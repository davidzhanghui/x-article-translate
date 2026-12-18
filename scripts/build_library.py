#!/usr/bin/env python3
"""
Build standard EPUB 3 packages and catalog.json for x-article-translate.

Usage:
    source .venv/bin/activate
    python scripts/build_library.py
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import mimetypes
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from xml.sax.saxutils import escape as xml_escape

import markdown

try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None
    ImageOps = None

EPUB_IMAGE_MAX_WIDTH = 1600
EPUB_JPEG_QUALITY = 82

ROOT = Path(__file__).resolve().parent.parent
EPUBS_DIR = ROOT / "epubs"
CATALOG_PATH = ROOT / "catalog.json"
INDEX_HTML_PATH = ROOT / "index.html"

FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)
SKIP_DIRS = {".git", ".github", ".venv", ".vercel", ".wrangler", "epubs", "scripts", "node_modules"}
MMDC_BIN = shutil.which("mmdc")

EPUB_CSS = """\
@charset "UTF-8";

html, body {
  margin: 0;
  padding: 0;
  line-height: 1.75;
  word-wrap: break-word;
  overflow-wrap: break-word;
}

.article-meta {
  border-left: 3px solid rgba(217, 119, 87, 0.85);
  background: rgba(128, 128, 128, 0.08);
  padding: 0.75em 1em;
  margin: 0 0 1.4em 0;
  border-radius: 6px;
  font-size: 0.92em;
}

.article-meta p {
  margin: 0.3em 0;
  text-indent: 0;
}

.article-cover {
  margin: 0 0 1.2em 0;
  text-align: center;
}

.article-cover img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
}

h1 {
  font-size: 1.45em;
  line-height: 1.35;
  margin: 0.4em 0 0.75em 0;
  font-weight: 700;
}

h2 {
  font-size: 1.25em;
  line-height: 1.4;
  margin: 1.4em 0 0.65em 0;
  padding-bottom: 0.25em;
  border-bottom: 1px solid rgba(128, 128, 128, 0.25);
  font-weight: 700;
}

h3 {
  font-size: 1.1em;
  line-height: 1.45;
  margin: 1.2em 0 0.5em 0;
  font-weight: 600;
}

p {
  margin: 0.75em 0;
}

blockquote {
  margin: 1em 0;
  padding: 0.55em 0.95em;
  border-left: 3px solid rgba(128, 128, 128, 0.45);
  background: rgba(128, 128, 128, 0.06);
  border-radius: 4px;
}

blockquote p {
  margin: 0.35em 0;
}

ul, ol {
  margin: 0.7em 0;
  padding-left: 1.5em;
}

li {
  margin: 0.35em 0;
}

hr {
  border: 0;
  border-top: 1px solid rgba(128, 128, 128, 0.25);
  margin: 1.4em 0;
}

img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0.9em auto;
  border-radius: 6px;
}

pre {
  background: rgba(128, 128, 128, 0.1);
  padding: 0.75em 0.9em;
  border-radius: 6px;
  overflow-x: auto;
  font-size: 0.88em;
  line-height: 1.55;
  white-space: pre-wrap;
  word-break: break-word;
}

code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.9em;
  background: rgba(128, 128, 128, 0.12);
  padding: 0.1em 0.32em;
  border-radius: 4px;
}

pre code {
  background: transparent;
  padding: 0;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 1em 0;
  font-size: 0.9em;
}

th, td {
  border: 1px solid rgba(128, 128, 128, 0.3);
  padding: 0.45em 0.6em;
  text-align: left;
  vertical-align: top;
}

th {
  background: rgba(128, 128, 128, 0.1);
  font-weight: 600;
}

.diagram-card {
  margin: 1.1em 0;
  padding: 0.85em 1em;
  border: 1px solid rgba(128, 128, 128, 0.3);
  border-radius: 8px;
  background: rgba(128, 128, 128, 0.05);
}

.diagram-title {
  font-size: 0.85em;
  font-weight: 600;
  opacity: 0.75;
  margin: 0 0 0.6em 0;
}

.diagram-steps {
  list-style: none;
  padding: 0;
  margin: 0;
}

.diagram-step {
  margin: 0.4em 0;
  padding: 0.45em 0.7em;
  border-left: 3px solid rgba(217, 119, 87, 0.8);
  background: rgba(128, 128, 128, 0.07);
  border-radius: 4px;
  font-size: 0.92em;
}

