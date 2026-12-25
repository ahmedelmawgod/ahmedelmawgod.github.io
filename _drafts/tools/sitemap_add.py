"""Add pages to sitemap.xml (EN + AR pair each), then run sitemap_html.py for the two HTML pages.
Usage: python3 sitemap_add.py <repo> <YYYY-MM-DD> /articles/slug/ /templates/ ...     (EN paths; a page already listed only gets the new lastmod)
Image title and address come from the page's own og tags. The file is Instinct's: she cannot push, so say it in the shared sheet."""
import html, os, re, sys
R, D, P = sys.argv[1], sys.argv[2], sys.argv[3:]; B = 'https://ahmedelmawgod.com'; f = f'{R}/sitemap.xml'
s = open(f, encoding='utf-8').read(); n = 0
x = lambda t: t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
for p in P:
    new = ''
    for u, l in ((p, 'en'), ('/ar' + p, 'ar')):
        m = re.search(rf'(<loc>{re.escape(B + u)}</loc>\s*<lastmod>)[^<]*', s)
        if m: s = s[:m.start()] + m.group(1) + D + s[m.end():]; continue
        h = open(f'{R}{u}index.html', encoding='utf-8').read(); g = lambda k: html.unescape(re.search(rf'<meta property="{k}" content="([^"]*)"', h).group(1))
        assert f'<link rel="canonical" href="{B}{u}">' in h and not re.search(r'<meta name="robots"[^>]*noindex', h), u
        img = g('og:image'); own = '/assets/img/' in img and os.path.exists(R + img.replace(B, '').split('?')[0])
        new += (f'  <url>\n    <loc>{B}{u}</loc>\n    <lastmod>{D}</lastmod>\n    <xhtml:link rel="alternate" hreflang="en" href="{B}{p}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="ar" href="{B}/ar{p}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="{B}{p}"/>\n'
                + (f'    <image:image>\n      <image:loc>{x(img)}</image:loc>\n      <image:title>{x(g("og:title"))}</image:title>\n    </image:image>\n' if own else '') + '  </url>\n'); n += 1
    s = s.replace('</urlset>', new + '</urlset>')
open(f, 'w', encoding='utf-8').write(s)
i = f'{R}/sitemap-index.xml'; t = open(i, encoding='utf-8').read(); open(i, 'w', encoding='utf-8').write(re.sub(r'<lastmod>[^<]*', f'<lastmod>{D}', t))
print('added', n)
