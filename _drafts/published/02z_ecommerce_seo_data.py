B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
DATASET = {"@context": "https://schema.org", "@type": "Dataset",
  "name": "eCommerce SEO results from five online stores in Egypt and Saudi Arabia",
  "description": "Organic clicks, impressions, click-through rate, average position and organic revenue before and after SEO work for five online stores (three in Egypt, two in Saudi Arabia), from each store's Google Search Console and Google Analytics 4.",
  "url": "https://ahmedelmawgod.github.io/articles/ecommerce-seo-data/",
  "creator": {"@id": "https://ahmedelmawgod.github.io/#person"},
  "license": "https://creativecommons.org/licenses/by/4.0/",
  "isAccessibleForFree": True, "spatialCoverage": ["Egypt", "Saudi Arabia"],
  "temporalCoverage": "2025/2026",
  "variableMeasured": ["organic clicks", "impressions", "click-through rate", "average position", "organic revenue", "organic orders"]}
import json as _j
LD = '\n        <script type="application/ld+json">' + _j.dumps(DATASET, ensure_ascii=False, separators=(',', ':')) + '</script>'
SPEC = {
 "slug": "ecommerce-seo-data", "date": "2026-12-29", "date_en": "December 29, 2026", "date_ar": "29 ديسمبر 2026",
 "en": {
  "title": "eCommerce SEO Data: 5 Stores in Egypt and Saudi Arabia | Ahmed Abd-Elmawgoud",
  "desc": "Search Console and GA4 data from five online stores in Egypt and Saudi Arabia: what moved clicks, CTR and organic revenue, and what the numbers say about where to start.",
  "og_title": "eCommerce SEO data from five Arabic online stores",
  "og_desc": "Clicks, CTR, position and organic revenue before and after SEO work in five stores in Egypt and Saudi Arabia, with five patterns and the method behind them.",
  "card": ("eCommerce SEO data:", "five stores, Egypt and Saudi"),
  "pill": "Data",
  "card_desc": "Before-and-after Search Console and GA4 numbers from five online stores in Egypt and Saudi Arabia, and the five patterns they show.",
  "crumb": "eCommerce SEO data",
  "h1": "eCommerce SEO data from five online stores in Egypt and Saudi Arabia",
  "lede": "Most eCommerce SEO advice in Arabic comes without numbers. These are the before-and-after figures from five stores I worked on, three in Egypt and two in Saudi Arabia, taken from each store's own Search Console and Google Analytics, and what they show when you put them side by side.",
  "answer": "Where a store starts decides what moves it. A store stuck on page two grew clicks almost eightfold by ranking higher; a store that was already visible grew clicks 54% mostly by earning more clicks from the same impressions. When the work targets buying pages, revenue tracks clicks closely (+83% clicks, +89% revenue). Blog content grows clicks faster than revenue. Every store moved within one to three months.",
  "about": ["eCommerce SEO", "Google Search Console", "SEO data", "Egypt", "Saudi Arabia"],
  "body": """
        <h2 id="stores">The five stores</h2>
        <table class="stat-table">
          <thead><tr><th scope="col">Store</th><th scope="col">Clicks before</th><th scope="col">Clicks after</th></tr></thead>
          <tbody>
            <tr><th scope="row"><a href="/case-studies/esterad/">Esterad</a><br><small>Electronics, Egypt, 3 months</small></th><td>1.61K</td><td>12.7K (+689%)</td></tr>
            <tr><th scope="row"><a href="/case-studies/noomi/">Noomi</a><br><small>Online store, Saudi Arabia, 1 month</small></th><td>1.08K</td><td>3.41K (+216%)</td></tr>
            <tr><th scope="row"><a href="/case-studies/#rakiza">Rakiza</a><br><small>Health and beauty, Saudi Arabia, 3 months</small></th><td>13.9K</td><td>25.4K (+83%)</td></tr>
            <tr><th scope="row"><a href="/case-studies/#kaza-stores">KAZA Stores</a><br><small>Electronics, Egypt, 3 months</small></th><td>19.1K</td><td>29.5K (+54%)</td></tr>
            <tr><th scope="row"><a href="/case-studies/#sns">SNS</a><br><small>Fashion, Egypt, 30 days</small></th><td>111</td><td>198 (+78%)</td></tr>
          </tbody>
        </table>
        <p>Clicks are Google Search Console organic clicks for the period shown, against the same length of time before the work. Each store's full numbers and the work behind them are on the <a href="/case-studies/">case studies page</a>.</p>

        <h2 id="start">1. Where the store starts decides the lever</h2>
        <p>Esterad and KAZA Stores both sell electronics in Egypt, and both were measured over three months. They grew for opposite reasons.</p>
        <table class="stat-table">
          <thead><tr><th scope="col">Metric</th><th scope="col">Esterad</th><th scope="col">KAZA Stores</th></tr></thead>
          <tbody>
            <tr><th scope="row">Starting position</th><td>13.9 (page two)</td><td>Already visible</td></tr>
            <tr><th scope="row">Impressions</th><td>50K → 291K</td><td>about 2.7M → 3.0M*</td></tr>
            <tr><th scope="row">Click-through rate</th><td>3.2% → 4.4%*</td><td>0.7% → 1.0%</td></tr>
            <tr><th scope="row">Clicks</th><td>+689%</td><td>+54%</td></tr>
          </tbody>
        </table>
        <p>Esterad was on page two, where people read and do not click. Keyword mapping, on-page work and internal linking moved its average position from 13.9 to 7.6, and impressions grew almost sixfold with it. KAZA already had millions of impressions; they grew by roughly 8%, while the click-through rate rose 43% after the titles and descriptions were rewritten. Same market, same sector, two different first jobs.</p>
        <p style="font-size:14px;color:var(--muted)">* Derived from the published figures: Esterad's CTR is clicks divided by impressions; KAZA's impressions are clicks divided by its published CTR, which is rounded, so they are approximate.</p>
        <p>The practical test: open Search Console's Performance report. If average position is above 10 for your money pages, ranking work comes first. If you rank on page one with a low CTR, start with <a href="/articles/title-meta-description/">titles and descriptions</a>.</p>

        <h2 id="revenue">2. Revenue follows clicks when the work targets buying pages</h2>
        <p>Rakiza, a health and beauty store in Saudi Arabia, is the cleanest example. The work went to the product and category searches with buying intent, and in three months organic clicks rose 83% and organic revenue 89%. When new traffic lands on pages that sell, revenue grows at least as fast as clicks.</p>

        <h2 id="blog">3. Content grows clicks faster than revenue</h2>
        <p>Noomi, an online store in Saudi Arabia, shows the other side. The month included 90 optimized product pages and 12 blog posts, and the blog brought people who were reading, not yet buying.</p>
        <table class="stat-table">
          <thead><tr><th scope="col">Organic search</th><th scope="col">July 2026</th><th scope="col">August 2026</th></tr></thead>
          <tbody>
            <tr><th scope="row">Clicks</th><td>1.08K</td><td>3.41K (+216%)</td></tr>
            <tr><th scope="row">Orders</th><td>75</td><td>160 (+113%)</td></tr>
            <tr><th scope="row">Revenue</th><td>SAR 24,224</td><td>SAR 56,246 (+132%)</td></tr>
            <tr><th scope="row">Revenue per click*</th><td>SAR 22.4</td><td>SAR 16.5</td></tr>
            <tr><th scope="row">Average order*</th><td>SAR 323</td><td>SAR 352</td></tr>
          </tbody>
        </table>
        <p style="font-size:14px;color:var(--muted)">* Calculated from the rows above.</p>
        <p>Revenue more than doubled, but revenue per click fell by about a quarter, because many of the new clicks were informational. That is not a problem; it is the reason to judge a store's SEO by organic revenue and orders in Google Analytics, not by clicks alone.</p>

        <h2 id="ctr">4. Do not compare click-through rates between stores</h2>
        <p>Across these stores, CTR ran from 0.7% to 4.4%. The lowest belongs to the biggest catalogue, which appears for millions of searches it will never win, and the highest to a smaller store whose impressions are mostly searches it ranks well for. A store's CTR is useful compared with its own past, page by page, not with another store's average.</p>

        <h2 id="blockers">5. Small stores: remove the blocker first</h2>
        <p>SNS, a fashion store in Egypt, had 111 clicks in 30 days, and part of the store was blocked from indexing. Fixing that and working on the buying pages took it to 198 clicks and its first organic sales within the same 30 days. For a small store, one technical blocker can hide more than any amount of content can add. The diagnosis is in <a href="/articles/product-pages-not-indexed/">product pages that are not indexed</a>.</p>

        <h2 id="time">How long it took</h2>
        <p>Every store moved within one to three months: SNS in 30 days, Noomi in one month, and Esterad, Rakiza and KAZA over three. None of them needed six months to show a result, but all of them needed the first month's measurement in place to prove it.</p>

        <h2 id="method">Method and limits</h2>
        <ul>
          <li><strong>Sources:</strong> each store's Google Search Console (clicks, impressions, CTR, position) and, for revenue and orders, the Organic Search channel in Google Analytics 4.</li>
          <li><strong>Periods differ:</strong> 30 days to three months, each compared with the same length of time before. Seasonality is not removed.</li>
          <li><strong>Small, selected sample:</strong> five stores I worked on, not a random sample of the market. Read the numbers as patterns, not market benchmarks.</li>
          <li><strong>Derived values</strong> are marked with an asterisk and calculated only from the published figures.</li>
        </ul>

        <h2 id="reuse">Using this data</h2>
        <p>You may quote or chart any figure on this page, in Arabic or English, with a link to this page as the source (CC BY 4.0). Suggested citation: <em>Ahmed Abd-Elmawgoud, "eCommerce SEO data from five online stores in Egypt and Saudi Arabia", 2026.</em> The same data is available <a href="/ar/articles/ecommerce-seo-data/">in Arabic</a>.</p>
""" + LD,
  "faq": [
   ("How fast does SEO work for an online store?", "In these five stores, results showed within one to three months: 30 days for a small store with an indexing blocker, one month for a store that added 90 product pages, and three months for larger catalogues."),
   ("Should I look at clicks or revenue?", "Revenue and orders. One store grew clicks 216% and revenue 132%, because blog traffic converts less than product traffic. Clicks tell you whether Google is sending people; revenue tells you whether it was worth it."),
   ("What is a good click-through rate for a store?", "There is no single number. In this data it ranged from 0.7% to 4.4%, mostly because of catalogue size. Compare a page's CTR with its own past and with pages at the same position."),
   ("Can I use these numbers in my article or presentation?", "Yes, with a link to this page as the source."),
  ],
  "related": [("/case-studies/", "Case studies", "The full numbers for every client"),
              ("/articles/ecommerce-seo-guide/", "eCommerce SEO guide", "The work behind these results"),
              ("/services/ecommerce-seo/", "eCommerce SEO", "How I work with online stores")],
  "read_next": "The case studies have each store's numbers and the Search Console screenshots behind them.",
 },
 "ar": {
  "title": "بيانات سيو المتاجر الإلكترونية: 5 متاجر في مصر والسعودية | أحمد عبد الموجود",
  "desc": "بيانات Search Console وGA4 من خمسة متاجر إلكترونية في مصر والسعودية: ما الذي حرّك النقرات ونسبة النقر والإيراد العضوي، وماذا تقول الأرقام عن نقطة البداية.",
  "og_title": "بيانات سيو المتاجر الإلكترونية من خمسة متاجر عربية",
  "og_desc": "النقرات ونسبة النقر والترتيب والإيراد العضوي قبل العمل وبعده في خمسة متاجر في مصر والسعودية، مع خمسة أنماط والطريقة التي جُمعت بها الأرقام.",
  "card": ("بيانات سيو المتاجر:", "خمسة متاجر في مصر والسعودية"),
  "pill": "بيانات",
  "card_desc": "أرقام Search Console وGA4 قبل العمل وبعده من خمسة متاجر إلكترونية في مصر والسعودية، والأنماط الخمسة التي تظهرها.",
  "crumb": "بيانات سيو المتاجر",
  "h1": "بيانات سيو المتاجر الإلكترونية من خمسة متاجر في مصر والسعودية",
  "lede": f"أغلب نصائح سيو المتاجر بالعربية تأتي بلا أرقام. هذه أرقام قبل العمل وبعده من خمسة متاجر عملت عليها، ثلاثة في مصر واثنان في السعودية، مأخوذة من {B('Search Console')} و{B('Google Analytics')} الخاصة بكل متجر، وما تظهره حين توضع جنبًا إلى جنب.",
  "answer": f"نقطة البداية تحدد ما يحرّك المتجر. متجر عالق في الصفحة الثانية ضاعف نقراته نحو ثماني مرات بتحسين ترتيبه، ومتجر ظاهر أصلًا زادت نقراته {B('54%')} أغلبها من نقرات أكثر على الظهور نفسه. وحين يستهدف العمل صفحات الشراء يسير الإيراد مع النقرات ({B('+83%')} نقرات و{B('+89%')} إيراد). والمحتوى يزيد النقرات أسرع من الإيراد. وكل المتاجر تحركت خلال شهر إلى ثلاثة أشهر.",
  "about": ["سيو المتاجر الإلكترونية", "Google Search Console", "بيانات السيو", "مصر", "السعودية"],
  "body": f"""
        <h2 id="stores" dir="rtl">المتاجر الخمسة</h2>
        <table class="stat-table">
          <thead><tr><th dir="rtl" scope="col">المتجر</th><th dir="rtl" scope="col">النقرات قبل</th><th dir="rtl" scope="col">النقرات بعد</th></tr></thead>
          <tbody>
            <tr><th dir="rtl" scope="row"><a href="/ar/case-studies/esterad/">استيراد</a><br><small>إلكترونيات، مصر، {B('3')} أشهر</small></th><td dir="ltr">{B('1.61K')}</td><td dir="ltr">{B('12.7K (+689%)')}</td></tr>
            <tr><th dir="rtl" scope="row"><a href="/ar/case-studies/noomi/">نومي</a><br><small>متجر إلكتروني، السعودية، شهر واحد</small></th><td dir="ltr">{B('1.08K')}</td><td dir="ltr">{B('3.41K (+216%)')}</td></tr>
            <tr><th dir="rtl" scope="row"><a href="/ar/case-studies/#rakiza">ركيزة</a><br><small>صحة وجمال، السعودية، {B('3')} أشهر</small></th><td dir="ltr">{B('13.9K')}</td><td dir="ltr">{B('25.4K (+83%)')}</td></tr>
            <tr><th dir="rtl" scope="row"><a href="/ar/case-studies/#kaza-stores">كذا ستورز</a><br><small>إلكترونيات، مصر، {B('3')} أشهر</small></th><td dir="ltr">{B('19.1K')}</td><td dir="ltr">{B('29.5K (+54%)')}</td></tr>
            <tr><th dir="rtl" scope="row"><a href="/ar/case-studies/#sns">{B('SNS')}</a><br><small>أزياء، مصر، {B('30')} يومًا</small></th><td dir="ltr">{B('111')}</td><td dir="ltr">{B('198 (+78%)')}</td></tr>
          </tbody>
        </table>
        <p dir="rtl">النقرات هي النقرات العضوية في {B('Google Search Console')} للفترة المذكورة، مقارنة بالمدة نفسها قبل العمل. الأرقام الكاملة لكل متجر والعمل وراءها في <a href="/ar/case-studies/">صفحة دراسات الحالة</a>.</p>

        <h2 id="start" dir="rtl">١. نقطة البداية تحدد ما يحرّك المتجر</h2>
        <p dir="rtl">استيراد وكذا ستورز يبيعان الإلكترونيات في مصر، وقيس كلاهما على ثلاثة أشهر. ونما كل منهما لسبب معاكس للآخر.</p>
        <table class="stat-table">
          <thead><tr><th dir="rtl" scope="col">المقياس</th><th dir="rtl" scope="col">استيراد</th><th dir="rtl" scope="col">كذا ستورز</th></tr></thead>
          <tbody>
            <tr><th dir="rtl" scope="row">نقطة البداية</th><td dir="rtl">{B('13.9')} (الصفحة الثانية)</td><td dir="rtl">ظاهر أصلًا</td></tr>
            <tr><th dir="rtl" scope="row">الظهور</th><td dir="ltr">{B('50K → 291K')}</td><td dir="rtl">نحو {B('2.7M → 3.0M')}*</td></tr>
            <tr><th dir="rtl" scope="row">نسبة النقر</th><td dir="ltr">{B('3.2% → 4.4%')}*</td><td dir="ltr">{B('0.7% → 1.0%')}</td></tr>
            <tr><th dir="rtl" scope="row">النقرات</th><td dir="ltr">{B('+689%')}</td><td dir="ltr">{B('+54%')}</td></tr>
          </tbody>
        </table>
        <p dir="rtl">كان استيراد في الصفحة الثانية، حيث يقرأ الناس ولا ينقرون. توزيع الكلمات وتحسين الصفحات والروابط الداخلية نقلت متوسط ترتيبه من {B('13.9')} إلى {B('7.6')}، ونما الظهور معه نحو ست مرات. أما كذا ستورز فكان له ملايين مرات الظهور أصلًا، ونمت بنحو {B('8%')} فقط، بينما ارتفعت نسبة النقر {B('43%')} بعد إعادة كتابة العناوين والأوصاف. السوق واحد والقطاع واحد، والمهمة الأولى مختلفة.</p>
        <p style="font-size:14px;color:var(--muted)" dir="rtl">* محسوبة من الأرقام المنشورة: نسبة النقر لاستيراد هي النقرات مقسومة على الظهور، والظهور لكذا ستورز هو النقرات مقسومة على نسبة النقر المنشورة، وهي مقرّبة، فالرقم تقريبي.</p>
        <p dir="rtl">الاختبار العملي: افتح تقرير الأداء في {B('Search Console')}. إن كان متوسط ترتيب صفحات البيع أعلى من {B('10')}، فالترتيب أولًا. وإن كنت في الصفحة الأولى بنسبة نقر منخفضة، فابدأ بـ<a href="/ar/articles/title-meta-description/">العناوين والأوصاف</a>.</p>

        <h2 id="revenue" dir="rtl">٢. الإيراد يتبع النقرات حين يستهدف العمل صفحات الشراء</h2>
        <p dir="rtl">ركيزة، متجر صحة وجمال في السعودية، أوضح مثال. ذهب العمل إلى عمليات البحث عن المنتجات والأقسام ذات نية الشراء، وفي ثلاثة أشهر زادت النقرات العضوية {B('83%')} والإيراد العضوي {B('89%')}. حين تصل الزيارات الجديدة إلى صفحات تبيع، ينمو الإيراد بسرعة النقرات على الأقل.</p>

        <h2 id="blog" dir="rtl">٣. المحتوى يزيد النقرات أسرع من الإيراد</h2>
        <p dir="rtl">نومي، متجر إلكتروني في السعودية، يُظهر الوجه الآخر. شمل الشهر {B('90')} صفحة منتج محسّنة و{B('12')} مقالًا في المدونة، والمدونة جلبت أناسًا يقرؤون ولم يقرروا الشراء بعد.</p>
        <table class="stat-table">
          <thead><tr><th dir="rtl" scope="col">البحث العضوي</th><th dir="rtl" scope="col">يوليو {B('2026')}</th><th dir="rtl" scope="col">أغسطس {B('2026')}</th></tr></thead>
          <tbody>
            <tr><th dir="rtl" scope="row">النقرات</th><td dir="ltr">{B('1.08K')}</td><td dir="ltr">{B('3.41K (+216%)')}</td></tr>
            <tr><th dir="rtl" scope="row">الطلبات</th><td dir="ltr">{B('75')}</td><td dir="ltr">{B('160 (+113%)')}</td></tr>
            <tr><th dir="rtl" scope="row">الإيراد</th><td dir="ltr">{B('SAR 24,224')}</td><td dir="ltr">{B('SAR 56,246 (+132%)')}</td></tr>
            <tr><th dir="rtl" scope="row">الإيراد لكل نقرة*</th><td dir="ltr">{B('SAR 22.4')}</td><td dir="ltr">{B('SAR 16.5')}</td></tr>
            <tr><th dir="rtl" scope="row">متوسط الطلب*</th><td dir="ltr">{B('SAR 323')}</td><td dir="ltr">{B('SAR 352')}</td></tr>
          </tbody>
        </table>
        <p style="font-size:14px;color:var(--muted)" dir="rtl">* محسوبة من الصفوف أعلاه.</p>
        <p dir="rtl">تضاعف الإيراد أكثر من مرة، لكن الإيراد لكل نقرة انخفض نحو الربع، لأن كثيرًا من النقرات الجديدة كانت معلوماتية. هذه ليست مشكلة، بل هي سبب الحكم على سيو المتجر بالإيراد والطلبات العضوية في {B('Google Analytics')}، لا بالنقرات وحدها.</p>

        <h2 id="ctr" dir="rtl">٤. لا تقارن نسبة النقر بين متجرين</h2>
        <p dir="rtl">تراوحت نسبة النقر في هذه المتاجر بين {B('0.7%')} و{B('4.4%')}. الأدنى لأكبر كتالوج، لأنه يظهر في ملايين عمليات البحث التي لن يفوز بها، والأعلى لمتجر أصغر أغلب ظهوره في عمليات بحث يترتب فيها جيدًا. نسبة نقر المتجر مفيدة مقارنةً بماضيه، صفحةً بصفحة، لا بمتوسط متجر آخر.</p>

        <h2 id="blockers" dir="rtl">٥. المتجر الصغير: أزل العائق أولًا</h2>
        <p dir="rtl">{B('SNS')}، متجر أزياء في مصر، كانت له {B('111')} نقرة في {B('30')} يومًا، وكان جزء منه ممنوعًا من الفهرسة. إصلاح ذلك والعمل على صفحات الشراء أوصله إلى {B('198')} نقرة وأول مبيعات عضوية خلال الأيام الثلاثين نفسها. في المتجر الصغير قد يُخفي عائق تقني واحد أكثر مما يضيفه أي قدر من المحتوى. والتشخيص في مقال <a href="/ar/articles/product-pages-not-indexed/">صفحات المنتجات غير المفهرسة</a>.</p>

        <h2 id="time" dir="rtl">كم استغرق الأمر</h2>
        <p dir="rtl">تحرك كل متجر خلال شهر إلى ثلاثة أشهر: {B('SNS')} في {B('30')} يومًا، ونومي في شهر، واستيراد وركيزة وكذا ستورز في ثلاثة أشهر. لم يحتج أي منها ستة أشهر ليظهر أثر، لكنها كلها احتاجت قياس الشهر الأول قائمًا لتثبته.</p>

        <h2 id="method" dir="rtl">الطريقة والحدود</h2>
        <ul>
          <li dir="rtl"><strong>المصادر:</strong> {B('Google Search Console')} لكل متجر (النقرات والظهور ونسبة النقر والترتيب)، وقناة البحث العضوي في {B('Google Analytics 4')} للإيراد والطلبات.</li>
          <li dir="rtl"><strong>الفترات مختلفة:</strong> من {B('30')} يومًا إلى ثلاثة أشهر، كل منها مقارنة بالمدة نفسها قبلها. ولم يُستبعد أثر المواسم.</li>
          <li dir="rtl"><strong>عينة صغيرة ومختارة:</strong> خمسة متاجر عملت عليها، لا عينة عشوائية من السوق. اقرأ الأرقام أنماطًا لا معايير للسوق.</li>
          <li dir="rtl"><strong>القيم المحسوبة</strong> معلّمة بنجمة، ومحسوبة من الأرقام المنشورة فقط.</li>
        </ul>

        <h2 id="reuse" dir="rtl">استخدام هذه البيانات</h2>
        <p dir="rtl">يمكنك اقتباس أي رقم في هذه الصفحة أو رسمه، بالعربية أو الإنجليزية، مع رابط إلى هذه الصفحة مصدرًا ({B('CC BY 4.0')}). صيغة الإشارة المقترحة: <em>أحمد عبد الموجود، «بيانات سيو المتاجر الإلكترونية من خمسة متاجر في مصر والسعودية»، {B('2026')}.</em> والبيانات نفسها متاحة <a href="/articles/ecommerce-seo-data/">بالإنجليزية</a>.</p>
""" + LD,
  "faq": [
   ("متى تظهر نتائج السيو في المتجر الإلكتروني؟", f"في هذه المتاجر الخمسة ظهرت النتائج خلال شهر إلى ثلاثة أشهر: {B('30')} يومًا لمتجر صغير كان فيه عائق فهرسة، وشهر لمتجر أضاف {B('90')} صفحة منتج، وثلاثة أشهر للكتالوجات الأكبر."),
   ("هل أتابع النقرات أم الإيراد؟", f"الإيراد والطلبات. أحد المتاجر زادت نقراته {B('216%')} وإيراده {B('132%')}، لأن زيارات المدونة تتحول أقل من زيارات المنتجات. النقرات تخبرك إن كان جوجل يرسل الناس، والإيراد يخبرك إن كان ذلك مجديًا."),
   ("ما نسبة النقر الجيدة للمتجر؟", f"لا يوجد رقم واحد. في هذه البيانات تراوحت بين {B('0.7%')} و{B('4.4%')}، وأغلب الفرق بسبب حجم الكتالوج. قارن نسبة نقر الصفحة بماضيها وبالصفحات في الترتيب نفسه."),
   ("هل يمكنني استخدام هذه الأرقام في مقالي أو عرضي؟", "نعم، مع رابط إلى هذه الصفحة مصدرًا."),
  ],
  "related": [("/ar/case-studies/", "دراسات الحالة", "الأرقام الكاملة لكل عميل"),
              ("/ar/articles/ecommerce-seo-guide/", "دليل سيو المتاجر", "العمل وراء هذه النتائج"),
              ("/ar/services/ecommerce-seo/", "سيو المتاجر الإلكترونية", "كيف أعمل مع المتاجر")],
  "read_next": "في دراسات الحالة أرقام كل متجر وصور Search Console التي وراءها.",
 },
}
