B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "google-keyword-planner", "date": "2027-01-06", "date_en": "January 6, 2027", "date_ar": "6 يناير 2027",
 "en": {
  "title": "Google Keyword Planner for SEO: How to Use It | Ahmed Abd-Elmawgoud",
  "desc": "How to open Google Keyword Planner without running ads, set the country and language, find keyword ideas, read the volume ranges, and what the competition column does and does not mean for SEO.",
  "og_title": "Google Keyword Planner for SEO: how to use it",
  "og_desc": "Access without a campaign, the two tools inside it, the settings that change every number, and how to read ranges and competition when you are doing SEO, not ads.",
  "card": ("Google Keyword Planner:", "how to use it for SEO"),
  "pill": "Keyword research",
  "card_desc": "Opening Keyword Planner without ads, the settings that change every number, reading volume ranges, and why the competition column is about ads, not SEO.",
  "crumb": "Google Keyword Planner",
  "h1": "Google Keyword Planner for SEO: how to use it",
  "lede": "Keyword Planner is a Google Ads tool, built to help advertisers plan campaigns. It is also the most reliable free source of search volume for Arabic markets, because the numbers are Google&rsquo;s own. Using it for SEO means knowing which parts to trust and which parts were made for ads.",
  "answer": "Open Google Ads, go to Tools, then Planning, then Keyword Planner. You can create an account without a campaign. Use \"Discover new keywords\" for ideas and \"Get search volume and forecasts\" for a list you already have. Always set the country and language first. Without ad spend, volumes show as ranges; treat them as orders of magnitude. The competition column measures advertisers, not how hard it is to rank.",
  "about": ["Google Keyword Planner", "keyword research", "Google Ads"],
  "body": """
        <h2 id="access">Getting in without running ads</h2>
        <ol>
          <li>Go to ads.google.com and sign in with your Google account.</li>
          <li>When Google Ads asks you to create a campaign, look for the option to switch to expert mode, then choose to create an account without a campaign.</li>
          <li>Confirm the country, time zone and currency. You do not need to add a payment method to use Keyword Planner.</li>
          <li>Open <strong>Tools</strong>, then <strong>Planning</strong>, then <strong>Keyword Planner</strong>.</li>
        </ol>

        <h2 id="tools">The two tools inside</h2>
        <ul>
          <li><strong>Discover new keywords.</strong> Enter up to ten seed words, or a website, and get ideas with volumes. Use it at the start of <a href="/articles/keyword-research/">keyword research</a>.</li>
          <li><strong>Get search volume and forecasts.</strong> Paste a list you already have and get volumes for each. Use it to check keywords from other tools or from Search Console.</li>
        </ul>

        <h2 id="settings">The settings that change every number</h2>
        <ul>
          <li><strong>Location.</strong> The default may be the whole world or your account&rsquo;s country. Set Egypt, Saudi Arabia or a specific city. Volumes for the same keyword can differ several times between the two countries.</li>
          <li><strong>Language.</strong> Set Arabic or English to match the keyword. Leaving &ldquo;All languages&rdquo; mixes results.</li>
          <li><strong>Search networks.</strong> Keep &ldquo;Google&rdquo; only; search partners add volume that is not Google search.</li>
          <li><strong>Date range.</strong> The default is the last 12 months. Look at the monthly trend for seasonal keywords such as Ramadan, back-to-school or White Friday.</li>
        </ul>

        <h2 id="read">Reading the results</h2>
        <h3>Average monthly searches</h3>
        <p>Accounts that do not spend on ads usually see ranges such as 10&ndash;100, 100&ndash;1K or 1K&ndash;10K. That is enough to choose between keywords: a 1K&ndash;10K keyword and a 10&ndash;100 one are different jobs. For exact numbers you need an account with active spend, or third-party tools, which are often less accurate for Arabic.</p>
        <h3>Close variants are grouped</h3>
        <p>Keyword Planner often merges spelling variants and plurals into one figure. In Arabic, &ldquo;جوجل&rdquo; and &ldquo;قوقل&rdquo;, or a word with and without &ldquo;ال&rdquo;, may show the same number. Check the search results to see whether Google treats them as one search before you plan separate pages.</p>
        <h3>Competition and bids</h3>
        <p>The &ldquo;Competition&rdquo; column (low, medium, high) and the &ldquo;Top of page bid&rdquo; columns describe how many advertisers bid on the keyword and what they pay. They do not measure how hard it is to rank organically. They are still useful for SEO in one way: a high bid means the searchers are valuable to businesses, which often means buying intent.</p>

        <h2 id="workflow">A simple SEO workflow</h2>
        <ol>
          <li>Enter 5&ndash;10 seed words in Arabic and English, with the right country and language.</li>
          <li>Download the ideas as a spreadsheet.</li>
          <li>Remove anything irrelevant, then mark the intent of each keyword after checking its search results.</li>
          <li>Group keywords that show the same results, and give each group one page in your keyword map.</li>
          <li>Add the queries you already get from Search Console, which Keyword Planner does not show.</li>
        </ol>

        <h2 id="limits">What Keyword Planner cannot tell you</h2>
        <ul>
          <li>How difficult a keyword is to rank for organically.</li>
          <li>Which pages rank today, and why.</li>
          <li>The long questions people type, which are often below its reporting threshold.</li>
          <li>Your own performance: for that, use <a href="/articles/google-search-console/">Google Search Console</a>.</li>
        </ul>
""",
  "faq": [
   ("Is Google Keyword Planner free?", "Yes. You need a Google Ads account, but you do not have to run a campaign or add a payment method to use it."),
   ("Why does Keyword Planner show ranges instead of exact numbers?", "Accounts without active ad spend see ranges such as 100–1K. Accounts that spend see more exact figures."),
   ("Is the competition column the same as SEO difficulty?", "No. It measures how many advertisers bid on the keyword. Organic difficulty depends on the pages that rank, which you see in the search results."),
   ("Is Keyword Planner accurate for Arabic keywords?", "It is the most reliable source for Arabic volumes because it is Google's own data, but it groups variants and rounds into ranges."),
   ("What is the difference between Keyword Planner and Search Console?", "Keyword Planner estimates how often a keyword is searched in general. Search Console shows the searches your own site already appears for, with real clicks and impressions."),
  ],
  "related": [("/articles/keyword-research/", "Keyword research", "From seed idea to keyword map"),
              ("/articles/google-search-console/", "Google Search Console", "The queries you already get"),
              ("/articles/salla-seo-keywords/", "Keyword mapping for a Salla store", "A worked example")],
  "read_next": 'Every content plan I build starts from Keyword Planner data for Egypt and Saudi Arabia. The <a href="/audit/">paid audit</a> includes a keyword map for your existing pages.',
 },
 "ar": {
  "title": "جوجل كيورد بلانر: كيف تستخدمه في بحث الكلمات للسيو | أحمد عبد الموجود",
  "desc": "كيف تفتح جوجل كيورد بلانر دون تشغيل إعلانات، وتحدد الدولة واللغة، وتجد أفكار الكلمات، وتقرأ نطاقات حجم البحث، وما يعنيه عمود المنافسة للسيو وما لا يعنيه.",
  "og_title": "جوجل كيورد بلانر: كيف تستخدمه في بحث الكلمات للسيو",
  "og_desc": "الدخول دون حملة، والأداتان داخله، والإعدادات التي تغير كل رقم، وكيف تقرأ النطاقات والمنافسة حين تعمل على السيو لا الإعلانات.",
  "card": ("جوجل كيورد بلانر:", "كيف تستخدمه للسيو"),
  "pill": "الكلمات المفتاحية",
  "card_desc": "فتح كيورد بلانر دون إعلانات، والإعدادات التي تغير كل رقم، وقراءة نطاقات حجم البحث، ولماذا عمود المنافسة عن الإعلانات لا السيو.",
  "crumb": "جوجل كيورد بلانر",
  "h1": "جوجل كيورد بلانر: كيف تستخدمه في بحث الكلمات للسيو",
  "lede": f"مخطط الكلمات الرئيسية ({B('Keyword Planner')}) أداة من {B('Google Ads')} صُممت لمساعدة المعلنين في التخطيط لحملاتهم. وهو أيضًا أدق مصدر مجاني لأحجام البحث في الأسواق العربية، لأن أرقامه من جوجل نفسه. واستخدامه للسيو يعني أن تعرف أي أجزائه تثق بها وأيها صُمم للإعلانات.",
  "answer": f"افتح {B('Google Ads')}، ثم الأدوات، ثم التخطيط، ثم مخطط الكلمات الرئيسية. يمكنك إنشاء حساب دون حملة. استخدم «اكتشاف كلمات رئيسية جديدة» للأفكار، و«الحصول على حجم البحث والتوقعات» لقائمة لديك. حدد الدولة واللغة أولًا دائمًا. ودون إنفاق إعلاني تظهر الأحجام نطاقات، فتعامل معها كمراتب تقريبية. وعمود المنافسة يقيس المعلنين لا صعوبة الترتيب.",
  "about": ["جوجل كيورد بلانر", "Google Keyword Planner", "البحث عن الكلمات المفتاحية"],
  "body": f"""
        <h2 id="access" dir="rtl">الدخول دون تشغيل إعلانات</h2>
        <ol>
          <li dir="rtl">ادخل إلى {B('ads.google.com')} بحساب جوجل.</li>
          <li dir="rtl">حين يطلب منك {B('Google Ads')} إنشاء حملة، ابحث عن خيار التحويل إلى وضع الخبير، ثم اختر إنشاء حساب دون حملة.</li>
          <li dir="rtl">أكّد الدولة والمنطقة الزمنية والعملة. لا تحتاج إلى إضافة وسيلة دفع لاستخدام مخطط الكلمات.</li>
          <li dir="rtl">افتح <strong>الأدوات</strong>، ثم <strong>التخطيط</strong>، ثم <strong>مخطط الكلمات الرئيسية</strong>.</li>
        </ol>

        <h2 id="tools" dir="rtl">الأداتان داخله</h2>
        <ul>
          <li dir="rtl"><strong>اكتشاف كلمات رئيسية جديدة.</strong> أدخل حتى عشر كلمات أولية، أو رابط موقع، لتحصل على أفكار بأحجامها. استخدمها في بداية <a href="/ar/articles/keyword-research/">البحث عن الكلمات المفتاحية</a>.</li>
          <li dir="rtl"><strong>الحصول على حجم البحث والتوقعات.</strong> الصق قائمة لديك لتحصل على حجم كل كلمة. استخدمها لمراجعة كلمات من أدوات أخرى أو من {B('Search Console')}.</li>
        </ul>

        <h2 id="settings" dir="rtl">الإعدادات التي تغير كل رقم</h2>
        <ul>
          <li dir="rtl"><strong>الموقع الجغرافي.</strong> قد يكون الافتراضي العالم كله أو دولة حسابك. حدد مصر أو السعودية أو مدينة بعينها، فحجم الكلمة نفسها قد يختلف أضعافًا بين البلدين.</li>
          <li dir="rtl"><strong>اللغة.</strong> اختر العربية أو الإنجليزية حسب الكلمة. ترك «كل اللغات» يخلط النتائج.</li>
          <li dir="rtl"><strong>شبكات البحث.</strong> أبقِ «جوجل» فقط، فشركاء البحث يضيفون حجمًا ليس من بحث جوجل.</li>
          <li dir="rtl"><strong>الفترة.</strong> الافتراضي آخر {B('12')} شهرًا. انظر إلى الاتجاه الشهري للكلمات الموسمية مثل رمضان والعودة إلى المدارس والجمعة البيضاء.</li>
        </ul>

        <h2 id="read" dir="rtl">قراءة النتائج</h2>
        <h3 dir="rtl">متوسط عمليات البحث الشهرية</h3>
        <p dir="rtl">الحسابات التي لا تنفق على الإعلانات ترى غالبًا نطاقات مثل {B('10–100')} أو {B('100–1K')} أو {B('1K–10K')}. وهذا يكفي للاختيار بين الكلمات: كلمة بين ألف وعشرة آلاف وكلمة بين عشرة ومئة مهمتان مختلفتان. وللأرقام الدقيقة تحتاج حسابًا بإنفاق فعلي، أو أدوات خارجية أقل دقة غالبًا للعربية.</p>
        <h3 dir="rtl">الصيغ المتقاربة مجمّعة</h3>
        <p dir="rtl">كثيرًا ما يدمج مخطط الكلمات الصيغ الإملائية والجمع في رقم واحد. في العربية قد تظهر «جوجل» و«قوقل»، أو الكلمة مع «ال» وبدونها، بالرقم نفسه. افحص نتائج البحث لتعرف إن كان جوجل يعاملها كبحث واحد قبل أن تخطط لصفحات منفصلة.</p>
        <h3 dir="rtl">المنافسة وعروض الأسعار</h3>
        <p dir="rtl">عمود «المنافسة» (منخفضة ومتوسطة ومرتفعة) وأعمدة «عرض السعر لأعلى الصفحة» تصف عدد المعلنين على الكلمة وما يدفعونه، ولا تقيس صعوبة الترتيب العضوي. لكنها مفيدة للسيو بطريقة واحدة: عرض السعر المرتفع يعني أن الباحثين ذوو قيمة للأنشطة التجارية، وهذا يعني غالبًا نية شراء.</p>

        <h2 id="workflow" dir="rtl">طريقة عمل بسيطة للسيو</h2>
        <ol>
          <li dir="rtl">أدخل من {B('5')} إلى {B('10')} كلمات أولية بالعربية والإنجليزية، مع الدولة واللغة الصحيحتين.</li>
          <li dir="rtl">نزّل الأفكار في جدول.</li>
          <li dir="rtl">احذف ما لا صلة له، ثم حدد نية كل كلمة بعد فحص نتائج بحثها.</li>
          <li dir="rtl">اجمع الكلمات التي تظهر لها النتائج نفسها، وأعط كل مجموعة صفحة واحدة في خريطة كلماتك.</li>
          <li dir="rtl">أضف عمليات البحث التي تصلك من {B('Search Console')}، وهي ما لا يعرضه مخطط الكلمات.</li>
        </ol>

        <h2 id="limits" dir="rtl">ما لا يخبرك به مخطط الكلمات</h2>
        <ul>
          <li dir="rtl">مدى صعوبة الترتيب العضوي للكلمة.</li>
          <li dir="rtl">الصفحات التي تترتب اليوم ولماذا.</li>
          <li dir="rtl">الأسئلة الطويلة التي يكتبها الناس، وكثير منها تحت حد ما يعرضه.</li>
          <li dir="rtl">أداء موقعك أنت، ولهذا استخدم <a href="/ar/articles/google-search-console/">جوجل سيرش كونسول</a>.</li>
        </ul>
""",
  "faq": [
   ("هل جوجل كيورد بلانر مجاني؟", f"نعم. تحتاج حساب {B('Google Ads')}، لكن لا يلزمك تشغيل حملة أو إضافة وسيلة دفع لاستخدامه."),
   ("لماذا يعرض كيورد بلانر نطاقات بدل أرقام دقيقة؟", f"الحسابات التي لا تنفق على الإعلانات ترى نطاقات مثل {B('100–1K')}، والحسابات التي تنفق ترى أرقامًا أدق."),
   ("هل عمود المنافسة هو صعوبة السيو؟", "لا. هو يقيس عدد المعلنين على الكلمة. أما صعوبة الترتيب العضوي فتعتمد على الصفحات التي تترتب، وتراها في نتائج البحث."),
   ("هل كيورد بلانر دقيق للكلمات العربية؟", "هو أدق مصدر لأحجام البحث العربية لأنه بيانات جوجل نفسه، لكنه يجمع الصيغ المتقاربة ويقرّب الأرقام إلى نطاقات."),
   ("ما الفرق بين كيورد بلانر وسيرش كونسول؟", "مخطط الكلمات يقدّر عدد مرات البحث عن الكلمة عمومًا، وسيرش كونسول يعرض عمليات البحث التي يظهر لها موقعك فعلًا بنقرات ومرات ظهور حقيقية."),
  ],
  "related": [("/ar/articles/keyword-research/", "البحث عن الكلمات المفتاحية", "من الفكرة إلى خريطة الكلمات"),
              ("/ar/articles/google-search-console/", "جوجل سيرش كونسول", "عمليات البحث التي تصلك فعلًا"),
              ("/ar/articles/salla-seo-keywords/", "توزيع الكلمات لمتجر على سلة", "مثال عملي")],
  "read_next": 'كل خطة محتوى أبنيها تبدأ من بيانات مخطط الكلمات لمصر والسعودية، و<a href="/ar/audit/">الفحص المدفوع</a> يتضمن خريطة كلمات لصفحاتك الموجودة.',
 },
}
