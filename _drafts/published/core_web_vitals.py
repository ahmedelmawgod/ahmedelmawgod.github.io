B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "core-web-vitals", "date": "2026-12-24", "date_en": "December 24, 2026", "date_ar": "24 ديسمبر 2026",
 "en": {
  "title": "Core Web Vitals: LCP, INP and CLS Explained | Ahmed Abd-Elmawgoud",
  "desc": "LCP, INP and CLS: what each Core Web Vital measures, the thresholds Google uses, where to read real-visitor data, and the fixes that move each one.",
  "og_title": "Core Web Vitals: what LCP, INP and CLS measure, and how to improve them",
  "og_desc": "Three numbers from real visitors decide whether a page passes. What each measures, where to read it, and the fixes that actually move it.",
  "card": ("Core Web Vitals:", "LCP, INP and CLS, fixed"),
  "pill": "Page speed",
  "card_desc": "LCP, INP and CLS: the thresholds, where the field data comes from, why lab and field disagree, and the fixes for each metric in the order that pays off.",
  "crumb": "Core Web Vitals",
  "h1": "Core Web Vitals: what LCP, INP and CLS measure, and how to improve them",
  "lede": "Core Web Vitals are three measurements taken from real visitors on real devices. A page passes when at least 75% of visits are good on all three. This guide explains each one, where to read it, and what fixes it.",
  "answer": "LCP should be 2.5 seconds or less, INP 200 milliseconds or less, and CLS 0.1 or less, measured at the 75th percentile of real visits. Read them in Search Console and PageSpeed Insights, fix the largest image and render-blocking files for LCP, long JavaScript tasks for INP, and missing dimensions for CLS.",
  "about": ["Core Web Vitals", "page speed", "technical SEO"],
  "body": """
        <h2 id="what">The three metrics in one table</h2>
        <p>Each metric answers a single question a visitor would ask. Google classifies every page as good, needs improvement or poor on each one, using the 75th percentile of visits over the last 28 days.</p>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>Metric</th><th>The question it answers</th><th>Good</th><th>Poor</th></tr></thead>
            <tbody>
              <tr><td class="client">LCP, Largest Contentful Paint</td><td>When does the main content appear?</td><td>2.5 s or less</td><td>over 4 s</td></tr>
              <tr><td class="client">INP, Interaction to Next Paint</td><td>When I tap or type, how fast does the page react?</td><td>200 ms or less</td><td>over 500 ms</td></tr>
              <tr><td class="client">CLS, Cumulative Layout Shift</td><td>Does the page jump while I read?</td><td>0.1 or less</td><td>over 0.25</td></tr>
            </tbody>
          </table>
        </div>
        <p>INP replaced First Input Delay in March 2024. Any guide that still talks about FID as a Core Web Vital is out of date.</p>

        <h2 id="field-lab">Field data and lab data are not the same number</h2>
        <p>PageSpeed Insights shows two blocks. The top block, "Discover what your real users are experiencing", is field data from the Chrome UX Report: real visits, 28 days, the 75th percentile. The lower block, the Lighthouse score out of 100, is a single simulated load on a throttled phone.</p>
        <p>Only the field data decides whether a page passes Core Web Vitals. The Lighthouse score is useful for finding causes, but a 45 in Lighthouse can sit next to a passing field assessment, and a 95 can sit next to a failing one. When a page has too little traffic for its own field data, PageSpeed Insights falls back to the origin's data, and Search Console groups it with similar URLs.</p>

        <h2 id="where">Where to read them</h2>
        <ul>
          <li><strong>Search Console, Core Web Vitals report.</strong> Mobile and desktop separately, URLs grouped by similar pages. Start here: it tells you which templates fail, not which single page.</li>
          <li><strong>PageSpeed Insights.</strong> One URL at a time, field data on top and a Lighthouse diagnosis below. Use it on one representative URL from each failing group.</li>
          <li><strong>Chrome DevTools, Performance panel.</strong> For INP you need to see which interaction is slow and which script runs during it. The live metrics view shows LCP, INP and CLS as you click.</li>
        </ul>

        <h2 id="lcp">LCP: making the main content appear sooner</h2>
        <p>The LCP element is usually the hero image, a large heading, or a banner. PageSpeed Insights names it under "Largest Contentful Paint element". The time splits into four parts: server response, the delay before the resource starts loading, the download itself, and rendering. Fix the largest part first.</p>
        <ul>
          <li><strong>Slow server response (TTFB).</strong> Caching, a CDN close to your visitors, and fewer redirects. A site served from Europe to visitors in Riyadh pays for the distance on every visit.</li>
          <li><strong>The image starts loading late.</strong> Do not lazy-load the LCP image. Add <code>fetchpriority="high"</code> to it, and make sure it is in the HTML rather than injected by JavaScript or set as a CSS background.</li>
          <li><strong>The image is too heavy.</strong> Serve WebP or AVIF at the size it is displayed. A 2400px photo shown at 760px is the most common LCP problem I see on store category pages.</li>
          <li><strong>Render-blocking CSS and fonts.</strong> Inline the critical CSS, defer the rest, and preload only the one or two fonts the first screen needs.</li>
        </ul>

        <h2 id="inp">INP: making the page respond when tapped</h2>
        <p>INP measures the delay between an interaction and the next frame the browser paints, across all interactions in a visit, and reports one of the slowest. A poor INP almost always means the main thread is busy running JavaScript when the visitor taps.</p>
        <ul>
          <li><strong>Find the slow interaction first.</strong> Menus, filters, add-to-cart buttons and cookie banners are the usual suspects. Record them in the Performance panel and look for long tasks over 50 ms.</li>
          <li><strong>Cut third-party scripts.</strong> Chat widgets, heatmaps and several analytics tags on the same page each add main-thread work. Load them after the page is interactive, or remove the ones nobody reads.</li>
          <li><strong>Break up long tasks.</strong> Split heavy handlers, and give the browser a chance to paint before doing the expensive work, for example with <code>requestAnimationFrame</code> or <code>scheduler.yield()</code> where supported.</li>
          <li><strong>Avoid re-rendering the whole page.</strong> On React or Vue stores, a filter that re-renders every product card is a classic INP failure.</li>
        </ul>

        <h2 id="cls">CLS: stopping the page from jumping</h2>
        <p>CLS adds up unexpected movements of visible content. Shifts within 500 ms of a tap or click do not count, because the visitor caused them.</p>
        <ul>
          <li><strong>Images and videos without dimensions.</strong> Give every image <code>width</code> and <code>height</code> attributes, or a CSS <code>aspect-ratio</code>, so the browser reserves the space.</li>
          <li><strong>Ads, banners and embeds that load late.</strong> Reserve their height with a fixed container.</li>
          <li><strong>Web fonts that swap.</strong> A fallback font with very different metrics pushes text when the real font arrives. Preload the font, or match the fallback with <code>size-adjust</code>.</li>
          <li><strong>Content injected above existing content.</strong> Notices and promotional bars should push nothing down after the page has rendered.</li>
        </ul>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/services/technical-seo/">Technical SEO<span>Crawling, indexing, speed and structured data</span></a></li>
<li><a href="/articles/shopify-seo/">Shopify SEO<span>Themes and apps that slow a store down</span></a></li>
</ul></aside>

        <h2 id="ranking">How much do Core Web Vitals affect rankings?</h2>
        <p>They are part of Google's page experience signals, and Google has said plainly that relevance and content quality come first. In practice, passing Core Web Vitals will not lift a page that does not answer the search better than its competitors, and failing them rarely sinks a page that does. Where they matter most is between pages that are otherwise close, and in conversions: a store page that appears in 1.5 seconds sells more than one that appears in 5.</p>
        <p>So treat them as a technical floor to reach, not a score to chase. Once a template passes, spend the next hour on content and internal links, not on moving Lighthouse from 92 to 99.</p>

        <h2 id="order">The order I fix them in</h2>
        <ol>
          <li>Open the Search Console report and list the failing groups, mobile first.</li>
          <li>Take one URL per group into PageSpeed Insights and note which metric fails and its cause.</li>
          <li>Fix per template, not per page: one change to the category template fixes hundreds of URLs.</li>
          <li>Ship, then click "Validate fix" in Search Console. Field data needs 28 days to fully reflect the change.</li>
        </ol>
""",
  "faq": [
   ("Is a Lighthouse score of 100 required?", "No. Lighthouse is a lab test of one simulated load. Passing Core Web Vitals depends on field data from real visits. Many pages pass with a Lighthouse score in the 60s or 70s."),
   ("Why does Search Console say there is not enough data?", "The Chrome UX Report needs a minimum number of real visits from Chrome users. New or low-traffic pages have no field data yet. Use the lab results in PageSpeed Insights until traffic grows."),
   ("How long after a fix does the report update?", "Field data covers the last 28 days, so a fix shows fully about four weeks later. The validation in Search Console runs over the same window."),
   ("Is FID still a Core Web Vital?", "No. Interaction to Next Paint (INP) replaced First Input Delay as a Core Web Vital in March 2024."),
   ("Do Core Web Vitals matter for an Arabic site?", "The thresholds are the same in every language. Arabic sites often load large Arabic web fonts, so font loading deserves extra attention for both LCP and CLS."),
  ],
  "related": [("/services/technical-seo/", "Technical SEO", "Crawling, indexing, speed and structured data"),
              ("/articles/product-pages-not-indexed/", "Pages not indexed", "When speed is fine and the page is still out"),
              ("/audit/", "Paid audit", "The ten problems that matter, in order")],
  "read_next": 'If the report shows failing templates and you want them fixed in the right order, the <a href="/services/technical-seo/">technical SEO page</a> sets out how I work, and the <a href="/audit/">paid audit</a> ranks the problems by their effect on clicks.',
 },
 "ar": {
  "title": "مؤشرات أداء الويب الأساسية: شرح LCP وINP وCLS | أحمد عبد الموجود",
  "desc": "مؤشرات أداء الويب الأساسية (Core Web Vitals): ما يقيسه LCP وINP وCLS، والحدود التي يعتمدها جوجل، وأين تقرؤها، وكيف تصلح كل مؤشر.",
  "og_title": "مؤشرات أداء الويب الأساسية (Core Web Vitals): ما تقيسه وكيف تحسنها",
  "og_desc": "ثلاثة أرقام من زيارات حقيقية تحدد إن كانت الصفحة تنجح. ما يقيسه كل رقم، وأين تقرؤه، وما الذي يحركه فعلًا.",
  "card": ("مؤشرات أداء الويب الأساسية", '<span dir="ltr">LCP · INP · CLS</span>'),
  "pill": "سرعة الموقع",
  "card_desc": "الحدود الثلاثة، ومن أين تأتي بيانات الزيارات الحقيقية، ولماذا يختلف المختبر عن الواقع، وإصلاح كل مؤشر بالترتيب الذي يعطي أثرًا.",
  "crumb": "مؤشرات أداء الويب الأساسية",
  "h1": f"مؤشرات أداء الويب الأساسية ({B('Core Web Vitals')}): ما تقيسه وكيف تحسنها",
  "lede": "مؤشرات أداء الويب الأساسية ثلاثة قياسات تُؤخذ من زيارات حقيقية على أجهزة حقيقية. تنجح الصفحة حين تكون 75% على الأقل من الزيارات جيدة في المؤشرات الثلاثة معًا. هذا الدليل يشرح كل مؤشر، وأين تقرؤه، وما الذي يصلحه.",
  "answer": f"يجب أن يكون {B('LCP')} ثانيتين ونصفًا أو أقل، و{B('INP')} مئتي ملّي ثانية أو أقل، و{B('CLS')} {B('0.1')} أو أقل، عند الشريحة المئوية 75 من الزيارات الحقيقية. اقرأها في {B('Search Console')} و{B('PageSpeed Insights')}، وأصلح الصورة الأكبر والملفات التي تعطل العرض من أجل {B('LCP')}، ومهام جافاسكربت الطويلة من أجل {B('INP')}، والأبعاد الناقصة للصور من أجل {B('CLS')}.",
  "about": ["Core Web Vitals", "سرعة الموقع", "السيو التقني"],
  "body": f"""
        <h2 id="what" dir="rtl">المؤشرات الثلاثة في جدول واحد</h2>
        <p dir="rtl">كل مؤشر يجيب عن سؤال واحد قد يطرحه الزائر. ويصنّف جوجل كل صفحة على كل مؤشر إلى جيدة أو تحتاج تحسينًا أو ضعيفة، اعتمادًا على الشريحة المئوية 75 من زيارات آخر 28 يومًا.</p>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>المؤشر</th><th>السؤال الذي يجيب عنه</th><th>جيد</th><th>ضعيف</th></tr></thead>
            <tbody>
              <tr><td class="client">{B('LCP')} أكبر عنصر مرئي</td><td>متى يظهر المحتوى الرئيسي؟</td><td>{B('2.5')} ثانية أو أقل</td><td>أكثر من {B('4')} ثوانٍ</td></tr>
              <tr><td class="client">{B('INP')} الاستجابة للتفاعل</td><td>حين أنقر أو أكتب، كم تتأخر الصفحة في الاستجابة؟</td><td>{B('200')} ملّي ثانية أو أقل</td><td>أكثر من {B('500')}</td></tr>
              <tr><td class="client">{B('CLS')} إزاحة التخطيط</td><td>هل تقفز الصفحة وأنا أقرأ؟</td><td>{B('0.1')} أو أقل</td><td>أكثر من {B('0.25')}</td></tr>
            </tbody>
          </table>
        </div>
        <p dir="rtl">حلّ {B('INP')} محلّ {B('FID')} في مارس 2024، وأي دليل ما زال يعدّ {B('FID')} من المؤشرات الأساسية دليل قديم.</p>

        <h2 id="field-lab" dir="rtl">بيانات الزيارات الحقيقية ليست رقم المختبر</h2>
        <p dir="rtl">تعرض أداة {B('PageSpeed Insights')} قسمين. القسم الأعلى بيانات حقيقية من تقرير تجربة مستخدمي كروم: زيارات فعلية خلال 28 يومًا عند الشريحة المئوية 75. والقسم الأسفل، درجة {B('Lighthouse')} من 100، تحميل واحد محاكى على هاتف بطيء.</p>
        <p dir="rtl">البيانات الحقيقية وحدها هي التي تحدد نجاح الصفحة في المؤشرات الأساسية. درجة {B('Lighthouse')} مفيدة لمعرفة الأسباب، لكن قد تحصل صفحة على 45 في المختبر وتنجح في الواقع، وقد تحصل أخرى على 95 وتفشل. وحين لا تكفي زيارات الصفحة لتكوين بيانات خاصة بها، تعرض الأداة بيانات النطاق كله، ويجمعها {B('Search Console')} مع صفحات مشابهة.</p>

        <h2 id="where" dir="rtl">أين تقرأ المؤشرات</h2>
        <ul>
          <li dir="rtl"><strong>تقرير مؤشرات أداء الويب في {B('Search Console')}.</strong> الجوال وسطح المكتب كلٌّ على حدة، والروابط مجمّعة في صفحات متشابهة. ابدأ منه، لأنه يخبرك أي قالب يفشل لا أي صفحة منفردة.</li>
          <li dir="rtl"><strong>{B('PageSpeed Insights')}.</strong> رابط واحد في كل مرة: البيانات الحقيقية في الأعلى وتشخيص المختبر في الأسفل. استخدمه على رابط يمثل كل مجموعة فاشلة.</li>
          <li dir="rtl"><strong>لوحة الأداء في أدوات مطوري كروم.</strong> لمعرفة أي تفاعل بطيء وأي سكربت يعمل أثناءه، وهذا ضروري في {B('INP')}.</li>
        </ul>

        <h2 id="lcp" dir="rtl">{B('LCP')}: إظهار المحتوى الرئيسي أسرع</h2>
        <p dir="rtl">عنصر {B('LCP')} غالبًا صورة الواجهة أو عنوان كبير أو بانر، وتسمّيه الأداة تحت بند العنصر الأكبر. ويتوزع زمنه على أربعة أجزاء: استجابة الخادم، والتأخر قبل بدء تحميل الملف، والتحميل نفسه، ثم العرض. ابدأ بالجزء الأكبر.</p>
        <ul>
          <li dir="rtl"><strong>استجابة الخادم البطيئة.</strong> التخزين المؤقت، وشبكة توزيع محتوى قريبة من زوارك، وتقليل التحويلات. الموقع المستضاف في أوروبا ويزوره عملاء من الرياض يدفع ثمن المسافة في كل زيارة.</li>
          <li dir="rtl"><strong>الصورة تبدأ التحميل متأخرة.</strong> لا تؤجل تحميل صورة {B('LCP')}، وأضف إليها {B('fetchpriority="high"')}، واجعلها في كود الصفحة لا مضافة بجافاسكربت ولا خلفية في {B('CSS')}.</li>
          <li dir="rtl"><strong>الصورة ثقيلة.</strong> قدّمها بصيغة {B('WebP')} أو {B('AVIF')} وبالحجم الذي تُعرض به. صورة عرضها 2400 بكسل تُعرض في 760 هي أكثر مشكلة أراها في صفحات تصنيفات المتاجر.</li>
          <li dir="rtl"><strong>ملفات {B('CSS')} والخطوط التي تعطل العرض.</strong> ضع الأنماط الضرورية للشاشة الأولى داخل الصفحة، وأجّل الباقي، وحمّل مسبقًا خطًا أو خطين فقط تحتاجهما الشاشة الأولى. والخطوط العربية الكبيرة تستحق انتباهًا خاصًا هنا.</li>
        </ul>

        <h2 id="inp" dir="rtl">{B('INP')}: استجابة الصفحة عند النقر</h2>
        <p dir="rtl">يقيس {B('INP')} التأخر بين التفاعل والإطار التالي الذي يرسمه المتصفح، عبر كل تفاعلات الزيارة، ويُبلغ عن أحد أبطئها. وضعف {B('INP')} يعني في أغلب الحالات أن المتصفح مشغول بتنفيذ جافاسكربت لحظة نقر الزائر.</p>
        <ul>
          <li dir="rtl"><strong>حدد التفاعل البطيء أولًا.</strong> القوائم والفلاتر وزر الإضافة إلى السلة وشريط ملفات تعريف الارتباط هي المشتبه بها المعتاد. سجّلها في لوحة الأداء وابحث عن المهام التي تتجاوز 50 ملّي ثانية.</li>
          <li dir="rtl"><strong>قلّل سكربتات الطرف الثالث.</strong> أدوات الدردشة وخرائط الحرارة وأكثر من وسم تحليلات في الصفحة نفسها، كلٌّ منها يضيف عملًا. حمّلها بعد أن تصبح الصفحة تفاعلية، أو احذف ما لا يقرؤه أحد.</li>
          <li dir="rtl"><strong>قسّم المهام الطويلة.</strong> جزّئ المعالجات الثقيلة، وامنح المتصفح فرصة للرسم قبل العمل الثقيل.</li>
          <li dir="rtl"><strong>لا تُعِد رسم الصفحة كلها.</strong> في المتاجر المبنية بـ{B('React')} أو {B('Vue')}، الفلتر الذي يعيد رسم كل بطاقات المنتجات فشل كلاسيكي في {B('INP')}.</li>
        </ul>

        <h2 id="cls" dir="rtl">{B('CLS')}: منع الصفحة من القفز</h2>
        <p dir="rtl">يجمع {B('CLS')} الإزاحات غير المتوقعة للمحتوى الظاهر. والإزاحات التي تقع خلال نصف ثانية من نقرة الزائر لا تُحتسب، لأنه هو من تسبب فيها.</p>
        <ul>
          <li dir="rtl"><strong>صور وفيديوهات بلا أبعاد.</strong> أعطِ كل صورة سمتي {B('width')} و{B('height')}، أو نسبة أبعاد في {B('CSS')}، ليحجز المتصفح مكانها.</li>
          <li dir="rtl"><strong>إعلانات وبانرات تتأخر في التحميل.</strong> احجز ارتفاعها بحاوية ثابتة.</li>
          <li dir="rtl"><strong>خطوط ويب تتبدل.</strong> الخط البديل المختلف في مقاساته يدفع النص حين يصل الخط الحقيقي. حمّل الخط مسبقًا، أو اضبط مقاس البديل.</li>
          <li dir="rtl"><strong>محتوى يُضاف فوق المحتوى الموجود.</strong> شرائط الإعلانات والتنبيهات يجب ألا تدفع شيئًا إلى الأسفل بعد عرض الصفحة.</li>
        </ul>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/services/technical-seo/">السيو التقني<span>الزحف والفهرسة والسرعة والبيانات المنظمة</span></a></li>
<li dir="rtl"><a href="/ar/articles/shopify-seo/">سيو شوبيفاي<span>القوالب والتطبيقات التي تبطئ المتجر</span></a></li>
</ul></aside>

        <h2 id="ranking" dir="rtl">إلى أي حد تؤثر المؤشرات في الترتيب؟</h2>
        <p dir="rtl">هي جزء من إشارات تجربة الصفحة عند جوجل، وجوجل نفسه يقول إن الصلة بالبحث وجودة المحتوى تأتيان أولًا. عمليًا، النجاح في المؤشرات لن يرفع صفحة لا تجيب عن البحث أفضل من منافسيها، والفشل فيها نادرًا ما يُسقط صفحة تجيب عنه. أكثر ما تؤثر فيه هو المفاضلة بين صفحتين متقاربتين، والمبيعات: صفحة المتجر التي تظهر في ثانية ونصف تبيع أكثر من التي تظهر في خمس ثوانٍ.</p>
        <p dir="rtl">لذلك تعامل معها كحد أدنى تقني تصل إليه، لا كدرجة تطاردها. حين ينجح القالب، اصرف الساعة التالية على المحتوى والروابط الداخلية، لا على رفع {B('Lighthouse')} من 92 إلى 99.</p>

        <h2 id="order" dir="rtl">الترتيب الذي أصلحها به</h2>
        <ol>
          <li dir="rtl">افتح التقرير في {B('Search Console')} واكتب المجموعات الفاشلة، الجوال أولًا.</li>
          <li dir="rtl">خذ رابطًا من كل مجموعة إلى {B('PageSpeed Insights')}، وسجّل المؤشر الفاشل وسببه.</li>
          <li dir="rtl">أصلح القالب لا الصفحة: تعديل واحد في قالب التصنيف يصلح مئات الروابط.</li>
          <li dir="rtl">انشر التعديل، ثم اضغط «التحقق من الإصلاح» في {B('Search Console')}. البيانات الحقيقية تحتاج 28 يومًا لتعكس التغيير كاملًا.</li>
        </ol>
""",
  "faq": [
   (f"هل درجة 100 في {B('Lighthouse')} ضرورية؟", f"لا. {B('Lighthouse')} اختبار مختبري لتحميل واحد محاكى، أما النجاح في المؤشرات الأساسية فيعتمد على بيانات الزيارات الحقيقية. صفحات كثيرة تنجح بدرجة بين 60 و80."),
   (f"لماذا يقول {B('Search Console')} إن البيانات غير كافية؟", "تقرير تجربة مستخدمي كروم يحتاج حدًا أدنى من الزيارات الحقيقية. الصفحات الجديدة أو قليلة الزيارات لا بيانات لها بعد، فاعتمد على نتائج المختبر حتى تزيد الزيارات."),
   ("متى يتحدث التقرير بعد الإصلاح؟", "البيانات الحقيقية تغطي آخر 28 يومًا، فيظهر أثر الإصلاح كاملًا بعد نحو أربعة أسابيع، وعملية التحقق في التقرير تعمل على المدة نفسها."),
   (f"هل ما زال {B('FID')} من المؤشرات الأساسية؟", f"لا. حلّ {B('INP')} محلّه في مارس 2024."),
   ("هل تختلف المؤشرات في المواقع العربية؟", "الحدود واحدة في كل اللغات، لكن المواقع العربية تحمّل غالبًا خطوطًا عربية كبيرة، فتحميل الخطوط يستحق انتباهًا إضافيًا في مؤشري التحميل والإزاحة."),
  ],
  "related": [("/ar/services/technical-seo/", "السيو التقني", "الزحف والفهرسة والسرعة والبيانات المنظمة"),
              ("/ar/articles/product-pages-not-indexed/", "صفحات غير مفهرسة", "حين تكون السرعة جيدة والصفحة خارج الفهرس"),
              ("/ar/audit/", "فحص مدفوع", "أهم عشر مشاكل مرتبة بالأولوية")],
  "read_next": 'إذا أظهر التقرير قوالب فاشلة وتريد إصلاحها بالترتيب الصحيح، فصفحة <a href="/ar/services/technical-seo/">السيو التقني</a> تشرح طريقة عملي، و<a href="/ar/audit/">الفحص المدفوع</a> يرتب المشاكل بأثرها على النقرات.',
 },
}