.diagram-arrow {
  text-align: center;
  opacity: 0.55;
  font-size: 0.85em;
  margin: 0.15em 0;
}

.diagram-svg {
  margin: 1em 0;
  text-align: center;
}

.diagram-svg svg {
  max-width: 100%;
  height: auto;
}
"""


@dataclass
class HeadingAnchor:
    level: int
    title: str
    anchor_id: str


@dataclass
class ChapterDoc:
    filename: str
    id_ref: str
    title: str
    xhtml: str
    subheadings: List[HeadingAnchor] = field(default_factory=list)


@dataclass
class ArticleMeta:
    slug: str
    rel_dir: str  # relative to repo root, e.g. 2026/12/<slug>
    dir_path: Path
    md_path: Path
    title: str
    subtitle: str
    author: str
    published_at: str
    source_url: str
    summary: str
    estimated_minutes: int
    image_count: int
    cover_rel: Optional[str]  # relative to repo root
    cover_local: Optional[Path]
    web_rel: Optional[str]


def discover_article_dirs(root: Path) -> List[Path]:
    """Recursively discover article directories containing <slug>/<slug>-zh.md (supports YYYY/MM/<slug>/ and other layouts)."""
    found: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS and not d.startswith(".") and d != "images"
        )
        cur = Path(dirpath)
        if cur == root:
            continue
        slug = cur.name
        if f"{slug}-zh.md" in filenames:
            found.append(cur)
            dirnames[:] = []  # Do not descend inside an article directory
    return sorted(found)


def strip_markdown_inline(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_~]+", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def clean_title(raw: str) -> str:
    title = raw.strip()
    title = re.sub(
        r"[（(]概要总结\s*[·•]\s*(?:全文翻译|原文归档|完整原文|原文收录)\s*[·•]\s*评论洞察[）)]$",
        "",
        title,
    )
    return title.strip()


def extract_meta_field(lines: List[str], field_names: List[str]) -> str:
    for line in lines[:35]:
        stripped = line.lstrip("> ").strip()
        for name in field_names:
            m = re.match(rf"^\*\*{re.escape(name)}\*\*[：:]\s*(.+)$", stripped)
            if m:
                return m.group(1).strip()
    return ""


def extract_summary(md_text: str) -> str:
    m = re.search(
        r"^###\s+1\.1[^\n]*\n+(.+?)(?:\n\n|\n###|\n##|\Z)",
        md_text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if m:
        return strip_markdown_inline(m.group(1))
    # Fallback: first non-meta paragraph
    for block in md_text.split("\n\n"):
        b = block.strip()
        if not b or b.startswith(("#", ">", "![", "---", "```")):
            continue
        return strip_markdown_inline(b)[:240]
    return ""


def estimate_reading_minutes(md_text: str) -> int:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", md_text))
    latin = len(re.findall(r"[A-Za-z0-9]+", md_text))
    total_units = cjk + latin * 0.6
    return max(3, int(round(total_units / 420.0)))


def parse_article_meta(article_dir: Path) -> Optional[ArticleMeta]:
    slug = article_dir.name
    md_path = article_dir / f"{slug}-zh.md"
    if not md_path.is_file():
        return None

    md_text = md_path.read_text(encoding="utf-8")
    lines = md_text.splitlines()

    raw_title = slug
    for line in lines[:10]:
        if line.startswith("# "):
            raw_title = line[2:].strip()
            break

    title = clean_title(raw_title)
    subtitle = strip_markdown_inline(extract_meta_field(lines, ["英文原标题", "原标题"]))
    if subtitle == title:
        subtitle = ""
    author = strip_markdown_inline(extract_meta_field(lines, ["作者"])) or "未知作者"

    raw_date = extract_meta_field(lines, ["发布时间", "发布日期"])
    dm = re.search(r"(\d{4}-\d{2}-\d{2})", raw_date)
    published_at = dm.group(1) if dm else "2026-01-01"

    raw_url = extract_meta_field(lines, ["原文链接"])
    um = re.search(r"https?://[^\s）)]+", raw_url)
    source_url = um.group(0) if um else ""

    summary = extract_summary(md_text)
    estimated_minutes = estimate_reading_minutes(md_text)

    images_dir = article_dir / "images"
    image_files: List[Path] = []
    if images_dir.is_dir():
        image_files = sorted(
            p for p in images_dir.iterdir()
            if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}
        )

    cover_local: Optional[Path] = None
    for candidate in ("cover.jpg", "cover.jpeg", "cover.png", "cover.webp"):
        p = images_dir / candidate
        if p.is_file():
            cover_local = p
            break
    if cover_local is None and image_files:
        cover_local = image_files[0]

    cover_rel = cover_local.relative_to(ROOT).as_posix() if cover_local else None
    web_html = article_dir / f"{slug}-zh.html"
    web_rel = web_html.relative_to(ROOT).as_posix() if web_html.is_file() else None
    rel_dir = article_dir.relative_to(ROOT).as_posix()

    return ArticleMeta(
        slug=slug,
        rel_dir=rel_dir,
        dir_path=article_dir,
        md_path=md_path,
        title=title,
        subtitle=subtitle,
        author=author,
        published_at=published_at,
        source_url=source_url,
        summary=summary,
        estimated_minutes=estimated_minutes,
        image_count=len(image_files),
        cover_rel=cover_rel,
        cover_local=cover_local,
        web_rel=web_rel,
    )


def render_mermaid_to_xhtml(code: str) -> str:
    """Render Mermaid block to inline SVG if mmdc is installed, else structured XHTML diagram card."""
    mmdc = MMDC_BIN
    if mmdc:
        with tempfile.TemporaryDirectory() as tmpdir:
            in_file = Path(tmpdir) / "diagram.mmd"
            out_file = Path(tmpdir) / "diagram.svg"
            in_file.write_text(code, encoding="utf-8")
            proc = subprocess.run(
                [mmdc, "-i", str(in_file), "-o", str(out_file), "-b", "transparent"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=30,
            )
            if proc.returncode == 0 and out_file.is_file():
                svg_text = out_file.read_text(encoding="utf-8")
                svg_start = svg_text.find("<svg")
                if svg_start != -1:
                    return f'<div class="diagram-svg">{svg_text[svg_start:]}</div>'

    # Structured fallback parser for flowchart / graph diagrams
    nodes: Dict[str, str] = {}
    ordered_nodes: List[str] = []
    edges: List[Tuple[str, str, str]] = []

    node_pattern = re.compile(
        r'\b([A-Za-z0-9_]+)\s*(?:\["([^"]+)"\]|\["?([^"\]]+)"?\]|\("([^"]+)"\)|\(\("([^"]+)"\)\)|\{("?[^}"]+"?)\})'
    )
    edge_pattern = re.compile(
        r'\b([A-Za-z0-9_]+)\b[^-\n]*?--+(?:\s*\|([^|]+)\|\s*)?>+\s*(?:\|([^|]+)\|\s*)?([A-Za-z0-9_]+)'
    )

    for raw_line in code.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(("%%", "flowchart", "graph", "subgraph", "end", "style", "classDef", "class ")):
            continue
        for m in node_pattern.finditer(line):
            nid = m.group(1)
            label = next((g for g in m.groups()[1:] if g), "").strip().strip('"')
            label = re.sub(r"<br\s*/?>", " · ", label, flags=re.IGNORECASE)
            if label and nid not in nodes:
                nodes[nid] = label
                ordered_nodes.append(nid)
        for em in edge_pattern.finditer(line):
            src, l1, l2, dst = em.group(1), em.group(2), em.group(3), em.group(4)
            edge_label = (l1 or l2 or "").strip()
            edges.append((src, edge_label, dst))

    if nodes:
        # Check if it's a linear chain or branching tree
        out_counts: Dict[str, int] = {}
        for src, _, _ in edges:
            out_counts[src] = out_counts.get(src, 0) + 1
        is_linear = bool(edges) and all(c <= 1 for c in out_counts.values())

        items_html: List[str] = []
        if is_linear:
            for idx, nid in enumerate(ordered_nodes):
                text = html.escape(nodes[nid])
                items_html.append(f'<li class="diagram-step">{text}</li>')
                if idx < len(ordered_nodes) - 1:
                    items_html.append('<li class="diagram-arrow">↓</li>')
        else:
            for src, elabel, dst in edges:
                s_txt = html.escape(nodes.get(src, src))
                d_txt = html.escape(nodes.get(dst, dst))
                arrow = f" —[{html.escape(elabel)}]→ " if elabel else " → "
                items_html.append(f'<li class="diagram-step">{s_txt}{arrow}{d_txt}</li>')
            if not items_html:
                for nid in ordered_nodes:
                    items_html.append(f'<li class="diagram-step">{html.escape(nodes[nid])}</li>')

        return (
            '<div class="diagram-card">'
            '<p class="diagram-title">结构示意图</p>'
            f'<ul class="diagram-steps">{"".join(items_html)}</ul>'
            "</div>"
        )

    return f"<pre><code>{html.escape(code.strip())}</code></pre>"


def preprocess_markdown_for_epub(md_text: str) -> Tuple[str, Dict[str, str]]:
    """Replace mermaid fenced blocks with placeholders and normalize image paths."""
    placeholders: Dict[str, str] = {}
    counter = 0

    def repl_mermaid(match: re.Match) -> str:
        nonlocal counter
        counter += 1
        token = f"MERMAIDPLACEHOLDERTOKEN{counter}END"
        placeholders[token] = render_mermaid_to_xhtml(match.group(1))
        return f"\n\n{token}\n\n"

    processed = re.sub(
        r"```mermaid\s*\n(.*?)```",
        repl_mermaid,
        md_text,
        flags=re.DOTALL,
    )
    # Normalize ./images/... to images/... for EPUB OEBPS layout
    processed = processed.replace("](./images/", "](images/")
    processed = processed.replace('src="./images/', 'src="images/')
    return processed, placeholders


def sanitize_xhtml_fragment(fragment: str) -> str:
    """Convert HTML5 fragment from python-markdown into valid self-closed XHTML."""
    # Self-close void elements for strict XHTML compatibility
    void_tags = ("img", "br", "hr", "meta", "link", "input", "col", "source")
    for tag in void_tags:
        fragment = re.sub(
            rf"<{tag}(\s[^>]*?)(?<!/)>",
            rf"<{tag}\1 />",
            fragment,
            flags=re.IGNORECASE,
        )
        fragment = re.sub(
            rf"<{tag}>",
            rf"<{tag} />",
            fragment,
            flags=re.IGNORECASE,
        )
    # Remove lazy loading attribute for offline EPUB rendering reliability
    fragment = re.sub(r'\s+loading="lazy"', "", fragment)
    return fragment


def markdown_to_chapter_xhtml(
    md_body: str,
    chapter_title: str,
    chapter_prefix: str,
    header_html: str = "",
) -> Tuple[str, List[HeadingAnchor]]:
    processed, placeholders = preprocess_markdown_for_epub(md_body)
    md_conv = markdown.Markdown(
        extensions=["extra", "fenced_code", "tables", "sane_lists"],
        output_format="xhtml",
    )
    body_html = md_conv.convert(processed)

    for token, diagram_html in placeholders.items():
        body_html = body_html.replace(f"<p>{token}</p>", diagram_html)
        body_html = body_html.replace(token, diagram_html)

    body_html = sanitize_xhtml_fragment(body_html)

    # Inject deterministic anchor IDs into h2 and h3 headings for EPUB TOC
    subheadings: List[HeadingAnchor] = []
    heading_counter = 0

    def add_heading_id(match: re.Match) -> str:
        nonlocal heading_counter
        level = int(match.group(1))
        attrs = match.group(2) or ""
        inner = match.group(3)
        plain = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        heading_counter += 1
        anchor_id = f"{chapter_prefix}-h{heading_counter}"
        if plain and level in (2, 3):
            subheadings.append(HeadingAnchor(level=level, title=plain, anchor_id=anchor_id))
        if "id=" in attrs:
            return match.group(0)
        return f'<h{level}{attrs} id="{anchor_id}">{inner}</h{level}>'

    body_html = re.sub(
        r"<h([23])([^>]*)>(.*?)</h\1>",
        add_heading_id,
        body_html,
        flags=re.DOTALL | re.IGNORECASE,
    )

    xhtml = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <title>{xml_escape(chapter_title)}</title>
  <link rel="stylesheet" type="text/css" href="style.css" />
</head>
<body>
{header_html}
{body_html}
</body>
</html>
"""
    return xhtml, subheadings


