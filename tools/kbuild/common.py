"""Shared page pieces: <head>, header, footer, App Store badge, phone frame, structured data.
Used by tools/kbuild/pages.py and tools/kbuild/blog.py. The text of the pages lives in content/."""
import datetime
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://www.krestrel.com'
STORE = 'https://apps.apple.com/us/app/krestrel/id6784455861'
APP_ID = '6784455861'
EMAIL = 'support@krestrel.com'

def P(depth):
    return '../' * depth if depth else './'

def esc(s):
    return html.escape(s, quote=True)

def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + '\n</script>'

ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": "Krestrel", "url": SITE + "/",
    "logo": SITE + "/assets/brand/web-icon-512.png", "email": EMAIL,
}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def head(depth, title, desc, path, og_image='assets/og/home.png', og_type='website', jsonld=(), css=('site',), robots='index, follow, max-image-preview:large', extra=''):
    p = P(depth)
    links = ''.join(f'  <link rel="stylesheet" href="{p}assets/{c}.css" />\n' for c in css)
    lds = '\n'.join(ld(o) for o in jsonld)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}" />
  <link rel="canonical" href="{SITE}{path}" />
  <meta name="robots" content="{robots}" />
  <meta name="apple-itunes-app" content="app-id={APP_ID}" />
{links}  <link rel="icon" href="{p}assets/brand/icon.svg" type="image/svg+xml" />
  <link rel="icon" href="{p}assets/brand/favicon-32.png" sizes="32x32" />
  <link rel="icon" href="{p}assets/brand/favicon-16.png" sizes="16x16" />
  <link rel="apple-touch-icon" href="{p}assets/brand/apple-touch-icon.png" />
  <meta name="theme-color" content="#FBF6EF" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#101923" media="(prefers-color-scheme: dark)" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="Krestrel" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{SITE}{path}" />
  <meta property="og:image" content="{SITE}/{og_image}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(desc)}" />
  <meta name="twitter:image" content="{SITE}/{og_image}" />
{extra}{lds}
</head>'''

NAV = [('Features', 'features/'), ('Works with AI', 'ai/'), ('Blog', 'blog/'), ('Support', 'support/')]

def header(depth, active=None, minimal=False):
    p = P(depth)
    items = [('Privacy', 'privacy/'), ('Support', 'support/')] if minimal else NAV
    nav = ''.join(f'<a href="{p}{u}"' + (' aria-current="page"' if active == n else '') + f'>{n}</a>' for n, u in items)
    cta = '' if minimal else f'\n    <a class="k-btn" href="{STORE}" data-store-url>Get the app</a>'
    return f'''<a class="k-skip" href="#main">Skip to content</a>
<header class="k-header">
  <div class="k-wrap">
    <a class="k-logo" href="{p}"><img src="{p}assets/brand/icon.svg" alt="" width="36" height="36" />Krestrel</a>
    <nav class="k-nav" aria-label="Main">{nav}</nav>{cta}
  </div>
