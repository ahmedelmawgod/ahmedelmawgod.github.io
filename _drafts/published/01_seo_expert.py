# C02 — commercial page /seo-expert/ (not an article). Built from the /seo-cairo/ page as template.
# publish_draft.sh calls build(repo_root, date) when SPEC["kind"] == "page".
import re, json, html
W = '\u2060'
B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {"slug": "seo-expert", "kind": "page", "date": "2026-12-27"}
SITE = "https://ahmedelmawgod.github.io"
WA_EN = "https://wa.me/201146441648?text=Hello%20Ahmed%2C%20I%27m%20looking%20for%20an%20SEO%20specialist%20for%20my%20site."
WA_AR = "https://wa.me/201146441648?text=%D9%85%D8%B1%D8%AD%D8%A8%D8%A7%20%D8%A3%D8%AD%D9%85%D8%AF%D8%8C%20%D8%A3%D8%A8%D8%AD%D8%AB%20%D8%B9%D9%86%20%D8%AE%D8%A8%D9%8A%D8%B1%20%D8%B3%D9%8A%D9%88%20%D9%84%D9%85%D9%88%D9%82%D8%B9%D9%8A."

EN = dict(
 title="SEO Specialist for Egypt and Saudi Arabia | Ahmed Abd-Elmawgoud",
 desc="An SEO specialist who does the work himself in Egypt and Saudi Arabia, in Arabic and English: audit, keywords, eCommerce and local SEO. Results are published.",
 og_title="SEO specialist for Egypt and Saudi Arabia: what I do and how I work",
 og_desc="One specialist from audit to report, Arabic and English, with results from the clients' own Search Console. Freelance, monthly or a one-off audit.",
 crumb_home="Home", crumb_mid=("/services/", "Services"), crumb="SEO specialist",
 h1="SEO specialist for Egypt and Saudi Arabia: what I do and how I work",
 lede="When you hire an SEO agency, the person who sells you the plan is rarely the person who does the work. I am an SEO specialist who works on your site directly, from the first audit to the monthly report, in Arabic and English, for businesses in Egypt and Saudi Arabia.",
 answer="I fix what stops Google reading your site, build pages around the searches that bring buyers, and measure the result in your own Search Console and GA4. The numbers I show are my clients' published data, and the price is agreed in writing before the work starts.",
 wa=WA_EN, audit="/audit/", btn_wa="WhatsApp", btn_audit="Start with a paid audit",
)
EN["body"] = """
<h2 id="who">Who you would be working with</h2>
          <p>I am Ahmed Abd-Elmawgoud, an SEO specialist based in Cairo. I work as SEO Specialist at Rabeh, a digital marketing agency, and before that managed SEO for more than 20 clients at Ace Digital Marketing, in eCommerce, healthcare, education, legal, insurance and SaaS. I take freelance projects alongside that work.</p>
          <ul>
<li><strong>Markets:</strong> Egypt, Saudi Arabia, the UAE, the US and Canada.</li>
<li><strong>Languages:</strong> I plan and write in Arabic and English, which matters when the same store sells in Egypt and the Gulf, and Saudi users search differently from Egyptian ones.</li>
<li><strong>Platforms:</strong> WordPress, Shopify, Salla, Zid, Magento and custom-built sites.</li>
<li><strong>Tools:</strong> Search Console, GA4, Tag Manager, Screaming Frog, Ahrefs, Semrush and Keyword Planner.</li>
</ul>
          <p>The full background is on the <a href="/about/">about page</a>.</p>
<h2 id="what">What an SEO specialist does for your site</h2>
          <ul class="symptoms">
<li><strong>Technical SEO</strong><span class="check">Crawling, indexing, speed, redirects, robots.txt, the sitemap and structured data. Content written on a site Google cannot read properly is wasted. <a href="/services/technical-seo/">Technical SEO</a></span></li>
<li><strong>Keywords on buying intent</strong><span class="check">A map of which search each page should win, starting with the searches that bring customers, not the biggest numbers. One keyword, one page, no two pages competing.</span></li>
<li><strong>eCommerce SEO</strong><span class="check">Category and product pages, filters and duplicate URLs, and product pages that Google crawls but will not index. <a href="/services/ecommerce-seo/">eCommerce SEO</a></span></li>
<li><strong>Local SEO</strong><span class="check">The Google Business Profile, branch and area pages, and reviews, for clinics, schools, gyms and service companies. <a href="/services/local-seo/">Local SEO</a></span></li>
<li><strong>Content and internal links</strong><span class="check">Rewriting the pages you already have before adding new ones, and moving strength from articles to the pages that sell.</span></li>
<li><strong>AI search</strong><span class="check">Pages that can be quoted in AI Overviews and assistants, built on the same basics as search. <a href="/services/geo/">GEO</a></span></li>
<li><strong>Measurement</strong><span class="check">Search Console for clicks and impressions, GA4 events for calls, WhatsApp, forms and orders, so the result is a number, not an opinion.</span></li>
</ul>
<h2 id="results">Published results</h2>
          <p>Every figure comes from the client&rsquo;s own Search Console or Google Analytics, and is published in the <a href="/case-studies/">case studies</a>:</p>
          <ul>
<li><strong>Esterad, electronics, Egypt:</strong> clicks from 1.61K to 12.7K in three months; average position from 13.9 to 7.6. <a href="/case-studies/esterad/">Case study</a></li>
<li><strong>Noomi, online store, Saudi Arabia:</strong> organic revenue from SAR 24,224 to SAR 56,246 in one month. <a href="/case-studies/noomi/">Case study</a></li>
<li><strong>Rakiza, health and beauty, Saudi Arabia:</strong> organic revenue +89% and clicks +83% in three months. <a href="/case-studies/#rakiza">Case study</a></li>
<li><strong>Learning Oasis International School, Saudi Arabia:</strong> clicks from 1,360 to 2,860 in three months. <a href="/case-studies/#learning-oasis">Case study</a></li>
<li><strong>Max Gym, Egypt:</strong> 270 lead-form submissions in one month. <a href="/case-studies/#max-gym">Case study</a></li>
</ul>
          <p>The patterns across the stores are in <a href="/articles/ecommerce-seo-data/">eCommerce SEO data from five stores</a>.</p>
<aside class="inbody"><p class="inbody-h">Before you hire anyone</p><ul>
<li><a href="/articles/choose-seo-expert/">How to choose an SEO expert<span>12 questions to ask before you pay</span></a></li>
<li><a href="/seo-pricing/">SEO pricing in Egypt<span>What the number is made of</span></a></li>
<li><a href="/saudi-seo-package/">Saudi monthly SEO package<span>1,150 or 1,950 SAR a month</span></a></li>
</ul></aside>
<h2 id="vs-agency">A specialist or an agency?</h2>
          <p>An agency gives you a team, more hands and someone to cover holidays. It also often gives you an account manager between you and the person doing the work, and a plan written for many clients at once. A specialist gives you one person who knows your site in detail, answers directly and changes course quickly.</p>
          <p>If your site needs hundreds of articles a month, an agency or a content team is the better fit. If it needs the technical problems fixed, the right pages built and the result measured, one specialist is usually faster and cheaper.</p>
<h2 id="how">How we work together</h2>
          <ol>
<li><strong>A short message.</strong> Your site, your market (Egypt, Saudi Arabia or both) and what you sell.</li>
<li><strong>A first look.</strong> I read your Search Console and crawl the site, then tell you the three biggest opportunities before any commitment.</li>
<li><strong>A written plan and price.</strong> What gets fixed first, which pages are improved, which new pages are worth building, and what it costs.</li>
<li><strong>The work.</strong> On your site directly where I have access, or as prioritised notes for your developer.</li>
<li><strong>A monthly report.</strong> Clicks, impressions, leads or revenue, what was done, and what comes next.</li>
</ol>
<h2 id="ways">Ways to work with me</h2>
          <ul>
<li><strong>A one-off paid audit.</strong> A report ordered by priority that you can execute yourself or with your developer. <a href="/audit/">The audit</a></li>
<li><strong>Monthly SEO.</strong> Ongoing work and reporting, with a minimum of three months before judging. For Saudi stores there is a fixed <a href="/saudi-seo-package/">monthly package</a>.</li>
<li><strong>A project.</strong> A migration, a redesign or a fixed technical clean-up, priced as one job.</li>
</ul>
<h2 id="fit">Is this right for you?</h2>
          <div class="fit"><div><h3>It fits you if</h3><ul>
<li>You run an online store or a service business in Egypt or Saudi Arabia.</li>
<li>You want one person accountable for the work and the result.</li>
<li>You can give read access to Search Console.</li>
<li>You can wait three months before judging.</li>
</ul></div><div><h3>It does not fit you if</h3><ul>
<li>You want a guaranteed first place.</li>
<li>You want results in two weeks.</li>
<li>You are looking for bulk links or bulk articles.</li>
<li>There is no way to measure leads or sales.</li>
</ul></div></div>
"""
EN["faq"] = [
 ("Do you work as a freelance SEO specialist?", "Yes. Alongside my agency role I take freelance projects: one-off audits, monthly SEO and fixed projects."),
 ("Do you work with businesses in Saudi Arabia?", "Yes. Three of my published case studies are Saudi: Noomi, Rakiza and Learning Oasis International School. The work is remote, and I write for how people in Saudi Arabia search, which is not always how Egyptians search."),
 ("Do you guarantee first place in Google?", "No. Nobody controls Google's ranking, and anyone who guarantees a position is guessing or selling something else. I commit to the work, the measurement and a written plan."),
 ("How much does it cost?", "It depends on the size of the site, the competition and whether you need new content. The price is agreed in writing before we start. The detail is on the <a href=\"/seo-pricing/\">pricing page</a>, and Saudi stores have a fixed monthly package."),
 ("What is the difference between an SEO specialist and an SEO expert or consultant?", "In practice, the titles are used for the same job. What matters is whether the person does the work themselves, shows published results and tells you what they will not do."),
 ("What do you need from me to start?", "Read access to Search Console, access to the site or to the person who changes it, and quick decisions on small questions."),
]
EN["cta_h"]="Looking for an SEO specialist for your site?"
EN["cta_p"]="Send your site and your market, and I will reply with the first three priorities before any commitment."
EN["cta_btn"]="Talk to me on WhatsApp"
EN["cta_small"]='Or start with <a href="/audit/">a paid audit</a> and receive a report ordered by priority.'
EN["faq_h"]="Questions"