def split_article_sections(md_text: str) -> List[Tuple[str, str, str]]:
    """
    Split a three-part translation markdown into (id_ref, chapter_title, markdown_body).
    Prefers top-level '## 第X部分' boundaries so subheadings inside the translation stay
    as smooth in-chapter TOC anchors; falls back to all '##' headings otherwise.
    """
    matches = list(re.finditer(r"^##\s+第[一二三四五六七八九十]+部分[：:\s].+$", md_text, flags=re.MULTILINE))
    if not matches:
        matches = list(re.finditer(r"^##\s+(.+)$", md_text, flags=re.MULTILINE))
    if not matches:
        return [("ch01", "正文内容", md_text)]

    sections: List[Tuple[str, str, str]] = []
    for idx, m in enumerate(matches):
        heading_line = re.sub(r"^##\s+", "", m.group(0)).strip()
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(md_text)
        chunk = md_text[start:end].strip()
        chunk = re.sub(r"\n---\s*$", "", chunk).strip()
        clean_sec_title = re.sub(r"^第[一二三四五六七八九十]+部分[：:]\s*", "", heading_line).strip()
        if not clean_sec_title:
            clean_sec_title = heading_line
        sections.append((f"ch{idx + 1:02d}", clean_sec_title, chunk))
    return sections


