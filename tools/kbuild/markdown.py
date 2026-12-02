"""A small Markdown converter for the Krestrel site. It supports exactly what the site uses.

Blocks (separate them with a blank line):
  ## Heading / ### Heading         optional attributes at the end: {#id key=value key="two words"}
  Paragraph text                   lines next to each other join into one paragraph
  - item / 1. item                 bulleted or numbered lists (indent a line to continue an item)
  > text                           a callout box; start with "> [!warning]" for the amber version
  | a | b |                        a table: header row, a |---| row, then rows. Leave the first
  |---|---|                        header cell empty to make the first column row labels.
  Table: caption                   optional line straight after a table
  ```chat ... ```                  an example conversation: lines start with "You:", "Claude:"
                                   (or "ChatGPT:", "AI:"), "tool:" or "note:"; other lines
                                   continue the message above
  <tag ...> ...                    a block that starts with "<" is raw HTML, copied as-is

Inside text:
  **bold**, *italic*, ==highlight==, [link text](url)
External links (http/https) open normally but carry rel="nofollow noopener".
Everything else is escaped, so "&", "<" and ">" are safe to type.
"""
import html
import re

from .frontmatter import ContentError

_ESC = lambda s: html.escape(s, quote=False)


def _attr(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- inline
_LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')


def inline(text):
    """Convert inline Markdown in one piece of text to HTML."""
    out = []
    pos = 0
    for m in _LINK.finditer(text):
        out.append(_inline_plain(text[pos:m.start()]))
        label, url = m.group(1), m.group(2)
        rel = ' rel="nofollow noopener"' if re.match(r'https?://', url) else ''
        out.append('<a href="%s"%s>%s</a>' % (_attr(url), rel, _inline_plain(label)))
        pos = m.end()
    out.append(_inline_plain(text[pos:]))
    return ''.join(out)


def _inline_plain(text):
    s = _ESC(text)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'==(.+?)==', r'<mark>\1</mark>', s)
    return s


def plain(text):
    """Inline Markdown reduced to plain text (for structured data and descriptions)."""
    s = _LINK.sub(r'\1', text)
    s = re.sub(r'\*\*(.+?)\*\*', r'\1', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'\1', s)
    s = re.sub(r'==(.+?)==', r'\1', s)
    return s


# ---------------------------------------------------------------- blocks
_HEADING = re.compile(r'^(#{2,3})\s+(.*?)\s*(\{([^}]*)\})?\s*$')
_ATTR = re.compile(r'#([\w-]+)|([\w-]+)=("([^"]*)"|\S+)')


def parse_attrs(raw):
    attrs = {}
    for m in _ATTR.finditer(raw or ''):
        if m.group(1):
            attrs['id'] = m.group(1)
        else:
            attrs[m.group(2)] = m.group(4) if m.group(4) is not None else m.group(3)
    return attrs


def parse_blocks(text, path='', first_line=1):
    """Split Markdown into blocks: (kind, data, line). Kinds: h2, h3, p, ul, ol,
    callout, table, chat, html."""
    lines = text.split('\n')
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        lineno = first_line + i
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith('```'):
            kind = stripped[3:].strip()
            j = i + 1
            body = []
            while j < n and lines[j].strip() != '```':
                body.append(lines[j])
                j += 1
            if j >= n:
                raise ContentError(path, lineno, 'a ``` block is never closed')
            if kind != 'chat':
                raise ContentError(path, lineno, 'only ```chat blocks are supported')
            blocks.append(('chat', body, lineno))
            i = j + 1
            continue
        hm = _HEADING.match(stripped)
        if hm:
            level = 'h2' if len(hm.group(1)) == 2 else 'h3'
            blocks.append((level, {'text': hm.group(2), 'attrs': parse_attrs(hm.group(4))}, lineno))
            i += 1
            continue
        # gather the block until a blank line
        j = i
        chunk = []
        while j < n and lines[j].strip():
            chunk.append(lines[j])
            j += 1
        i = j
        first = chunk[0].lstrip()
        if first.startswith('<'):
            blocks.append(('html', '\n'.join(chunk), lineno))
        elif first.startswith('>'):
            content = [re.sub(r'^\s*>\s?', '', c) for c in chunk]
            warn = bool(content and content[0].strip().lower() == '[!warning]')
            if warn:
                content = content[1:]
            blocks.append(('callout', {'warn': warn, 'text': ' '.join(c.strip() for c in content if c.strip())}, lineno))
        elif first.startswith('|'):
            rows = []
            caption = None
            for c in chunk:
                cs = c.strip()
                if cs.lower().startswith('table:'):
                    caption = cs[6:].strip()
                    continue
                cells = [x.strip() for x in cs.strip('|').split('|')]
                rows.append(cells)
            if len(rows) < 2 or not all(re.match(r'^:?-{2,}:?$', x) for x in rows[1]):
                raise ContentError(path, lineno, 'a table needs a header row followed by a |---|---| row')
            blocks.append(('table', {'head': rows[0], 'rows': rows[2:], 'caption': caption}, lineno))
        elif re.match(r'(-|\d+\.)\s+', first):
            ordered = bool(re.match(r'\d+\.', first))
            items = []
            for c in chunk:
                m = re.match(r'\s*(-|\d+\.)\s+(.*)$', c)
                if m and (len(c) - len(c.lstrip())) < 2:
                    items.append(m.group(2).strip())
                elif items:
                    items[-1] += ' ' + c.strip()
            blocks.append(('ol' if ordered else 'ul', items, lineno))
        else:
            blocks.append(('p', ' '.join(c.strip() for c in chunk), lineno))
    return blocks


