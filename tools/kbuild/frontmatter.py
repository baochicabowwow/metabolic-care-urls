"""Read the settings block at the top of a content file.

A content file looks like this:

    ---
    title: My post
    takeaways:
      - First point
      - Second point
    tabs:
      - id: protein
        label: Protein
    ---
    Markdown body...

Supported (a small, forgiving subset of YAML):
  key: value                   a single line of text
  key: true / false            yes/no settings
  key:                         followed by "  - item" lines: a list of text items
  key:                         for the few settings that hold records (homepage tabs, setup
                               steps): "  - name: value" lines, with more indented
                               "name: value" lines under each
  # comment                    whole-line comments
  value   # comment            a comment after two or more spaces (so URLs like
                               features/#protein are left alone)
Text can be wrapped in "double" or 'single' quotes if it needs to start with a
special character; the quotes are removed.
"""
import re


class ContentError(Exception):
    """A mistake in a content file, reported with the file name and line number."""

    def __init__(self, path, line, message):
        self.path, self.line, self.message = path, line, message
        where = path if line is None else '%s, line %d' % (path, line)
        super().__init__('%s: %s' % (where, message))


_COMMENT = re.compile(r'\s{2,}#.*$')


def _scalar(raw):
    value = _COMMENT.sub('', raw).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
        return value[1:-1]
    if value in ('true', 'yes'):
        return True
    if value in ('false', 'no'):
        return False
    return value


# Settings whose list items are small records (name: value pairs) rather than plain text.
RECORD_LISTS = {'tabs', 'steps', 'howto_steps'}


def split(text, path):
    """Return (settings dict, body text, line number where the body starts)."""
    lines = text.split('\n')
    if not lines or lines[0].strip() != '---':
        raise ContentError(path, 1, 'the file must start with a line containing only ---')
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == '---')
    except StopIteration:
        raise ContentError(path, None, 'the settings block is never closed with a line containing only ---')
    settings = parse(lines[1:end], path, first_line=2)
    body = '\n'.join(lines[end + 1:])
    return settings, body, end + 2


def parse(lines, path, first_line=1):
    data = {}
    i = 0
    n = len(lines)

    def indent_of(s):
        return len(s) - len(s.lstrip(' '))

    def skip(j):
        while j < n and (not lines[j].strip() or lines[j].lstrip().startswith('#')):
            j += 1
        return j

    i = skip(0)
    while i < n:
        line = lines[i]
        lineno = first_line + i
        if '\t' in line[:indent_of(line) + 1]:
            raise ContentError(path, lineno, 'use spaces, not tabs, for indentation')
        if indent_of(line) != 0:
            raise ContentError(path, lineno, 'unexpected indentation (top-level settings start at the left edge)')
        m = re.match(r'([A-Za-z_][A-Za-z0-9_]*)\s*:(.*)$', line)
        if not m:
            raise ContentError(path, lineno, 'expected "name: value", got: %s' % line.strip())
        key, rest = m.group(1), m.group(2)
        if key in data:
            raise ContentError(path, lineno, 'the setting "%s" appears twice' % key)
        if _COMMENT.sub('', rest).strip():
            data[key] = _scalar(rest)
            i = skip(i + 1)
            continue
        # A list follows (or the value is empty).
        j = skip(i + 1)
        items = []
        while j < n and indent_of(lines[j]) > 0 and lines[j].lstrip().startswith('- '):
            item_indent = indent_of(lines[j])
            first = lines[j].lstrip()[2:]
            rm = re.match(r'([A-Za-z_][A-Za-z0-9_]*)\s*:(.*)$', first)
            if key in RECORD_LISTS:
                if not rm:
                    raise ContentError(path, first_line + j, 'each item in "%s" needs "name: value" lines' % key)
                record = {rm.group(1): _scalar(rm.group(2))}
                k = skip(j + 1)
                while k < n and indent_of(lines[k]) > item_indent and not lines[k].lstrip().startswith('- '):
                    fm = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)\s*:(.*)$', lines[k])
                    if not fm:
                        raise ContentError(path, first_line + k, 'expected "name: value" inside the list item')
                    record[fm.group(1)] = _scalar(fm.group(2))
                    k = skip(k + 1)
                items.append(record)
                j = k
            else:
                items.append(_scalar(first))
                j = skip(j + 1)
        if j < n and indent_of(lines[j]) > 0:
            raise ContentError(path, first_line + j, 'list items must start with "- "')
        data[key] = items
        i = j
    return data
