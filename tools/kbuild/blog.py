"""Blog: reads content/blog/*.md and writes each post page, the blog index, the post list
in the sitemap and the blog list in llms.txt."""
import datetime
import glob
import os
import re

from . import markdown as md
from .common import (COLORS, ROOT, SCREENS, SITE, P, cta_band, crumbs_ld, esc, faq_ld, fmt_date,
                     footer, head, header, ld, phone, store_btn, write)
from .frontmatter import ContentError, split

REQUIRED = ('title', 'description', 'summary', 'category', 'author', 'published', 'reading_time',
            'thumbnail', 'color', 'takeaways')
DEFAULT_END_CTA = 'Krestrel keeps the protein total, formula, labs and the whole care log in one place.'


def _date(meta, key, path):
    value = meta.get(key)
    try:
        datetime.date.fromisoformat(str(value))
    except ValueError:
        raise ContentError(path, None, '"%s" must be a date like 2026-11-28, got "%s"' % (key, value))
    return str(value)


def load_posts():
    posts = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'content', 'blog', '*.md'))):
        name = os.path.basename(path)
        if name.startswith('_'):
            continue
        rel = os.path.relpath(path, ROOT)
        slug = name[:-3]
        if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', slug):
            raise ContentError(rel, None, 'file names become web addresses: use lowercase letters, numbers and hyphens only')
        with open(path, encoding='utf-8') as f:
            meta, body, body_line = split(f.read(), rel)
        for key in REQUIRED:
            if meta.get(key) in (None, '', []):
                raise ContentError(rel, None, 'missing the "%s" setting' % key)
        if meta['thumbnail'] not in SCREENS:
            raise ContentError(rel, None, 'thumbnail must be one of: %s' % ', '.join(SCREENS))
        if meta['color'] not in COLORS:
            raise ContentError(rel, None, 'color must be one of: %s' % ', '.join(COLORS))
        if meta.get('author_type', 'person') not in ('person', 'team'):
            raise ContentError(rel, None, 'author_type must be person or team')
        try:
            minutes = int(meta['reading_time'])
        except ValueError:
            raise ContentError(rel, None, 'reading_time must be a number of minutes')
        published = _date(meta, 'published', rel)
        updated = _date(meta, 'updated', rel) if meta.get('updated') else published
        blocks = md.parse_blocks(body, rel, body_line)
        before, faq, after = md.split_faq(blocks)
        posts.append(dict(meta=meta, slug=slug, path=rel, published=published, updated=updated, minutes=minutes,
                          blocks=before + after, faq=faq, draft=meta.get('draft') is True,
                          order=int(meta.get('order', 100))))
    slugs = {p['slug'] for p in posts}
    for p in posts:
        for r in p['meta'].get('related') or []:
            if r not in slugs:
                raise ContentError(p['path'], None, 'related post "%s" doesn\'t exist (no content/blog/%s.md)' % (r, r))
            if r == p['slug']:
                raise ContentError(p['path'], None, 'a post can\'t list itself as related')
    # newest first; posts published the same day follow their "order" setting
    posts.sort(key=lambda p: (-datetime.date.fromisoformat(p['published']).toordinal(), p['order'], p['meta']['title']))
    return posts


def card(depth, post, heading='h3'):
    pre = P(depth)
    m = post['meta']
    url = '%sblog/%s/' % (pre, post['slug'])
    return ('<li class="k-post"><a class="k-thumb t-%s" href="%s" tabindex="-1" aria-hidden="true">%s</a>\n'
            '<div class="k-body"><span class="k-cat">%s</span><%s><a href="%s">%s</a></%s><p>%s</p>'
            '<span class="k-when">%s · %d min read</span></div></li>') % (
        m['color'], url, phone(depth, m['thumbnail'], ''), esc(m['category']), heading, url, md.inline(m['title']),
        heading, md.inline(m['summary']), fmt_date(post['published']), post['minutes'])


def _og(slug):
    if os.path.exists(os.path.join(ROOT, 'assets', 'og', slug + '.png')):
        return 'assets/og/%s.png' % slug
    return 'assets/og/home.png'


def _author_ld(m):
    if m.get('author_type') == 'team':
        a = {"@type": "Organization", "name": m.get('author_schema_name') or 'The Krestrel team'}
        if m.get('author_schema_url') != 'none':
            a["url"] = SITE + "/"
        return a
    return {"@type": "Person", "name": m.get('author_schema_name') or md.plain(m['author'])}


