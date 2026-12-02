"""Main pages: homepage, Features and Works with AI, built from content/pages/*.md."""
import os

from . import markdown as md
from .common import (COLORS, DISCLAIMER, ORG, ROOT, SCREENS, SITE, STORE, crumbs_ld, cta_band, esc, faq_html,
                     faq_ld, footer, head, header, phone, store_btn, write)
from .frontmatter import ContentError, split

SCREENSHOT_URLS = ['%s/assets/screens/%s.webp' % (SITE, n) for n in ['today', 'diet', 'feeds', 'labs', 'growth', 'emergency', 'ai']]


def load_page(name):
    rel = os.path.join('content', 'pages', name + '.md')
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        meta, body, body_line = split(f.read(), rel)
    blocks = md.parse_blocks(body, rel, body_line)
    return meta, blocks, rel


def need(meta, rel, *keys):
    for k in keys:
        if meta.get(k) in (None, '', []):
            raise ContentError(rel, None, 'missing the "%s" setting' % k)


def screen(meta_value, rel, what):
    if meta_value not in SCREENS:
        raise ContentError(rel, None, '%s must be one of: %s (got "%s")' % (what, ', '.join(SCREENS), meta_value))
    return meta_value


def faq_pairs(blocks, rel):
    _, faq, _ = md.split_faq(blocks)
    if not faq:
        raise ContentError(rel, None, 'expected a "## Frequently asked questions" section with ### questions')
    return [(md.plain(q), ' '.join(md.block_text(b) for b in answer).strip(), answer) for q, answer in faq]


def app_ld(home_meta):
    return {
        "@context": "https://schema.org", "@type": "MobileApplication", "@id": SITE + "/#app",
        "name": "Krestrel", "operatingSystem": "iOS 16 or later", "applicationCategory": "HealthApplication",
        "description": home_meta['app_description'],
        "url": SITE + "/", "downloadUrl": STORE, "installUrl": STORE,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "screenshot": SCREENSHOT_URLS, "featureList": list(home_meta['feature_list']),
        "publisher": {"@id": SITE + "/#org"},
    }


TABS_SCRIPT = '''<script>
/* Feature tabs: progressive enhancement. Without JS the first panel shows and each tab links to the Features page. */
(function(){
  var list=document.querySelector('.k-tabs'); if(!list) return;
  var tabs=[].slice.call(list.querySelectorAll('[role="tab"]'));
  function select(i, focus){
    tabs.forEach(function(t,j){ var on=i===j; t.setAttribute('aria-selected',on); t.tabIndex=on?0:-1;
      document.getElementById(t.getAttribute('aria-controls')).hidden=!on; });
    if(focus) tabs[i].focus();
  }
  tabs.forEach(function(t,i){ t.addEventListener('click',function(e){ e.preventDefault(); select(i); }); });
  list.addEventListener('keydown',function(e){
    var i=tabs.indexOf(document.activeElement); if(i<0) return;
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){ e.preventDefault(); select((i+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length,true); }
    if(e.key==='Home'){ e.preventDefault(); select(0,true); } if(e.key==='End'){ e.preventDefault(); select(tabs.length-1,true); }
  });
})();
</script>'''


