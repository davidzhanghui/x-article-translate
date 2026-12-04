import sys, os, re, html, glob, datetime

TPL_PATH = '/Users/david/.agents/skills/md2html/template.html'

def slug(s, i):
    return 'section-%d' % i

def inline(s):
    codes = []
    def keep(m):
        codes.append(m.group(1))
        return '\x00%d\x00' % (len(codes)-1)
    s = re.sub(r'`([^`]+)`', keep, s)
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    for i, c in enumerate(codes):
        s = s.replace('\x00%d\x00' % i, '<code>%s</code>' % html.escape(c))
    return s

def convert(md):
    lines = md.split('\n')
    out, toc = [], []
    i = 0
    hid = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].startswith('```'):
                buf.append(html.escape(lines[j])); j += 1
            out.append('<pre><code>%s</code></pre>' % '\n'.join(buf))
            i = j + 1; continue
        m = re.match(r'^(#{1,4})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1))
            txt = m.group(2).strip()
            if lvl == 1:
                i += 1; continue
            hid += 1
            sid = slug(txt, hid)
            if lvl <= 3:
                toc.append((lvl, sid, re.sub(r'[*`\[\]]', '', txt)))
            out.append('<h%d id="%s">%s</h%d>' % (lvl, sid, inline(txt), lvl))
            i += 1; continue
        if line.strip() == '---':
            out.append('<hr>'); i += 1; continue
        if line.startswith('>'):
            buf = []
            while i < len(lines) and lines[i].startswith('>'):
                buf.append(re.sub(r'^>\s?', '', lines[i])); i += 1
            paras = [p for p in '\n'.join(buf).split('\n\n')]
            inner = ''.join('<p>%s</p>' % inline(p.replace('\n', '<br>')) for p in paras if p.strip())
            out.append('<blockquote>%s</blockquote>' % inner); continue
        m = re.match(r'^[-*]\s+(.*)$', line)
        if m:
            items = []
            while i < len(lines) and re.match(r'^[-*]\s+', lines[i]):
                items.append(re.sub(r'^[-*]\s+', '', lines[i])); i += 1
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in items)); continue
        m = re.match(r'^\d+\.\s+(.*)$', line)
        if m:
            items = []
            while i < len(lines) and re.match(r'^\d+\.\s+', lines[i]):
                items.append(re.sub(r'^\d+\.\s+', '', lines[i])); i += 1
            out.append('<ol>%s</ol>' % ''.join('<li>%s</li>' % inline(x) for x in items)); continue
        if line.strip() == '':
            i += 1; continue
        buf = []
        while i < len(lines) and lines[i].strip() != '' and not re.match(r'^(#{1,4}\s|>|[-*]\s|\d+\.\s|```)', lines[i]):
            buf.append(lines[i]); i += 1
        out.append('<p>%s</p>' % inline(' '.join(buf)))
    return '\n'.join(out), toc

def esc(s):
    return html.escape(s, quote=False)

def render(path):
    md = open(path, encoding='utf-8').read()
    lines = md.split('\n')
    title = os.path.splitext(os.path.basename(path))[0]
    subtitle = 'X KOL 长帖：原文与中文翻译'
    for ln in lines:
        if ln.startswith('# '):
            title = ln[2:].strip(); break
    body, toc = convert(md)
    read_min = max(1, round(len(md) / 700))
    date_hint = os.path.basename(os.path.dirname(os.path.abspath(path)))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_hint):
        date_hint = datetime.date.today().isoformat()
    toc_html = '\n'.join('<a href="#%s" class="lvl-%d">%s</a>' % (sid, lvl, esc(txt)) for lvl, sid, txt in toc)
    tpl = open(TPL_PATH, encoding='utf-8').read()
    vals = {
        '{{LANG}}': 'zh', '{{REC_LABEL}}': '★ 推荐', '{{TITLE}}': esc(title),
        '{{SUBTITLE}}': esc(subtitle), '{{DOC_TYPE}}': 'NOTES',
        '{{SOURCE_FILE}}': esc(os.path.basename(path)), '{{DATE}}': date_hint,
        '{{READ_TIME}}': '约 %d 分钟阅读' % read_min, '{{BRAND_LABEL}}': '笔记',
        '{{TOC_TITLE}}': '目录', '{{PRINT_TOOLTIP}}': '打印 / 保存 PDF',
        '{{THEME_TOOLTIP}}': '切换主题', '{{CLOSE_LABEL}}': '关闭',
        '{{SKIP_LINK_LABEL}}': '跳到正文', '{{FOOTER_NOTE}}': '来源: %s' % esc(os.path.basename(path)),
    }
    for k, v in vals.items():
        tpl = tpl.replace(k, v)
    tpl = tpl.replace('<!-- TOC_ENTRIES -->', toc_html)
    a = tpl.find('<!-- CONTENT_START -->'); b = tpl.find('<!-- CONTENT_END -->')
    tpl = tpl[:a] + body + tpl[b:]
    out = os.path.splitext(path)[0] + '.html'
    open(out, 'w', encoding='utf-8').write(tpl)
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(render(p))
