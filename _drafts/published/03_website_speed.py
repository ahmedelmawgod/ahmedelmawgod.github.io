B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "website-speed", "date": "2026-12-28", "date_en": "December 28, 2026", "date_ar": "28 ديسمبر 2026",
 "en": {
  "title": "Website Speed Test: How to Read PageSpeed Insights | Ahmed Abd-Elmawgoud",
  "desc": "How to test your website's speed with PageSpeed Insights, what the field data and the Lighthouse score each mean, and the fixes that make the biggest difference, in order.",
  "og_title": "Website speed test: how to read PageSpeed Insights and fix what it finds",
  "og_desc": "Run the test, read the right half of the report, and fix the few things that move the numbers. A practical guide for stores and service sites.",
  "card": ("Website speed test:", "read PageSpeed Insights right"),
  "pill": "Page speed",
  "card_desc": "How to run a speed test, which half of the PageSpeed Insights report actually matters, and the fixes that make the biggest difference for stores and service sites.",
  "crumb": "Website speed test",
  "h1": "Website speed test: how to read PageSpeed Insights and fix what it finds",
  "lede": "A speed test is easy to run and easy to misread. PageSpeed Insights gives you two very different things on one page: what real visitors experienced, and a simulated test of a single load. Knowing which is which decides what you fix.",
  "answer": "Test a few representative pages, not just the home page, in PageSpeed Insights on mobile. Judge them by the field data at the top, not the Lighthouse score. Then fix in this order: images (format, size, lazy loading below the fold), third-party scripts, render-blocking CSS and fonts, and server response time.",
  "about": ["page speed", "PageSpeed Insights", "technical SEO"],
  "body": """
        <h2 id="run">Running the test properly</h2>
        <ul>
          <li><strong>Use PageSpeed Insights</strong> (pagespeed.web.dev). It combines real-visitor data from Chrome with a Lighthouse lab test.</li>
          <li><strong>Test mobile first.</strong> Most visitors in Egypt and Saudi Arabia browse on phones, and Google indexes the mobile version.</li>
          <li><strong>Test templates, not just the home page.</strong> One category page, one product or service page, and one article usually cover a whole site.</li>
          <li><strong>Run the lab test two or three times.</strong> Lighthouse scores move by several points between runs. Look at the trend, not one number.</li>
        </ul>

        <h2 id="read">Reading the report: two halves</h2>
        <p><strong>The top half</strong> is field data: Core Web Vitals (LCP, INP, CLS) from real Chrome users over the last 28 days, with a pass or fail. This is the part that reflects what visitors live with, and the part Google uses for page experience.</p>
        <p><strong>The bottom half</strong> is the Lighthouse lab test: a score out of 100 from one simulated load on a throttled phone, plus "Insights" and "Diagnostics". Use it to find causes, not to judge success. A page can score 50 in the lab and pass in the field.</p>
        <p>If the top half says there is not enough data, the page does not get enough Chrome visits yet. Then the lab test is all you have, and the Search Console Core Web Vitals report may show the data for a group of similar pages instead.</p>

        <h2 id="fixes">The fixes that matter most, in order</h2>
        <ol>
          <li><strong>Images.</strong> Serve WebP or AVIF, at the size they are displayed, with width and height set. Lazy-load images below the first screen, but never the main image at the top.</li>
          <li><strong>Third-party scripts.</strong> Chat widgets, heatmaps, several pixels and tags often cost more than everything else together. Remove the ones nobody uses and delay the rest until after the page loads.</li>
          <li><strong>Render-blocking CSS and fonts.</strong> Load only the CSS the first screen needs before rendering. Preload one or two fonts; Arabic web fonts are large, so subset them where you can.</li>
          <li><strong>Server response time.</strong> Caching, a CDN, and hosting close to your visitors. A server in Europe adds delay for every visitor in Riyadh or Cairo.</li>
          <li><strong>JavaScript weight.</strong> Large theme and app bundles slow down both loading and responsiveness. On stores, apps that are installed but unused often leave their scripts behind.</li>
        </ol>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/articles/core-web-vitals/">Core Web Vitals<span>LCP, INP and CLS explained</span></a></li>
<li><a href="/services/technical-seo/">Technical SEO<span>Speed is one part of the audit</span></a></li>
</ul></aside>

        <h2 id="platforms">Platform notes</h2>
        <ul>
          <li><strong>WordPress:</strong> a caching plugin, an image optimisation plugin, and fewer plugins overall. Page builders add weight; a lighter theme often helps more than any setting.</li>
          <li><strong>Shopify:</strong> the theme and installed apps decide most of the speed. Audit apps every few months and remove what you no longer use.</li>
          <li><strong>Salla and Zid:</strong> hosting is handled for you, so the levers are image sizes, the number of banners and sliders, and third-party scripts added through the dashboard.</li>
        </ul>

        <h2 id="seo">How much speed matters for SEO</h2>
        <p>Speed is part of Google's page experience signals, but relevance and content come first. In practice, a slow site rarely loses rankings only for being slow, while it does lose visitors and sales: people leave pages that take several seconds on a phone. Fix speed to the point where the field data passes, then put the effort back into content and links.</p>

        <h2 id="measure">Measuring the result</h2>
        <p>Lab scores change the moment you deploy. Field data needs up to 28 days to reflect a fix, both in PageSpeed Insights and in Search Console's Core Web Vitals report. Note the numbers before you change anything, so you can compare like with like a month later.</p>
""",
  "faq": [
   ("What is a good PageSpeed Insights score?", "The score that matters is the field data at the top: passing Core Web Vitals. A Lighthouse score of 90 or more is good, but many pages pass in the field with lower lab scores."),
   ("Why does my score change every time I test?", "The Lighthouse lab test runs one simulated load, and network and server timing vary between runs. Run it a few times and look at the range."),
   ("Is mobile or desktop speed more important?", "Mobile. Most visitors use phones, and Google uses the mobile version of pages for indexing and ranking."),
   ("Will a faster site rank higher?", "Speed helps through page experience and through visitors staying longer, but it will not outrank a page that answers the search better. Treat it as a floor to reach, not the main lever."),
   ("Which free tools can test website speed?", "PageSpeed Insights for field and lab data, the Core Web Vitals report in Search Console for groups of pages, and the Performance panel in Chrome DevTools to find the exact cause."),
  ],
  "related": [("/articles/core-web-vitals/", "Core Web Vitals", "What LCP, INP and CLS measure"),
              ("/services/technical-seo/", "Technical SEO", "Crawling, indexing and speed"),
              ("/audit/", "Paid audit", "Speed issues ranked by impact")],
  "read_next": 'Speed is one of the ten areas I check in every audit. The <a href="/services/technical-seo/">technical SEO page</a> lists the rest, and the <a href="/audit/">paid audit</a> ranks what is slowing your pages by its effect on clicks.',
 },
 "ar": {
  "title": "سرعة الموقع: كيف تقيسها في PageSpeed Insights وتحسنها | أحمد عبد الموجود",
  "desc": "كيف تقيس سرعة موقعك بأداة PageSpeed Insights، وما يعنيه كل من بيانات الزيارات الحقيقية ودرجة Lighthouse، والإصلاحات التي تحدث الفرق الأكبر بالترتيب.",
  "og_title": "سرعة الموقع: كيف تقيسها في PageSpeed Insights وتحسنها",
  "og_desc": "شغّل الاختبار، واقرأ النصف الصحيح من التقرير، وأصلح الأشياء القليلة التي تحرك الأرقام. دليل عملي للمتاجر ومواقع الخدمات.",
  "card": ("سرعة الموقع:", "كيف تقيسها وتحسنها"),
  "pill": "سرعة الموقع",
  "card_desc": "كيف تشغّل اختبار السرعة، وأي نصف من تقرير PageSpeed Insights هو المهم فعلًا، والإصلاحات التي تحدث الفرق الأكبر للمتاجر ومواقع الخدمات.",
  "crumb": "سرعة الموقع",
  "h1": f"سرعة الموقع: كيف تقيسها في {B('PageSpeed Insights')} وتحسنها",
  "lede": f"اختبار السرعة سهل التشغيل وسهل سوء الفهم. أداة {B('PageSpeed Insights')} تعرض في صفحة واحدة شيئين مختلفين تمامًا: ما عاشه الزوار الحقيقيون، واختبارًا محاكى لتحميل واحد. ومعرفة الفرق بينهما تحدد ما تصلحه.",
  "answer": f"اختبر عدة صفحات تمثل الموقع، لا الصفحة الرئيسية وحدها، في {B('PageSpeed Insights')} على الجوال. احكم عليها ببيانات الزيارات الحقيقية في الأعلى لا بدرجة {B('Lighthouse')}. ثم أصلح بهذا الترتيب: الصور (الصيغة والحجم والتحميل المؤجل لما تحت الشاشة الأولى)، وسكربتات الطرف الثالث، وملفات {B('CSS')} والخطوط التي تعطل العرض، وزمن استجابة الخادم.",
  "about": ["سرعة الموقع", "PageSpeed Insights", "السيو التقني"],
  "body": f"""
        <h2 id="run" dir="rtl">تشغيل الاختبار بالطريقة الصحيحة</h2>
        <ul>
          <li dir="rtl"><strong>استخدم {B('PageSpeed Insights')}</strong> ({B('pagespeed.web.dev')}). تجمع بيانات الزوار الحقيقيين من كروم مع اختبار {B('Lighthouse')} المختبري.</li>
          <li dir="rtl"><strong>اختبر الجوال أولًا.</strong> أغلب الزوار في مصر والسعودية يتصفحون من الهاتف، وجوجل يفهرس نسخة الجوال.</li>
          <li dir="rtl"><strong>اختبر القوالب لا الرئيسية وحدها.</strong> صفحة تصنيف، وصفحة منتج أو خدمة، ومقال واحد تغطي غالبًا الموقع كله.</li>
          <li dir="rtl"><strong>شغّل الاختبار المختبري مرتين أو ثلاثًا.</strong> درجة {B('Lighthouse')} تتغير عدة نقاط بين مرة وأخرى، فانظر إلى الاتجاه لا إلى رقم واحد.</li>
        </ul>

        <h2 id="read" dir="rtl">قراءة التقرير: نصفان</h2>
        <p dir="rtl"><strong>النصف الأعلى</strong> بيانات حقيقية: مؤشرات أداء الويب الأساسية ({B('LCP')} و{B('INP')} و{B('CLS')}) من مستخدمي كروم خلال آخر 28 يومًا، مع نجاح أو فشل. هذا هو الجزء الذي يعكس ما يعيشه الزوار، وهو ما يعتمد عليه جوجل في تجربة الصفحة.</p>
        <p dir="rtl"><strong>النصف الأسفل</strong> اختبار {B('Lighthouse')} المختبري: درجة من 100 لتحميل واحد محاكى على هاتف بطيء، مع قسمي <bdi dir="ltr">Insights</bdi> و<bdi dir="ltr">Diagnostics</bdi>. استخدمه لمعرفة الأسباب لا للحكم على النجاح، فقد تحصل صفحة على 50 في المختبر وتنجح في الواقع.</p>
        <p dir="rtl">وإذا قال النصف الأعلى إن البيانات غير كافية، فالصفحة لا تحصل بعد على زيارات كافية من كروم، ويبقى الاختبار المختبري هو كل ما لديك، وقد يعرض تقرير مؤشرات أداء الويب في {B('Search Console')} بيانات مجموعة صفحات متشابهة بدلًا منها.</p>

        <h2 id="fixes" dir="rtl">أهم الإصلاحات بالترتيب</h2>
        <ol>
          <li dir="rtl"><strong>الصور.</strong> قدّمها بصيغة {B('WebP')} أو {B('AVIF')}، وبالحجم الذي تُعرض به، مع تحديد العرض والارتفاع. أجّل تحميل الصور التي تحت الشاشة الأولى، ولا تؤجل أبدًا الصورة الرئيسية في الأعلى.</li>
          <li dir="rtl"><strong>سكربتات الطرف الثالث.</strong> أدوات الدردشة وخرائط الحرارة والبكسلات والوسوم الكثيرة تكلف غالبًا أكثر من كل شيء آخر مجتمعًا. احذف ما لا يُستخدم، وأجّل الباقي حتى يكتمل تحميل الصفحة.</li>
          <li dir="rtl"><strong>ملفات {B('CSS')} والخطوط التي تعطل العرض.</strong> حمّل قبل العرض أنماط الشاشة الأولى فقط، وحمّل مسبقًا خطًا أو خطين. والخطوط العربية كبيرة، فقلّص حروفها حيث تستطيع.</li>
          <li dir="rtl"><strong>زمن استجابة الخادم.</strong> التخزين المؤقت، وشبكة توزيع محتوى، واستضافة قريبة من زوارك. الخادم في أوروبا يضيف تأخيرًا لكل زائر في الرياض أو القاهرة.</li>
          <li dir="rtl"><strong>حجم جافاسكربت.</strong> ملفات القوالب والتطبيقات الكبيرة تبطئ التحميل والاستجابة معًا. وفي المتاجر، التطبيقات المثبتة غير المستخدمة تترك سكربتاتها غالبًا.</li>
        </ol>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/articles/core-web-vitals/">مؤشرات أداء الويب الأساسية<span>شرح {B('LCP')} و{B('INP')} و{B('CLS')}</span></a></li>
<li dir="rtl"><a href="/ar/services/technical-seo/">السيو التقني<span>السرعة جزء من الفحص</span></a></li>
</ul></aside>

        <h2 id="platforms" dir="rtl">ملاحظات حسب المنصة</h2>
        <ul>
          <li dir="rtl"><strong>ووردبريس:</strong> إضافة تخزين مؤقت، وإضافة لضغط الصور، وعدد أقل من الإضافات عمومًا. أدوات بناء الصفحات تضيف وزنًا، والقالب الأخف يفيد غالبًا أكثر من أي إعداد.</li>
          <li dir="rtl"><strong>شوبيفاي:</strong> القالب والتطبيقات المثبتة يحددان أغلب السرعة. راجع التطبيقات كل بضعة أشهر واحذف ما لم تعد تستخدمه.</li>
          <li dir="rtl"><strong>سلة وزد:</strong> الاستضافة مُدارة عنك، فأدواتك هي أحجام الصور، وعدد البانرات والسلايدرات، والسكربتات المضافة من لوحة التحكم.</li>
        </ul>

        <h2 id="seo" dir="rtl">إلى أي حد تهم السرعة في السيو</h2>
        <p dir="rtl">السرعة جزء من إشارات تجربة الصفحة عند جوجل، لكن الصلة بالبحث والمحتوى يأتيان أولًا. عمليًا، نادرًا ما يخسر الموقع البطيء ترتيبه بسبب البطء وحده، لكنه يخسر الزوار والمبيعات: الناس يغادرون الصفحة التي تستغرق عدة ثوانٍ على الهاتف. أصلح السرعة حتى تنجح البيانات الحقيقية، ثم أعد الجهد إلى المحتوى والروابط.</p>

        <h2 id="measure" dir="rtl">قياس النتيجة</h2>
        <p dir="rtl">درجات المختبر تتغير لحظة نشر التعديل، أما البيانات الحقيقية فتحتاج حتى 28 يومًا لتعكس الإصلاح، في {B('PageSpeed Insights')} وفي تقرير مؤشرات أداء الويب في {B('Search Console')}. سجّل الأرقام قبل أي تغيير، لتقارن الشيء بمثله بعد شهر.</p>
""",
  "faq": [
   (f"ما الدرجة الجيدة في {B('PageSpeed Insights')}؟", f"الدرجة المهمة هي البيانات الحقيقية في الأعلى: النجاح في مؤشرات أداء الويب الأساسية. درجة {B('Lighthouse')} 90 أو أكثر جيدة، لكن صفحات كثيرة تنجح في الواقع بدرجات مختبر أقل."),
   ("لماذا تتغير الدرجة في كل اختبار؟", f"اختبار {B('Lighthouse')} يشغّل تحميلًا محاكى واحدًا، وتوقيت الشبكة والخادم يختلف بين مرة وأخرى. شغّله عدة مرات وانظر إلى المدى."),
   ("أيهما أهم: سرعة الجوال أم سطح المكتب؟", "الجوال. أغلب الزوار يستخدمون الهاتف، وجوجل يعتمد نسخة الجوال من الصفحات في الفهرسة والترتيب."),
   ("هل يرفع الموقع الأسرع ترتيبي؟", "السرعة تفيد عبر تجربة الصفحة وبقاء الزوار مدة أطول، لكنها لن تتفوق على صفحة تجيب عن البحث أفضل. تعامل معها كحد أدنى تصل إليه لا كالأداة الرئيسية."),
   ("ما الأدوات المجانية لقياس سرعة الموقع؟", f"{B('PageSpeed Insights')} للبيانات الحقيقية والمختبرية، وتقرير مؤشرات أداء الويب في {B('Search Console')} لمجموعات الصفحات، ولوحة الأداء في أدوات مطوري كروم لمعرفة السبب بالضبط."),
  ],
  "related": [("/ar/articles/core-web-vitals/", "مؤشرات أداء الويب الأساسية", "ما يقيسه LCP وINP وCLS"),
              ("/ar/services/technical-seo/", "السيو التقني", "الزحف والفهرسة والسرعة"),
              ("/ar/audit/", "فحص مدفوع", "مشاكل السرعة مرتبة بأثرها")],
  "read_next": 'السرعة من المجالات العشرة التي أفحصها في كل فحص. صفحة <a href="/ar/services/technical-seo/">السيو التقني</a> تعرض باقيها، و<a href="/ar/audit/">الفحص المدفوع</a> يرتب ما يبطئ صفحاتك بأثره على النقرات.',
 },
}
