B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "keyword-research", "date": "2026-12-31", "date_en": "December 31, 2026", "date_ar": "31 ديسمبر 2026",
 "en": {
  "title": "Keyword Research: From a Seed Idea to a Keyword Map | Ahmed Abd-Elmawgoud",
  "desc": "How to do keyword research step by step: seed terms, free data from Keyword Planner and Search Console, search intent, grouping, and a keyword map that gives every page one job.",
  "og_title": "Keyword research: from a seed idea to a keyword map",
  "og_desc": "A practical method for keyword research in Arabic and English markets: where the data comes from, how to read intent, and how to turn a list into a map of pages.",
  "card": ("Keyword research:", "from seed idea to keyword map"),
  "pill": "Keyword research",
  "card_desc": "The method I use for keyword research: seed terms, free data sources, intent, grouping, and a keyword map with one page per job.",
  "crumb": "Keyword research",
  "h1": "Keyword research: from a seed idea to a keyword map",
  "lede": "Keyword research is not a list of words with big numbers next to them. It is the decision about which search each page on your site should win, made with data rather than guesses. The list is a step; the map is the result.",
  "answer": "Start from the words your customers use, collect volumes from Keyword Planner and the queries you already get in Search Console, check the search results to see the intent, group keywords that Google answers with the same pages, then give each group one page. Prioritise by buying intent and by how close you already rank, not by volume alone.",
  "about": ["keyword research", "keywords", "search intent", "SEO"],
  "body": """
        <h2 id="seed">1. Start from how customers talk, not from tools</h2>
        <p>Every tool needs a starting point, and the best starting points come from outside the tools: the words customers use on WhatsApp, in calls and in reviews; the names of your categories and services; the problems your product solves; and the competitors people compare you with.</p>
        <p>Write down 10 to 30 of these seed terms in every language and dialect your customers use. In Arabic markets that matters more than people expect: a store in Saudi Arabia may need &ldquo;عطور&rdquo; and &ldquo;عطورات&rdquo;, an Egyptian clinic both &ldquo;دكتور اسنان&rdquo; and &ldquo;عيادة اسنان&rdquo;, and many buyers search the English product name in Latin letters.</p>

        <h2 id="data">2. Collect the data (most of it is free)</h2>
        <ul>
          <li><strong>Google Keyword Planner.</strong> Free inside a Google Ads account. Enter your seeds, set the country and language, and download the ideas with monthly search ranges. It is the most reliable source of volume for Egypt and Saudi Arabia, because it is Google&rsquo;s own data.</li>
          <li><strong>Google Search Console.</strong> The Performance report shows the queries you already appear for, with impressions and position. Queries with many impressions and a position between 5 and 20 are the fastest wins on most sites.</li>
          <li><strong>The search results themselves.</strong> Autocomplete, &ldquo;People also ask&rdquo; and related searches show how people phrase the question, especially for long Arabic queries that tools often miss.</li>
          <li><strong>Paid tools</strong> (Semrush, Ahrefs) add keyword difficulty and competitors&rsquo; keywords. Useful, but their Arabic volumes are often less accurate than Keyword Planner&rsquo;s, so I use them for competition and ideas, not for final volumes.</li>
        </ul>
        <p>Search volume is a range, not a promise. A keyword with &ldquo;100 to 1K&rdquo; searches may bring nothing if the results are full of ads, maps or big marketplaces.</p>

        <h2 id="intent">3. Read the intent from the results, not from the words</h2>
        <p>Search the keyword in an incognito window in the target country and look at what Google shows on page one:</p>
        <ul>
          <li><strong>Product and category pages:</strong> the searcher wants to buy. A blog post will not rank here.</li>
          <li><strong>Articles and guides:</strong> the searcher wants to learn. A product page will not rank here.</li>
          <li><strong>A map with local businesses:</strong> the searcher wants a place nearby. This needs a Google Business Profile and a local page.</li>
          <li><strong>Mixed results:</strong> Google is not sure. A page that answers the question and links to the offer can win.</li>
        </ul>
        <p>The intent decides the type of page. Getting it wrong is the most common reason a well-written page never ranks.</p>

        <h2 id="group">4. Group keywords that share the same results</h2>
        <p>&ldquo;Website speed test&rdquo;, &ldquo;page speed&rdquo; and &ldquo;PageSpeed Insights&rdquo; are three keywords but one topic: Google shows mostly the same pages for all three. They belong on one page. &ldquo;Website speed test&rdquo; and &ldquo;Core Web Vitals&rdquo; share a theme but show different results, so they deserve two pages.</p>
        <p>The test is simple: if two keywords share three or more of the same top-10 results, put them on one page. If not, they are separate jobs. This is how you avoid two of your own pages competing for the same search.</p>

        <h2 id="map">5. Build the keyword map</h2>
        <p>The map is a table with one row per page:</p>
        <div class="ex-scroll"><table class="stat-table" style="min-width:560px">
          <thead><tr><th>Page</th><th>Main keyword</th><th>Secondary keywords</th><th>Intent</th></tr></thead>
          <tbody>
            <tr><td>/category/perfumes/</td><td>buy perfumes online</td><td>perfume store, original perfumes</td><td>Buy</td></tr>
            <tr><td>/blog/how-to-choose-perfume/</td><td>how to choose a perfume</td><td>long-lasting perfume, perfume notes</td><td>Learn</td></tr>
            <tr><td>/branches/riyadh/</td><td>perfume shop riyadh</td><td>perfume store near me</td><td>Visit</td></tr>
          </tbody>
        </table></div>
        <p>Map existing pages first. On most sites I audit, the biggest gains come from pointing a page that already exists at the right keyword, not from writing new pages. A worked example for a store is in <a href="/articles/salla-seo-keywords/">how I mapped keywords for a Salla store</a>.</p>

        <h2 id="priority">6. Prioritise</h2>
        <ol>
          <li><strong>Buying intent first.</strong> A keyword with 90 searches from people ready to buy beats one with 5,000 from students.</li>
          <li><strong>Close to page one.</strong> Queries where you already sit between positions 5 and 20 move fastest.</li>
          <li><strong>Competition you can beat.</strong> If page one is all marketplaces and government sites, a new store will wait a long time.</li>
          <li><strong>Volume last.</strong> Use it to choose between options that pass the first three tests.</li>
        </ol>
        <p>The <a href="/articles/ecommerce-seo-data/">data from five stores</a> shows why: the store that grew fastest was the one whose pages were already close to page one.</p>

        <h2 id="mistakes">Common mistakes</h2>
        <ul>
          <li>Choosing keywords by volume alone.</li>
          <li>Writing a new article for every variation of the same keyword.</li>
          <li>Ignoring the second dialect or the English spelling your customers use.</li>
          <li>Trusting third-party tool volumes for Arabic without checking Keyword Planner.</li>
          <li>Doing the research once and never comparing it with Search Console again.</li>
        </ul>
""",
  "faq": [
   ("What is the best free keyword research tool?", "Google Keyword Planner for search volume, and Google Search Console for the queries you already appear for. Together they cover most of what a small business needs."),
   ("How many keywords should one page target?", "One main keyword and the variations that Google answers with the same results. If two keywords show different results, they need different pages."),
   ("Is keyword difficulty important?", "It is a rough guide. Look at the actual page-one results: if they are big marketplaces or strong brands, expect a long wait whatever the difficulty number says."),
   ("How often should I redo keyword research?", "Review it every three to six months against Search Console. New queries appear, and some pages start ranking for searches you did not plan."),
   ("Should I target Arabic or English keywords?", "Both, if your customers use both. In Egypt and Saudi Arabia many people search product names in English and questions in Arabic."),
  ],
  "related": [("/articles/salla-seo-keywords/", "Keyword mapping for a Salla store", "A worked example"),
              ("/articles/ecommerce-seo-data/", "eCommerce SEO data", "What moved five stores"),
              ("/audit/", "Paid audit", "The full audit includes keyword research")],
  "read_next": 'Keyword research is the first step in every project I take on. The <a href="/services/">services page</a> shows what comes after it, and the <a href="/audit/">full audit</a> includes keyword research: which search deserves a page, and which page answers it.',
 },
 "ar": {
  "title": "البحث عن الكلمات المفتاحية: من الفكرة إلى خريطة الكلمات | أحمد عبد الموجود",
  "desc": "كيف تبحث عن الكلمات المفتاحية خطوة بخطوة: الكلمات الأولية، والبيانات المجانية من Keyword Planner وSearch Console، ونية البحث، والتجميع، وخريطة كلمات تعطي كل صفحة مهمة واحدة.",
  "og_title": "البحث عن الكلمات المفتاحية: من الفكرة إلى خريطة الكلمات",
  "og_desc": "طريقة عملية للبحث عن الكلمات المفتاحية في الأسواق العربية والإنجليزية: من أين تأتي البيانات، وكيف تقرأ نية البحث، وكيف تحول القائمة إلى خريطة صفحات.",
  "card": ("الكلمات المفتاحية:", "من الفكرة إلى خريطة الكلمات"),
  "pill": "الكلمات المفتاحية",
  "card_desc": "الطريقة التي أستخدمها في البحث عن الكلمات المفتاحية: الكلمات الأولية، ومصادر البيانات المجانية، ونية البحث، والتجميع، وخريطة بصفحة واحدة لكل مهمة.",
  "crumb": "الكلمات المفتاحية",
  "h1": "البحث عن الكلمات المفتاحية: من الفكرة إلى خريطة الكلمات",
  "lede": "البحث عن الكلمات المفتاحية ليس قائمة كلمات بجانبها أرقام كبيرة. إنه قرار أي بحث يجب أن تفوز به كل صفحة في موقعك، مبني على البيانات لا على التخمين. القائمة خطوة، والخريطة هي النتيجة.",
  "answer": f"ابدأ من الكلمات التي يستخدمها عملاؤك، واجمع أحجام البحث من {B('Keyword Planner')} وعمليات البحث التي تظهر لها فعلًا في {B('Search Console')}، وافحص نتائج البحث لتعرف النية، واجمع الكلمات التي يجيب عنها جوجل بالصفحات نفسها، ثم أعط كل مجموعة صفحة واحدة. رتّب الأولوية حسب نية الشراء وقربك من الصفحة الأولى، لا حسب الحجم وحده.",
  "about": ["الكلمات المفتاحية", "البحث عن الكلمات المفتاحية", "نية البحث", "السيو"],
  "body": f"""
        <h2 id="seed" dir="rtl">١. ابدأ من طريقة كلام العملاء لا من الأدوات</h2>
        <p dir="rtl">كل أداة تحتاج نقطة بداية، وأفضل نقاط البداية تأتي من خارج الأدوات: الكلمات التي يستخدمها العملاء في واتساب والمكالمات والتقييمات، وأسماء أقسامك وخدماتك، والمشكلات التي يحلها منتجك، والمنافسون الذين يقارنك الناس بهم.</p>
        <p dir="rtl">اكتب من {B('10')} إلى {B('30')} كلمة أولية بكل لغة ولهجة يستخدمها عملاؤك. وفي الأسواق العربية يهم هذا أكثر مما يتوقع الناس: قد يحتاج متجر في السعودية «عطور» و«عطورات»، وعيادة في مصر «دكتور اسنان» و«عيادة اسنان» معًا، وكثير من المشترين يبحثون باسم المنتج الإنجليزي بالحروف اللاتينية.</p>

        <h2 id="data" dir="rtl">٢. اجمع البيانات (وأغلبها مجاني)</h2>
        <ul>
          <li dir="rtl"><strong>{B('Google Keyword Planner')}.</strong> مجاني داخل حساب {B('Google Ads')}. أدخل كلماتك الأولية، وحدد الدولة واللغة، ونزّل الأفكار مع نطاقات البحث الشهرية. هو أدق مصدر لأحجام البحث في مصر والسعودية، لأنها بيانات جوجل نفسها.</li>
          <li dir="rtl"><strong>{B('Google Search Console')}.</strong> يعرض تقرير الأداء عمليات البحث التي تظهر لها فعلًا، مع مرات الظهور والترتيب. عمليات البحث كثيرة الظهور التي ترتيبها بين {B('5')} و{B('20')} هي أسرع المكاسب في أغلب المواقع.</li>
          <li dir="rtl"><strong>نتائج البحث نفسها.</strong> الإكمال التلقائي، و«أسئلة ذات صلة»، وعمليات البحث المرتبطة تكشف كيف يصوغ الناس السؤال، خصوصًا في عمليات البحث العربية الطويلة التي تفوتها الأدوات غالبًا.</li>
          <li dir="rtl"><strong>الأدوات المدفوعة</strong> ({B('Semrush')} و{B('Ahrefs')}) تضيف صعوبة الكلمة وكلمات المنافسين. مفيدة، لكن أحجامها العربية أقل دقة غالبًا من {B('Keyword Planner')}، لذلك أستخدمها للمنافسة والأفكار لا للأحجام النهائية.</li>
        </ul>
        <p dir="rtl">حجم البحث نطاق لا وعد. كلمة يبحث عنها «من {B('100')} إلى {B('1000')}» شخص قد لا تجلب شيئًا إن امتلأت نتائجها بالإعلانات والخرائط والمتاجر الكبرى.</p>

        <h2 id="intent" dir="rtl">٣. اقرأ النية من النتائج لا من الكلمات</h2>
        <p dir="rtl">ابحث عن الكلمة في نافذة تصفح خفي في الدولة المستهدفة، وانظر إلى ما يعرضه جوجل في الصفحة الأولى:</p>
        <ul>
          <li dir="rtl"><strong>صفحات منتجات وأقسام:</strong> الباحث يريد الشراء، ولن يترتب مقال هنا.</li>
          <li dir="rtl"><strong>مقالات وأدلة:</strong> الباحث يريد التعلم، ولن تترتب صفحة منتج هنا.</li>
          <li dir="rtl"><strong>خريطة بأنشطة محلية:</strong> الباحث يريد مكانًا قريبًا، وهذا يحتاج ملف نشاط تجاري على جوجل وصفحة محلية.</li>
          <li dir="rtl"><strong>نتائج مختلطة:</strong> جوجل غير متأكد، والصفحة التي تجيب عن السؤال وتربط بالعرض قد تفوز.</li>
        </ul>
        <p dir="rtl">النية تحدد نوع الصفحة، والخطأ فيها أشيع سبب لصفحة مكتوبة جيدًا لا تترتب أبدًا.</p>

        <h2 id="group" dir="rtl">٤. اجمع الكلمات التي تتشارك النتائج نفسها</h2>
        <p dir="rtl">«قياس سرعة الموقع» و«اختبار سرعة الموقع» و«{B('PageSpeed Insights')}» ثلاث كلمات لكنها موضوع واحد: يعرض جوجل الصفحات نفسها تقريبًا للثلاث، فمكانها صفحة واحدة. أما «سرعة الموقع» و«مؤشرات أداء الويب الأساسية» فتتشاركان الموضوع لكن نتائجهما مختلفة، فتستحقان صفحتين.</p>
        <p dir="rtl">الاختبار بسيط: إن تشاركت كلمتان ثلاث نتائج أو أكثر من العشر الأولى، فضعهما في صفحة واحدة، وإلا فهما مهمتان منفصلتان. بهذا تتجنب أن تتنافس صفحتان من موقعك على البحث نفسه.</p>

        <h2 id="map" dir="rtl">٥. ابنِ خريطة الكلمات</h2>
        <p dir="rtl">الخريطة جدول فيه صف لكل صفحة:</p>
        <div class="ex-scroll"><table class="stat-table" style="min-width:560px">
          <thead><tr><th dir="rtl">الصفحة</th><th dir="rtl">الكلمة الرئيسية</th><th dir="rtl">الكلمات الفرعية</th><th dir="rtl">النية</th></tr></thead>
          <tbody>
            <tr><td>{B('/category/perfumes/')}</td><td dir="rtl">شراء عطور اون لاين</td><td dir="rtl">متجر عطور، عطور اصلية</td><td dir="rtl">شراء</td></tr>
            <tr><td>{B('/blog/choose-perfume/')}</td><td dir="rtl">كيف اختار عطر</td><td dir="rtl">عطر يدوم طويلا، مكونات العطر</td><td dir="rtl">تعلم</td></tr>
            <tr><td>{B('/branches/riyadh/')}</td><td dir="rtl">محل عطور الرياض</td><td dir="rtl">محل عطور قريب مني</td><td dir="rtl">زيارة</td></tr>
          </tbody>
        </table></div>
        <p dir="rtl">ابدأ بالصفحات الموجودة. في أغلب المواقع التي أفحصها يأتي المكسب الأكبر من توجيه صفحة قائمة إلى الكلمة الصحيحة، لا من كتابة صفحات جديدة. ومثال عملي لمتجر في <a href="/ar/articles/salla-seo-keywords/">كيف وزعت الكلمات لمتجر على سلة</a>.</p>

        <h2 id="priority" dir="rtl">٦. رتّب الأولوية</h2>
        <ol>
          <li dir="rtl"><strong>نية الشراء أولًا.</strong> كلمة يبحث عنها {B('90')} شخصًا جاهزين للشراء أفضل من كلمة يبحث عنها {B('5000')} طالب.</li>
          <li dir="rtl"><strong>القرب من الصفحة الأولى.</strong> عمليات البحث التي ترتيبك فيها بين {B('5')} و{B('20')} تتحرك أسرع.</li>
          <li dir="rtl"><strong>منافسة يمكنك التغلب عليها.</strong> إن كانت الصفحة الأولى كلها متاجر كبرى ومواقع حكومية، فسينتظر المتجر الجديد طويلًا.</li>
          <li dir="rtl"><strong>الحجم أخيرًا.</strong> استخدمه للاختيار بين الخيارات التي تجتاز الاختبارات الثلاثة الأولى.</li>
        </ol>
        <p dir="rtl">و<a href="/ar/articles/ecommerce-seo-data/">بيانات خمسة متاجر</a> توضح السبب: المتجر الأسرع نموًا كان الذي كانت صفحاته قريبة من الصفحة الأولى أصلًا.</p>

        <h2 id="mistakes" dir="rtl">أخطاء شائعة</h2>
        <ul>
          <li dir="rtl">اختيار الكلمات حسب الحجم وحده.</li>
          <li dir="rtl">كتابة مقال جديد لكل صيغة من الكلمة نفسها.</li>
          <li dir="rtl">تجاهل اللهجة الثانية أو الكتابة الإنجليزية التي يستخدمها عملاؤك.</li>
          <li dir="rtl">الوثوق بأحجام الأدوات الخارجية للعربية دون مراجعة {B('Keyword Planner')}.</li>
          <li dir="rtl">إجراء البحث مرة واحدة وعدم مقارنته بـ{B('Search Console')} بعد ذلك.</li>
        </ul>
""",
  "faq": [
   ("ما أفضل أداة مجانية للبحث عن الكلمات المفتاحية؟", f"{B('Google Keyword Planner')} لأحجام البحث، و{B('Google Search Console')} لعمليات البحث التي تظهر لها فعلًا. معًا يغطيان أغلب ما يحتاجه النشاط الصغير."),
   ("كم كلمة تستهدف الصفحة الواحدة؟", "كلمة رئيسية واحدة والصيغ التي يجيب عنها جوجل بالنتائج نفسها. وإن أظهرت كلمتان نتائج مختلفة، فتحتاجان صفحتين."),
   ("هل صعوبة الكلمة مهمة؟", "هي مؤشر تقريبي. انظر إلى نتائج الصفحة الأولى الفعلية: إن كانت متاجر كبرى أو علامات قوية، فتوقع انتظارًا طويلًا أيًا كان رقم الصعوبة."),
   ("كل متى أعيد البحث عن الكلمات؟", f"راجعه كل ثلاثة إلى ستة أشهر مقارنةً بـ{B('Search Console')}. تظهر عمليات بحث جديدة، وتبدأ بعض الصفحات بالترتيب لعمليات بحث لم تخطط لها."),
   ("هل أستهدف كلمات عربية أم إنجليزية؟", "الاثنتين إن كان عملاؤك يستخدمونهما. في مصر والسعودية يبحث كثيرون عن أسماء المنتجات بالإنجليزية وعن الأسئلة بالعربية."),
  ],
  "related": [("/ar/articles/salla-seo-keywords/", "توزيع الكلمات لمتجر على سلة", "مثال عملي"),
              ("/ar/articles/ecommerce-seo-data/", "بيانات سيو المتاجر", "ما حرّك خمسة متاجر"),
              ("/ar/audit/", "الفحص المدفوع", "الفحص الكامل يتضمن بحث الكلمات")],
  "read_next": 'البحث عن الكلمات أول خطوة في كل مشروع أعمل عليه. <a href="/ar/services/">صفحة الخدمات</a> تعرض ما يأتي بعده، و<a href="/ar/audit/">الفحص الكامل</a> يتضمن بحث الكلمات: أي بحث يستحق صفحة، وأي صفحة تجيب عنه.',
 },
}
