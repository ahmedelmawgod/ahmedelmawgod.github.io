"""Build the Arabic CV PDF.  python3 cv_ar.py <site repo>   writes assets/cv/ahmed-elmawgod-cv-ar.pdf (one A4 page)
The text is the CV Ahmed published; change it here and in the English CV together. Latin runs are isolated with <bdi>, so nothing jumbles."""
import os, re, subprocess, sys, tempfile
root = os.path.abspath(sys.argv[1]); F = root + '/assets/fonts'
src = open(os.path.dirname(os.path.abspath(__file__)) + '/../mk.py', encoding='utf-8').read(); ns = {'__name__': 'mk'}; exec(src[:src.rindex('main(*sys.argv')], ns)
I = lambda t: ns['inline'](t, True)
job = lambda t, w, items: f'<h3>{I(t)}</h3><p class="w">{I(w)}</p>' + ul(items)
ul = lambda x: '<ul>' + ''.join(f'<li>{I(i)}</li>' for i in x) + '</ul>'
A = lambda u, t: f'<a href="{u}"><bdi dir="ltr">{t}</bdi></a>'
S = '<i>|</i>'
body = f'''<h1>أحمد عبد الموجود</h1><p class="role">{I('أخصائي تحسين محركات البحث (SEO Specialist)')}</p>
<p class="c">القاهرة، مصر {S} {A('tel:+201146441648', '+20 114 644 1648')} {S} {A('mailto:ahmedelmawgod@gmail.com', 'ahmedelmawgod@gmail.com')}</p>
<p class="c">{A('https://www.linkedin.com/in/ahmedelmawgod/', 'linkedin.com/in/ahmedelmawgod')} {S} {A('https://ahmedelmawgod.com/ar/', 'ahmedelmawgod.com')}</p>
<h2>ملخص</h2><p>{I('أخصائي SEO بخبرة تزيد على سنتين داخل وكالات تسويق، في السيو التقني وسيو الصفحات وبناء الروابط، على WordPress وShopify وMagento. نمّيت الزيارات العضوية والإيراد لأكثر من 20 عميلًا في مصر والسعودية والإمارات والولايات المتحدة وكندا، منها زيادة 689% في نقرات Esterad في 3 أشهر، ونمو 89% في الإيراد العضوي لـRakiza. كل نتيجة موثّقة ببيانات Search Console وGA4 في ملف أعمالي. العربية لغة أم، والإنجليزية بطلاقة.')}</p>
<h2>الخبرة العملية</h2>
{job('أخصائي SEO، Rabeh Marketing', 'المعادي، القاهرة (حضور هجين) | أغسطس 2026 – الآن', ['أضع استراتيجية السيو لموقع Rabeh (rabeh.org)، وأرتّب الكلمات التجارية التي تجلب العملاء والمبيعات في السعودية ومصر.', 'أدعم الكلمات ذات الأولوية بالروابط الداخلية وبناء الروابط الخلفية يوميًا وتحسين المحتوى، مع ترتيب الكلمات المعلوماتية أيضًا.', 'أحسّن السيو التقني والظهور في AI Overviews والمساعدات الذكية (GEO وAEO).'])}
{job('أخصائي SEO، Ace Digital Marketing', 'المعادي، القاهرة (حضور هجين) | نوفمبر 2024 – أغسطس 2026', ['أدرت السيو لعملاء في مصر والسعودية والإمارات والولايات المتحدة وكندا، في التجارة الإلكترونية والرعاية الصحية والتعليم والقانون والتأمين وSaaS.', 'نفّذت فحوصًا تقنية وأصلحت أخطاء الزحف ومشكلات الفهرسة وCore Web Vitals، وطبّقت البيانات المنظمة وخرائط XML وrobots.txt.', 'حسّنت أكثر من 1,000 صفحة منتج وتصنيف على WordPress وShopify وMagento.', 'بنيت خرائط كلمات حسب نية البحث وعناقيد موضوعية لبناء السلطة الموضوعية في الصحة والتجارة الإلكترونية.', 'بنيت روابط خارجية بالتواصل وتحليل فجوات المنافسين، وحسّنت ملفات Google Business Profile لأندية رياضية ومدارس، بنمو يزيد على 100% في مشاهدات الخرائط.'])}
<h4>النتائج:</h4>{ul(['Esterad: +689% نقرات (من 1.61K إلى 12.7K)، ومتوسط الترتيب من 13.9 إلى 7.6 في 3 أشهر.', 'Rakiza: +89% إيراد عضوي و+83% نقرات (من 13.9K إلى 25.4K) في 3 أشهر.', 'KAZA Stores: +54% نقرات (من 19.1K إلى 29.5K)، ونسبة النقر من 0.7% إلى 1.0% في 3 أشهر.', 'Learning Oasis International School: +110% نقرات (من 1,360 إلى 2,860) في 3 أشهر.', 'Max Gym: +85% نقرات في 3 أشهر، مع 270 عميلًا محتملًا في شهر واحد.', 'Shop No Skip: +78% نقرات في 30 يومًا، وأول مبيعات من البحث العضوي للمتجر.'])}
{job('متدرب تسويق وسائل التواصل، Marzone Marketing Agency', 'القاهرة (عن بُعد) | سبتمبر 2024 – نوفمبر 2024', ['خططت تقويمات المحتوى وأنتجت فيديوهات قصيرة لإنستجرام وتيك توك.'])}
<h2>التعليم</h2><p>{I('بكالوريوس إدارة الأعمال، Ain Shams University، القاهرة | 2021 – 2025 | التقدير: جيد جدًا')}</p>
<h2>الدورات</h2>{ul(['SEO Manager Course، Blue Array Academy (2025 – 2026)', 'SEO Advanced Strategies، Backlinko (2024)', 'شهادة التسويق الرقمي والتجارة الإلكترونية، Google / Coursera (2024)'])}
<h2>المهارات</h2>
<p>{I('**السيو:** السيو التقني، سيو الصفحات، بناء الروابط، بحث الكلمات وتوزيعها، استراتيجية المحتوى وكتابة الموجزات، الروابط الداخلية، البيانات المنظمة، Core Web Vitals، السيو المحلي، السيو العربي والثنائي اللغة، GEO/AEO')}</p>
<p>{I('**الأدوات:** Google Search Console، GA4، Google Tag Manager، Looker Studio، Ahrefs، Semrush، Screaming Frog، Keyword Planner')}</p>
<p>{I('**أنظمة إدارة المحتوى:** WordPress، Shopify، Magento، Salla، Framer، ومواقع مبرمجة خصيصًا')}</p>
<p>{I('**اللغات:** العربية (لغة أم)، الإنجليزية (بطلاقة)')}</p>'''
body = body.replace(' | ', f' {S} ')
css = f'''@font-face{{font-family:P;font-weight:400;src:url(file://{F}/plex-arabic-400.woff2)}}@font-face{{font-family:P;font-weight:600;src:url(file://{F}/plex-arabic-600.woff2)}}
@font-face{{font-family:P;font-weight:700;src:url(file://{F}/plex-arabic-700.woff2)}}@font-face{{font-family:L;font-weight:200 900;src:url(file://{F}/source-sans-3-latin.woff2)}}
@page{{size:A4;margin:11mm 14mm}}*{{margin:0;padding:0;box-sizing:border-box}}body{{font:400 9.6pt/1.55 L,P;color:#1B2733}}
bdi{{unicode-bidi:isolate}}a{{color:inherit;text-decoration:none}}i{{font-style:normal;color:#9AA7B1;margin:0 4px}}
h1{{font-size:21pt;line-height:1.3;color:#051C2C}}.role{{font-size:12pt;font-weight:600;color:#1F5FBF;margin-bottom:2px}}.c{{color:#4B5B66}}
h2{{font-size:12pt;line-height:1.4;color:#051C2C;border-bottom:1px solid #051C2C;margin:8px 0 4px;padding-bottom:1px}}
h3{{font-size:10.6pt;color:#051C2C;margin-top:4px}}h4{{font-size:9.8pt;color:#051C2C;margin-top:2px}}.w{{color:#5B6B78;font-size:9.2pt}}
ul{{list-style:none}}li{{position:relative;padding-inline-start:13px}}li::before{{content:"•";position:absolute;inset-inline-start:2px}}'''
html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>السيرة الذاتية | أحمد عبد الموجود</title><style>{css}</style></head><body>{body}</body></html>'
out = root + '/assets/cv/ahmed-elmawgod-cv-ar.pdf'
with tempfile.TemporaryDirectory() as t:
    open(t + '/cv.html', 'w', encoding='utf-8').write(html)
    open(t + '/r.js', 'w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[3],preferCSSPageSize:true,printBackground:true,tagged:true});await b.close()})()")
    subprocess.run(['node', t + '/r.js', t + '/cv.html', out], check=True)