def build_intro_header_html(meta: ArticleMeta) -> str:
    parts: List[str] = [f"<h1>{xml_escape(meta.title)}</h1>"]
    meta_rows: List[str] = []
    if meta.subtitle:
        meta_rows.append(f"<p><strong>原标题：</strong>{xml_escape(meta.subtitle)}</p>")
    meta_rows.append(f"<p><strong>作者：</strong>{xml_escape(meta.author)}</p>")
    meta_rows.append(f"<p><strong>发布日期：</strong>{xml_escape(meta.published_at)}</p>")
    if meta.source_url:
        safe_url = xml_escape(meta.source_url)
        meta_rows.append(
            f'<p><strong>原文链接：</strong><a href="{safe_url}">{safe_url}</a></p>'
        )
    parts.append(f'<div class="article-meta">{"".join(meta_rows)}</div>')

    if meta.cover_local is not None:
        cover_name = xml_escape(meta.cover_local.name)
        parts.append(
            f'<div class="article-cover"><img src="images/{cover_name}" alt="{xml_escape(meta.title)}" /></div>'
        )
    return "\n".join(parts)


def build_nav_xhtml(meta: ArticleMeta, chapters: List[ChapterDoc]) -> str:
    nav_items: List[str] = []
    for ch in chapters:
        sub_lis: List[str] = []
        for sub in ch.subheadings:
            # Skip subheading if identical to chapter title
            if sub.title == ch.title or ch.title in sub.title and sub.level == 2:
                continue
            sub_lis.append(
                f'          <li><a href="{xml_escape(ch.filename)}#{xml_escape(sub.anchor_id)}">{xml_escape(sub.title)}</a></li>'
            )
        if sub_lis:
            nested = "\n        <ol>\n" + "\n".join(sub_lis) + "\n        </ol>\n      "
        else:
            nested = ""
        nav_items.append(
            f'      <li><a href="{xml_escape(ch.filename)}">{xml_escape(ch.title)}</a>{nested}</li>'
        )

    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <title>目录 - {xml_escape(meta.title)}</title>
  <link rel="stylesheet" type="text/css" href="style.css" />
