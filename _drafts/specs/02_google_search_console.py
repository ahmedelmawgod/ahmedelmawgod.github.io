B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "google-search-console", "date": "2026-12-27", "date_en": "December 27, 2026", "date_ar": "27 ديسمبر 2026",
 "en": {
  "title": "Google Search Console: A Practical Guide to the Reports | Ahmed Abd-Elmawgoud",
  "desc": "How to add and verify a site in Google Search Console, then read the reports that matter: Performance, Pages, URL Inspection, Sitemaps and Core Web Vitals, with a weekly routine.",
  "og_title": "Google Search Console: a practical guide from setup to reports",
  "og_desc": "Add the site, verify it, and read the five reports that explain your traffic. What each number means and the weekly checks that catch problems early.",
  "card": ("Google Search Console:", "from setup to the reports"),
  "pill": "Search Console",
  "card_desc": "Domain or URL-prefix property, verification, and the five reports that explain your traffic: Performance, Pages, URL Inspection, Sitemaps and Core Web Vitals.",
  "crumb": "Google Search Console",
  "h1": "Google Search Console: a practical guide from setup to reports",
  "lede": "Search Console is Google's free tool for site owners. It shows which searches bring people to your site, which pages Google has indexed and why others are left out, and what is broken. Until 2015 it was called Google Webmaster Tools, and many people still search for it by that name. Every number in my case studies comes from it.",
  "answer": "Add your site as a Domain property, verify it with a DNS record, and submit your sitemap. Then read five reports: Performance for clicks and searches, Pages for indexing, URL Inspection for a single page, Sitemaps for discovery, and Core Web Vitals for speed. A 15-minute weekly check of those five catches most problems before they cost traffic.",
  "about": ["Google Search Console", "indexing", "SEO reporting"],
  "body": """
        <h2 id="setup">Adding and verifying your site</h2>
        <p>Search Console offers two kinds of property:</p>
        <ul>
          <li><strong>Domain property:</strong> covers every version of the site at once, http and https, www and non-www, and all subdomains. It is verified only by adding a TXT record to your DNS. This is the one to choose when you control the domain.</li>
          <li><strong>URL-prefix property:</strong> covers one exact address, such as <code>https://www.example.com/</code>. It can be verified with an HTML file, a meta tag, Google Analytics or Google Tag Manager. Useful when you cannot edit DNS, or to separate one section of a site.</li>
        </ul>
        <p>Once verified, submit your XML sitemap under Sitemaps, and add the people who need access under Settings, Users and permissions. Give agencies and freelancers "Full" or "Restricted" access, never ownership, so the account stays in your name.</p>

        <h2 id="performance">The Performance report</h2>
        <p>This is where traffic lives. It shows four numbers for Google Search: clicks, impressions, average click-through rate and average position, with up to 16 months of history.</p>
        <ul>
          <li><strong>Queries:</strong> the searches that showed your pages. Sort by impressions to find terms where you appear but rarely get clicked.</li>
          <li><strong>Pages:</strong> which URLs earn clicks. Click a page, then switch to Queries, to see what that page ranks for.</li>
          <li><strong>Countries and devices:</strong> essential for sites selling in Egypt and Saudi Arabia, and for comparing mobile with desktop.</li>
          <li><strong>Compare:</strong> the date filter compares two periods side by side. Compare 28 days with the previous 28 days, not a week with a week, to smooth out weekly patterns.</li>
        </ul>
        <p>Average position is an average across every impression, so a page that ranks 3 for one query and 40 for another can show 20. Read it per query, not per site.</p>

        <h2 id="pages">The Pages report: indexing</h2>
        <p>Pages lists which URLs are indexed and, for those that are not, the reason. The reasons that matter most:</p>
        <ul>
          <li><strong>Crawled – currently not indexed:</strong> Google fetched the page and decided not to index it yet, often because it adds little compared with other pages.</li>
          <li><strong>Discovered – currently not indexed:</strong> Google knows the URL but has not crawled it, usually a crawl priority or internal linking issue.</li>
          <li><strong>Alternate page with proper canonical tag</strong> and <strong>Duplicate without user-selected canonical:</strong> canonical decisions; check the canonical on each.</li>
          <li><strong>Excluded by 'noindex' tag</strong> and <strong>Blocked by robots.txt:</strong> fine when deliberate, a disaster when not.</li>
          <li><strong>Not found (404)</strong> and <strong>Soft 404:</strong> missing pages and empty pages returning 200.</li>
        </ul>
        <p>Not every excluded URL is a problem. Filter parameters and duplicate versions should be excluded. What matters is whether the pages you want in search are on the indexed side.</p>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/articles/product-pages-not-indexed/">Pages not indexed<span>Diagnosis and fix order</span></a></li>
<li><a href="/articles/sitemap/">Sitemap not working<span>Reading the file before the report</span></a></li>
</ul></aside>

        <h2 id="inspection">URL Inspection</h2>
        <p>Paste any URL from your property into the bar at the top. It shows whether the page is on Google, the canonical Google chose, the last crawl, mobile usability and detected structured data. "Test live URL" fetches the page now and shows the rendered HTML, which is how you check that content loaded by JavaScript is visible to Google. "Request indexing" asks Google to recrawl one URL; use it for important new or fixed pages, not for hundreds.</p>

        <h2 id="sitemaps">Sitemaps</h2>
        <p>The Sitemaps report shows each submitted sitemap, when Google last read it, and how many URLs it discovered. If the status says "Couldn't fetch" or the discovered count is zero, read the file itself before anything else.</p>

        <h2 id="cwv">Core Web Vitals and other reports</h2>
        <ul>
          <li><strong>Core Web Vitals:</strong> LCP, INP and CLS from real visits, grouped by similar pages, for mobile and desktop.</li>
          <li><strong>HTTPS:</strong> pages served over http or with certificate problems.</li>
          <li><strong>Links:</strong> top linking sites, top linked pages and internal links. Useful for spotting pages with no internal links.</li>
          <li><strong>Manual actions and Security issues:</strong> should both say "No issues detected". Check them whenever traffic falls suddenly.</li>
          <li><strong>Settings, Crawl stats:</strong> how often Googlebot visits, response times, and the share of requests spent discovering new pages versus refreshing known ones.</li>
        </ul>

        <h2 id="routine">A 15-minute weekly routine</h2>
        <ol>
          <li>Performance: last 28 days against the previous 28. Note clicks, impressions and the pages that moved most.</li>
          <li>Queries with high impressions and low CTR: candidates for better titles and descriptions.</li>
          <li>Pages report: any new spike in a "not indexed" reason.</li>
          <li>Sitemaps: last read date and discovered count.</li>
          <li>Manual actions and Security issues: still empty.</li>
        </ol>
        <p>Write the numbers down each week. A spreadsheet with four numbers a week is enough to see a trend long before anyone notices it in sales.</p>
""",
  "faq": [
   ("Is Google Search Console free?", "Yes. It is free for any site you can verify, with no paid tier."),
   ("What is the difference between Search Console and Google Analytics?", "Search Console shows what happens in Google Search before the click: searches, impressions, rankings and indexing. Analytics shows what visitors do on your site after they arrive, from every channel."),
   ("How long does Search Console keep data?", "The Performance report keeps 16 months of data. Other reports cover shorter recent periods."),
   ("Why do the numbers differ from Analytics?", "They measure different things. Search Console counts clicks from Google Search; Analytics counts sessions that load its tag, which consent banners and blockers can prevent. Some gap is normal."),
   ("Should I use request indexing for every new page?", "No. Use it for important new or fixed pages. Good internal links and an up-to-date sitemap are how most pages should be discovered."),
  ],
  "related": [("/services/technical-seo/", "Technical SEO", "Indexing, crawling and site health"),
              ("/articles/product-pages-not-indexed/", "Pages not indexed", "When the Pages report shows a problem"),
              ("/audit/", "Paid audit", "A Search Console reading in every audit")],
  "read_next": 'If the reports show problems you are not sure how to rank, the <a href="/audit/">paid audit</a> starts from your own Search Console data and lists the ten that matter, in order.',
 },
 "ar": {
  "title": "جوجل سيرش كونسول: دليل عملي لقراءة التقارير | أحمد عبد الموجود",
  "desc": "كيف تضيف موقعك إلى جوجل سيرش كونسول وتتحقق منه، ثم تقرأ التقارير المهمة: الأداء والصفحات وفحص الرابط وخرائط الموقع ومؤشرات أداء الويب، مع روتين أسبوعي.",
  "og_title": "جوجل سيرش كونسول: دليل عملي من الإضافة إلى قراءة التقارير",
  "og_desc": "أضف الموقع، وتحقق منه، واقرأ التقارير الخمسة التي تشرح زياراتك. ما يعنيه كل رقم، والفحوص الأسبوعية التي تكتشف المشاكل مبكرًا.",
  "card": ("جوجل سيرش كونسول:", "من الإضافة إلى التقارير"),
  "pill": "سيرش كونسول",
  "card_desc": "نوع الموقع والتحقق منه، والتقارير الخمسة التي تشرح زياراتك: الأداء، والصفحات، وفحص الرابط، وخرائط الموقع، ومؤشرات أداء الويب.",
  "crumb": "جوجل سيرش كونسول",
  "h1": f"جوجل سيرش كونسول ({B('Google Search Console')}): دليل عملي من الإضافة إلى قراءة التقارير",
  "lede": "سيرش كونسول أداة مجانية من جوجل لأصحاب المواقع. تعرض عمليات البحث التي تجلب الناس إلى موقعك، والصفحات التي فهرسها جوجل ولماذا تُركت غيرها، وما المعطل. وكان اسمها حتى عام <bdi dir=\"ltr\">2015</bdi> «أدوات مشرفي المواقع» (<bdi dir=\"ltr\">Google Webmaster Tools</bdi>)⁠، ولا يزال كثيرون يبحثون عنها بهذا الاسم. وكل رقم في دراسات الحالة عندي مأخوذ منها.",
  "answer": f"أضف موقعك كخاصية نطاق ({B('Domain')})، وتحقق منه بسجل {B('DNS')}، وأرسل خريطة الموقع. ثم اقرأ خمسة تقارير: الأداء للنقرات وعمليات البحث، والصفحات للفهرسة، وفحص الرابط لصفحة واحدة، وخرائط الموقع للاكتشاف، ومؤشرات أداء الويب للسرعة. فحص أسبوعي مدته ربع ساعة لهذه الخمسة يكتشف أغلب المشاكل قبل أن تكلفك زيارات.",
  "about": ["Google Search Console", "الفهرسة", "تقارير السيو"],
  "body": f"""
        <h2 id="setup" dir="rtl">إضافة موقعك والتحقق منه</h2>
        <p dir="rtl">يعرض سيرش كونسول نوعين من الخصائص:</p>
        <ul>
          <li dir="rtl"><strong>خاصية النطاق ({B('Domain')}):</strong> تغطي كل نسخ الموقع معًا، {B('http')} و{B('https')}، وبـ{B('www')} أو بدونها، وكل النطاقات الفرعية. ولا تتحقق منها إلا بإضافة سجل {B('TXT')} في إعدادات {B('DNS')}، وهي الخيار الصحيح حين تتحكم في النطاق.</li>
          <li dir="rtl"><strong>خاصية بادئة الرابط ({B('URL-prefix')}):</strong> تغطي عنوانًا واحدًا بعينه، مثل {B('https://www.example.com/')}، ويمكن التحقق منها بملف {B('HTML')} أو وسم ميتا أو {B('Google Analytics')} أو {B('Google Tag Manager')}. مفيدة حين لا تستطيع تعديل {B('DNS')}، أو لفصل قسم من الموقع.</li>
        </ul>
        <p dir="rtl">بعد التحقق، أرسل خريطة الموقع من قسم خرائط الموقع، وأضف من يحتاج الوصول من الإعدادات ثم المستخدمين والأذونات. أعطِ الوكالات والمستقلين صلاحية «كاملة» أو «محدودة»، لا الملكية، حتى يبقى الحساب باسمك.</p>

        <h2 id="performance" dir="rtl">تقرير الأداء</h2>
        <p dir="rtl">هنا تعيش الزيارات. يعرض التقرير أربعة أرقام لبحث جوجل: النقرات، ومرات الظهور، ومتوسط نسبة النقر، ومتوسط الترتيب، مع تاريخ يصل إلى 16 شهرًا.</p>
        <ul>
          <li dir="rtl"><strong>طلبات البحث:</strong> عمليات البحث التي ظهرت فيها صفحاتك. رتّبها بالظهور لتجد كلمات تظهر فيها ونادرًا ما يُنقر عليك.</li>
          <li dir="rtl"><strong>الصفحات:</strong> أي الروابط تجلب النقرات. اضغط على صفحة ثم انتقل إلى طلبات البحث لترى ما تظهر عليه.</li>
          <li dir="rtl"><strong>البلدان والأجهزة:</strong> ضرورية للمواقع التي تبيع في مصر والسعودية، ولمقارنة الجوال بسطح المكتب.</li>
          <li dir="rtl"><strong>المقارنة:</strong> فلتر التاريخ يقارن فترتين جنبًا إلى جنب. قارن 28 يومًا بالـ28 السابقة، لا أسبوعًا بأسبوع، لتتجاوز تقلبات أيام الأسبوع.</li>
        </ul>
        <p dir="rtl">متوسط الترتيب متوسط لكل مرات الظهور، فالصفحة التي تأتي ثالثة في بحث وأربعين في بحث آخر قد تُظهر 20. اقرأه لكل كلمة، لا للموقع كله.</p>

        <h2 id="pages" dir="rtl">تقرير الصفحات: الفهرسة</h2>
        <p dir="rtl">يعرض التقرير الروابط المفهرسة، ولغير المفهرسة السبب. أهم الأسباب:</p>
        <ul>
          <li dir="rtl"><strong>{B('Crawled – currently not indexed')}:</strong> زحف جوجل إلى الصفحة وقرر ألا يفهرسها الآن، غالبًا لأنها لا تضيف كثيرًا مقارنة بصفحات أخرى.</li>
          <li dir="rtl"><strong>{B('Discovered – currently not indexed')}:</strong> جوجل يعرف الرابط لكنه لم يزحف إليه بعد، وغالبًا السبب أولوية الزحف أو ضعف الروابط الداخلية.</li>
          <li dir="rtl"><strong>صفحة بديلة بوسم {B('canonical')} صحيح</strong> و<strong>مكررة دون {B('canonical')} محدد:</strong> قرارات الصفحة الأساسية، فافحص وسم {B('canonical')} في كل منها.</li>
          <li dir="rtl"><strong>مستبعدة بوسم {B('noindex')}</strong> و<strong>محظورة بواسطة {B('robots.txt')}:</strong> لا بأس بها إن كانت مقصودة، وكارثة إن لم تكن.</li>
          <li dir="rtl"><strong>{B('Not found (404)')}</strong> و<strong>{B('Soft 404')}:</strong> صفحات مفقودة، وصفحات فارغة تعيد {B('200')}.</li>
        </ul>
        <p dir="rtl">ليس كل رابط مستبعد مشكلة: روابط الفلاتر والنسخ المكررة يجب أن تُستبعد. المهم أن تكون الصفحات التي تريدها في البحث في جهة المفهرس.</p>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/articles/product-pages-not-indexed/">صفحات غير مفهرسة<span>التشخيص وترتيب الإصلاح</span></a></li>
<li dir="rtl"><a href="/ar/articles/sitemap/">خريطة الموقع<span>اقرأ الملف قبل التقرير</span></a></li>
</ul></aside>

        <h2 id="inspection" dir="rtl">فحص الرابط</h2>
        <p dir="rtl">الصق أي رابط من موقعك في الشريط العلوي. يعرض الفحص هل الصفحة على جوجل، والصفحة الأساسية التي اختارها جوجل، وآخر زحف، وسهولة الاستخدام على الجوال، والبيانات المنظمة المكتشفة. وزر «اختبار عنوان URL المباشر» يجلب الصفحة الآن ويعرض الكود بعد العرض، وهكذا تتأكد أن المحتوى المحمّل بجافاسكربت يراه جوجل. أما «طلب الفهرسة» فيطلب من جوجل إعادة الزحف لرابط واحد، فاستخدمه للصفحات المهمة الجديدة أو المصلحة، لا لمئات الروابط.</p>

        <h2 id="sitemaps" dir="rtl">خرائط الموقع</h2>
        <p dir="rtl">يعرض التقرير كل خريطة أرسلتها، ومتى قرأها جوجل آخر مرة، وكم رابطًا اكتشف منها. إذا كانت الحالة «تعذّر الجلب» أو عدد الروابط المكتشفة صفرًا، فاقرأ الملف نفسه قبل أي شيء آخر.</p>

        <h2 id="cwv" dir="rtl">مؤشرات أداء الويب وتقارير أخرى</h2>
        <ul>
          <li dir="rtl"><strong>مؤشرات أداء الويب الأساسية:</strong> {B('LCP')} و{B('INP')} و{B('CLS')} من زيارات حقيقية، مجمّعة في صفحات متشابهة، للجوال وسطح المكتب.</li>
          <li dir="rtl"><strong>{B('HTTPS')}:</strong> الصفحات المقدمة عبر {B('http')} أو التي فيها مشاكل شهادة.</li>
          <li dir="rtl"><strong>الروابط:</strong> أكثر المواقع ربطًا إليك، وأكثر صفحاتك ارتباطًا، والروابط الداخلية. مفيد لاكتشاف صفحات بلا روابط داخلية.</li>
          <li dir="rtl"><strong>الإجراءات اليدوية ومشاكل الأمان:</strong> يجب أن يقول كلاهما «لم يتم رصد أي مشاكل»، وافحصهما كلما انخفضت الزيارات فجأة.</li>
          <li dir="rtl"><strong>إحصاءات الزحف في الإعدادات:</strong> كم مرة يزور {B('Googlebot')} الموقع، وزمن الاستجابة، ونسبة الطلبات المخصصة لاكتشاف صفحات جديدة مقابل تحديث صفحات معروفة.</li>
        </ul>

        <h2 id="routine" dir="rtl">روتين أسبوعي في ربع ساعة</h2>
        <ol>
          <li dir="rtl">الأداء: آخر 28 يومًا مقابل الـ28 السابقة. سجّل النقرات والظهور والصفحات الأكثر تغيرًا.</li>
          <li dir="rtl">طلبات البحث كثيرة الظهور قليلة النقر: مرشحة لعناوين وأوصاف أفضل.</li>
          <li dir="rtl">تقرير الصفحات: أي قفزة جديدة في سبب من أسباب عدم الفهرسة.</li>
          <li dir="rtl">خرائط الموقع: تاريخ آخر قراءة وعدد الروابط المكتشفة.</li>
          <li dir="rtl">الإجراءات اليدوية ومشاكل الأمان: ما زالت فارغة.</li>
        </ol>
        <p dir="rtl">سجّل الأرقام كل أسبوع. جدول فيه أربعة أرقام أسبوعيًا يكفي لرؤية الاتجاه قبل أن يلاحظه أحد في المبيعات بوقت طويل.</p>
""",
  "faq": [
   ("هل جوجل سيرش كونسول مجاني؟", "نعم، مجاني لأي موقع تستطيع التحقق منه، ولا توجد نسخة مدفوعة."),
   (f"ما الفرق بين سيرش كونسول و{B('Google Analytics')}؟", "سيرش كونسول يعرض ما يحدث في بحث جوجل قبل النقرة: عمليات البحث والظهور والترتيب والفهرسة. أما التحليلات فتعرض ما يفعله الزوار داخل موقعك بعد وصولهم، من كل القنوات."),
   ("كم مدة احتفاظ سيرش كونسول بالبيانات؟", "تقرير الأداء يحتفظ ببيانات 16 شهرًا، والتقارير الأخرى تغطي فترات حديثة أقصر."),
   ("لماذا تختلف الأرقام عن التحليلات؟", "لأنهما يقيسان أشياء مختلفة. سيرش كونسول يعد النقرات من بحث جوجل، والتحليلات تعد الجلسات التي يُحمّل فيها الوسم، وقد تمنعها نوافذ الموافقة وأدوات الحجب. بعض الفرق طبيعي."),
   ("هل أطلب الفهرسة لكل صفحة جديدة؟", "لا. استخدمه للصفحات المهمة الجديدة أو المصلحة. الروابط الداخلية الجيدة وخريطة الموقع المحدّثة هما الطريق الذي يجب أن تُكتشف به أغلب الصفحات."),
  ],
  "related": [("/ar/services/technical-seo/", "السيو التقني", "الفهرسة والزحف وصحة الموقع"),
              ("/ar/articles/product-pages-not-indexed/", "صفحات غير مفهرسة", "حين يُظهر تقرير الصفحات مشكلة"),
              ("/ar/audit/", "فحص مدفوع", "قراءة سيرش كونسول في كل فحص")],
  "read_next": 'إذا أظهرت التقارير مشاكل لا تعرف كيف ترتبها، فإن <a href="/ar/audit/">الفحص المدفوع</a> يبدأ من بيانات سيرش كونسول الخاصة بك ويحدد أهم عشر مشاكل بالترتيب.',
 },
}