AR = dict(
 title="خبير سيو في مصر والسعودية: ما أقدمه وكيف أعمل | أحمد عبد الموجود",
 desc="خبير سيو ينفذ العمل بنفسه: فحص تقني، وكلمات بنية الشراء، وسيو المتاجر والسيو المحلي، بالعربية والإنجليزية، في مصر والسعودية. نتائج منشورة، والسعر يُتفق عليه أولًا.",
 og_title="خبير سيو في مصر والسعودية: ما أقدمه وكيف أعمل",
 og_desc="متخصص سيو واحد من الفحص إلى التقرير، بالعربية والإنجليزية، ونتائج من Search Console الخاص بالعملاء. عمل حر أو شهري أو فحص لمرة واحدة.",
 crumb_home="الرئيسية", crumb_mid=("/ar/services/", "الخدمات"), crumb="خبير سيو",
 h1="خبير سيو في مصر والسعودية: ما أقدمه وكيف أعمل",
 lede=f"حين تتعاقد مع شركة سيو⁠، نادرًا ما يكون من يبيعك الخطة هو من ينفذها⁠. أنا متخصص سيو أعمل على موقعك مباشرة⁠، من الفحص الأول إلى التقرير الشهري⁠، بالعربية والإنجليزية⁠، للأعمال في مصر والسعودية⁠.",
 answer=f"أصلح ما يمنع جوجل من قراءة موقعك⁠، وأبني الصفحات حول عمليات البحث التي تجلب المشترين⁠، وأقيس النتيجة في {B('Search Console')} و{B('GA4')} الخاصين بك⁠. الأرقام التي أعرضها بيانات منشورة لعملائي⁠، والسعر يُتفق عليه كتابةً قبل بدء العمل⁠.",
 wa=WA_AR, audit="/ar/audit/", btn_wa="واتساب", btn_audit="ابدأ بفحص مدفوع",
)
AR["body"] = f"""
<h2 dir="rtl" id="who">مع من ستعمل</h2>
          <p dir="rtl">أنا أحمد عبد الموجود⁠، متخصص سيو مقيم في القاهرة⁠. أعمل أخصائي سيو في وكالة ربح للتسويق الرقمي⁠، وقبلها أدرت السيو لأكثر من {B('20')} عميلًا في {B('Ace Digital Marketing')}⁠، في المتاجر الإلكترونية والرعاية الصحية والتعليم والمحاماة والتأمين والبرمجيات⁠. وأقبل مشروعات العمل الحر إلى جانب ذلك⁠.</p>
          <ul>
<li dir="rtl"><strong>الأسواق:</strong> مصر والسعودية والإمارات والولايات المتحدة وكندا⁠.</li>
<li dir="rtl"><strong>اللغات:</strong> أخطط وأكتب بالعربية والإنجليزية⁠، وهذا مهم حين يبيع المتجر نفسه في مصر والخليج⁠، لأن المستخدم السعودي يبحث بصيغ تختلف عن المصري⁠.</li>
<li dir="rtl"><strong>المنصات:</strong> ووردبريس وشوبيفاي وسلة وزد وماجنتو والمواقع المبرمجة خصيصًا⁠.</li>
<li dir="rtl"><strong>الأدوات:</strong> {B('Search Console')} و{B('GA4')} و{B('Tag Manager')} و{B('Screaming Frog')} و{B('Ahrefs')} و{B('Semrush')} و{B('Keyword Planner')}⁠.</li>
</ul>
          <p dir="rtl">الخلفية الكاملة في <a href="/ar/about/">صفحة النبذة</a>⁠.</p>
<h2 dir="rtl" id="what">ما الذي يقدمه خبير السيو لموقعك</h2>
          <ul class="symptoms">
<li dir="rtl"><strong>السيو التقني</strong><span class="check">الزحف والفهرسة والسرعة والتحويلات وملف {B('robots.txt')} وخريطة الموقع والبيانات المنظمة⁠. المحتوى المكتوب على موقع لا يقرؤه جوجل جيدًا جهد ضائع⁠. <a href="/ar/services/technical-seo/">السيو التقني</a></span></li>
<li dir="rtl"><strong>كلمات بنية الشراء</strong><span class="check">خريطة تحدد أي بحث تفوز به كل صفحة⁠، تبدأ بعمليات البحث التي تجلب العملاء لا بالأرقام الأكبر⁠. كلمة واحدة لصفحة واحدة⁠، بلا صفحتين تتنافسان⁠.</span></li>
<li dir="rtl"><strong>سيو المتاجر الإلكترونية</strong><span class="check">صفحات الأقسام والمنتجات⁠، والفلاتر والروابط المكررة⁠، وصفحات المنتجات التي يزحف إليها جوجل ولا يفهرسها⁠. <a href="/ar/services/ecommerce-seo/">سيو المتاجر</a></span></li>
<li dir="rtl"><strong>السيو المحلي</strong><span class="check">ملف النشاط التجاري على جوجل⁠، وصفحات الفروع والمناطق⁠، والتقييمات⁠، للعيادات والمدارس والصالات الرياضية وشركات الخدمات⁠. <a href="/ar/services/local-seo/">السيو المحلي</a></span></li>
<li dir="rtl"><strong>المحتوى والروابط الداخلية</strong><span class="check">إعادة كتابة الصفحات الموجودة قبل إضافة جديدة⁠، ونقل القوة من المقالات إلى الصفحات التي تبيع⁠.</span></li>
<li dir="rtl"><strong>البحث بالذكاء الاصطناعي</strong><span class="check">صفحات قابلة للاقتباس في إجابات جوجل والمساعدات الذكية⁠، مبنية على أساسيات السيو نفسها⁠. <a href="/ar/services/geo/">{B('GEO')}</a></span></li>
<li dir="rtl"><strong>القياس</strong><span class="check">{B('Search Console')} للنقرات والظهور⁠، وأحداث {B('GA4')} للمكالمات وواتساب والنماذج والطلبات⁠، لتكون النتيجة رقمًا لا رأيًا⁠.</span></li>
</ul>
<h2 dir="rtl" id="results">نتائج منشورة</h2>
          <p dir="rtl">كل رقم هنا من {B('Search Console')} أو {B('Google Analytics')} الخاص بالعميل⁠، ومنشور في <a href="/ar/case-studies/">دراسات الحالة</a>⁠:</p>
          <ul>
<li dir="rtl"><strong>استيراد⁠، إلكترونيات⁠، مصر:</strong> النقرات من {B('1.61K')} إلى {B('12.7K')} في ثلاثة أشهر⁠، ومتوسط الترتيب من {B('13.9')} إلى {B('7.6')}⁠. <a href="/ar/case-studies/esterad/">دراسة الحالة</a></li>
<li dir="rtl"><strong>نومي⁠، متجر إلكتروني⁠، السعودية:</strong> الإيراد العضوي من {B('24,224')} إلى {B('56,246')} ريالًا في شهر واحد⁠. <a href="/ar/case-studies/noomi/">دراسة الحالة</a></li>
<li dir="rtl"><strong>ركيزة⁠، صحة وجمال⁠، السعودية:</strong> الإيراد العضوي {B('+89%')} والنقرات {B('+83%')} في ثلاثة أشهر⁠. <a href="/ar/case-studies/#rakiza">دراسة الحالة</a></li>
<li dir="rtl"><strong>مدرسة واحة العلم العالمية⁠، السعودية:</strong> النقرات من {B('1,360')} إلى {B('2,860')} في ثلاثة أشهر⁠. <a href="/ar/case-studies/#learning-oasis">دراسة الحالة</a></li>
<li dir="rtl"><strong>ماكس جيم⁠، مصر:</strong> {B('270')} طلب تواصل في شهر واحد⁠. <a href="/ar/case-studies/#max-gym">دراسة الحالة</a></li>
</ul>
          <p dir="rtl">والأنماط المشتركة بين المتاجر في <a href="/ar/articles/ecommerce-seo-data/">بيانات سيو المتاجر من خمسة متاجر</a>⁠.</p>
<aside class="inbody"><p class="inbody-h" dir="rtl">قبل أن تتعاقد مع أي أحد</p><ul>
<li dir="rtl"><a href="/ar/articles/choose-seo-expert/">كيف تختار خبير سيو<span>12 سؤالًا قبل أن تدفع</span></a></li>
<li dir="rtl"><a href="/ar/seo-pricing/">سعر السيو في مصر<span>مما يتكون الرقم</span></a></li>
<li dir="rtl"><a href="/ar/saudi-seo-package/">باقة السيو الشهرية للسعودية<span>{B('1,150')} أو {B('1,950')} ريالًا شهريًا</span></a></li>
</ul></aside>
<h2 dir="rtl" id="vs-agency">متخصص أم شركة سيو⁠؟</h2>
          <p dir="rtl">الشركة تمنحك فريقًا وأيدي أكثر ومن يغطي الإجازات⁠. وكثيرًا ما تضع أيضًا مدير حساب بينك وبين من ينفذ⁠، وخطة مكتوبة لعملاء كثيرين في الوقت نفسه⁠. أما المتخصص فيمنحك شخصًا واحدًا يعرف موقعك بالتفصيل⁠، ويرد مباشرة⁠، ويغير الاتجاه بسرعة⁠.</p>
          <p dir="rtl">إن كان موقعك يحتاج مئات المقالات شهريًا⁠، فالشركة أو فريق المحتوى أنسب⁠. وإن كان يحتاج إصلاح المشكلات التقنية وبناء الصفحات الصحيحة وقياس النتيجة⁠، فالمتخصص الواحد غالبًا أسرع وأقل تكلفة⁠.</p>
<h2 dir="rtl" id="how">كيف نعمل معًا</h2>
          <ol>
<li dir="rtl"><strong>رسالة قصيرة.</strong> موقعك⁠، وسوقك (مصر أو السعودية أو كلاهما)⁠، وما تبيعه⁠.</li>
<li dir="rtl"><strong>نظرة أولى.</strong> أقرأ {B('Search Console')} وأزحف إلى الموقع⁠، ثم أخبرك بأكبر ثلاث فرص قبل أي التزام⁠.</li>
<li dir="rtl"><strong>خطة وسعر مكتوبان.</strong> ما يُصلح أولًا⁠، وأي الصفحات تُحسّن⁠، وأي الصفحات الجديدة تستحق البناء⁠، وكم يكلف ذلك⁠.</li>
<li dir="rtl"><strong>التنفيذ.</strong> على موقعك مباشرة حين تتاح لي الصلاحية⁠، أو ملاحظات مرتبة بالأولوية لمطورك⁠.</li>
<li dir="rtl"><strong>تقرير شهري.</strong> النقرات والظهور والعملاء المحتملون أو الإيراد⁠، وما نُفذ⁠، وما يليه⁠.</li>
</ol>
<h2 dir="rtl" id="ways">طرق العمل معي</h2>
          <ul>
<li dir="rtl"><strong>فحص مدفوع لمرة واحدة.</strong> تقرير مرتب بالأولوية تنفذه بنفسك أو مع مطورك⁠. <a href="/ar/audit/">الفحص</a></li>
<li dir="rtl"><strong>سيو شهري.</strong> عمل وتقارير مستمرة⁠، بحد أدنى ثلاثة أشهر قبل الحكم⁠. وللمتاجر السعودية <a href="/ar/saudi-seo-package/">باقة شهرية</a> ثابتة⁠.</li>
<li dir="rtl"><strong>مشروع.</strong> نقل موقع أو إعادة تصميم أو تنظيف تقني محدد⁠، بسعر واحد للعمل كله⁠.</li>
</ul>
<h2 dir="rtl" id="fit">هل يناسبك هذا⁠؟</h2>
          <div class="fit"><div><h3 dir="rtl">يناسبك إن</h3><ul>
<li dir="rtl">كان لديك متجر إلكتروني أو نشاط خدمي في مصر أو السعودية⁠.</li>
<li dir="rtl">أردت شخصًا واحدًا مسؤولًا عن العمل والنتيجة⁠.</li>
<li dir="rtl">استطعت منح صلاحية قراءة على {B('Search Console')}⁠.</li>
<li dir="rtl">استطعت الانتظار ثلاثة أشهر قبل الحكم⁠.</li>
</ul></div><div><h3 dir="rtl">لا يناسبك إن</h3><ul>
<li dir="rtl">أردت المركز الأول مضمونًا⁠.</li>
<li dir="rtl">أردت نتائج خلال أسبوعين⁠.</li>
<li dir="rtl">كنت تبحث عن روابط أو مقالات بالجملة⁠.</li>
<li dir="rtl">لم تكن هناك طريقة لقياس العملاء أو المبيعات⁠.</li>
</ul></div></div>
"""
AR["faq"] = [
 ("هل تعمل خبير سيو بنظام العمل الحر؟", "نعم. إلى جانب عملي في الوكالة أقبل مشروعات حرة: فحصًا لمرة واحدة، أو سيو شهريًا، أو مشروعًا محددًا."),
 ("هل تعمل مع شركات في السعودية؟", "نعم. ثلاث من دراسات الحالة المنشورة سعودية: نومي وركيزة ومدرسة واحة العلم العالمية. العمل عن بعد، وأكتب بالصيغ التي يبحث بها المستخدم السعودي، وهي لا تطابق دائمًا صيغ المصري."),
 ("هل تضمن المركز الأول في جوجل؟", "لا. لا أحد يتحكم في ترتيب جوجل، ومن يضمن مركزًا إما يخمّن أو يبيع شيئًا آخر. ألتزم بالعمل والقياس وبخطة مكتوبة."),
 ("كم يكلف؟", "يعتمد على حجم الموقع والمنافسة وحاجتك إلى محتوى جديد. يُتفق على السعر كتابةً قبل البدء. التفاصيل في <a href=\"/ar/seo-pricing/\">صفحة الأسعار</a>، وللمتاجر السعودية باقة شهرية ثابتة."),
 ("ما الفرق بين خبير السيو ومتخصص السيو واستشاري السيو؟", "عمليًا تُستخدم المسميات للعمل نفسه. المهم أن ينفذ الشخص العمل بنفسه، وأن يعرض نتائج منشورة، وأن يخبرك بما لن يفعله."),
 ("ماذا تحتاج مني لنبدأ؟", "صلاحية قراءة على Search Console، وصلاحية على الموقع أو على من يعدّله، وقرارات سريعة في الأسئلة الصغيرة."),
]
AR["cta_h"]="تبحث عن خبير سيو لموقعك⁠؟"
AR["cta_p"]="أرسل رابط موقعك وسوقك⁠، وأرجع إليك بأول ثلاث أولويات قبل أي التزام⁠."
AR["cta_btn"]="تحدث معي على واتساب"
AR["cta_small"]='أو ابدأ بـ<a href="/ar/audit/">فحص مدفوع</a> تستلم بعده تقريرًا مرتبًا بالأولوية⁠.'
AR["faq_h"]="أسئلة شائعة"