def heading_id(text):
    s = re.sub(r'[^\w\s-]', '', plain(text).lower())
    return re.sub(r'[\s_]+', '-', s).strip('-')


def render_block(block, indent='    '):
    kind, data, _ = block
    if kind in ('h2', 'h3'):
        hid = data['attrs'].get('id')
        id_attr = ' id="%s"' % _attr(hid) if hid else ''
        return '%s<%s%s>%s</%s>' % (indent, kind, id_attr, inline(data['text']), kind)
    if kind == 'p':
        return '%s<p>%s</p>' % (indent, inline(data))
    if kind in ('ul', 'ol'):
        items = '\n'.join('%s  <li>%s</li>' % (indent, inline(x)) for x in data)
        return '%s<%s>\n%s\n%s</%s>' % (indent, kind, items, indent, kind)
    if kind == 'callout':
        cls = 'callout warn' if data['warn'] else 'callout'
        return '%s<div class="%s">%s</div>' % (indent, cls, inline(data['text']))
    if kind == 'table':
        head = data['head']
        row_labels = head and head[0] == ''
        caption = ''
        if data['caption']:
            caption = ('<caption class="updated" style="caption-side:bottom;text-align:left;padding:8px 12px">%s</caption>'
                       % inline(data['caption']))
        th = ''.join('<th scope="col">%s</th>' % inline(h) for h in head)
        body = ''
        for r in data['rows']:
            cells = ''
            for k, c in enumerate(r):
                if k == 0 and row_labels:
                    cells += '<th scope="row">%s</th>' % inline(c)
                else:
                    cells += '<td>%s</td>' % inline(c)
            body += '<tr>%s</tr>' % cells
        return '%s<div class="k-table"><table>%s<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (indent, caption, th, body)
    if kind == 'chat':
        return indent + render_chat(data)
    if kind == 'html':
        return data
    raise ValueError(kind)


def render_chat(lines):
    parts = []
    current = None  # [kind, [pieces]]

    def flush():
        if current is None:
            return
        kind, pieces = current
        text = '<br>'.join(pieces)
        if kind == 'u':
            parts.append('<div class="u">%s</div>' % text)
        elif kind == 'a':
            parts.append('<div class="a">%s</div>' % text)
        elif kind == 't':
            parts.append('<span class="t">%s</span>' % text)
        else:
            parts.append('<p class="note">%s</p>' % text)

    for raw in lines:
        m = re.match(r'\s*(You|Parent|Claude|ChatGPT|AI|Assistant|tool|note)\s*:\s?(.*)$', raw)
        if m:
            flush()
            who = m.group(1)
            kind = 'u' if who in ('You', 'Parent') else 't' if who == 'tool' else 'n' if who == 'note' else 'a'
            current = [kind, [inline(m.group(2).strip())]]
        elif current is not None:
            current[1].append(inline(raw.strip()) if raw.strip() else '')
    flush()
    return '<div class="k-chat" role="figure" aria-label="Example conversation">%s</div>' % ''.join(parts)


def render(blocks, indent='    '):
    return '\n'.join(render_block(b, indent) for b in blocks)


def block_text(block):
    """Plain text of a paragraph-like block (for FAQ answers in structured data)."""
    kind, data, _ = block
    if kind == 'p':
        return plain(data)
    if kind in ('ul', 'ol'):
        return ' '.join(plain(x) for x in data)
    if kind == 'callout':
        return plain(data['text'])
    if kind == 'html':
        return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', data))).strip()
    return ''


def split_faq(blocks):
    """Pull out a '## Frequently asked questions' section: returns (before, faq, after),
    where faq is a list of (question, [answer blocks])."""
    start = None
    for k, b in enumerate(blocks):
        if b[0] == 'h2' and plain(b[1]['text']).strip().lower() in ('frequently asked questions', 'faq'):
            start = k
            break
    if start is None:
        return blocks, [], []
    end = len(blocks)
    for k in range(start + 1, len(blocks)):
        if blocks[k][0] == 'h2':
            end = k
            break
    return blocks[:start], faq_items(blocks[start + 1:end]), blocks[end:]


def faq_items(blocks):
    items = []
    for b in blocks:
        if b[0] == 'h3':
            items.append([b[1]['text'], []])
        elif items:
            items[-1][1].append(b)
    return items
