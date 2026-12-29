"""Generate AR+EN article pages for ahmedelmawgod.com from a spec module.

usage: python3 gen.py spec_module_path [--publish-date YYYY-MM-DD]
The spec module defines SPEC = {slug, date, en:{...}, ar:{...}} (see specs/).
Writes articles/<slug>/index.html, ar/articles/<slug>/index.html,
assets/img/<slug>-{en,ar}.{png,webp}, and adds a card to both article hubs.
"""
from urllib.parse import quote
import sys, re, json, html, importlib.util, subprocess, os
REPO = os.environ.get('SITE_REPO', '/home/user/ahmedelmawgod.github.io')
WORK = os.environ.get('WORK', '/tmp/claude-0/s/123096095789/scratchpad'); os.makedirs(WORK + '/gen', exist_ok=True)      # temp folder; node must find playwright from here
BASE = 'https://ahmedelmawgod.com'
W = '\u2060'

def load(path):
    spec = importlib.util.spec_from_file_location('spec', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.SPEC

def esc(t): return html.escape(t, quote=True)
def plain(t): return html.unescape(re.sub(r'<[^>]+>', '', t)).replace(W, '').strip()

def ar_punct(t):
    """Site convention: U+2060 before Arabic punctuation in visible Arabic text (not inside tags)."""
    out = []
    for part in re.split(r'(<[^>]+>)', t):
        if part.startswith('<'): out.append(part); continue
        out.append(re.sub(r'(?<![\u2060\s])([،؟:.])(?=\s|$|<)', W + r'\1', part) if False else part)
    return ''.join(out)

# Free tools box (Ahmed, 24 Dec): every new article links the free tools section.
# A spec may set SPEC['tools'] = ['schema-generator', ...] (tool slugs or 'tpl:<template>');
# otherwise the slug picks the closest tool, and the hub link is always added.
TOOL_INFO = {
    'serp-preview': (('Free tool: Google result preview', 'Check the pixel width of your title and description'),
                     ('أداة مجانية: معاينة نتيجة جوجل', 'افحص عرض العنوان والوصف بالبكسل')),
    'robots-txt-tester': (('Free tool: robots.txt tester', 'See whether Googlebot or AI crawlers can reach a URL'),
                          ('أداة مجانية: اختبار robots.txt', 'اعرف هل يستطيع Googlebot أو زواحف الذكاء الاصطناعي الوصول إلى رابط')),
    'schema-generator': (('Free tool: schema markup generator', 'JSON-LD for FAQ, local business, product and more'),
                         ('أداة مجانية: مولّد ترميز Schema', 'كود JSON-LD للأسئلة والنشاط المحلي والمنتجات وغيرها')),
    'hreflang-generator': (('Free tool: hreflang generator', 'Tags for Arabic and English, Egypt and Saudi versions'),
                           ('أداة مجانية: مولّد hreflang', 'وسوم للنسخ العربية والإنجليزية والمصرية والسعودية')),
    'utm-builder': (('Free tool: UTM link builder', 'Tagged links that land in the right GA4 channel'),
                    ('أداة مجانية: منشئ روابط UTM', 'روابط تتبع تُصنَّف في القناة الصحيحة في GA4')),
    'tpl:keyword-plan': (('Free template: keyword research and mapping plan', 'Excel sheet with priority scores and a cannibalisation check'),
                         ('قالب مجاني: خطة الكلمات المفتاحية', 'ورقة Excel بدرجات الأولوية وتنبيه تنافس الصفحات')),
    'tpl:content-audit': (('Free template: content audit', 'Paste a Search Console export and decide page by page'),
                          ('قالب مجاني: تدقيق المحتوى', 'الصق تصدير Search Console وقرّر لكل صفحة')),
    'tpl:technical-seo-checklist': (('Free template: technical SEO checklist', '48 checks, each with where to check it'),
                                    ('قالب مجاني: قائمة فحص السيو التقني', '48 بندًا، ولكل بند مكان التحقق منه')),
    'tpl:local-seo-checklist': (('Free template: local SEO checklist', 'Google Business Profile, reviews, branch pages'),
                                ('قالب مجاني: قائمة فحص السيو المحلي', 'ملف النشاط على جوجل والمراجعات وصفحات الفروع')),
    'tpl:monthly-seo-report': (('Free template: monthly SEO report', 'Search Console and GA4 numbers with monthly and yearly change'),
                               ('قالب مجاني: التقرير الشهري للسيو', 'أرقام Search Console وGA4 مع التغير الشهري والسنوي')),
}
TOOL_BY_WORD = [  # first match on the slug wins
    ('robots', ['robots-txt-tester']), ('index', ['robots-txt-tester', 'tpl:technical-seo-checklist']),
    ('crawl', ['robots-txt-tester']), ('ai-', ['robots-txt-tester']), ('geo', ['robots-txt-tester']),
    ('hreflang', ['hreflang-generator']), ('multilingual', ['hreflang-generator']), ('international', ['hreflang-generator']),
    ('schema', ['schema-generator']), ('rich', ['schema-generator']),
    ('title', ['serp-preview']), ('meta', ['serp-preview']), ('ctr', ['serp-preview']),
    ('business-profile', ['tpl:local-seo-checklist', 'schema-generator']), ('local', ['tpl:local-seo-checklist', 'schema-generator']),
    ('maps', ['tpl:local-seo-checklist']), ('review', ['tpl:local-seo-checklist']), ('clinic', ['tpl:local-seo-checklist', 'schema-generator']),
    ('keyword', ['tpl:keyword-plan']), ('search-console', ['tpl:monthly-seo-report', 'tpl:content-audit']),
    ('analytics', ['utm-builder', 'tpl:monthly-seo-report']), ('ga4', ['utm-builder']), ('utm', ['utm-builder']),
    ('report', ['tpl:monthly-seo-report']), ('audit', ['tpl:technical-seo-checklist', 'tpl:content-audit']),
    ('content', ['tpl:content-audit', 'serp-preview']), ('speed', ['tpl:technical-seo-checklist']), ('web-vitals', ['tpl:technical-seo-checklist']),
    ('types-of-seo', ['tpl:technical-seo-checklist']),
    ('technical', ['tpl:technical-seo-checklist', 'robots-txt-tester']), ('ecommerce', ['schema-generator', 'serp-preview']),
    ('product', ['schema-generator']), ('salla', ['schema-generator']), ('shopify', ['schema-generator']),
    ('backlink', ['tpl:monthly-seo-report']), ('tools', ['serp-preview', 'robots-txt-tester']),
]

TPL_PAGE = {'keyword-plan': 'keyword-research', 'monthly-seo-report': 'seo-report'}      # page slug where it differs from the file name

def tools_box(lang, S):
    keys = S.get('tools')
    if keys is None:
        keys = next((v for w, v in TOOL_BY_WORD if w in S['slug']), [])
    d = ' dir="rtl"' if lang == 'ar' else ''
    i = 0 if lang == 'en' else 1
    hub = '/tools/' if lang == 'en' else '/ar/tools/'
    items = []
    for k in keys[:2]:
        title, sub = TOOL_INFO[k][i]
        href = f'{hub[:-6]}templates/{TPL_PAGE.get(k[4:], k[4:])}/' if k.startswith('tpl:') else f'{hub}{k}/'
        items.append(f'<li><a href="{href}">{title}<span>{sub}</span></a></li>')
    tpl = bool(keys) and all(k.startswith('tpl:') for k in keys[:2])      # only templates above: link the templates hub, else the tools hub
    all_t, all_s = ((('All free SEO templates', 'Five Excel sheets that also open in Google Sheets'), ('كل قوالب السيو المجانية', 'خمسة ملفات Excel تعمل أيضًا في Google Sheets')) if tpl else
                    (('All free SEO tools', 'Five tools, no sign-up'), ('كل أدوات السيو المجانية', 'خمس أدوات بلا تسجيل')))[i]
    items.append(f'<li><a href="{hub[:-6] + "templates/" if tpl else hub}">{all_t}<span>{all_s}</span></a></li>')
    h = ('Free templates', 'قوالب مجانية')[i] if tpl else ('Free tools', 'أدوات مجانية')[i]
    return f'<aside class="inbody"{d}><p class="inbody-h">{h}</p><ul>\n' + '\n'.join(items) + '\n</ul></aside>\n\n'

def build(lang, S):
    L = S[lang]; slug = S['slug']; date = S['date']
    tpl_path = f'{REPO}/articles/sitemap/index.html' if lang == 'en' else f'{REPO}/ar/articles/sitemap/index.html'
    t = open(tpl_path, encoding='utf-8').read()
    url_en = f'{BASE}/articles/{slug}/'; url_ar = f'{BASE}/ar/articles/{slug}/'
    url = url_en if lang == 'en' else url_ar
    img = f'{BASE}/assets/img/{slug}-{lang}.png'
    alt = (f'Title card for the article {L["og_title"]}, by Ahmed Abd-Elmawgoud.' if lang == 'en'
           else f'بطاقة عنوان لمقال {L["og_title"]}، لأحمد عبد الموجود.')
    head_end = t.index('<script type="application/ld+json">')
    head = t[:head_end]
    rep = [
        (r'<title>.*?</title>', f'<title>{esc(L["title"])}</title>'),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(L["desc"])}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
        (r'<link rel="alternate" hreflang="en" href="[^"]*">', f'<link rel="alternate" hreflang="en" href="{url_en}">'),
        (r'<link rel="alternate" hreflang="ar" href="[^"]*">', f'<link rel="alternate" hreflang="ar" href="{url_ar}">'),
        (r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{url_en}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(L["og_title"])}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(L["og_desc"])}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{img}">'),
        (r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{esc(alt)}">'),
        (r'<meta property="article:published_time" content="[^"]*">', f'<meta property="article:published_time" content="{date}">'),
        (r'<meta property="article:modified_time" content="[^"]*">', f'<meta property="article:modified_time" content="{date}">'),
        (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{esc(L["og_title"])}">'),
        (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{esc(L["og_desc"])}">'),
        (r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{img}">'),
        (r'<meta name="twitter:image:alt" content="[^"]*">', f'<meta name="twitter:image:alt" content="{esc(alt)}">'),
    ]
    for pat, new in rep:
        head, n = re.subn(pat, lambda m: new, head, count=1, flags=re.S)
        assert n == 1, (lang, pat)
    # JSON-LD: reuse template graph, swap the Article node
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    g = json.loads(blocks[0])
    for node in g['@graph']:
        if node.get('@type') == 'Article':
            node.update({"@id": url + "#article", "headline": L["og_title"], "description": L["desc"],
                         "inLanguage": lang, "datePublished": date, "dateModified": date, "image": img,
                         "mainEntityOfPage": url, "about": [{"@type": "Thing", "name": a} for a in L["about"]]})
        if node.get('@type') == 'BreadcrumbList':
            items = node['itemListElement']
            items[-1]['name'] = plain(L['crumb']); items[-1]['item'] = url
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
           "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in L['faq']]}
    ld = ('<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False, separators=(',', ':')) + '</script>\n'
          '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False, separators=(',', ':')) + '</script>\n')
    rest = t[t.index('</head>'):]
    body_head = rest[:rest.index('<main')]
    body_head = re.sub(r'(<a class="lang-pill" href=")[^"]*(")',
                       lambda m: m.group(1) + (f'/ar/articles/{slug}/' if lang == 'en' else f'/articles/{slug}/') + m.group(2), body_head, count=1)
    after_main = rest[rest.index('</main>'):]
    msg = 'Hello Ahmed, I would like help with SEO for my site: ' if lang == 'en' else 'مرحبًا أحمد، أريد مساعدة في تحسين محركات البحث لموقعي.'
    after_main, n = re.subn(r'(class="wa-fab" href="https://wa\.me/\d+\?text=)[^"]*', lambda m: m.group(1) + quote(msg, safe="!~*'()"), after_main)
    after_main, k = re.subn(r'(class="foot-lang" href=")[^"]*', lambda m: m.group(1) + (f'/ar/articles/{slug}/' if lang == 'en' else f'/articles/{slug}/'), after_main)
    assert n == k == 1, 'WhatsApp button or footer language link'      # the template article has its own message
    d = ' dir="rtl"' if lang == 'ar' else ''
    home, arts = ('/', '/articles/') if lang == 'en' else ('/ar/', '/ar/articles/')
    crumbs_lbl = ('Breadcrumb', 'Home', 'Articles') if lang == 'en' else ('مسار التنقل', 'الرئيسية', 'المقالات')
    byline = (f'<a href="/about/">By Ahmed Abd-Elmawgoud</a> &middot; Published {S["date_en"]}' if lang == 'en'
              else f'<a href="/ar/about/">أحمد عبد الموجود</a> · نُشر في {S["date_ar"]}')
    qa_lbl = 'Quick answer:' if lang == 'en' else 'الخلاصة السريعة:'
    faq_h = 'Questions' if lang == 'en' else 'أسئلة شائعة'
    rel_h = 'Read next' if lang == 'en' else 'اقرأ أيضًا'
    rel_items = ''.join(f'\n        <li{d}><a href="{u}">{tt}<span>{sub}</span></a></li>' for u, tt, sub in L['related'])
    faq_html = ''.join(f'\n          <details><summary{d}>{q}</summary><p{d}>{a}</p></details>' for q, a in L['faq'])
    main = f'''<main id="main">
  <div class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="{crumbs_lbl[0]}"><ol><li{d}><a href="{home}">{crumbs_lbl[1]}</a></li><li{d}><a href="{arts}">{crumbs_lbl[2]}</a></li><li{d} aria-current="page">{L["crumb"]}</li></ol></nav>
      <h1{d}>{L["h1"]}</h1>
      <p class="source"{d}>{byline}</p>
      <p class="lede"{d}>{L["lede"]}</p>
      <p class="answer"{d}><strong>{qa_lbl}</strong> {L["answer"]}</p>
    </div>
  </div>

  <div style="background:#fff;border-block-end:1px solid #D5DADD">
    <div class="wrap" style="padding-top:26px;padding-bottom:26px">
      <figure style="margin:0">
        <img src="/assets/img/{slug}-{lang}.webp" width="1200" height="630" alt="{esc(alt)}" decoding="async" style="display:block;width:100%;max-width:760px;height:auto;margin-inline:auto;border-radius:14px;box-shadow:0 12px 34px rgba(5,28,44,.14)">
      </figure>
    </div>
  </div>

  <section>
    <div class="wrap">
      <div class="prose">
{L["body"]}

        {'' if ('/tools/' in L["body"] or S.get('tools') == []) else tools_box(lang, S)}<h2 id="faq"{d}>{faq_h}</h2>
        <div class="faq">{faq_html}
        </div>
      </div>
    </div>
  </section>

  <div class="related">
    <div class="wrap">
      <h2{d}>{rel_h}</h2>
      <p{d} style="margin:0 0 24px;max-width:70ch">{L["read_next"]}</p>
      <ul>{rel_items}
      </ul>
    </div>
  </div>
'''
    return head + ld + body_head + main + after_main, alt

def card(lang, S, alt):
    L = S[lang]; slug = S['slug']
    rtl = lang == 'ar'
    font_css = ('@font-face{font-family:P;font-weight:400;src:url(file://%s/assets/fonts/plex-arabic-400.woff2)}'
                '@font-face{font-family:P;font-weight:700;src:url(file://%s/assets/fonts/plex-arabic-700.woff2)}'
                '@font-face{font-family:S;font-weight:400 700;src:url(file://%s/assets/fonts/source-sans-3-latin.woff2)}') % (REPO, REPO, REPO)
    fam = 'P,S' if rtl else 'S'
    l1, l2 = L['card']
    page = f'''<!doctype html><html dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>{font_css}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#F0F3F6;font-family:{fam};position:relative;overflow:hidden}}
.s{{position:absolute;top:-40px;height:720px;transform:rotate(-14deg)}}
.pill{{position:absolute;top:68px;{'right' if rtl else 'left'}:76px;background:#fff;border:1px solid #D5DADD;border-radius:28px;padding:10px 26px;font-size:24px;color:#1A2B3C}}
.t{{position:absolute;{'right' if rtl else 'left'}:86px;{'left' if rtl else 'right'}:86px;top:{'270' if l2 else '300'}px;color:#051C2C}}
.t1{{font-size:40px;font-weight:{700 if rtl else 600};line-height:1.3}}.t2{{font-size:58px;font-weight:700;line-height:1.25;margin-top:6px}}
.rule{{position:absolute;left:100px;right:100px;top:508px;height:2px;background:#D5DADD}}
.bar{{position:absolute;top:541px;{'right' if rtl else 'left'}:76px;width:98px;height:7px;background:#2251FF}}
.by{{position:absolute;top:545px;{'right' if rtl else 'left'}:200px;font-size:24px;color:#5B6B78}}
</style></head><body>
<div class="s" style="left:60px;width:22px;background:#DCE6F0"></div><div class="s" style="left:150px;width:48px;background:#DEE4F7"></div><div class="s" style="left:330px;width:24px;background:#E6ECF3"></div>
<div class="pill">{L["pill"]}</div>
<div class="t"><div class="t1">{l1}</div>{f'<div class="t2">{l2}</div>' if l2 else ''}</div>
<div class="rule"></div><div class="bar"></div><div class="by">{'أحمد عبد الموجود، أخصائي تحسين محركات البحث' if rtl else 'Ahmed Abd-Elmawgoud, SEO Specialist'}</div>
</body></html>'''
    tmp = f'{WORK}/gen/card-{slug}-{lang}.html'
    open(tmp, 'w', encoding='utf-8').write(page)
    png = f'{REPO}/assets/img/{slug}-{lang}.png'
    js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1200,height:630}}}});await p.goto('file://{tmp}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({{path:'{png}'}});await b.close()}})()'''
    subprocess.run(['node', '-e', js], check=True, cwd=WORK)
    from PIL import Image
    Image.open(png).convert('RGB').save(png[:-4] + '.webp', 'WEBP', quality=82, method=6)
    im = Image.open(png).convert('P', palette=Image.ADAPTIVE, colors=128); im.save(png, optimize=True)

def hub(lang, S, alt):
    L = S[lang]; slug = S['slug']
    f = f'{REPO}/articles/index.html' if lang == 'en' else f'{REPO}/ar/articles/index.html'
    s = open(f, encoding='utf-8').read()
    href = f'/articles/{slug}/' if lang == 'en' else f'/ar/articles/{slug}/'
    if f'<a href="{href}"><img class="art-thumb"' in s: return
    d = ' dir="rtl"' if lang == 'ar' else ''
    li = (f'<li{d}><a href="{href}"><img class="art-thumb" src="/assets/img/{slug}-{lang}.webp" width="1200" height="630" loading="lazy" decoding="async" alt="{esc(alt)}">'
          f'<span class="art-text"><span class="art-title">{L["og_title"]}</span><span class="art-desc">{L["card_desc"]}</span></span></a></li>\n')
    i = s.find('<li', s.find('class="art-thumb"') - 400)
    i = s.rfind('<li', 0, s.find('class="art-thumb"'))
    s = s[:i] + li + s[i:]
    def addld(m):
        g = json.loads(m.group(2))
        for n in g.get('@graph', []):
            if n.get('@type') == 'ItemList':
                n['itemListElement'].append({"@type": "ListItem", "position": len(n['itemListElement']) + 1,
                                             "url": BASE + href, "name": plain(L['og_title'])})
        return m.group(1) + json.dumps(g, ensure_ascii=False, separators=(',', ':')) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: addld(m) if 'ItemList' in m.group(2) else m.group(0), s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)

