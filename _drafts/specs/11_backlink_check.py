B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "backlink-check", "date": "2027-01-24", "date_en": "January 24, 2027", "date_ar": "24 يناير 2027",
 "en": {
  "title": "How to Check Your Backlinks and Spot Harmful Ones | Ahmed Abd-Elmawgoud",
  "desc": "How to check your backlinks for free in Google Search Console, what paid backlink checkers add, how to read the results, which links are actually harmful, and when (rarely) to use the disavow tool.",
  "og_title": "How to check your backlinks and spot the harmful ones",
  "og_desc": "The free Search Console Links report, what Ahrefs and Semrush add, what a harmful link really looks like, and why the disavow tool is rarely needed.",
  "card": ("Backlink check:", "find and judge your links"),
  "pill": "Off-page SEO",
  "card_desc": "Checking backlinks in Search Console and paid tools, reading the results, recognising links that are really harmful, and when the disavow tool is needed.",
  "crumb": "Backlink check",
  "h1": "How to check your backlinks and spot the harmful ones",
  "lede": "Checking backlinks answers three questions: who links to you, which of your pages attract links, and whether anything in the list should worry you. The first two are useful every month. The third is asked far more often than it needs to be.",
  "answer": "Start with the Links report in Google Search Console: it is free, it is Google's own data, and it lists the sites linking to you and your most linked pages. Use Ahrefs or Semrush when you need more history, anchors or a comparison with competitors. Most low-quality links are simply ignored by Google; you only need the disavow tool if you have a manual action or a history of bought links.",
  "about": ["backlink check", "backlinks", "Google Search Console"],
  "body": """
        <h2 id="gsc">Free: the Search Console Links report</h2>
        <ol>
          <li>Open Google Search Console and choose your property.</li>
          <li>Go to <strong>Links</strong> in the left menu.</li>
          <li>Read the three external tables: <strong>Top linked pages</strong>, <strong>Top linking sites</strong> and <strong>Top linking text</strong>.</li>
          <li>Use <strong>Export external links</strong> for the full list, with the date each link was last crawled.</li>
        </ol>
        <p>The report is a sample, not every link, and it updates slowly. It is still the best starting point, because these are links Google has actually found. Setup is in the <a href="/articles/google-search-console/">Search Console guide</a>.</p>

        <h2 id="tools">What paid backlink checkers add</h2>
        <ul>
          <li><strong>Ahrefs and Semrush</strong> keep their own link indexes, with first-seen and lost dates, anchor text, and whether a link is followed or nofollow. Both offer a limited free check.</li>
          <li><strong>Competitor comparison:</strong> which sites link to competitors and not to you, which is the most useful list for planning <a href="/articles/backlinks/">link building</a>.</li>
          <li><strong>Alerts</strong> for new and lost links.</li>
        </ul>
        <p>Their link counts differ from each other and from Search Console. Compare trends inside one tool, not numbers across tools.</p>

        <h2 id="read">Reading the results</h2>
        <ul>
          <li><strong>Which pages earn links?</strong> Usually the home page and a few useful guides. If your service or category pages have none, internal links from the linked pages can pass some of that strength.</li>
          <li><strong>Who links to you?</strong> Look for relevant sites in your industry or city: those are the ones to strengthen relationships with.</li>
          <li><strong>What do the anchors say?</strong> Mostly your brand name and natural phrases is healthy. Dozens of identical keyword anchors suggest someone built links for you.</li>
          <li><strong>Lost links:</strong> a lost link from a good site is worth a polite message if the page moved; if your own page moved, add a redirect.</li>
        </ul>

        <h2 id="harmful">Which links are actually harmful?</h2>
        <p>&ldquo;Toxic score&rdquo; numbers in SEO tools are the tools&rsquo; own guesses, not Google signals. Google says its systems ignore most spammy links automatically. A link is a real problem when it is part of a link scheme you or someone working for you took part in:</p>
        <ul>
          <li>links you paid for that pass ranking credit;</li>
          <li>links from private blog networks built to sell links;</li>
          <li>large-scale link exchanges;</li>
          <li>thousands of links with exact-match keyword anchors from unrelated sites.</li>
        </ul>
        <p>Random spam links from scraper sites, or foreign-language directories that copy everyone, are normal on any site that has existed for a while. They are not an attack and do not need action.</p>

        <h2 id="disavow">When to use the disavow tool</h2>
        <p>Use it only when you have a <strong>manual action for unnatural links</strong> in Search Console (under Security &amp; Manual actions), or you know the site bought links in the past and want to clean up before an action comes. In that case, remove what you can first, then upload a disavow file listing the remaining domains. Disavowing good links by mistake can hurt, which is why Google calls it an advanced tool.</p>

        <h2 id="routine">A monthly routine</h2>
        <ol>
          <li>Export new links from Search Console or your tool.</li>
          <li>Note new relevant sites and thank or follow up where it makes sense.</li>
          <li>Check lost links from good sites and fix redirects on your side.</li>
          <li>Check Manual actions in Search Console. If it says no issues, you do not need to disavow anything.</li>
        </ol>
""",
  "faq": [
   ("How can I check my backlinks for free?", "Use the Links report in Google Search Console. Ahrefs and Semrush also offer limited free backlink checks."),
   ("Why do backlink tools show different numbers?", "Each tool crawls the web with its own crawler and keeps its own index. None of them sees every link, including Search Console."),
   ("Can bad backlinks hurt my site?", "Usually Google ignores them. They become a problem when they are part of a link scheme, such as bought links or link networks, which can lead to a manual action."),
   ("Should I disavow toxic backlinks?", "Only if you have a manual action for unnatural links or a known history of buying links. A tool's toxic score alone is not a reason."),
  ],
  "related": [("/articles/backlinks/", "Backlinks", "What they are and how to build safe ones"),
              ("/articles/guest-post/", "Guest posting", "When it helps"),
              ("/articles/google-search-console/", "Google Search Console", "Where the Links report lives")],
  "read_next": 'A backlink review is part of every audit I run. The <a href="/audit/">paid audit</a> tells you whether your link profile is a problem or, more often, simply too small.',
 },
 "ar": {
  "title": "فحص الباك لينك: كيف تفحص روابطك وتكتشف الضار منها | أحمد عبد الموجود",
  "desc": "كيف تفحص الروابط الخلفية مجانًا في Google Search Console، وما تضيفه أدوات الفحص المدفوعة، وكيف تقرأ النتائج، وأي الروابط ضار فعلًا، ومتى تستخدم أداة التبرؤ (ونادرًا ما تحتاجها).",
  "og_title": "فحص الباك لينك: كيف تفحص روابطك وتكتشف الضار منها",
  "og_desc": "تقرير الروابط المجاني في Search Console، وما يضيفه Ahrefs وSemrush، وكيف يبدو الرابط الضار فعلًا، ولماذا نادرًا ما تحتاج أداة التبرؤ.",
  "card": ("فحص الباك لينك:", "اعرف روابطك واحكم عليها"),
  "pill": "السيو الخارجي",
  "card_desc": "فحص الروابط الخلفية في Search Console والأدوات المدفوعة، وقراءة النتائج، والتعرف على الروابط الضارة فعلًا، ومتى تحتاج أداة التبرؤ.",
  "crumb": "فحص الباك لينك",
  "h1": "فحص الباك لينك: كيف تفحص روابطك وتكتشف الضار منها",
  "lede": "فحص الروابط الخلفية يجيب عن ثلاثة أسئلة: من يربط إليك، وأي صفحاتك تجذب الروابط، وهل في القائمة ما يدعو للقلق. والسؤالان الأولان مفيدان كل شهر، أما الثالث فيُطرح أكثر بكثير مما يلزم.",
  "answer": f"ابدأ بتقرير الروابط في {B('Google Search Console')}: مجاني، وبيانات جوجل نفسه، ويعرض المواقع التي تربط إليك وأكثر صفحاتك حصولًا على الروابط. واستخدم {B('Ahrefs')} أو {B('Semrush')} حين تحتاج سجلًا أطول أو نصوص الروابط أو مقارنة بالمنافسين. وأغلب الروابط الرديئة يتجاهلها جوجل ببساطة، ولا تحتاج أداة التبرؤ إلا إن كان عليك إجراء يدوي أو لك تاريخ في شراء الروابط.",
  "about": ["فحص الباك لينك", "الروابط الخلفية", "Google Search Console"],
  "body": f"""
        <h2 id="gsc" dir="rtl">مجانًا: تقرير الروابط في {B('Search Console')}</h2>
        <ol>
          <li dir="rtl">افتح {B('Google Search Console')} واختر موقعك.</li>
          <li dir="rtl">اذهب إلى <strong>الروابط</strong> في القائمة الجانبية.</li>
          <li dir="rtl">اقرأ الجداول الخارجية الثلاثة: <strong>أكثر الصفحات المرتبطة</strong>، و<strong>أكثر المواقع الرابطة</strong>، و<strong>أكثر نصوص الروابط</strong>.</li>
          <li dir="rtl">استخدم <strong>تصدير الروابط الخارجية</strong> للقائمة الكاملة، مع تاريخ آخر زحف لكل رابط.</li>
        </ol>
        <p dir="rtl">التقرير عينة لا كل الروابط، ويتحدث ببطء. لكنه أفضل نقطة بداية، لأن هذه روابط وجدها جوجل فعلًا. والإعداد في <a href="/ar/articles/google-search-console/">دليل جوجل سيرش كونسول</a>.</p>

        <h2 id="tools" dir="rtl">ما تضيفه أدوات الفحص المدفوعة</h2>
        <ul>
          <li dir="rtl"><strong>{B('Ahrefs')} و{B('Semrush')}</strong> تحتفظان بفهرس روابط خاص بهما، مع تاريخ ظهور الرابط وفقدانه، ونص الرابط، وهل هو {B('follow')} أو {B('nofollow')}. وكلتاهما تتيح فحصًا مجانيًا محدودًا.</li>
          <li dir="rtl"><strong>المقارنة بالمنافسين:</strong> أي المواقع تربط إلى منافسيك ولا تربط إليك، وهي أنفع قائمة للتخطيط لـ<a href="/ar/articles/backlinks/">بناء الروابط</a>.</li>
          <li dir="rtl"><strong>تنبيهات</strong> بالروابط الجديدة والمفقودة.</li>
        </ul>
        <p dir="rtl">أعداد الروابط تختلف بين الأدوات وبينها وبين {B('Search Console')}، فقارن الاتجاه داخل أداة واحدة لا الأرقام بين الأدوات.</p>

        <h2 id="read" dir="rtl">قراءة النتائج</h2>
        <ul>
          <li dir="rtl"><strong>أي الصفحات تكسب الروابط؟</strong> عادة الصفحة الرئيسية وبعض الأدلة المفيدة. وإن لم يكن لصفحات الخدمات أو الأقسام روابط، فالروابط الداخلية من الصفحات المرتبطة تنقل إليها شيئًا من تلك القوة.</li>
          <li dir="rtl"><strong>من يربط إليك؟</strong> ابحث عن مواقع ذات صلة في مجالك أو مدينتك، فهي التي تستحق تقوية العلاقة معها.</li>
          <li dir="rtl"><strong>ماذا تقول نصوص الروابط؟</strong> أغلبها اسم علامتك وعبارات طبيعية، وهذا صحي. أما عشرات النصوص المتطابقة بالكلمة المفتاحية فتوحي بأن أحدًا بنى لك روابط.</li>
          <li dir="rtl"><strong>الروابط المفقودة:</strong> رابط مفقود من موقع جيد يستحق رسالة مهذبة إن انتقلت الصفحة، وإن انتقلت صفحتك أنت فأضف تحويلًا.</li>
        </ul>

        <h2 id="harmful" dir="rtl">أي الروابط ضار فعلًا؟</h2>
        <p dir="rtl">أرقام «درجة السمّية» في أدوات السيو تخمينات من الأدوات نفسها لا إشارات من جوجل، ويقول جوجل إن أنظمته تتجاهل أغلب روابط السبام تلقائيًا. والرابط مشكلة حقيقية حين يكون جزءًا من مخطط روابط شاركت فيه أنت أو من يعمل لحسابك:</p>
        <ul>
          <li dir="rtl">روابط دفعت مقابلها وتنقل قيمة ترتيبية؛</li>
          <li dir="rtl">روابط من شبكات مدونات خاصة بُنيت لبيع الروابط؛</li>
          <li dir="rtl">تبادل روابط على نطاق واسع؛</li>
          <li dir="rtl">آلاف الروابط بنص الكلمة المفتاحية حرفيًا من مواقع لا علاقة لها بك.</li>
        </ul>
        <p dir="rtl">أما روابط السبام العشوائية من مواقع النسخ، أو الأدلة الأجنبية التي تنسخ الجميع، فطبيعية في أي موقع مضى عليه وقت. ليست هجومًا ولا تحتاج إجراء.</p>

        <h2 id="disavow" dir="rtl">متى تستخدم أداة التبرؤ</h2>
        <p dir="rtl">استخدمها فقط حين يكون لديك <strong>إجراء يدوي بسبب روابط غير طبيعية</strong> في {B('Search Console')} (ضمن الأمان والإجراءات اليدوية)، أو تعرف أن الموقع اشترى روابط سابقًا وتريد التنظيف قبل أن يأتي إجراء. وفي هذه الحالة أزل ما تستطيع أولًا، ثم ارفع ملف تبرؤ بالنطاقات المتبقية. والتبرؤ من روابط جيدة بالخطأ قد يضر، ولهذا يسميها جوجل أداة متقدمة.</p>

        <h2 id="routine" dir="rtl">روتين شهري</h2>
        <ol>
          <li dir="rtl">صدّر الروابط الجديدة من {B('Search Console')} أو من أداتك.</li>
          <li dir="rtl">سجّل المواقع الجديدة ذات الصلة، وتابع معها حيث يكون ذلك مناسبًا.</li>
          <li dir="rtl">راجع الروابط المفقودة من مواقع جيدة وأصلح التحويلات من جهتك.</li>
          <li dir="rtl">افحص الإجراءات اليدوية في {B('Search Console')}. إن كانت «لا توجد مشكلات»، فلا تحتاج التبرؤ من شيء.</li>
        </ol>
""",
  "faq": [
   ("كيف أفحص الباك لينك مجانًا؟", f"استخدم تقرير الروابط في {B('Google Search Console')}. و{B('Ahrefs')} و{B('Semrush')} تتيحان أيضًا فحصًا مجانيًا محدودًا."),
   ("لماذا تظهر أدوات الباك لينك أرقامًا مختلفة؟", f"كل أداة تزحف إلى الويب بزاحفها وتحتفظ بفهرسها، ولا ترى أي منها كل الروابط، ومنها {B('Search Console')}."),
   ("هل تضر الروابط السيئة بموقعي؟", "عادة يتجاهلها جوجل. وتصبح مشكلة حين تكون جزءًا من مخطط روابط، مثل الروابط المشتراة أو شبكات الروابط، وقد تؤدي إلى إجراء يدوي."),
   ("هل أتبرأ من الروابط السامة؟", "فقط إن كان عليك إجراء يدوي بسبب روابط غير طبيعية، أو لك تاريخ معروف في شراء الروابط. درجة السمّية في أداة ليست سببًا وحدها."),
  ],
  "related": [("/ar/articles/backlinks/", "الباك لينك", "ما هو وكيف تبني روابط آمنة"),
              ("/ar/articles/guest-post/", "الجيست بوست", "متى يفيد"),
              ("/ar/articles/google-search-console/", "جوجل سيرش كونسول", "مكان تقرير الروابط")],
  "read_next": 'مراجعة الروابط جزء من كل فحص أقوم به، و<a href="/ar/audit/">الفحص المدفوع</a> يخبرك إن كانت روابطك مشكلة أو، وهو الأغلب، قليلة فقط.',
 },
}