def _byline(post):
    m = post['meta']
    parts = ['By <strong>%s</strong>%s' % (md.inline(m['author']), ', ' + esc(m['author_role']) if m.get('author_role') else ''),
             'Published ' + fmt_date(post['published'])]
    if m.get('byline_updated'):
        parts.append('Updated ' + md.inline(m['byline_updated']))
    parts.append('%d min read' % post['minutes'])
    return ' · '.join(parts)


def _inline_cta(text):
    return ('<div class="k-inline-cta"><img src="../../assets/brand/web-icon-512.png" alt="" width="44" height="44" />'
            '<p>%s</p>%s</div>') % (md.inline(text), store_btn(2))


def render_post(post, by_slug):
    m = post['meta']
    slug = post['slug']
    title = md.plain(m['title'])
    url = '%s/blog/%s/' % (SITE, slug)
    og = _og(slug)
    blog_posting = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": title,
                    "description": m['description'], "datePublished": post['published'],
                    "dateModified": post['updated'], "inLanguage": "en", "author": _author_ld(m),
                    "publisher": {"@type": "Organization", "name": "Krestrel", "url": SITE + "/",
                                  "logo": {"@type": "ImageObject", "url": SITE + "/assets/brand/web-icon-512.png"}},
                    "image": "%s/%s" % (SITE, og), "articleSection": m['category'],
                    "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "about": {"@id": SITE + "/#app"}}
    jsonld = [blog_posting, crumbs_ld([('Home', '/'), ('Blog', '/blog/'), (title, '/blog/%s/' % slug)])]
    faq_pairs = [(md.plain(q), ' '.join(md.block_text(b) for b in answer).strip()) for q, answer in post['faq']]
    if faq_pairs:
        jsonld.append(faq_ld(faq_pairs))
    if m.get('howto_steps'):
        steps = []
        for st in m['howto_steps']:
            step = {"@type": "HowToStep"}
            if st.get('name'):
                step["name"] = st['name']
            step["text"] = st.get('text', '')
            steps.append(step)
        jsonld.append({"@context": "https://schema.org", "@type": "HowTo", "name": m.get('howto_name') or title, "step": steps})
    extra = ('  <meta property="article:published_time" content="%s" />\n'
             '  <meta property="article:modified_time" content="%s" />\n'
             '  <meta property="article:section" content="%s" />\n') % (post['published'], post['updated'], esc(m['category']))
    robots = 'noindex, nofollow' if post['draft'] else 'index, follow, max-image-preview:large'
    page_head = head(2, m.get('seo_title') or title + ' | Krestrel', m['description'], '/blog/%s/' % slug,
                     og_image=og, og_type='article', jsonld=jsonld, css=('style', 'site'), robots=robots, extra=extra)

    # body, with the optional mid-article download box before the third section heading
    blocks = post['blocks']
    body_parts = []
    h2_seen = 0
    for b in blocks:
        if b[0] == 'h2':
            h2_seen += 1
            if h2_seen == 3 and m.get('mid_cta'):
                body_parts.append('    ' + _inline_cta(m['mid_cta']))
        body_parts.append(md.render_block(b))
    faq_html = ''
    if post['faq']:
        faq_html = '    <h2 id="faq">Frequently asked questions</h2>\n' + '\n'.join(
            '    <h3>%s</h3>\n%s' % (md.inline(q), md.render(answer)) for q, answer in post['faq'])
    related = [by_slug[s] for s in (m.get('related') or []) if not by_slug[s]['draft']]
    related_html = ''
    if related:
        related_html = ('<section class="k-related" aria-labelledby="rel"><h2 id="rel">Keep reading</h2><ul class="k-posts">'
                        + ''.join(card(2, r) for r in related) + '</ul></section>')
    takeaways = ('<aside class="k-takeaways" aria-labelledby="tldr"><h2 id="tldr">Key takeaways</h2><ul>'
                 + ''.join('<li>%s</li>' % md.inline(t) for t in m['takeaways']) + '</ul></aside>')
    crumbs = ('<nav aria-label="Breadcrumb"><ol class="k-crumbs"><li><a href="../../">Home</a></li>'
              '<li><a href="../">Blog</a></li><li aria-current="page">%s</li></ol></nav>') % esc(m['category'])
    end_cta = '' if m.get('cta') == 'none' else _inline_cta(m.get('end_cta') or DEFAULT_END_CTA)
    html = page_head + '''
<body class="k-doc">
%s
<main id="main" class="wrap">
  <article>
    %s
    <h1>%s</h1>
    <p class="updated">%s</p>
    %s
%s
%s
    %s
    %s
  </article>
</main>
%s
</body>
</html>''' % (header(2, 'Blog'), crumbs, md.inline(m['title']), _byline(post), takeaways,
              '\n'.join(body_parts), faq_html, end_cta, related_html, footer(2))
    write('blog/%s/index.html' % slug, html)


