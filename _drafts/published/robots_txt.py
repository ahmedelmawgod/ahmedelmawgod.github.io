B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
PRE = 'style="direction:ltr;text-align:left;background:#F4F6F8;border:1px solid #DDE3EA;border-radius:12px;padding:14px;overflow-x:auto;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:1.7"'
EX1 = """User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /*?sort=
Disallow: /search

Sitemap: https://example.com/sitemap.xml"""
SPEC = {
 "slug": "robots-txt", "date": "2026-12-24", "date_en": "December 24, 2026", "date_ar": "24 ديسمبر 2026",
 "en": {
  "title": "robots.txt: What It Does, With Ready Examples | Ahmed Abd-Elmawgoud",
  "desc": "What robots.txt controls and what it does not, the syntax that matters, ready examples for stores and WordPress, the mistakes that hide whole sites from Google, and how to test the file.",
  "og_title": "robots.txt: what it does, with ready examples",
  "og_desc": "robots.txt controls crawling, not indexing. The lines that matter, examples for stores and WordPress, and the one mistake that removes a site from Google.",
  "card": ("robots.txt:", "what it does, with examples"),
  "pill": "Technical SEO",
  "card_desc": "What robots.txt controls and what it does not, ready examples for a store and WordPress, the mistakes that block a whole site, and how to test the file.",
  "crumb": "robots.txt",
  "h1": "robots.txt: what it does, with ready examples",
  "lede": "robots.txt is a plain text file at the root of a domain that tells crawlers which paths they may fetch. It is one of the smallest files on a site and one of the few that can remove a whole site from Google with one line.",
  "answer": "robots.txt controls crawling, not indexing. Use it to stop crawlers wasting time on cart, checkout, internal search and filter URLs, and to point to your sitemap. Never use it to hide a page from results: a blocked page can still be indexed from links. To keep a page out of Google, allow crawling and add a noindex tag.",
  "about": ["robots.txt", "crawling", "technical SEO"],
  "body": f"""
        <h2 id="what">What robots.txt controls</h2>
        <p>The file lives at exactly <code>https://yourdomain.com/robots.txt</code>. Well-behaved crawlers, including Googlebot and Bingbot, read it before crawling and skip the paths it disallows. It applies per host: <code>www</code>, a subdomain and the bare domain each need their own file.</p>
        <p>What it does not do is just as important. It does not remove pages from Google's index, it does not hide content from people, and malicious bots ignore it. Google can index a URL it is not allowed to crawl if other pages link to it, showing it with no description.</p>

        <h2 id="syntax">The lines that matter</h2>
        <ul>
          <li><strong>User-agent:</strong> which crawler the group applies to. <code>*</code> means all.</li>
          <li><strong>Disallow:</strong> a path the crawler should not fetch. <code>Disallow: /</code> blocks the entire site.</li>
          <li><strong>Allow:</strong> an exception inside a disallowed folder. The more specific rule wins.</li>
          <li><strong>Sitemap:</strong> the full URL of your XML sitemap. You can list more than one.</li>
          <li><strong>Wildcards:</strong> <code>*</code> matches any characters and <code>$</code> marks the end of a URL, so <code>Disallow: /*?sort=</code> blocks sorted versions of every page.</li>
        </ul>
        <p>Google ignores <code>Crawl-delay</code> and <code>Noindex</code> lines in robots.txt. Paths are case-sensitive.</p>

        <h2 id="examples">Ready examples</h2>
        <p><strong>An online store</strong> that keeps crawlers away from pages with no search value:</p>
        <div class="ex-scroll"><pre {PRE}>{EX1}</pre></div>
        <p><strong>WordPress:</strong> the default virtual file blocks <code>/wp-admin/</code> and allows <code>admin-ajax.php</code>. That is usually enough. Do not block <code>/wp-content/</code> or <code>/wp-includes/</code>: Google needs the CSS and JavaScript there to render the page.</p>
        <p><strong>Shopify, Salla and Zid</strong> generate the file for you with sensible rules for cart, checkout and filters. Shopify lets you edit it through a <code>robots.txt.liquid</code> template; change it only for a clear reason.</p>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/articles/sitemap/">Sitemap not working<span>The Sitemap line and the sitemap itself</span></a></li>
<li><a href="/articles/product-pages-not-indexed/">Pages not indexed<span>When robots.txt is the reason</span></a></li>
</ul></aside>

        <h2 id="mistakes">Mistakes that cost traffic</h2>
        <ol>
          <li><strong><code>Disallow: /</code> left over from staging.</strong> The most expensive line in SEO. Developers block the test site, the file is copied to the live site, and traffic disappears within days.</li>
          <li><strong>Blocking CSS and JavaScript.</strong> Google renders pages like a browser. If it cannot load the files, it may misread the layout and the mobile version.</li>
          <li><strong>Using robots.txt to remove indexed pages.</strong> Blocking a page that is already indexed stops Google seeing the noindex tag you added, so it stays in results longer.</li>
          <li><strong>Blocking the sitemap's own URLs.</strong> If the sitemap lists URLs that robots.txt blocks, Search Console reports them as "Blocked by robots.txt" and they never get crawled.</li>
          <li><strong>The file returns an error.</strong> If robots.txt returns a 5xx server error, Google may pause crawling the site. A 404 is treated as "no rules", which is fine.</li>
        </ol>

        <h2 id="test">How to test it</h2>
        <ul>
          <li>Open <code>/robots.txt</code> in a browser and read every line.</li>
          <li>In Search Console, the robots.txt report under Settings shows the version Google fetched, when, and any parsing problems.</li>
          <li>Use URL Inspection on an important page: it says whether crawling is allowed.</li>
          <li>After any change, recheck the Pages report a week later for new "Blocked by robots.txt" entries.</li>
        </ul>

        <h2 id="ai">robots.txt and AI crawlers</h2>
        <p>AI companies publish their own user-agents, such as GPTBot for OpenAI and Google-Extended for some Google AI uses. You can disallow them by name. Blocking them keeps your content out of those systems' training or answers, depending on the bot; it does not affect normal Google Search ranking, which uses Googlebot. Decide per bot based on whether you want to be cited in AI answers.</p>
""",
  "faq": [
   ("Does robots.txt stop a page from appearing in Google?", "No. It stops crawling, not indexing. A blocked URL can still appear if other pages link to it. To keep a page out of results, allow crawling and use a noindex meta tag or header."),
   ("Where must robots.txt be placed?", "At the root of the host, for example https://example.com/robots.txt. A file in a subfolder is ignored, and each subdomain needs its own file."),
   ("Do I need a robots.txt at all?", "No. Without one, crawlers assume everything may be crawled. Most sites still benefit from a short file with a Sitemap line and rules for cart, search and filter URLs."),
   ("Does Google support Crawl-delay?", "No. Google ignores Crawl-delay. Bing and some other crawlers respect it."),
   ("Should I block AI crawlers?", "It depends on whether you want your content used or cited by those systems. Blocking GPTBot or Google-Extended does not change your ranking in normal Google Search."),
  ],
  "related": [("/services/technical-seo/", "Technical SEO", "Crawling, indexing and site files"),
              ("/articles/sitemap/", "Sitemap not working", "Reading the file before Search Console"),
              ("/audit/", "Paid audit", "robots.txt is checked in every audit")],
  "read_next": 'robots.txt and the sitemap are the first two files I read on any site. The <a href="/services/technical-seo/">technical SEO page</a> covers the rest of the crawl checks, and the <a href="/audit/">paid audit</a> ranks what is blocking your pages.',
 },
 "ar": {
  "title": "ملف robots.txt: ما يفعله وأمثلة جاهزة | أحمد عبد الموجود",
  "desc": "ما يتحكم فيه ملف robots.txt وما لا يتحكم فيه، والأوامر المهمة، وأمثلة جاهزة للمتاجر وووردبريس، والأخطاء التي تخفي مواقع كاملة عن جوجل، وكيف تختبر الملف.",
  "og_title": "ملف robots.txt: ما يفعله وأمثلة جاهزة",
  "og_desc": "ملف robots.txt يتحكم في الزحف لا في الفهرسة. الأوامر المهمة، وأمثلة للمتاجر وووردبريس، والخطأ الواحد الذي يُخرج الموقع من جوجل.",
  "card": ('ملف <span dir="ltr">robots.txt</span>:', "ما يفعله وأمثلة جاهزة"),
  "pill": "السيو التقني",
  "card_desc": "ما يتحكم فيه الملف وما لا يتحكم فيه، وأمثلة جاهزة للمتجر وووردبريس، والأخطاء التي تحجب موقعًا كاملًا، وكيف تختبر الملف.",
  "crumb": "ملف robots.txt",
  "h1": f"ملف {B('robots.txt')}: ما يفعله وأمثلة جاهزة",
  "lede": f"ملف {B('robots.txt')} ملف نصي في جذر النطاق يخبر برامج الزحف بالمسارات المسموح لها بزيارتها. هو من أصغر ملفات الموقع، ومن القليلة التي يمكن أن تُخرج موقعًا كاملًا من جوجل بسطر واحد.",
  "answer": f"ملف {B('robots.txt')} يتحكم في الزحف لا في الفهرسة. استخدمه لتمنع برامج الزحف من إضاعة الوقت في روابط السلة والدفع والبحث الداخلي والفلاتر، ولتشير إلى خريطة موقعك. ولا تستخدمه أبدًا لإخفاء صفحة من النتائج، لأن الصفحة المحجوبة قد تُفهرس من الروابط. لإبقاء صفحة خارج جوجل، اسمح بالزحف إليها وأضف وسم {B('noindex')}.",
  "about": ["robots.txt", "الزحف", "السيو التقني"],
  "body": f"""
        <h2 id="what" dir="rtl">ما الذي يتحكم فيه الملف</h2>
        <p dir="rtl">يوجد الملف في العنوان {B('https://yourdomain.com/robots.txt')} تحديدًا. برامج الزحف الملتزمة، ومنها {B('Googlebot')} و{B('Bingbot')}، تقرؤه قبل الزحف وتتجاوز المسارات الممنوعة. وهو يخص كل نطاق على حدة: {B('www')} والنطاق الفرعي والنطاق المجرد يحتاج كل منها ملفه.</p>
        <p dir="rtl">وما لا يفعله لا يقل أهمية: لا يحذف الصفحات من فهرس جوجل، ولا يخفي المحتوى عن الناس، والروبوتات الضارة تتجاهله. وقد يفهرس جوجل رابطًا ممنوعًا من الزحف إذا ربطت إليه صفحات أخرى، فيعرضه بلا وصف.</p>

        <h2 id="syntax" dir="rtl">الأوامر المهمة</h2>
        <ul>
          <li dir="rtl"><strong>{B('User-agent')}:</strong> برنامج الزحف الذي تنطبق عليه المجموعة، و{B('*')} تعني الجميع.</li>
          <li dir="rtl"><strong>{B('Disallow')}:</strong> مسار لا يزوره برنامج الزحف، و{B('Disallow: /')} تحجب الموقع كله.</li>
          <li dir="rtl"><strong>{B('Allow')}:</strong> استثناء داخل مجلد ممنوع، والقاعدة الأكثر تحديدًا هي التي تُطبق.</li>
          <li dir="rtl"><strong>{B('Sitemap')}:</strong> الرابط الكامل لخريطة الموقع، ويمكن ذكر أكثر من خريطة.</li>
          <li dir="rtl"><strong>الرموز البديلة:</strong> {B('*')} تطابق أي حروف، و{B('$')} تعني نهاية الرابط، فالأمر {B('Disallow: /*?sort=')} يحجب نسخ الترتيب من كل الصفحات.</li>
        </ul>
        <p dir="rtl">يتجاهل جوجل أمري {B('Crawl-delay')} و{B('Noindex')} داخل الملف، والمسارات حساسة لحالة الأحرف.</p>

        <h2 id="examples" dir="rtl">أمثلة جاهزة</h2>
        <p dir="rtl"><strong>متجر إلكتروني</strong> يُبعد برامج الزحف عن صفحات لا قيمة لها في البحث:</p>
        <div class="ex-scroll"><pre {PRE}>{EX1}</pre></div>
        <p dir="rtl"><strong>ووردبريس:</strong> الملف الافتراضي يحجب {B('/wp-admin/')} ويسمح بـ{B('admin-ajax.php')}، وهذا يكفي غالبًا. لا تحجب {B('/wp-content/')} ولا {B('/wp-includes/')}، فجوجل يحتاج ملفات {B('CSS')} وجافاسكربت فيها ليعرض الصفحة.</p>
        <p dir="rtl"><strong>شوبيفاي وسلة وزد</strong> تنشئ الملف تلقائيًا بقواعد معقولة للسلة والدفع والفلاتر. وشوبيفاي يسمح بتعديله عبر قالب {B('robots.txt.liquid')}، فلا تغيّره إلا لسبب واضح.</p>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/articles/sitemap/">خريطة الموقع<span>سطر الخريطة والخريطة نفسها</span></a></li>
<li dir="rtl"><a href="/ar/articles/product-pages-not-indexed/">صفحات غير مفهرسة<span>حين يكون الملف هو السبب</span></a></li>
</ul></aside>

        <h2 id="mistakes" dir="rtl">أخطاء تكلف زيارات</h2>
        <ol>
          <li dir="rtl"><strong>{B('Disallow: /')} المتبقي من موقع الاختبار.</strong> أغلى سطر في السيو: يحجب المطورون موقع الاختبار، ثم يُنسخ الملف إلى الموقع الفعلي، فتختفي الزيارات خلال أيام.</li>
          <li dir="rtl"><strong>حجب ملفات {B('CSS')} وجافاسكربت.</strong> جوجل يعرض الصفحات كما يعرضها المتصفح، وإذا لم يستطع تحميل الملفات فقد يسيء فهم التصميم ونسخة الجوال.</li>
          <li dir="rtl"><strong>استخدام الملف لحذف صفحات مفهرسة.</strong> حجب صفحة مفهرسة أصلًا يمنع جوجل من رؤية وسم {B('noindex')} الذي أضفته، فتبقى في النتائج مدة أطول.</li>
          <li dir="rtl"><strong>حجب روابط موجودة في خريطة الموقع.</strong> إذا كانت الخريطة تضم روابط يحجبها الملف، يعرضها {B('Search Console')} بحالة «محظورة بواسطة {B('robots.txt')}» ولا يُزحف إليها أبدًا.</li>
          <li dir="rtl"><strong>الملف يعيد خطأ.</strong> إذا أعاد الملف خطأ خادم من فئة {B('5xx')}، قد يوقف جوجل الزحف إلى الموقع. أما {B('404')} فيُعامل كأنه «لا قواعد»، وهذا لا بأس به.</li>
        </ol>

        <h2 id="test" dir="rtl">كيف تختبره</h2>
        <ul>
          <li dir="rtl">افتح {B('/robots.txt')} في المتصفح واقرأ كل سطر.</li>
          <li dir="rtl">في {B('Search Console')}، يعرض تقرير {B('robots.txt')} في الإعدادات النسخة التي جلبها جوجل ومتى وأي مشاكل في قراءتها.</li>
          <li dir="rtl">استخدم فحص الرابط على صفحة مهمة، فهو يخبرك إن كان الزحف مسموحًا.</li>
          <li dir="rtl">بعد أي تعديل، راجع تقرير الصفحات بعد أسبوع بحثًا عن حالات «محظورة» جديدة.</li>
        </ul>

        <h2 id="ai" dir="rtl">الملف وبرامج زحف الذكاء الاصطناعي</h2>
        <p dir="rtl">تنشر شركات الذكاء الاصطناعي أسماء برامج زحفها، مثل {B('GPTBot')} من {B('OpenAI')} و{B('Google-Extended')} لبعض استخدامات جوجل للذكاء الاصطناعي، ويمكنك منعها بالاسم. منعها يُبقي محتواك خارج تدريب تلك الأنظمة أو إجاباتها حسب البرنامج، ولا يؤثر في ترتيبك في بحث جوجل العادي الذي يعتمد على {B('Googlebot')}. قرر لكل برنامج حسب رغبتك في أن تُذكر في إجابات الذكاء الاصطناعي.</p>
""",
  "faq": [
   (f"هل يمنع {B('robots.txt')} ظهور الصفحة في جوجل؟", f"لا. يمنع الزحف لا الفهرسة، وقد يظهر الرابط المحجوب إذا ربطت إليه صفحات أخرى. لإبقاء صفحة خارج النتائج، اسمح بالزحف واستخدم وسم {B('noindex')}."),
   ("أين يجب أن يوضع الملف؟", f"في جذر النطاق، مثل {B('https://example.com/robots.txt')}. الملف داخل مجلد فرعي يُتجاهل، وكل نطاق فرعي يحتاج ملفه."),
   ("هل أحتاج الملف أصلًا؟", "لا. بدونه تفترض برامج الزحف أن كل شيء مسموح. لكن أغلب المواقع تستفيد من ملف قصير فيه سطر الخريطة وقواعد للسلة والبحث والفلاتر."),
   (f"هل يدعم جوجل {B('Crawl-delay')}؟", "لا، جوجل يتجاهله، بينما تلتزم به بينج وبعض برامج الزحف الأخرى."),
   ("هل أمنع برامج زحف الذكاء الاصطناعي؟", f"يعتمد على رغبتك في أن تستخدم تلك الأنظمة محتواك أو تذكره. منع {B('GPTBot')} أو {B('Google-Extended')} لا يغير ترتيبك في بحث جوجل العادي."),
  ],
  "related": [("/ar/services/technical-seo/", "السيو التقني", "الزحف والفهرسة وملفات الموقع"),
              ("/ar/articles/sitemap/", "خريطة الموقع", "اقرأ الملف قبل Search Console"),
              ("/ar/audit/", "فحص مدفوع", "الملف يُراجع في كل فحص")],
  "read_next": 'ملف robots.txt وخريطة الموقع أول ملفين أقرؤهما في أي موقع. صفحة <a href="/ar/services/technical-seo/">السيو التقني</a> تعرض باقي فحوص الزحف، و<a href="/ar/audit/">الفحص المدفوع</a> يرتب ما يحجب صفحاتك.',
 },
}
