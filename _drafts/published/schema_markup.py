B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "schema-markup", "date": "2026-12-24", "date_en": "December 24, 2026", "date_ar": "24 ديسمبر 2026",
 "en": {
  "title": "Schema Markup: What It Adds and How to Test It | Ahmed Abd-Elmawgoud",
  "desc": "Schema markup (structured data) tells search engines what a page is about. Which types are worth adding, how to write them in JSON-LD, how to test them, and what they do and do not change.",
  "og_title": "Schema markup: what it adds to a site and how to test it",
  "og_desc": "Structured data does not rank a page by itself. It makes the page eligible for rich results and easier to understand. Which types to use and how to check them.",
  "card": ("Schema markup:", "what it adds, how to test it"),
  "pill": "Technical SEO",
  "card_desc": "Which structured data types are worth adding for a store, a clinic or a service business, how to write them in JSON-LD, and how to test them before Google does.",
  "crumb": "Schema markup",
  "h1": "Schema markup: what it adds to a site and how to test it",
  "lede": "Schema markup is a block of structured data, usually JSON-LD, that describes a page in a vocabulary search engines share: this is a product with this price, this is a business at this address, this article was written by this person.",
  "answer": "Add the types that match what the page really is: Organization or LocalBusiness on the home page, Product with offers on product pages, Article on articles, BreadcrumbList everywhere. Write them in JSON-LD, test with Google's Rich Results Test and the Schema Markup Validator, and watch the Enhancements reports in Search Console. Markup makes a page eligible for rich results; it does not guarantee them or ranking.",
  "about": ["structured data", "schema.org", "JSON-LD", "technical SEO"],
  "body": """
        <h2 id="what">What structured data does, and what it does not</h2>
        <p>Search engines read your page text either way. Structured data removes the guessing: it states the price, the rating, the opening hours or the author in a fixed format. Google uses it in two ways: to show rich results, such as product prices and stock in search, and to understand entities, such as who runs a business and where.</p>
        <p>It is not a ranking switch. Google says structured data helps it understand content and makes pages eligible for rich results, which can raise clicks. A page that does not answer the search well will not climb because of markup.</p>

        <h2 id="types">The types worth adding, by kind of site</h2>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>Site</th><th>Pages</th><th>Type</th></tr></thead>
            <tbody>
              <tr><td class="client">Any site</td><td>Home page</td><td>Organization or Person, WebSite</td></tr>
              <tr><td class="client">Any site</td><td>Every inner page</td><td>BreadcrumbList</td></tr>
              <tr><td class="client">Online store</td><td>Product pages</td><td>Product with Offer (price, currency, availability), and reviews only if real</td></tr>
              <tr><td class="client">Clinic, gym, school, branch business</td><td>Home and branch pages</td><td>LocalBusiness or a subtype such as Dentist, with address, phone and hours</td></tr>
              <tr><td class="client">Blog or guide</td><td>Articles</td><td>Article with author and dates</td></tr>
              <tr><td class="client">Service pages</td><td>Service pages</td><td>Service, inside the Organization's graph</td></tr>
            </tbody>
          </table>
        </div>
        <p>FAQPage and HowTo markup still describe content correctly, but Google limited FAQ rich results to a small set of authoritative government and health sites in 2023 and stopped showing HowTo rich results. Add FAQPage if it reflects a real FAQ on the page; do not add it expecting the old dropdowns in search.</p>

        <h2 id="jsonld">Writing it in JSON-LD</h2>
        <p>Google recommends JSON-LD: a script block in the page that does not touch the visible HTML. A minimal product looks like this:</p>
        <div class="ex-scroll"><pre style="direction:ltr;text-align:left;background:#F4F6F8;border:1px solid #DDE3EA;border-radius:12px;padding:14px;overflow-x:auto;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:1.7">{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Wireless earbuds X2",
  "image": "https://example.com/x2.webp",
  "offers": {
    "@type": "Offer",
    "price": "1499",
    "priceCurrency": "EGP",
    "availability": "https://schema.org/InStock"
  }
}</pre></div>
        <p>Three rules matter more than any template. The markup must describe what a visitor can see on the page. Every required property for the rich result must be present. And prices, stock and ratings must match the page exactly, or Google can ignore the markup or issue a manual action.</p>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/services/technical-seo/">Technical SEO<span>Structured data is part of every audit</span></a></li>
<li><a href="/services/geo/">GEO<span>Entities and structured data for AI search</span></a></li>
</ul></aside>

        <h2 id="test">Testing before Google does</h2>
        <ol>
          <li><strong>Rich Results Test</strong> (search.google.com/test/rich-results): shows which rich results the page is eligible for and lists errors and warnings.</li>
          <li><strong>Schema Markup Validator</strong> (validator.schema.org): checks the markup against the full schema.org vocabulary, including types Google does not show as rich results.</li>
          <li><strong>Search Console, Enhancements and Shopping reports:</strong> after Google recrawls, these show valid items and errors across the site. Fix per template.</li>
        </ol>

        <h2 id="mistakes">Common mistakes</h2>
        <ul>
          <li>Ratings and reviews added to pages that have none, or copied from another site.</li>
          <li>Two plugins each writing their own Product or Organization block, with different values.</li>
          <li>Prices in the markup that are not updated when the page price changes.</li>
          <li>LocalBusiness on every page of the site instead of the business and branch pages.</li>
          <li>Markup injected by Google Tag Manager only, which Google may or may not render reliably. Put important markup in the HTML.</li>
        </ul>

        <h2 id="ai">Structured data and AI search</h2>
        <p>Answer engines and Google's AI features read the page itself, and structured data helps them connect facts: who the business is, where it operates, what it sells. Consistent Organization or Person markup, with the same name, address and profiles as your Google Business Profile and social accounts, is the part that pays off there.</p>
""",
  "faq": [
   ("Does schema markup improve rankings?", "Not directly. It helps Google understand the page and makes it eligible for rich results, which can improve click-through. Relevance and content quality still decide ranking."),
   ("JSON-LD, Microdata or RDFa?", "JSON-LD. Google recommends it, it sits in one block separate from the visible HTML, and it is the easiest to maintain."),
   ("Why does my valid markup not show rich results?", "Eligibility is not a guarantee. Google decides per search and per page whether to show a rich result, and some types are restricted, such as FAQ results to a small set of authoritative sites."),
   ("Do I need a plugin?", "On WordPress or Shopify a good SEO plugin or the theme usually outputs the basics. Check what it produces with the Rich Results Test, and avoid two tools writing overlapping markup."),
   ("Can wrong markup hurt my site?", "Markup that misrepresents the page, such as fake reviews, can lead Google to ignore it or apply a manual action that removes rich results. Accurate markup has no downside."),
  ],
  "related": [("/services/technical-seo/", "Technical SEO", "Structured data, crawling and indexing"),
              ("/services/geo/", "GEO (AI search)", "Entities and markup for AI answers"),
              ("/audit/", "Paid audit", "Markup errors included in the ten problems")],
  "read_next": 'Structured data is one line in every audit I run. The <a href="/services/technical-seo/">technical SEO page</a> lists the rest, and the <a href="/services/geo/">GEO page</a> covers how entities help in AI search.',
 },
 "ar": {
  "title": "السكيما: ما تضيفه للموقع وكيف تختبرها | أحمد عبد الموجود",
  "desc": "السكيما أو البيانات المنظمة تخبر محركات البحث بما تتحدث عنه الصفحة. أي الأنواع تستحق الإضافة، وكيف تكتبها بصيغة JSON-LD، وكيف تختبرها، وما الذي تغيّره فعلًا.",
  "og_title": "السكيما (البيانات المنظمة): ما تضيفه للموقع وكيف تختبرها",
  "og_desc": "البيانات المنظمة لا ترفع ترتيب الصفحة وحدها، لكنها تجعلها مؤهلة للنتائج المنسقة وأسهل فهمًا. أي الأنواع تستخدم وكيف تفحصها.",
  "card": ("السكيما (البيانات المنظمة):", "ما تضيفه وكيف تختبرها"),
  "pill": "السيو التقني",
  "card_desc": "أي أنواع البيانات المنظمة تستحق الإضافة للمتجر والعيادة وشركة الخدمات، وكيف تكتبها بصيغة JSON-LD، وكيف تختبرها قبل جوجل.",
  "crumb": "السكيما",
  "h1": "السكيما (البيانات المنظمة): ما تضيفه للموقع وكيف تختبرها",
  "lede": f"السكيما كتلة من البيانات المنظمة، غالبًا بصيغة {B('JSON-LD')}، تصف الصفحة بمفردات تتفق عليها محركات البحث: هذا منتج بهذا السعر، وهذا نشاط تجاري في هذا العنوان، وهذا المقال كتبه هذا الشخص.",
  "answer": f"أضف الأنواع التي تطابق حقيقة الصفحة: {B('Organization')} أو {B('LocalBusiness')} في الصفحة الرئيسية، و{B('Product')} مع العرض في صفحات المنتجات، و{B('Article')} في المقالات، و{B('BreadcrumbList')} في كل الصفحات. اكتبها بصيغة {B('JSON-LD')}، واختبرها بأداة اختبار النتائج المنسقة من جوجل ومدقق {B('Schema.org')}، وتابع تقارير التحسينات في {B('Search Console')}. السكيما تجعل الصفحة مؤهلة للنتائج المنسقة، ولا تضمنها ولا تضمن الترتيب.",
  "about": ["البيانات المنظمة", "schema.org", "JSON-LD", "السيو التقني"],
  "body": f"""
        <h2 id="what" dir="rtl">ما تفعله البيانات المنظمة وما لا تفعله</h2>
        <p dir="rtl">محركات البحث تقرأ نص صفحتك في كل الأحوال، والبيانات المنظمة تلغي التخمين: تذكر السعر والتقييم ومواعيد العمل والكاتب بصيغة ثابتة. ويستخدمها جوجل بطريقتين: لعرض نتائج منسقة، مثل سعر المنتج وتوفره في نتائج البحث، ولفهم الكيانات، مثل من يدير النشاط وأين.</p>
        <p dir="rtl">وهي ليست مفتاحًا للترتيب. جوجل يقول إنها تساعده على فهم المحتوى وتجعل الصفحة مؤهلة للنتائج المنسقة، وهذا قد يرفع النقرات. أما الصفحة التي لا تجيب عن البحث جيدًا فلن ترتفع بسبب السكيما.</p>

        <h2 id="types" dir="rtl">الأنواع التي تستحق الإضافة حسب نوع الموقع</h2>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>الموقع</th><th>الصفحات</th><th>النوع</th></tr></thead>
            <tbody>
              <tr><td class="client">أي موقع</td><td>الصفحة الرئيسية</td><td>{B('Organization')} أو {B('Person')}، و{B('WebSite')}</td></tr>
              <tr><td class="client">أي موقع</td><td>كل الصفحات الداخلية</td><td>{B('BreadcrumbList')}</td></tr>
              <tr><td class="client">متجر إلكتروني</td><td>صفحات المنتجات</td><td>{B('Product')} مع {B('Offer')} (السعر والعملة والتوفر)، والتقييمات إن كانت حقيقية فقط</td></tr>
              <tr><td class="client">عيادة أو صالة أو مدرسة أو نشاط بفروع</td><td>الرئيسية وصفحات الفروع</td><td>{B('LocalBusiness')} أو نوع فرعي مثل {B('Dentist')}، مع العنوان والهاتف والمواعيد</td></tr>
              <tr><td class="client">مدونة أو أدلة</td><td>المقالات</td><td>{B('Article')} مع الكاتب والتواريخ</td></tr>
              <tr><td class="client">صفحات الخدمات</td><td>صفحات الخدمات</td><td>{B('Service')} ضمن بيانات النشاط</td></tr>
            </tbody>
          </table>
        </div>
        <p dir="rtl">ما زالت سكيما {B('FAQPage')} و{B('HowTo')} تصف المحتوى وصفًا صحيحًا، لكن جوجل حصر نتائج الأسئلة الشائعة في 2023 في عدد صغير من المواقع الحكومية والصحية الموثوقة، وأوقف عرض نتائج {B('HowTo')}. أضف {B('FAQPage')} إذا كانت في الصفحة أسئلة حقيقية، ولا تضفها انتظارًا للقوائم المنسدلة القديمة في نتائج البحث.</p>

        <h2 id="jsonld" dir="rtl">كتابتها بصيغة {B('JSON-LD')}</h2>
        <p dir="rtl">يوصي جوجل بصيغة {B('JSON-LD')}: كتلة سكربت في الصفحة لا تمس الكود الظاهر. هذا مثال مختصر لمنتج:</p>
        <div class="ex-scroll"><pre style="direction:ltr;text-align:left;background:#F4F6F8;border:1px solid #DDE3EA;border-radius:12px;padding:14px;overflow-x:auto;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:1.7">{{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "سماعات لاسلكية X2",
  "image": "https://example.com/x2.webp",
  "offers": {{
    "@type": "Offer",
    "price": "1499",
    "priceCurrency": "EGP",
    "availability": "https://schema.org/InStock"
  }}
}}</pre></div>
        <p dir="rtl">ثلاث قواعد أهم من أي قالب: يجب أن تصف السكيما ما يراه الزائر في الصفحة، ويجب أن تكتمل كل الخصائص المطلوبة للنتيجة المنسقة، ويجب أن تطابق الأسعار والتوفر والتقييمات ما في الصفحة تمامًا، وإلا قد يتجاهلها جوجل أو يتخذ إجراءً يدويًا.</p>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/services/technical-seo/">السيو التقني<span>البيانات المنظمة جزء من كل فحص</span></a></li>
<li dir="rtl"><a href="/ar/services/geo/">{B('GEO')}<span>الكيانات والبيانات المنظمة في بحث الذكاء الاصطناعي</span></a></li>
</ul></aside>

        <h2 id="test" dir="rtl">اختبرها قبل جوجل</h2>
        <ol>
          <li dir="rtl"><strong>أداة اختبار النتائج المنسقة</strong> من جوجل: تعرض النتائج المنسقة التي تتأهل لها الصفحة والأخطاء والتحذيرات.</li>
          <li dir="rtl"><strong>مدقق {B('Schema.org')}</strong>: يفحص السكيما مقابل مفردات {B('schema.org')} كاملة، بما فيها أنواع لا يعرضها جوجل نتائج منسقة.</li>
          <li dir="rtl"><strong>تقارير التحسينات والتسوق في {B('Search Console')}</strong>: بعد إعادة الزحف تعرض العناصر الصالحة والأخطاء في الموقع كله. أصلح القالب لا الصفحة.</li>
        </ol>

        <h2 id="mistakes" dir="rtl">أخطاء شائعة</h2>
        <ul>
          <li dir="rtl">تقييمات ومراجعات مضافة لصفحات لا تقييمات فيها، أو منسوخة من موقع آخر.</li>
          <li dir="rtl">إضافتان تكتب كل منهما كتلة {B('Product')} أو {B('Organization')} خاصة بها بقيم مختلفة.</li>
          <li dir="rtl">أسعار في السكيما لا تتحدث حين يتغير سعر الصفحة.</li>
          <li dir="rtl">{B('LocalBusiness')} في كل صفحات الموقع بدل صفحة النشاط وصفحات الفروع.</li>
          <li dir="rtl">سكيما تُضاف عبر {B('Google Tag Manager')} فقط، وقد لا يقرؤها جوجل بثبات. ضع السكيما المهمة في كود الصفحة.</li>
        </ul>

        <h2 id="ai" dir="rtl">البيانات المنظمة وبحث الذكاء الاصطناعي</h2>
        <p dir="rtl">محركات الإجابة وميزات الذكاء الاصطناعي في جوجل تقرأ الصفحة نفسها، والبيانات المنظمة تساعدها على ربط الحقائق: من هو النشاط، وأين يعمل، وماذا يبيع. والجزء الذي يعطي أثرًا هنا هو سكيما {B('Organization')} أو {B('Person')} المتسقة، بالاسم والعنوان والحسابات نفسها الموجودة في ملف النشاط التجاري على جوجل وفي الحسابات الاجتماعية.</p>
""",
  "faq": [
   ("هل تحسّن السكيما الترتيب؟", "ليس مباشرة. تساعد جوجل على فهم الصفحة وتجعلها مؤهلة للنتائج المنسقة، وهذا قد يرفع نسبة النقر. أما الترتيب فتحدده الصلة بالبحث وجودة المحتوى."),
   (f"أي صيغة أستخدم: {B('JSON-LD')} أم {B('Microdata')}؟", f"{B('JSON-LD')}. يوصي بها جوجل، وتوضع في كتلة واحدة منفصلة عن الكود الظاهر، وهي الأسهل في الصيانة."),
   ("لماذا لا تظهر النتائج المنسقة رغم أن السكيما صحيحة؟", "التأهل ليس ضمانًا. جوجل يقرر في كل بحث وكل صفحة إن كان سيعرض النتيجة المنسقة، وبعض الأنواع مقيدة، مثل نتائج الأسئلة الشائعة المحصورة في مواقع قليلة موثوقة."),
   ("هل أحتاج إضافة؟", "في ووردبريس وشوبيفاي تُخرج إضافة سيو جيدة أو القالب الأساسيات غالبًا. افحص ما تنتجه بأداة اختبار النتائج المنسقة، وتجنب أداتين تكتبان سكيما متداخلة."),
   ("هل تضر السكيما الخاطئة بالموقع؟", "السكيما التي تُضلل عن محتوى الصفحة، مثل التقييمات المزيفة، قد تجعل جوجل يتجاهلها أو يتخذ إجراءً يدويًا يحذف النتائج المنسقة. أما السكيما الدقيقة فلا ضرر منها."),
  ],
  "related": [("/ar/services/technical-seo/", "السيو التقني", "البيانات المنظمة والزحف والفهرسة"),
              ("/ar/services/geo/", "GEO (بحث الذكاء الاصطناعي)", "الكيانات والسكيما في إجابات الذكاء الاصطناعي"),
              ("/ar/audit/", "فحص مدفوع", "أخطاء السكيما ضمن أهم عشر مشاكل")],
  "read_next": 'البيانات المنظمة بند في كل فحص أجريه. صفحة <a href="/ar/services/technical-seo/">السيو التقني</a> تعرض باقي البنود، وصفحة <a href="/ar/services/geo/">GEO</a> تشرح كيف تساعد الكيانات في بحث الذكاء الاصطناعي.',
 },
}