</head>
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


def build_toc_ncx(meta: ArticleMeta, chapters: List[ChapterDoc]) -> str:
    nav_points: List[str] = []
    play_order = 1
    for ch in chapters:
        ch_order = play_order
        play_order += 1
        child_points: List[str] = []
        for sub in ch.subheadings:
            if sub.title == ch.title or (ch.title in sub.title and sub.level == 2):
                continue
            sub_order = play_order
            play_order += 1
            child_points.append(
                f"""      <navPoint id="np-{sub_order}" playOrder="{sub_order}">
        <navLabel><text>{xml_escape(sub.title)}</text></navLabel>
        <content src="{xml_escape(ch.filename)}#{xml_escape(sub.anchor_id)}" />
      </navPoint>"""
            )
        children_xml = ("\n" + "\n".join(child_points) + "\n    ") if child_points else ""
        nav_points.append(
            f"""    <navPoint id="np-{ch_order}" playOrder="{ch_order}">
      <navLabel><text>{xml_escape(ch.title)}</text></navLabel>
      <content src="{xml_escape(ch.filename)}" />{children_xml}</navPoint>"""
        )

    return f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="urn:x-article-translate:{xml_escape(meta.slug)}" />
    <meta name="dtb:depth" content="2" />
    <meta name="dtb:totalPageCount" content="0" />
    <meta name="dtb:maxPageNumber" content="0" />
  </head>
  <docTitle><text>{xml_escape(meta.title)}</text></docTitle>
  <navMap>
{chr(10).join(nav_points)}
  </navMap>
