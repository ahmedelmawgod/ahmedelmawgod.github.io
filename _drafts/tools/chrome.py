"""Give every article page and both article hubs the header, footer and WhatsApp button the rest of the site uses.
python3 chrome.py <site repo>     source: /services/local-seo/ and /ar/services/local-seo/ ; safe to run again.
New articles inherit all of it, because gen.py copies /articles/sitemap/ and /ar/articles/sitemap/."""
import glob, os, re, sys, urllib.parse
R = sys.argv[1]
GEN = {'en': 'Hello Ahmed, I would like help with SEO for my site: ', 'ar': 'مرحبًا أحمد، أريد مساعدة في تحسين محركات البحث لموقعي.'}
AR = {'sitemap': 'خريطة موقعي لا تعمل وأريد أن أعرف السبب.', 'dental-clinic-seo': 'لديّ عيادة أسنان وأريد أن أعرف ما الذي يحتاج إلى إصلاح في الموقع والملف التجاري.',
      'google-business-profile-suspended': 'ملف نشاطي التجاري معلّق على جوجل وأريد أن أعرف كيف أستعيده.',
      'product-pages-not-indexed': 'لديّ متجر ومنتجات كثيرة غير مفهرسة على جوجل وأريد أن أعرف السبب.',
      'ai-seo': 'أريد أن أعرف هل يمكن أن تُقتبس صفحاتي في إجابات الذكاء الاصطناعي، وما الذي أصلحه أولًا.',
      'salla-seo-keywords': 'لديّ متجر على سلة وأريد توزيع الكلمات المفتاحية على صفحاته.', 'school-seo': 'لديّ مدرسة وأريد أن أعرف ما ينقص موقعها قبل موسم القبول.',
      'shopify-seo': 'متجري على Shopify وأريد أن تراجع بنيته.'}
rd = lambda f: open(f'{R}/{f}', encoding='utf-8').read()
cut = lambda s, a, b: s[s.index(a):s.index(b, s.index(a)) + len(b)]
def one(pat, new, s):
    s, n = re.subn(pat, lambda m: new, s, flags=re.S); assert n == 1, (pat, n); return s
for lang in ('en', 'ar'):
    pre = '/ar' if lang == 'ar' else ''; src = rd(f'{pre[1:] + "/" if pre else ""}services/local-seo/index.html')
    head = cut(src, '<header', '</header>'); foot = cut(src, '<footer', '</footer>'); fab = cut(src, '<aside aria-label="' + ('تواصل سريع' if pre else 'Quick contact'), '</aside>')
    head = head.replace(' class="active" aria-current="page"', ''); head = one(rf'<a href="{pre}/articles/">', f'<a href="{pre}/articles/" class="active" aria-current="page">', head)
    for f in sorted(glob.glob(f'{R}{pre}/articles/*/index.html') + [f'{R}{pre}/articles/index.html']):
        slug = os.path.relpath(os.path.dirname(f), f'{R}{pre}/articles'); s = o = open(f, encoding='utf-8').read(); s = s.replace('\r\n', '\n')
        other = ('' if pre else '/ar') + '/articles/' + ('' if slug == '.' else slug + '/'); assert os.path.exists(R + other + 'index.html'), other
        h = one(r'(?<=class="lang-pill" href=")[^"]*', other, head); t = one(r'(?<=class="foot-lang" href=")[^"]*', other, foot)
        old = re.search(r'class="wa-fab" href="https://wa\.me/\d+\?text=([^"]*)"', s); msg = urllib.parse.unquote(old.group(1)) if old else GEN[lang]
        if pre and slug in AR: msg = 'مرحبًا أحمد، ' + AR[slug]
        elif 'مش شغالة' in msg: msg = GEN['ar']
        b = one(r'(?<=wa\.me/201146441648\?text=)[^"]*', urllib.parse.quote(msg, safe="!~*'()"), fab)
        s = s.replace(cut(s, '<header', '</header>'), h, 1); i = s.index('<footer'); j = s.index('</footer>') + 9; tail = s[j:]
        tail = re.sub(r'\s*(<aside aria-label="(?:Quick contact|تواصل سريع)">)?<a class="wa-fab".*?</a>(</aside>)?', '', tail, count=1, flags=re.S)
        tail = re.sub(r'\s*<script src="/assets/wa\.js[^"]*" defer></script>', '', tail)
        s = s[:i] + t + '\n' + b + '\n<script src="/assets/wa.js" defer></script>\n' + tail.lstrip()
        if s != o: open(f, 'w', encoding='utf-8').write(s); print('updated', f[len(R):])