def llms(lang, S):      # one line after the last article of the same language; nothing else in llms.txt changes
    f = f'{REPO}/llms.txt'; pre = '/ar/articles/' if lang == 'ar' else '/articles/'; url = f'{BASE}{pre}{S["slug"]}/'
    if not os.path.exists(f): return
    L = open(f, encoding='utf-8').read().split('\n'); at = [i for i, x in enumerate(L) if f']({BASE}{pre}' in x]
    if not at or any(f']({url})' in x for x in L): return
    L.insert(at[-1] + 1, f'- [{plain(S[lang]["og_title"])}]({url})'); open(f, 'w', encoding='utf-8').write('\n'.join(L))

AR_M = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']
def set_date(S, d):
    import datetime as dt
    x = dt.date.fromisoformat(d)
    S['date'] = d; S['date_en'] = x.strftime('%B ') + str(x.day) + x.strftime(', %Y'); S['date_ar'] = f"{x.day} {AR_M[x.month-1]} {x.year}"

if __name__ == '__main__':
    S = load(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2].startswith('--date='): set_date(S, sys.argv[2].split('=',1)[1])
    for lang in ('en', 'ar'):
        page, alt = build(lang, S)
        out = f'{REPO}/articles/{S["slug"]}/index.html' if lang == 'en' else f'{REPO}/ar/articles/{S["slug"]}/index.html'
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(page)
        card(lang, S, alt)
        hub(lang, S, alt); llms(lang, S)
        print('wrote', out)