</ncx>
"""


def build_content_opf(
    meta: ArticleMeta,
    chapters: List[ChapterDoc],
    image_files: List[Path],
) -> str:
    manifest_lines: List[str] = [
        '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav" />',
        '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml" />',
        '    <item id="style" href="style.css" media-type="text/css" />',
    ]
    spine_lines: List[str] = []

    for ch in chapters:
        manifest_lines.append(
            f'    <item id="{xml_escape(ch.id_ref)}" href="{xml_escape(ch.filename)}" media-type="application/xhtml+xml" />'
        )
        spine_lines.append(f'    <itemref idref="{xml_escape(ch.id_ref)}" />')

    cover_meta_line = ""
    for idx, img_path in enumerate(image_files):
        mime, _ = mimetypes.guess_type(img_path.name)
        media_type = mime or "image/jpeg"
        is_cover = meta.cover_local is not None and img_path.resolve() == meta.cover_local.resolve()
        item_id = "cover-image" if is_cover else f"img-{idx + 1:03d}"
        props = ' properties="cover-image"' if is_cover else ""
        if is_cover:
            cover_meta_line = '    <meta name="cover" content="cover-image" />'
        manifest_lines.append(
            f'    <item id="{item_id}" href="images/{xml_escape(img_path.name)}" media-type="{media_type}"{props} />'
        )

    modified_iso = f"{meta.published_at}T00:00:00Z"
    return f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="zh-CN">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">urn:x-article-translate:{xml_escape(meta.slug)}</dc:identifier>
    <dc:title>{xml_escape(meta.title)}</dc:title>
    <dc:creator>{xml_escape(meta.author)}</dc:creator>
    <dc:language>zh-CN</dc:language>
    <dc:date>{xml_escape(meta.published_at)}</dc:date>
    <dc:description>{xml_escape(meta.summary)}</dc:description>
    <meta property="dcterms:modified">{xml_escape(modified_iso)}</meta>
{cover_meta_line}
  </metadata>
  <manifest>
{chr(10).join(manifest_lines)}
  </manifest>
  <spine toc="ncx">
{chr(10).join(spine_lines)}
  </spine>
</package>
"""


def write_zip_entry(zf: zipfile.ZipFile, arcname: str, data: bytes, compress_type: int = zipfile.ZIP_DEFLATED) -> None:
    info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_TIME)
    info.compress_type = compress_type
    info.external_attr = 0o644 << 16
    zf.writestr(info, data, compress_type=compress_type)


def build_epub_for_article(meta: ArticleMeta, out_epub: Path) -> Tuple[str, int]:
    md_text = meta.md_path.read_text(encoding="utf-8")
    raw_sections = split_article_sections(md_text)

    chapters: List[ChapterDoc] = []
    for idx, (id_ref, sec_title, sec_md) in enumerate(raw_sections):
        header_html = build_intro_header_html(meta) if idx == 0 else ""
        filename = f"{id_ref}.xhtml"
        xhtml, subheadings = markdown_to_chapter_xhtml(
            md_body=sec_md,
            chapter_title=sec_title,
            chapter_prefix=id_ref,
            header_html=header_html,
        )
        chapters.append(
            ChapterDoc(
                filename=filename,
                id_ref=id_ref,
                title=sec_title,
                xhtml=xhtml,
                subheadings=subheadings,
            )
        )

    images_dir = meta.dir_path / "images"
    image_files: List[Path] = []
    if images_dir.is_dir():
        image_files = sorted(
            p for p in images_dir.iterdir()
            if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}
        )

    container_xml = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml" />
  </rootfiles>