def render_index(posts, page_meta):
    d = 1
    public = [p for p in posts if not p['draft']]
    if not public:
        raise ContentError('content/blog', None, 'there are no published posts')
    lead, rest = public[0], public[1:]
    lm = lead['meta']
    blog_ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Krestrel blog", "url": SITE + "/blog/",
               "publisher": {"@type": "Organization", "name": "Krestrel", "url": SITE + "/"},
               "blogPost": [{"@type": "BlogPosting", "headline": md.plain(p['meta']['title']),
                             "url": "%s/blog/%s/" % (SITE, p['slug']), "datePublished": p['published']} for p in public]}
    featured = '''<article class="k-featured">
    <a class="k-thumb t-%s" href="%s/" tabindex="-1" aria-hidden="true">%s</a>
    <div class="k-body"><span class="k-cat">%s · Latest</span><h2 class="k-h2"><a href="%s/">%s</a></h2><p class="k-p">%s</p><span class="k-when">%s · %d min read</span><p><a class="k-link" href="%s/">Read the post →</a></p></div>
  </article>''' % (lm['color'], lead['slug'], phone(d, lm['thumbnail'], ''), esc(lm['category']), lead['slug'],
                   md.inline(lm['title']), md.inline(lm['summary']), fmt_date(lead['published']), lead['minutes'], lead['slug'])
    pm = page_meta
    html = head(d, pm['title'], pm['description'], '/blog/',
                jsonld=[blog_ld, crumbs_ld([('Home', '/'), ('Blog', '/blog/')])]) + '''
<body class="k">
%s
<main id="main" class="k-wrap">
  <section class="k-fhero">
    <p class="k-kicker">%s</p>
    <h1 class="k-h1">%s</h1>
    <p class="k-lede">%s</p>
  </section>
  %s
  <h2 class="k-h2 k-blog-all">%s</h2>
  <ul class="k-posts k-blog-grid">%s</ul>
  %s
</main>
%s
</body>
</html>''' % (header(d, 'Blog'), esc(pm['kicker']), md.inline(pm['hero_title']), md.inline(pm['hero_intro']), featured,
              esc(pm.get('all_posts_title', 'All posts')), ''.join(card(d, p, 'h3') for p in rest), cta_band(d), footer(d))
    write('blog/index.html', html)


def update_sitemap(posts):
    path = os.path.join(ROOT, 'sitemap.xml')
    with open(path, encoding='utf-8') as f:
        xml = f.read()
    lines = xml.split('\n')
    existing = {}
    kept = []
    for line in lines:
        m = re.search(r'<loc>%s/blog/([a-z0-9-]+)/</loc>' % re.escape(SITE), line)
        if m:
            existing[m.group(1)] = line
            continue
        kept.append(line)
    new = []
    for p in posts:
        if p['draft']:
            continue
        old = existing.get(p['slug'], '')
        freq = re.search(r'<changefreq>(\w+)</changefreq>', old)
        prio = re.search(r'<priority>([\d.]+)</priority>', old)
        new.append('  <url><loc>%s/blog/%s/</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>'
                   % (SITE, p['slug'], p['updated'], freq.group(1) if freq else 'monthly', prio.group(1) if prio else '0.7'))
    out = []
    for line in kept:
        out.append(line)
        if '<loc>%s/blog/</loc>' % SITE in line:
            out.extend(new)
    write('sitemap.xml', '\n'.join(out))


def update_llms(posts):
    path = os.path.join(ROOT, 'llms.txt')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    listing = '\n'.join('- [%s](%s/blog/%s/)' % (md.plain(p['meta']['title']), SITE, p['slug']) for p in posts if not p['draft'])
    new, n = re.subn(r'(## Blog\n\n)(?:- .*\n?)*', lambda m: m.group(1) + listing + '\n', text)
    if n != 1:
        raise ContentError('llms.txt', None, 'could not find the "## Blog" list to update')
    write('llms.txt', new)


def build(page_meta):
    posts = load_posts()
    by_slug = {p['slug']: p for p in posts}
    for p in posts:
        for r in p['meta'].get('related') or []:
            if by_slug[r]['draft'] and not p['draft']:
                raise ContentError(p['path'], None, 'related post "%s" is a draft' % r)
        render_post(p, by_slug)
    render_index(posts, page_meta)
    update_sitemap(posts)
    update_llms(posts)
    return posts
