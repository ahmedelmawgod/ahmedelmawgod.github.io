"""Add to /sitemap.html and /ar/sitemap.html every page of sitemap.xml that they do not list yet. Only inserts <li> lines.
Usage: python3 sitemap_html.py <repo>. The label comes from LABEL, or from the page's own last breadcrumb.
These two pages are Instinct's: run this only when she asked, or when she has stalled and the sheet says so first."""
import re, sys
R = sys.argv[1]
LABEL = {'/services/geo/': 'GEO (AI search)', '/saudi-seo-package/': 'Saudi monthly SEO package', '/seo-cairo/': 'SEO for Cairo',
         '/seo-riyadh/': 'SEO for Riyadh', '/seo-pricing/': 'SEO pricing in Egypt', '/articles/sitemap/': 'Sitemap not working',
         '/articles/school-seo/': 'School SEO guide', '/articles/salla-seo-keywords/': 'Salla keyword mapping guide',
         '/articles/ai-seo/': 'AI search optimization guide', '/articles/shopify-seo/': 'Shopify SEO guide',
         '/ar/services/geo/': '<bdi dir="ltr">GEO</bdi> (بحث الذكاء الاصطناعي)', '/ar/saudi-seo-package/': 'باقة السيو الشهرية للسعودية',
         '/ar/articles/sitemap/': 'خريطة الموقع في جوجل', '/tools/': 'Free SEO tools', '/ar/tools/': 'أدوات سيو مجانية', '/templates/': 'Free SEO templates', '/ar/templates/': 'قوالب سيو مجانية',
         '/seo-expert/': 'SEO specialist for Egypt and Saudi Arabia', '/ar/seo-expert/': 'خبير سيو في مصر والسعودية',
         '/articles/ecommerce-seo-data/': 'eCommerce SEO data from five stores', '/ar/articles/ecommerce-seo-data/': 'بيانات سيو المتاجر من خمسة متاجر'}
urls = re.findall(r'<loc>https://ahmedelmawgod\.com([^<]*)', open(f'{R}/sitemap.xml', encoding='utf-8').read())
def label(u):
    if u in LABEL: return LABEL[u]
    s = open(f'{R}{u}index.html', encoding='utf-8').read()
    return re.search(r'<li[^>]*aria-current="page"[^>]*>([^\n]*?)</li>', s[s.index('<main'):]).group(1).strip()      # not the nav's own aria-current
def group(u):      # pages that belong together: services, articles, tools, case studies, and the top-level pages
    p = u.replace('/ar/', '/', 1).strip('/').split('/')
    return p[0] if p[0] in ('services', 'articles', 'tools', 'templates', 'case-studies') else 'top'
for f in ('sitemap.html', 'ar/sitemap.html'):
    s = open(f'{R}/{f}', encoding='utf-8').read(); done = []
    for lang, hid in (('en', 'en-pages'), ('ar', 'ar-pages')):
        a = s.index('<ul class="sitemap-list">', s.index(f'id="{hid}"')); b = s.index('</ul>', a); ul = s[a:b]
        have = set(re.findall(r'href="([^"]+)"', ul))
        for u in urls:
            if u.startswith('/ar/') != (lang == 'ar') or u in have: continue
            rows = list(re.finditer(r'<li[^>]*><a href="([^"]+)">.*?</a></li>', ul)); g = group(u)
            same = [r for r in rows if r.group(1).startswith('/') and '#' not in r.group(1) and group(r.group(1)) == g]
            if g == 'top': same = [r for r in rows if re.search(r'/(seo-pricing|saudi-seo-package|seo-riyadh|seo-cairo)/$', r.group(1))] or \
                                  [r for r in rows if group(r.group(1)) == 'services']
            if g in ('tools', 'templates') and not same: same = [r for r in rows if group(r.group(1)) == ('articles' if g == 'tools' else 'tools')]
            at = same[-1]; li = re.match(r'<li[^>]*>', at.group(0)).group(0)
            t = label(u); t = f'<bdi dir="ltr">{t}</bdi>' if f.startswith('ar/') and lang == 'en' and t.endswith(')') else t
            ul = ul[:at.end()] + f'\n        {li}<a href="{u}">{t}</a></li>' + ul[at.end():]; done.append(u)
        s = s[:a] + ul + s[b:]
    open(f'{R}/{f}', 'w', encoding='utf-8').write(s); print(f, 'added', len(done))