</header>'''

PHONE_GLYPH = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="18" r="1.2" fill="currentColor"/></svg>'

def store_btn(depth=0, on_dark=False):
    # Apple's official "Download on the App Store" badge (assets/brand/app-store-badge-*.svg).
    # Black badge on light backgrounds, white badge on dark ones; never recolour or redraw it.
    p = P(depth)
    if on_dark:
        img = f'<img src="{p}assets/brand/app-store-badge-white.svg" width="150" height="50" alt="Download on the App Store" />'
    else:
        img = (f'<picture><source srcset="{p}assets/brand/app-store-badge-white.svg" media="(prefers-color-scheme: dark)" />'
               f'<img src="{p}assets/brand/app-store-badge-black.svg" width="150" height="50" alt="Download on the App Store" /></picture>')
    return f'<a class="k-store" href="{STORE}" data-store-url>{img}</a>'

def meta_line():
    return '<ul class="k-meta"><li>No ads</li><li>No tracking</li><li>iPhone &amp; iPad</li></ul>'

def pic(depth, name, alt, eager=False, w=786, h=1702):
    p = P(depth)
    loading = 'eager" fetchpriority="high' if eager else 'lazy'
    return (f'<picture><source srcset="{p}assets/screens/{name}-dark.webp" media="(prefers-color-scheme: dark)" />'
            f'<img src="{p}assets/screens/{name}.webp" width="{w}" height="{h}" alt="{esc(alt)}" loading="{loading}" decoding="async" /></picture>')

def phone(depth, name, alt, eager=False, style=''):
    st = f' style="{style}"' if style else ''
    return f'<div class="k-phone"{st}>{pic(depth, name, alt, eager)}</div>'

def cta_band(depth, title='Start your child’s care log today.', sub='On iPhone and iPad. No ads, no tracking.'):
    return f'''<section class="k-cta" aria-label="Download Krestrel">
  <div><h2 class="k-h2">{title}</h2><p>{sub}</p></div>
  {store_btn(depth, on_dark=True)}
</section>'''

DISCLAIMER = ('Krestrel is a record-keeping tool, not medical advice. It doesn’t recommend diets, restrictions or amounts. '
              'Nutrient figures are reference values from public food-composition tables (USDA FoodData Central and others) '
              'and may not match specific products. Always confirm values and your child’s plan with your metabolic dietitian and care team.')

def footer(depth, minimal=False):
    p = P(depth)
    links = ([('Privacy', 'privacy/'), ('Terms', 'terms/'), ('Support', 'support/')] if minimal else
             [('Features', 'features/'), ('Works with AI', 'ai/'), ('Blog', 'blog/'), ('Compare apps', 'blog/krestrel-vs-flok-vs-metabolic-diet-app/'),
              ('Support', 'support/'), ('Privacy', 'privacy/'), ('Terms', 'terms/')])
    nav = ''.join(f'<a href="{p}{u}">{n}</a>' for n, u in links)
    mail = '' if minimal else f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    fine = '' if minimal else f'\n    <p class="k-fine">{DISCLAIMER}</p>'
    return f'''<footer class="k-footer">
  <div class="k-wrap">
    <nav aria-label="Footer">{nav}{mail}<span class="k-copy">&copy; 2026 Krestrel</span></nav>{fine}
  </div>
</footer>'''

WRITTEN = []


def write(rel, content):
    """Write a generated file (relative to the repo root) and remember it for the summary."""
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = content.rstrip() + '\n'
    old = None
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            old = f.read()
    if old != data:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(data)
        WRITTEN.append(rel)


def fmt_date(iso):
    d = datetime.date.fromisoformat(iso)
    return '%d %s' % (d.day, d.strftime('%B %Y'))

def faq_html(faq, heading='Frequently asked questions', hid='faq', level='h2', cls='k-h2'):
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
    return f'<{level} class="{cls}" id="{hid}">{heading}</{level}><div class="k-faq">{items}</div>'

ICONS = {
 'diet': '<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 7c0-2 2-2 2-4M13 7c0-2 2-2 2-4"/>',
 'feeds': '<path d="M9 2h6M10 2v3l-2 3v12a2 2 0 0 0 2 2h4a2 2 0 0 0 2-2V8l-2-3V2"/><path d="M8 12h8"/>',
 'labs': '<path d="M9 3h6M10 3v12a2 2 0 0 0 4 0V3"/><path d="M10 10h4"/>',
 'meds': '<rect x="3" y="8" width="18" height="8" rx="4"/><path d="M12 8v8"/>',
 'growth': '<path d="M3 20h18"/><path d="M4 16l5-5 4 3 7-8"/>',
 'appointments': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'health': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
 'emergency': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M12 9v6M9 12h6"/>',
}
def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


SCREENS = ('today', 'diet', 'feeds', 'labs', 'growth', 'emergency', 'circle', 'ai', 'aiaccess')
COLORS = ('apricot', 'coral', 'mint', 'lilac', 'slate')