def home(meta, blocks, rel):
    need(meta, rel, 'title', 'description', 'hero_title', 'hero_subhead', 'tabs', 'app_description', 'feature_list')
    d = 0
    tabs = meta['tabs']
    for t in tabs:
        for k in ('id', 'label', 'screen', 'eyebrow', 'title', 'text', 'link', 'link_text'):
            if not t.get(k):
                raise ContentError(rel, None, 'tab "%s" is missing "%s"' % (t.get('label') or t.get('id') or '?', k))
        screen(t['screen'], rel, 'tab screen')
    tab_btns = ''.join(
        '<a role="tab" class="k-tab" id="tab-%s" href="features/#%s" aria-controls="pane-%s" aria-selected="%s" tabindex="%d">%s</a>'
        % (t['id'], t['id'], t['id'], 'true' if i == 0 else 'false', 0 if i == 0 else -1, esc(t['label']))
        for i, t in enumerate(tabs))
    panes = ''.join(
        '''<div class="k-pane" role="tabpanel" id="pane-%s" aria-labelledby="tab-%s"%s>
      <div><p class="k-kicker">%s</p><h3 class="k-h2 k-pane-h">%s</h3><p class="k-p">%s</p><p><a class="k-link" href="%s">%s →</a></p></div>
      <div class="k-pane-shot">%s</div>
    </div>''' % (t['id'], t['id'], '' if i == 0 else ' hidden', esc(t['eyebrow']), md.inline(t['title']), md.inline(t['text']),
                 esc(t['link']), esc(t['link_text']), phone(d, t['screen'], t.get('image_alt', ''))) for i, t in enumerate(tabs))
    faq = faq_pairs(blocks, rel)
    visible = int(meta.get('faq_visible', len(faq)))
    faq_items = ''.join('<details><summary>%s</summary>%s</details>' % (esc(q), ''.join(
        '<p>%s</p>' % md.inline(b[1]) if b[0] == 'p' else md.render_block(b, '') for b in answer)) for q, _a, answer in faq[:visible])
    jsonld = [
        dict({"@context": "https://schema.org"}, **ORG),
        {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#site", "name": "Krestrel", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
        app_ld(meta), faq_ld([(q, a) for q, a, _ in faq]),
    ]
    html = head(d, meta['title'], meta['description'], '/', jsonld=jsonld) + '''
<body class="k">
%s
<main id="main">
  <div class="k-wrap">
    <section class="k-hero">
      <div>
        <h1 class="k-h1">%s</h1>
        <p class="k-lede">%s</p>
        <div class="k-cta-row">%s</div>
        <p class="k-fineprint">%s</p>
      </div>
      <div class="k-fan">
        %s
        %s
        <img class="k-mascot k-hover" src="assets/brand/mascot.svg" alt="" width="104" height="135" />
      </div>
    </section>

    <section class="k-show" aria-labelledby="see-h">
      <h2 class="k-h2" id="see-h">%s</h2>
      <div class="k-tabs" role="tablist" aria-label="Krestrel features">%s</div>
      %s
    </section>

    <section class="k-faq-wrap" aria-labelledby="faq">
      <h2 class="k-h2" id="faq">%s</h2>
      <div class="k-faq">%s</div>
      <p style="margin-top:16px"><a class="k-link" href="support/">More questions → Support</a></p>
    </section>

    %s
  </div>
</main>
%s
%s
</body>
</html>''' % (header(d), md.inline(meta['hero_title']), md.inline(meta['hero_subhead']), store_btn(d),
              md.inline(meta.get('hero_fineprint', '')),
              phone(d, screen(meta.get('hero_back_screen', 'diet'), rel, 'hero_back_screen'), meta.get('hero_back_alt', '')),
              phone(d, screen(meta.get('hero_front_screen', 'today'), rel, 'hero_front_screen'), meta.get('hero_front_alt', ''), eager=True),
              md.inline(meta.get('showcase_title', 'See it in the app.')), tab_btns, panes,
              md.inline(meta.get('faq_title', 'Questions parents ask')), faq_items, cta_band(d), footer(d), TABS_SCRIPT)
    write('index.html', html)


FEATURES_SCRIPT = '''<script>
/* Highlight the current chapter in the side menu while scrolling. */
(function(){
  var links=[].slice.call(document.querySelectorAll('.k-fnav a')); if(!('IntersectionObserver' in window)||!links.length) return;
  var byId={}; links.forEach(function(l){ byId[l.getAttribute('href').slice(1)]=l; });
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ var l=byId[e.target.id]; if(!l) return;
    links.forEach(function(x){ x.removeAttribute('aria-current'); }); l.setAttribute('aria-current','true');
    var ch=l.closest('ul').closest('li'); if(ch){ var c=ch.querySelector('.k-fnav-ch'); if(c&&c!==l) c.setAttribute('aria-current','true'); } } }); }, {rootMargin:'-30% 0px -60% 0px'});
  document.querySelectorAll('.k-feature[id], .k-fcard[id], .k-chapter[id]').forEach(function(s){ io.observe(s); });
})();
</script>'''


def parse_features(blocks, rel):
    chapters = []
    for b in blocks:
        kind, data, line = b
        if kind == 'h2':
            cid = data['attrs'].get('id')
            if not cid:
                raise ContentError(rel, line, 'each chapter heading needs an anchor, e.g. "## Diet & protein {#ch-diet}"')
            chapters.append({'id': cid, 'title': data['text'], 'intro': [], 'features': []})
        elif kind == 'h3':
            if not chapters:
                raise ContentError(rel, line, 'a feature (###) must come after a chapter (##)')
            a = data['attrs']
            if not a.get('id') or not a.get('nav'):
                raise ContentError(rel, line, 'each feature heading needs {#anchor nav="Menu name"}')
            if a.get('screen'):
                screen(a['screen'], rel, 'screen')
                if a.get('color', 'apricot') not in COLORS:
                    raise ContentError(rel, line, 'color must be one of: %s' % ', '.join(COLORS))
            chapters[-1]['features'].append({'id': a['id'], 'nav': a['nav'], 'title': data['text'], 'screen': a.get('screen'),
                                             'color': a.get('color', 'apricot'), 'paras': [], 'bullets': []})
        elif chapters:
            target = chapters[-1]['features'][-1] if chapters[-1]['features'] else None
            if target is None:
                if kind != 'p':
                    raise ContentError(rel, line, 'only a short paragraph can follow a chapter heading')
                chapters[-1]['intro'].append(data)
            elif kind == 'p':
                target['paras'].append(data)
            elif kind == 'ul':
                target['bullets'].extend(data)
            else:
                raise ContentError(rel, line, 'under a feature, use a paragraph and a bulleted list')
    return chapters


def features(meta, blocks, rel, app):
    need(meta, rel, 'title', 'description', 'hero_title')
    d = 1
    chapters = parse_features(blocks, rel)
    sections = []
    n = 0
    for ch in chapters:
        body = ''
        cards = []

        def flush_cards():
            out = ''
            if cards:
                out = '<div class="k-fcards">' + ''.join(cards) + '</div>'
                del cards[:]
            return out
        for f in ch['features']:
            text = ''.join('<p class="k-p">%s</p>' % md.inline(p) for p in f['paras']) if f['screen'] else ''.join('<p>%s</p>' % md.inline(p) for p in f['paras'])
            if f['screen']:
                body += flush_cards()
                bullets = ''.join('<li>%s</li>' % md.inline(x) for x in f['bullets'])
                body += ('<article class="k-feature%s" id="%s"><div><h3 class="k-h2 k-fh">%s</h3>%s<ul class="k-ticks">%s</ul></div>'
                         '<div class="k-shot t-%s">%s</div></article>') % (
                    ' is-flip' if n % 2 == 1 else '', f['id'], md.inline(f['title']), text, bullets, f['color'],
                    phone(d, f['screen'], md.plain(f['title']) + ' in the Krestrel app'))
                n += 1
            else:
                bullets = ''.join('<li>%s</li>' % md.inline(x) for x in f['bullets'])
                cards.append('<article class="k-fcard" id="%s"><h3>%s</h3>%s<ul>%s</ul></article>' % (f['id'], md.inline(f['title']), text, bullets))
        body += flush_cards()
        intro = ''.join('<p class="k-p">%s</p>' % md.inline(p) for p in ch['intro'])
        sections.append('<section class="k-chapter" id="%s" aria-labelledby="%s-h"><header class="k-chapter-head"><h2 class="k-h2" id="%s-h">%s</h2>%s</header>%s</section>'
                        % (ch['id'], ch['id'], ch['id'], md.inline(ch['title']), intro, body))
    nav = ''.join('<li><a class="k-fnav-ch" href="#%s">%s</a><ul>%s</ul></li>' % (
        ch['id'], md.inline(ch['title']), ''.join('<li><a href="#%s">%s</a></li>' % (f['id'], esc(f['nav'])) for f in ch['features']))
        for ch in chapters)
    jsonld = [app, crumbs_ld([('Home', '/'), ('Features', '/features/')])]
    html = head(d, meta['title'], meta['description'], '/features/', jsonld=jsonld) + '''
<body class="k">
%s
<main id="main" class="k-wrap">
  <section class="k-fhero">
    <p class="k-kicker">%s</p>
    <h1 class="k-h1">%s</h1>
    <p class="k-lede">%s</p>
    <div class="k-cta-row">%s</div>
  </section>
  <details class="k-jump"><summary>Jump to a section</summary><ul class="k-fnav-list">%s</ul></details>
  <div class="k-fdoc">
    <aside class="k-fnav" aria-label="On this page"><p class="k-fnav-title">On this page</p><ul class="k-fnav-list">%s</ul></aside>
    <div class="k-fbody">
      %s
      <p class="k-disclaimer">%s</p>
    </div>
  </div>
  %s
</main>
%s
%s
</body>
</html>''' % (header(d, 'Features'), esc(meta.get('kicker', 'Features')), md.inline(meta['hero_title']), md.inline(meta.get('hero_intro', '')),
              store_btn(d), nav, nav, ''.join(sections), DISCLAIMER, cta_band(d), footer(d), FEATURES_SCRIPT)
    write('features/index.html', html)


def ai(meta, blocks, rel):
    need(meta, rel, 'title', 'description', 'hero_title', 'prompts', 'lookup', 'add', 'steps')
    d = 1
    faq = faq_pairs(blocks, rel)
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": meta.get('howto_name', 'Connect Krestrel to Claude or ChatGPT'),
             "totalTime": "PT3M", "step": [dict([("@type", "HowToStep")] + ([("name", s['name'])] if s.get('name') else []) + [("text", s.get('text', ''))])
                                           for s in meta.get('howto_steps') or []]}
    li = lambda items: ''.join('\n        <li>%s</li>' % md.inline(x) for x in items)
    html = head(d, meta['title'], meta['description'], '/ai/',
                jsonld=[howto, faq_ld([(q, a) for q, a, _ in faq]), crumbs_ld([('Home', '/'), ('Works with AI', '/ai/')])]) + '''
<body class="k">
%s
<main id="main" class="k-wrap">
  <section class="k-hero">
    <div>
      <p class="k-kicker lilac">%s</p>
      <h1 class="k-h1" style="font-size:clamp(36px,5vw,62px)">%s</h1>
      <p class="k-lede">%s</p>
      <div class="k-cta-row">%s<a class="k-link" href="#connect">%s</a></div>
    </div>
    <div class="k-stage"><div class="k-blob" style="background:var(--k-lilac)"></div>%s</div>
  </section>

  <section class="k-section" style="padding-top:0" aria-labelledby="ask-h">
    <div class="k-section-head"><p class="k-kicker">%s</p><h2 class="k-h2" id="ask-h">%s</h2></div>
    <div class="k-chat" style="max-width:760px">%s
    </div>
  </section>

  <section aria-labelledby="tools-h">
    <div class="k-section-head"><p class="k-kicker">%s</p><h2 class="k-h2" id="tools-h">%s</h2></div>
    <div class="k-tools">
      <div><h3>%s</h3><ul>%s</ul></div>
      <div><h3>%s</h3><ul>%s</ul></div>
    </div>
  </section>

  <section class="k-section" aria-labelledby="control-h">
    <div class="k-privacy" style="background:var(--k-lilac-l)">
      <div><p class="k-kicker lilac">%s</p><h2 class="k-h2" id="control-h">%s</h2>
        <p class="k-p">%s</p></div>
      <ul class="k-ticks">%s</ul>
    </div>
  </section>

  <section aria-labelledby="connect">
    <div class="k-section-head"><p class="k-kicker">%s</p><h2 class="k-h2" id="connect">%s</h2></div>
    <ol class="k-steps">%s
    </ol>
    <div class="k-cta-row"><a class="k-btn" href="../support/connect-claude/">Step-by-step for Claude</a><a class="k-btn" href="../support/connect-chatgpt/" style="background:var(--k-slate-d);color:#fff !important">Step-by-step for ChatGPT</a></div>
  </section>

  <section class="k-section">%s</section>
  <p class="k-disclaimer">%s</p>
  %s
</main>
%s
</body>
</html>''' % (header(d, 'Works with AI'), esc(meta.get('kicker', '')), md.inline(meta['hero_title']), md.inline(meta.get('hero_intro', '')),
              store_btn(d), esc(meta.get('hero_link', 'Connect in 3 minutes →')), phone(d, 'ai', meta.get('hero_image_alt', ''), eager=True),
              esc(meta.get('prompts_kicker', '')), md.inline(meta.get('prompts_title', '')),
              ''.join('\n      <div class="u">%s</div>' % md.inline(p) for p in meta['prompts']),
              esc(meta.get('tools_kicker', '')), md.inline(meta.get('tools_title', '')),
              md.inline(meta.get('lookup_title', 'Look up (Read)')), li(meta['lookup']), md.inline(meta.get('add_title', 'Add (Read & add)')), li(meta['add']),
              esc(meta.get('control_kicker', '')), md.inline(meta.get('control_title', '')), md.inline(meta.get('control_text', '')),
              ''.join('<li>%s</li>' % md.inline(x) for x in meta.get('control_points') or []),
              esc(meta.get('setup_kicker', '')), md.inline(meta.get('setup_title', '')),
              ''.join('\n      <li><b>%s</b><span>%s</span></li>' % (md.inline(s.get('title', '')), md.inline(s.get('text', ''))) for s in meta['steps']),
              faq_html([(q, a) for q, a, _ in faq]), md.inline(meta.get('disclaimer', '')),
              cta_band(d, md.inline(meta.get('cta_title', 'Get Krestrel, then connect your assistant.'))), footer(d))
    write('ai/index.html', html)


def build():
    home_meta, home_blocks, home_rel = load_page('home')
    home(home_meta, home_blocks, home_rel)
    f_meta, f_blocks, f_rel = load_page('features')
    features(f_meta, f_blocks, f_rel, app_ld(home_meta))
    a_meta, a_blocks, a_rel = load_page('ai')
    ai(a_meta, a_blocks, a_rel)
    b_meta, _b, b_rel = load_page('blog')
    need(b_meta, b_rel, 'title', 'description', 'hero_title')
    return b_meta
