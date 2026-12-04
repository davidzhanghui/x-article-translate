#!/usr/bin/env python3
"""Build daily HTML pages, EPUBs, catalog.json and index.html for x-kol-daily.

Usage:
  python3 tools/build_feed.py [--force] [--date YYYY-MM-DD]

The catalog follows the schema consumed by easylib's Online Library tab:
  id, title, author, publishedAt, summary, epub, sha256, fileSize
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import os
import re
import sys
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
import render_md  # noqa: E402

BUILDER_VERSION = "1"
STATE_PATH = ROOT / ".feed-state.json"
CATALOG_PATH = ROOT / "catalog.json"
INDEX_PATH = ROOT / "index.html"

CSS = """
:root{color-scheme:light dark}
body{margin:0;padding:0 16px 72px;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Noto Sans CJK SC",sans-serif;line-height:1.75;background:#FAFAF7;color:#1A1A1A}
main{max-width:860px;margin:0 auto}
header{padding:32px 0 20px;border-bottom:1px solid #E5E4DC;margin-bottom:24px}
h1{font-size:1.6rem;margin:0 0 6px}
h2{font-size:1.15rem;margin:28px 0 8px;padding-top:8px;border-top:1px solid #E5E4DC}
h3{font-size:1rem;margin:20px 0 6px}
p{margin:8px 0}
blockquote{margin:8px 0;padding:4px 0 4px 14px;border-left:3px solid #D97757;color:#4A4A45}
ul,ol{padding-left:22px}
a{color:#A85533}
code{background:#F5F5F0;padding:1px 4px;border-radius:4px}
@media (prefers-color-scheme:dark){body{background:#1A1714;color:#F5F0E8}header{border-color:#2E2924}h2{border-color:#2E2924}blockquote{color:#C8C0B6;border-color:#E89572}a{color:#F5B493}code{background:#2A2520}}
"""

XHTML = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
<h1>{title}</h1>
{body}
</body>
</html>
"""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fix_xhtml(body: str) -> str:
    body = body.replace("<br>", "<br/>").replace("<hr>", "<hr/>")
    body = re.sub(r"<img([^>]*?)(?<!/)>", r"<img\1/>", body)
    return body


def plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`>#]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def md_title(md: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md, re.M)
    return m.group(1).strip() if m else fallback


def md_subtitle(md: str) -> str:
    m = re.search(r"^>\s*抓取范围[：:]\s*(.+)$", md, re.M)
    if m:
        return plain(m.group(1))
    accounts = len(re.findall(r"^###\s+", md, re.M))
    entries = len(re.findall(r"^- \*\*", md, re.M))
    if accounts:
        return f"{accounts} 个账号 · {entries} 条推文"
    m = re.search(r"共\s*(\d+)\s*个账号", md)
    return f"历史日报 · {m.group(1)} 个账号" if m else "历史日报"


def md_summary(md: str) -> str:
    m = re.search(r"^##\s+全局总结\s*$(.*?)(?=^##\s+|\Z)", md, re.M | re.S)
    block = m.group(1) if m else md
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith(("#", ">", "-", "*", "|")):
            continue
        text = plain(line)
        if text:
            return text[:220]
    return ""


def extract_long_ids(md: str) -> list[str]:
    return list(dict.fromkeys(re.findall(r"\]\(long/(\d+)\.html\)", md)))


def split_daily(md: str) -> list[tuple[str, str]]:
    """Return (chapter title, markdown body) for a daily report."""
    chapters: list[tuple[str, str]] = []
    title = md_title(md, "X KOL 日报")
    # Global summary + failures: everything before "## 账号动态".
    m = re.search(r"^##\s+账号动态\s*$", md, re.M)
    if m:
        head = md[: m.start()]
        rest = md[m.end():]
    else:
        first = re.search(r"^###\s+", md, re.M)
        if first:
            head = md[: first.start()]
            rest = md[first.start():]
        else:
            head, rest = md, ""
    head = re.sub(r"^#\s+.+$", "", head, count=1, flags=re.M).strip()
    if head:
        chapters.append(("全局总结", head))

    if rest:
        parts = re.split(r"(?m)^###\s+", rest)
        for part in parts:
            part = part.strip()
            if not part:
                continue
            lines = part.splitlines()
            chapter_title = lines[0].strip()
            body = "\n".join(lines[1:]).strip()
            chapters.append((chapter_title, body))

        fail = re.search(r"^##\s+抓取失败\s*$(.*)\Z", rest, re.M | re.S)
        if fail and fail.group(1).strip():
            chapters.append(("抓取失败", fail.group(1).strip()))
    return chapters


def split_generic(md: str) -> list[tuple[str, str]]:
    """Split a legacy markdown doc by H2 headings."""
    title = md_title(md, "X KOL 日报")
    body = re.sub(r"^#\s+.+$", "", md, count=1, flags=re.M).strip()
    parts = re.split(r"(?m)^##\s+", body)
    if len(parts) <= 1:
        return [(title, body)]
    chapters: list[tuple[str, str]] = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        lines = part.splitlines()
        chapters.append((lines[0].strip(), "\n".join(lines[1:]).strip()))
    return chapters


def long_chapters(date_dir: Path, md: str) -> list[tuple[str, str]]:
    chapters: list[tuple[str, str]] = []
    for long_id in extract_long_ids(md):
        p = date_dir / "long" / f"{long_id}.md"
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        title = md_title(text, f"长帖 {long_id}")
        body = re.sub(r"^#\s+.+$", "", text, count=1, flags=re.M).strip()
        chapters.append((f"长帖：{title}", body))
    return chapters


def build_epub(date_dir: Path, md_path: Path, out_path: Path) -> None:
    md = md_path.read_text(encoding="utf-8")
    title = md_title(md, f"X KOL 日报 · {date_dir.name}")
    is_daily = md_path.name == "daily.md"
    base = split_daily(md) if is_daily else split_generic(md)
    if not base:
        base = [(title, md)]

    long_pairs: list[tuple[str, str, str]] = []
    for long_id in extract_long_ids(md):
        lp = date_dir / "long" / f"{long_id}.md"
        if not lp.exists():
            continue
        text = lp.read_text(encoding="utf-8")
        ltitle = md_title(text, f"长帖 {long_id}")
        lbody = re.sub(r"^#\s+.+$", "", text, count=1, flags=re.M).strip()
        long_pairs.append((long_id, f"长帖：{ltitle}", lbody))

    long_target = {lid: f"chapter-{len(base) + i:03d}.xhtml" for i, (lid, _, _) in enumerate(long_pairs)}
    chapters = list(base) + [(t, b) for _, t, b in long_pairs]
    for i, (_, body) in enumerate(chapters):
        for lid, target in long_target.items():
            body = body.replace(f"](long/{lid}.html)", f"]({target})")
        chapters[i] = (chapters[i][0], body)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    book_id = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"x-kol-daily-{date_dir.name}"))
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    manifest = ['    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '    <item id="css" href="style.css" media-type="text/css"/>']
    spine = []
    nav_items = []
    chapter_files: list[tuple[str, str, str]] = []
    for idx, (chap_title, body) in enumerate(chapters):
        name = f"chapter-{idx:03d}.xhtml"
        cid = f"ch{idx:03d}"
        html_body, _ = render_md.convert(body)
        html_body = fix_xhtml(html_body)
        content = XHTML.format(title=xml_escape(chap_title), body=html_body)
        chapter_files.append((name, cid, chap_title))
        manifest.append(f'    <item id="{cid}" href="{name}" media-type="application/xhtml+xml"/>')
        spine.append(f'    <itemref idref="{cid}"/>')
        nav_items.append(f'      <li><a href="{name}">{xml_escape(chap_title)}</a></li>')

    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{xml_escape(book_id)}</dc:identifier>
    <dc:title>{xml_escape(title)}</dc:title>
    <dc:creator>david-kol-x-news</dc:creator>
    <dc:language>zh-CN</dc:language>
    <dc:date>{date_dir.name}</dc:date>
    <meta property="dcterms:modified">{modified}</meta>
  </metadata>
  <manifest>
{chr(10).join(manifest)}
  </manifest>
  <spine toc="ncx">
{chr(10).join(spine)}
  </spine>
</package>
"""

    nav = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN" lang="zh-CN">
<head><meta charset="utf-8"/><title>目录</title></head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>目录</h1>
    <ol>
{chr(10).join(nav_items)}
    </ol>
  </nav>
</body>
</html>
"""

    nav_points = []
    for order, (name, _, chap_title) in enumerate(chapter_files, start=1):
        nav_points.append(f"""    <navPoint id="np{order}" playOrder="{order}">
      <navLabel><text>{xml_escape(chap_title)}</text></navLabel>
      <content src="{name}"/>
    </navPoint>""")
    ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{xml_escape(book_id)}"/>
    <meta name="dtb:depth" content="1"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle><text>{xml_escape(title)}</text></docTitle>
  <navMap>
{chr(10).join(nav_points)}
  </navMap>
</ncx>
"""

    container = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""

    tmp = out_path.with_suffix(".epub.tmp")
    with zipfile.ZipFile(tmp, "w") as zf:
        zf.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", ncx, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/style.css", CSS.strip(), compress_type=zipfile.ZIP_DEFLATED)
        for name, _, chap_title in chapter_files:
            idx = int(re.search(r"(\d+)", name).group(1))
            body, _ = render_md.convert(chapters[idx][1])
            content = XHTML.format(title=xml_escape(chap_title), body=fix_xhtml(body))
            zf.writestr(f"OEBPS/{name}", content, compress_type=zipfile.ZIP_DEFLATED)
    os.replace(tmp, out_path)


def render_daily_html(date_dir: Path, md_path: Path) -> Path:
    html_path = date_dir / "daily.html"
    render_md.render(str(md_path))
    produced = md_path.with_suffix(".html")
    if produced != html_path and produced.exists():
        produced.replace(html_path)
    return html_path


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_state(state: dict) -> None:
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def date_dirs() -> list[Path]:
    return sorted([p for p in ROOT.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.name)], reverse=True)


def process_date(date_dir: Path, state: dict, force: bool) -> dict | None:
    daily = date_dir / "daily.md"
    legacy = date_dir / "x-kol-daily.md"
    md_path = daily if daily.exists() else legacy if legacy.exists() else None
    if md_path is None:
        return None

    if md_path.name == "daily.md":
        html_path = render_daily_html(date_dir, md_path)
    else:
        html_path = date_dir / "x-kol-daily.html"

    md = md_path.read_text(encoding="utf-8")
    title = md_title(md, f"X KOL 日报 · {date_dir.name}")
    epub_name = f"x-kol-daily-{date_dir.name}.epub"
    epub_path = date_dir / epub_name

    source_hash = sha256_bytes((md + BUILDER_VERSION).encode("utf-8"))
    prev = state.get(date_dir.name, {})
    if force or prev.get("sourceHash") != source_hash or not epub_path.exists():
        build_epub(date_dir, md_path, epub_path)
    state[date_dir.name] = {"sourceHash": source_hash, "epub": epub_name}

    return {
        "id": f"x-kol-daily-{date_dir.name}",
        "title": title,
        "subtitle": md_subtitle(md),
        "author": "david-kol-x-news",
        "publishedAt": date_dir.name,
        "summary": md_summary(md),
        "estimatedMinutes": max(1, round(len(md) / 700)),
        "imageCount": 0,
        "epub": f"{date_dir.name}/{epub_name}",
        "webUrl": f"{date_dir.name}/{html_path.name}",
        "sha256": sha256_file(epub_path),
        "fileSize": epub_path.stat().st_size,
    }


def build_catalog(items: list[dict]) -> None:
    catalog = {
        "schemaVersion": 1,
        "id": "x-kol-daily",
        "title": "X KOL 日报",
        "description": "22 位 X KOL 每日推文简报：逐条翻译、作者总结、全局总结，长帖附完整原文与译文。",
        "category": "KOL 日报",
        "homepage": "https://x-article-translate.zkf15138.workers.dev/x-kol-daily/",
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "items": sorted(items, key=lambda x: x["publishedAt"], reverse=True),
    }
    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def index_card(date_dir: Path) -> str:
    daily = date_dir / "daily.md"
    legacy = date_dir / "x-kol-daily.md"
    md = daily if daily.exists() else legacy if legacy.exists() else None
    epub = date_dir / f"x-kol-daily-{date_dir.name}.epub"
    web = date_dir / "daily.html"
    if not web.exists():
        web = date_dir / "x-kol-daily.html"
    long_count = len(list((date_dir / "long").glob("*.html"))) if (date_dir / "long").exists() else len(list(date_dir.glob("long-*.html")))

    title = md_title(md.read_text(encoding="utf-8"), f"X KOL 日报 · {date_dir.name}") if md else f"{date_dir.name} 历史长帖"
    subtitle = md_subtitle(md.read_text(encoding="utf-8")) if md else "旧版格式归档"

    links = []
    if web.exists():
        links.append(f'<a href="{date_dir.name}/{web.name}">网页版</a>')
    if epub.exists():
        links.append(f'<a href="{date_dir.name}/{epub.name}">EPUB</a>')
    if md:
        links.append(f'<a href="{date_dir.name}/{md.name}">Markdown</a>')
    if not links and (date_dir / "long").exists():
        files = sorted(p.name for p in (date_dir / "long").glob("*.html"))
        links = [f'<a href="{date_dir.name}/long/{f}">{html.escape(f)}</a>' for f in files[:6]]
    elif not links:
        files = sorted(p.name for p in date_dir.glob("long-*.html"))
        links = [f'<a href="{date_dir.name}/{f}">{html.escape(f)}</a>' for f in files[:6]]

    return f"""    <article class="card">
      <div class="card-meta"><span>{date_dir.name}</span>{f'<span>· {long_count} 个长帖</span>' if long_count else ''}</div>
      <h2>{html.escape(title)}</h2>
      <p class="sub">{html.escape(subtitle)}</p>
      <div class="links">{' · '.join(links)}</div>
    </article>"""


def build_index() -> None:
    cards = "\n".join(index_card(d) for d in date_dirs())
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<title>X KOL 日报 · 22 位 KOL 每日推文简报</title>
<style>
:root{{--bg:#FAFAF7;--surface:#FFF;--text:#1A1A1A;--muted:#4A4A45;--subtle:#6B6B66;--accent:#D97757;--accent-strong:#A85533;--border:#E5E4DC;--soft:#FBEEE6}}
@media (prefers-color-scheme:dark){{:root{{--bg:#1A1714;--surface:#221E1A;--text:#F5F0E8;--muted:#C8C0B6;--subtle:#9A938A;--accent:#E89572;--accent-strong:#F5B493;--border:#2E2924;--soft:#3A2A22}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Inter","PingFang SC","Noto Sans CJK SC",sans-serif;line-height:1.6}}
main{{max-width:860px;margin:0 auto;padding:40px 20px 80px}}
.top{{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:8px}}
h1{{font-size:1.7rem;margin:0}}
.back{{color:var(--accent-strong);text-decoration:none;font-size:14px}}
.hero{{color:var(--muted);margin:0 0 28px;font-size:15px}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:20px 22px;margin-bottom:14px}}
.card-meta{{display:flex;gap:8px;color:var(--subtle);font-size:12px;margin-bottom:6px}}
.card h2{{font-size:1.05rem;margin:0 0 6px;line-height:1.4}}
.sub{{margin:0 0 10px;color:var(--muted);font-size:13px}}
.links{{font-size:13px;display:flex;flex-wrap:wrap;gap:10px}}
.links a{{color:var(--accent-strong);text-decoration:none}}
.links a:hover{{text-decoration:underline}}
footer{{margin-top:32px;color:var(--subtle);font-size:12px}}
</style>
</head>
<body>
<main>
  <div class="top">
    <h1>X KOL 日报</h1>
    <a class="back" href="../index.html">← 返回长文研读库</a>
  </div>
  <p class="hero">22 位 X KOL 的每日推文简报：逐条翻译、作者总结、全局总结；每日一个 EPUB，可在轻阅 EasyLib 的「文库」中订阅。</p>
{cards}
  <footer>订阅源：<code>catalog.json</code> · 由 david-kol-x-news 自动生成</footer>
</main>
</body>
</html>
"""
    INDEX_PATH.write_text(page, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="仅刷新指定日期")
    ap.add_argument("--force", action="store_true", help="强制重建 EPUB")
    args = ap.parse_args()

    state = load_state()
    items = []
    for d in date_dirs():
        if args.date and d.name != args.date:
            if state.get(d.name):
                continue
        item = process_date(d, state, args.force)
        if item:
            items.append(item)
    # rebuild catalog from all dates, not only the filtered one
    all_items = []
    for d in date_dirs():
        item = None
        epub = d / f"x-kol-daily-{d.name}.epub"
        if epub.exists():
            md = d / "daily.md" if (d / "daily.md").exists() else d / "x-kol-daily.md" if (d / "x-kol-daily.md").exists() else None
            if md:
                title = md_title(md.read_text(encoding="utf-8"), f"X KOL 日报 · {d.name}")
                web = d / "daily.html" if (d / "daily.html").exists() else d / "x-kol-daily.html"
                all_items.append({
                    "id": f"x-kol-daily-{d.name}",
                    "title": title,
                    "subtitle": md_subtitle(md.read_text(encoding="utf-8")),
                    "author": "david-kol-x-news",
                    "publishedAt": d.name,
                    "summary": md_summary(md.read_text(encoding="utf-8")),
                    "estimatedMinutes": max(1, round(len(md.read_text(encoding="utf-8")) / 700)),
                    "imageCount": 0,
                    "epub": f"{d.name}/{epub.name}",
                    "webUrl": f"{d.name}/{web.name}" if web.exists() else f"{d.name}/daily.html",
                    "sha256": sha256_file(epub),
                    "fileSize": epub.stat().st_size,
                })
    build_catalog(all_items)
    save_state(state)
    build_index()
    print(f"catalog: {len(all_items)} items; index rebuilt")


if __name__ == "__main__":
    main()