def plain(t): return html.unescape(re.sub(r'<[^>]+>', '', t)).replace(W, '').strip()

def ar_q(t):
    t = re.sub(r'(Search Console)', r'<bdi dir="ltr">\1</bdi>', t)
    return re.sub(r'([؟.،])', W + r'\1', t)

def build_one(repo, lang, date):
    L = EN if lang == 'en' else AR
    pre = '' if lang == 'en' else '/ar'
    src = open(f'{repo}{pre}/seo-cairo/index.html', encoding='utf-8').read()
    url = f'{SITE}{pre}/seo-expert/'
    hi = src.index('</head>')
    s = src[:hi].replace('/seo-cairo/', '/seo-expert/') + src[hi:]
    s = re.sub(r'href="(/ar)?/seo-cairo/"( hreflang="(?:ar|en)")', lambda m: f'href="{m.group(1) or ""}/seo-expert/"{m.group(2)}', s)
    s = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(L["title"], quote=False)}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(L['desc']), s, count=1)
    for k, v in (('og:title', L['og_title']), ('og:description', L['og_desc'])):
        s = re.sub(rf'(<meta property="{k}" content=")[^"]*', lambda m: m.group(1) + html.escape(v), s, count=1)
    for k, v in (('twitter:title', L['og_title']), ('twitter:description', L['og_desc'])):
        s = re.sub(rf'(<meta name="{k}" content=")[^"]*', lambda m: m.group(1) + html.escape(v), s, count=1)
    # JSON-LD: graph (WebPage + Service) and FAQ
    blocks = list(re.finditer(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', s, re.S))
    out = s
    for m in reversed(blocks):
        d = json.loads(m.group(2))
        if d.get('@type') == 'FAQPage':
            d['mainEntity'] = [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in L['faq']]
        elif '@graph' in d:
            for n in d['@graph']:
                if n.get('@type') == 'WebPage':
                    n['name'] = L['title']
                    n['about'] = {"@id": url + "#service"}
                elif n.get('@type') == 'Service':
                    n['@id'] = url + '#service'; n['url'] = url
                    n['name'] = 'SEO specialist services' if lang == 'en' else 'خدمات خبير السيو'
                    n['serviceType'] = 'Search engine optimisation' if lang == 'en' else 'تحسين محركات البحث'
                    n['description'] = plain(L['desc'])
                    n['areaServed'] = [{"@type": "Country", "name": "Egypt"}, {"@type": "Country", "name": "Saudi Arabia"}]
                elif n.get('@type') == 'BreadcrumbList':
                    n['itemListElement'][-1]['name'] = L['crumb']
        else:
            continue
        out = out[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + out[m.end(2):]
    s = out
    d = '' if lang == 'en' else ' dir="rtl"'
    faq = ''.join(f'\n<details><summary{d}>{q if lang=="en" else ar_q(q)}</summary><p{d}>{a if lang=="en" else ar_q(a)}</p></details>' for q, a in L['faq'])
    side = re.search(r'<aside class="side">.*?</aside>', s, re.S).group(0)
    if '/seo-expert/' not in side.split('<ul>')[1][:0]:
        pass
    main = f'''<main id="main">
  <div class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="{'Breadcrumb' if lang=='en' else 'مسار التنقل'}"><ol><li{d}><a href="{pre}/">{L['crumb_home']}</a></li><li{d}><a href="{L['crumb_mid'][0]}">{L['crumb_mid'][1]}</a></li><li{d} aria-current="page">{L['crumb']}</li></ol></nav>
      <h1>{L['h1']}</h1>
      <p{d} class="lede">{L['lede']}</p>
      <p{d} class="answer"><strong>{'Quick answer:' if lang=='en' else 'الخلاصة السريعة:'}</strong> {L['answer']}</p>
      <div class="actions"><a class="btn primary" href="{L['wa']}" rel="noopener">{L['btn_wa']}</a><a class="btn" href="{L['audit']}">{L['btn_audit']}</a></div>
    </div>
  </div>
  <section>
    <div class="wrap">
      <div class="layout">
        {side}
        <div class="prose">
{L['body']}
<h2{d} id="faq">{L['faq_h']}</h2>
<div class="faq">{faq}
</div>
<div class="wa-cta" id="wa-cta"><h2{d}>{L['cta_h']}</h2><p{d}>{L['cta_p']}</p><a class="btn" href="{L['wa']}" rel="noopener">{L['cta_btn']}</a><p{d} style="margin:14px 0 0;font-size:15px">{L['cta_small']}</p></div>
        </div>
      </div>
    </div>
  </section>
'''
    s = s[:s.index('<main id="main">')] + main + s[s.index('</main>'):]
    import os
    os.makedirs(f'{repo}{pre}/seo-expert', exist_ok=True)
    open(f'{repo}{pre}/seo-expert/index.html', 'w', encoding='utf-8').write(s)
    return f'{pre}/seo-expert/index.html'

def link_from_services(repo):
    """One link to the new page from each services hub, so it is not an orphan."""
    for pre, key, title, sub in (('', '/articles/choose-seo-expert/', 'SEO specialist for Egypt and Saudi Arabia', 'What I do and how I work'),
                                 ('/ar', '/ar/articles/choose-seo-expert/', 'خبير سيو في مصر والسعودية', 'ما أقدمه وكيف أعمل')):
        p = f'{repo}{pre}/services/index.html'; s = open(p, encoding='utf-8').read()
        if f'href="{pre}/seo-expert/"' in s: continue
        m = [x for x in re.finditer(r'[ \t]*<li[^>]*>(?:(?!</li>).)*</li>', s, re.S) if f'href="{key}"' in x.group(0)]
        assert len(m) == 1, (p, len(m)); m = m[0]
        li = m.group(0).replace(key, f'{pre}/seo-expert/')
        li = re.sub(r'(<a [^>]*>)[^<]*(<span[^>]*>)[^<]*', lambda k: k.group(1) + title + k.group(2) + sub, li, count=1)
        s = s[:m.start()] + li + '\n' + s[m.start():]
        open(p, 'w', encoding='utf-8').write(s)

def build(repo, date=None):
    link_from_services(repo)
    return [build_one(repo, l, date) for l in ('en', 'ar')]

if __name__ == '__main__':
    import sys
    print(build(sys.argv[1] if len(sys.argv) > 1 else '/home/user/ahmedelmawgod.github.io'))