</container>
"""
    content_opf = build_content_opf(meta, chapters, image_files)
    nav_xhtml = build_nav_xhtml(meta, chapters)
    toc_ncx = build_toc_ncx(meta, chapters)

    out_epub.parent.mkdir(parents=True, exist_ok=True)
    tmp_epub = out_epub.with_suffix(".epub.tmp")

    with zipfile.ZipFile(tmp_epub, "w") as zf:
        # EPUB spec requires mimetype to be first entry and uncompressed
        write_zip_entry(zf, "mimetype", b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        write_zip_entry(zf, "META-INF/container.xml", container_xml.encode("utf-8"))
        write_zip_entry(zf, "OEBPS/content.opf", content_opf.encode("utf-8"))
        write_zip_entry(zf, "OEBPS/nav.xhtml", nav_xhtml.encode("utf-8"))
        write_zip_entry(zf, "OEBPS/toc.ncx", toc_ncx.encode("utf-8"))
        write_zip_entry(zf, "OEBPS/style.css", EPUB_CSS.encode("utf-8"))

        for ch in chapters:
            write_zip_entry(zf, f"OEBPS/{ch.filename}", ch.xhtml.encode("utf-8"))

        for img_path in image_files:
            write_zip_entry(zf, f"OEBPS/images/{img_path.name}", optimize_image_for_epub(img_path))

    raw_bytes = tmp_epub.read_bytes()
    sha256_hex = hashlib.sha256(raw_bytes).hexdigest()
    file_size = len(raw_bytes)

    # Preserve existing file untouched if byte-identical
    if out_epub.is_file() and out_epub.read_bytes() == raw_bytes:
        tmp_epub.unlink()
    else:
        tmp_epub.replace(out_epub)

    return sha256_hex, file_size


def optimize_image_for_epub(img_path: Path) -> bytes:
    """Resize oversized images and re-encode with balanced compression for EPUB."""
    raw = img_path.read_bytes()
    if Image is None:
        return raw
    ext = img_path.suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
        return raw
    try:
        with Image.open(io.BytesIO(raw)) as im:
            im = ImageOps.exif_transpose(im)
            if im.width > EPUB_IMAGE_MAX_WIDTH:
                new_h = max(1, round(im.height * EPUB_IMAGE_MAX_WIDTH / im.width))
                im = im.resize((EPUB_IMAGE_MAX_WIDTH, new_h), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            if ext in {".jpg", ".jpeg"}:
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    bg = Image.new("RGB", im.size, (255, 255, 255))
                    rgba = im.convert("RGBA")
                    bg.paste(rgba, mask=rgba.split()[-1])
                    im = bg
                elif im.mode != "RGB":
                    im = im.convert("RGB")
                im.save(buf, format="JPEG", quality=EPUB_JPEG_QUALITY, optimize=True, progressive=True)
            elif ext == ".png":
                im.save(buf, format="PNG", optimize=True)
            elif ext == ".webp":
                im.save(buf, format="WEBP", quality=EPUB_JPEG_QUALITY, method=4)
            optimized = buf.getvalue()
            return optimized if 0 < len(optimized) < len(raw) else raw
    except Exception:
        return raw


def resolve_added_at(meta: ArticleMeta, prev_item: Optional[dict], now_iso: str) -> str:
    """Preserve existing addedAt; otherwise seed from git first-commit date or current UTC time."""
    if prev_item and isinstance(prev_item.get("addedAt"), str) and prev_item["addedAt"].strip():
        return prev_item["addedAt"].strip()
    try:
        rel_md = f"{meta.rel_dir}/{meta.slug}-zh.md"
        res = subprocess.run(
            ["git", "log", "--diff-filter=A", "--follow", "--format=%aI", "-n", "1", "--", rel_md],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=5,
        )
        iso = res.stdout.strip()
        if iso:
            dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone.utc)
            return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        pass
    return now_iso


def inject_epub_links_into_index(metas: List[ArticleMeta]) -> bool:
    """Idempotently add EPUB download button to each article card in index.html."""
    if not INDEX_HTML_PATH.is_file():
        return False

    original = INDEX_HTML_PATH.read_text(encoding="utf-8")
    updated = original

    for meta in metas:
        slug = meta.slug
        epub_href = f"./epubs/{slug}.epub"
        if epub_href in updated:
            continue
        for candidate_rel in (meta.rel_dir, slug):
            target = f'<a class="btn-ghost" href="./{candidate_rel}/comments-summary.md">评论</a>'
            if target in updated:
                replacement = (
                    f'{target}\n'
                    f'              <a class="btn-ghost" href="{epub_href}" download="{slug}.epub">EPUB</a>'
                )
                updated = updated.replace(target, replacement, 1)
                break

    if updated != original:
        INDEX_HTML_PATH.write_text(updated, encoding="utf-8")
        return True
    return False


def parse_cli_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build EPUB 3 packages and catalog.json")
    parser.add_argument(
        "--slug",
        action="append",
        default=[],
        help="Incrementally rebuild only specified article slug(s) plus any missing/modified EPUBs.",
    )
    return parser.parse_args()


def load_previous_catalog_items() -> Dict[str, dict]:
    if not CATALOG_PATH.is_file():
        return {}
    try:
        prev = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
        return {
            item["id"]: item
            for item in prev.get("items", [])
            if isinstance(item, dict) and item.get("id")
        }
    except Exception:
        return {}


def main() -> None:
    args = parse_cli_args()
    target_slugs = set(args.slug or [])
    incremental = bool(target_slugs)
    prev_items_by_id = load_previous_catalog_items()
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    article_dirs = discover_article_dirs(ROOT)

    metas: List[ArticleMeta] = []
    for d in article_dirs:
        meta = parse_article_meta(d)
        if meta is not None:
            metas.append(meta)

    metas.sort(key=lambda m: (m.published_at, m.slug), reverse=True)

    EPUBS_DIR.mkdir(parents=True, exist_ok=True)
    expected_epubs = {f"{m.slug}.epub" for m in metas}
    for stale in EPUBS_DIR.glob("*.epub"):
        if stale.name not in expected_epubs:
            stale.unlink()

    catalog_items = []
    rebuilt_count = 0
    reused_count = 0

    for meta in metas:
        epub_path = EPUBS_DIR / f"{meta.slug}.epub"
        prev_item = prev_items_by_id.get(meta.slug)

        can_reuse = (
            incremental
            and meta.slug not in target_slugs
            and prev_item is not None
            and epub_path.is_file()
            and prev_item.get("sha256")
            and isinstance(prev_item.get("fileSize"), int)
            and epub_path.stat().st_size == prev_item["fileSize"]
            and epub_path.stat().st_mtime >= meta.md_path.stat().st_mtime
        )

        if can_reuse:
            sha256_hex = prev_item["sha256"]
            file_size = prev_item["fileSize"]
            reused_count += 1
        else:
            sha256_hex, file_size = build_epub_for_article(meta, epub_path)
            rebuilt_count += 1
            print(f"  [EPUB] {meta.slug}.epub ({file_size / 1024:.1f} KB, sha256={sha256_hex[:12]})")

        catalog_items.append(
            {
                "id": meta.slug,
                "title": meta.title,
                "subtitle": meta.subtitle,
                "author": meta.author,
                "publishedAt": meta.published_at,
                "addedAt": resolve_added_at(meta, prev_item, now_iso),
                "summary": meta.summary,
                "estimatedMinutes": meta.estimated_minutes,
                "imageCount": meta.image_count,
                "cover": meta.cover_rel,
                "epub": f"epubs/{meta.slug}.epub",
                "webUrl": meta.web_rel,
                "sourceUrl": meta.source_url,
                "sha256": sha256_hex,
                "fileSize": file_size,
            }
        )

    # Only bump generatedAt when items change so git diff stays clean on no-op runs
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if CATALOG_PATH.is_file():
        try:
            prev = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
            if prev.get("items") == catalog_items and prev.get("generatedAt"):
                generated_at = prev["generatedAt"]
        except Exception:
            pass

    catalog = {
        "schemaVersion": 1,
        "id": "x-article-translate",
        "title": "X 长文深度研读库",
        "description": "X / Twitter 深度长文采集、高清原图本地化、评论区洞察与三段式中文全文翻译归档库",
        "category": "X 长文",
        "homepage": "https://x-article-translate.zkf15138.workers.dev/",
        "generatedAt": generated_at,
        "items": catalog_items,
    }

    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
    if not CATALOG_PATH.is_file() or CATALOG_PATH.read_text(encoding="utf-8") != catalog_text:
        CATALOG_PATH.write_text(catalog_text, encoding="utf-8")

    index_changed = inject_epub_links_into_index(metas)
    mode_tag = f"rebuilt={rebuilt_count}, reused={reused_count}" if incremental else f"full={rebuilt_count}"
    print(f"\nBuilt {len(catalog_items)} EPUBs ({mode_tag}) -> {CATALOG_PATH.name} (index.html updated: {index_changed})")


if __name__ == "__main__":
    main()
