B = lambda t: f'<bdi dir="ltr">{t}</bdi>'
SPEC = {
 "slug": "404-error", "date": "2026-12-24", "date_en": "December 24, 2026", "date_ar": "24 ديسمبر 2026",
 "en": {
  "title": "404 Errors and 301 Redirects for SEO | Ahmed Abd-Elmawgoud",
  "desc": "What a 404 error means for SEO, when to leave it, when to redirect it with a 301, when to use 410, and how to find and fix 404s in Search Console.",
  "og_title": "404 errors and 301 redirects: fix them without losing rankings",
  "og_desc": "Not every 404 is a problem. Which ones to leave, which to redirect, and how to find the ones that cost you clicks.",
  "card": ("404 errors and 301 redirects:", "fix them without losing rankings"),
  "pill": "Technical SEO",
  "card_desc": "Which 404s to leave alone, which to redirect with a 301, when 410 is the right answer, and how to find the 404s that are costing clicks.",
  "crumb": "404 errors",
  "h1": "404 errors and 301 redirects: fix them without losing rankings",
  "lede": "A 404 means the server says the page does not exist. That is normal for pages that never existed and harmful for pages that had links, traffic or sales. The work is telling the two apart.",
  "answer": "Leave 404s for URLs that never had value. Redirect with a 301 when a page moved or has a close replacement. Return 410 when a page is gone for good with no replacement. Never redirect every 404 to the homepage: Google treats that as a soft 404. Find the ones worth fixing in Search Console's Pages report and in your own internal links.",
  "about": ["HTTP 404", "301 redirect", "technical SEO"],
  "body": """
        <h2 id="what">What a 404 actually tells Google</h2>
        <p>Every page request returns a status code. 200 means the page exists, 301 means it moved permanently, 404 means not found, and 410 means gone. When Google meets a 404 it does not punish the site. It simply drops that URL from the index after a while and crawls it less often.</p>
        <p>So a 404 is only a problem when the URL was worth something: it ranked, it had backlinks, it was linked from your own menu or articles, or customers had it bookmarked. In those cases the 404 throws that value away.</p>

        <h2 id="decide">Leave it, redirect it, or mark it gone</h2>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>Situation</th><th>Right response</th><th>Why</th></tr></thead>
            <tbody>
              <tr><td class="client">URL never existed (typos, bots, old spam links)</td><td>404</td><td>Nothing to preserve. Redirecting junk only creates noise.</td></tr>
              <tr><td class="client">Page moved to a new URL</td><td>301 to the new URL</td><td>Passes signals and keeps visitors on the same content.</td></tr>
              <tr><td class="client">Product discontinued, close substitute exists</td><td>301 to the substitute or its category</td><td>The visitor's intent can still be served.</td></tr>
              <tr><td class="client">Page removed for good, no replacement</td><td>410, or 404</td><td>410 says "gone on purpose" and tends to drop from the index a little faster.</td></tr>
              <tr><td class="client">Temporary out of stock</td><td>Keep the page at 200</td><td>Say it is out of stock and link to alternatives. Do not 404 it.</td></tr>
            </tbody>
          </table>
        </div>

        <h2 id="soft">The soft 404 trap</h2>
        <p>A soft 404 is a page that says "not found" or is nearly empty but returns 200, or a dead URL redirected to an unrelated page such as the homepage. Google detects these and reports them as "Soft 404" in Search Console. They waste crawl effort and pass nothing.</p>
        <p>The common cause is a plugin or a rule that sends every missing URL to the homepage. Remove it. A missing page should either return a real 404 or redirect to a page that genuinely replaces it.</p>

        <h2 id="find">How to find the 404s that matter</h2>
        <ol>
          <li><strong>Search Console, Pages report, "Not found (404)".</strong> Open the list and sort by what you recognise. Old product and article URLs are the ones to act on.</li>
          <li><strong>Check backlinks.</strong> In any backlink tool, filter target pages by status 404. A dead page with links from other sites is the highest-value fix.</li>
          <li><strong>Crawl your own site.</strong> A crawler such as Screaming Frog lists every internal link pointing at a 404. Fix the link at the source, not just with a redirect.</li>
          <li><strong>Read your analytics.</strong> Landing pages with the 404 template's title tell you which broken URLs visitors actually arrive on.</li>
        </ol>

        <aside class="inbody"><p class="inbody-h">Related, inside the site</p><ul>
<li><a href="/services/technical-seo/">Technical SEO<span>Crawling, indexing and redirects</span></a></li>
<li><a href="/articles/sitemap/">Sitemap not working<span>Dead URLs inside the sitemap</span></a></li>
</ul></aside>

        <h2 id="redirects">Doing 301s properly</h2>
        <ul>
          <li><strong>One hop.</strong> Old URL straight to the final URL. Chains of three or four redirects slow crawling and leak signals.</li>
          <li><strong>Page to equivalent page.</strong> A redirect to an unrelated page is treated like a soft 404.</li>
          <li><strong>Update internal links too.</strong> Redirects are for outside links and bookmarks. Your own menus, articles and sitemap should point to the final URL directly.</li>
          <li><strong>Keep them.</strong> Leave important redirects in place for at least a year, and longer for pages with strong backlinks.</li>
          <li><strong>Migrations need a map.</strong> When URLs change across a whole site, map every old URL to its new one before launch. Most traffic drops after a redesign come from a missing redirect map.</li>
        </ul>

        <h2 id="page">A useful 404 page</h2>
        <p>Visitors will still hit 404s. A good 404 page returns the real 404 status, says clearly that the page is not there, and offers a search box, the main categories and a contact link. It should not auto-redirect after a few seconds.</p>

        <h2 id="platforms">Platform notes</h2>
        <ul>
          <li><strong>WordPress:</strong> use one redirect plugin, not several, and switch off any "redirect all 404s to home" option.</li>
          <li><strong>Shopify:</strong> URL redirects live under Navigation; Shopify can create them automatically when you change a product handle, if the box is ticked.</li>
          <li><strong>Salla and Zid:</strong> deleting a product leaves its URL as a 404, so redirect it to the category before deleting where the dashboard allows it.</li>
          <li><strong>Static sites:</strong> the host decides; GitHub Pages serves your 404.html with a 404 status but has no server-side redirects, so moved pages need a replacement page or a host that supports redirects.</li>
        </ul>
""",
  "faq": [
   ("Do 404 errors hurt my whole site's rankings?", "No. Google drops the missing URLs and moves on. The cost is only the value those specific URLs had: their rankings, backlinks and visitors."),
   ("Should I redirect all 404s to the homepage?", "No. Google treats a redirect to an unrelated page as a soft 404, so you gain nothing and confuse visitors. Redirect only to a page that genuinely replaces the old one."),
   ("Is 410 better than 404?", "For a page removed on purpose with no replacement, 410 states that clearly and may drop from the index slightly faster. In practice both work; the important decision is redirect or not."),
   ("How long should I keep a 301 redirect?", "At least a year for ordinary pages, and indefinitely for pages that still have backlinks pointing to the old URL."),
   ("Search Console shows thousands of 404s. Should I panic?", "Usually not. Most are junk URLs from bots or old links. Act on the ones that had traffic, backlinks or internal links, and ignore the rest."),
  ],
  "related": [("/services/technical-seo/", "Technical SEO", "Crawling, indexing and redirects"),
              ("/articles/product-pages-not-indexed/", "Pages not indexed", "When the page exists and Google still leaves it out"),
              ("/audit/", "Paid audit", "The ten problems that matter, in order")],
  "read_next": 'If you are planning a redesign or a platform move, the <a href="/services/technical-seo/">technical SEO page</a> covers how I build the redirect map, and the <a href="/audit/">paid audit</a> lists the broken URLs that are costing clicks today.',
 },
 "ar": {
  "title": "خطأ 404: ما معناه وكيف تصلحه دون أن تخسر ترتيبك | أحمد عبد الموجود",
  "desc": "ما يعنيه خطأ 404 للسيو، ومتى تتركه، ومتى تحوّله بتحويل 301، ومتى تستخدم 410، وكيف تجد صفحات 404 وتصلحها في Search Console.",
  "og_title": "خطأ 404: ما معناه وكيف تصلحه دون أن تخسر ترتيبك",
  "og_desc": "ليست كل صفحة 404 مشكلة. أيها تترك، وأيها تحوّل، وكيف تجد الصفحات التي تكلفك نقرات.",
  "card": ("خطأ 404 والتحويل 301:", "الإصلاح دون خسارة الترتيب"),
  "pill": "السيو التقني",
  "card_desc": "أي صفحات 404 تتركها، وأيها تحوّلها بتحويل 301، ومتى يكون 410 هو الصحيح، وكيف تجد الصفحات المعطلة التي تكلفك نقرات.",
  "crumb": "خطأ 404",
  "h1": f"خطأ {B('404')}: ما معناه وكيف تصلحه دون أن تخسر ترتيبك",
  "lede": f"خطأ {B('404')} يعني أن الخادم يقول إن الصفحة غير موجودة. هذا طبيعي لروابط لم توجد أصلًا، وضار لصفحات كانت لها روابط أو زيارات أو مبيعات. العمل الحقيقي هو التمييز بين الحالتين.",
  "answer": f"اترك {B('404')} للروابط التي لم تكن لها قيمة. حوّل بتحويل {B('301')} حين تنتقل الصفحة أو يوجد بديل قريب منها. أرجع {B('410')} حين تُحذف الصفحة نهائيًا دون بديل. ولا تحوّل كل صفحات {B('404')} إلى الصفحة الرئيسية، لأن جوجل يعدّ ذلك «{B('404')} ناعمًا». وابحث عن الصفحات التي تستحق الإصلاح في تقرير الصفحات في {B('Search Console')} وفي روابطك الداخلية.",
  "about": ["خطأ 404", "تحويل 301", "السيو التقني"],
  "body": f"""
        <h2 id="what" dir="rtl">ماذا يقول خطأ {B('404')} لجوجل فعلًا</h2>
        <p dir="rtl">كل طلب صفحة يعيد رمز حالة: {B('200')} تعني أن الصفحة موجودة، و{B('301')} أنها انتقلت نهائيًا، و{B('404')} أنها غير موجودة، و{B('410')} أنها حُذفت. حين يجد جوجل {B('404')} فهو لا يعاقب الموقع، بل يُسقط الرابط من الفهرس بعد مدة ويقلل زحفه إليه.</p>
        <p dir="rtl">لذلك لا تكون صفحة {B('404')} مشكلة إلا إذا كان للرابط قيمة: كان يظهر في البحث، أو عليه روابط من مواقع أخرى، أو يربط إليه موقعك من القائمة والمقالات، أو يحفظه العملاء. في هذه الحالات تضيّع الصفحة المعطلة تلك القيمة.</p>

        <h2 id="decide" dir="rtl">اتركه، أو حوّله، أو أعلن أنه حُذف</h2>
        <div class="ex-scroll">
          <table class="ex-table">
            <thead><tr><th>الحالة</th><th>الاستجابة الصحيحة</th><th>السبب</th></tr></thead>
            <tbody>
              <tr><td class="client">رابط لم يوجد أصلًا (أخطاء كتابة، روبوتات، روابط قديمة عشوائية)</td><td>{B('404')}</td><td>لا شيء يُحفظ، وتحويل الروابط العشوائية يصنع ضوضاء فقط.</td></tr>
              <tr><td class="client">الصفحة انتقلت إلى رابط جديد</td><td>{B('301')} إلى الرابط الجديد</td><td>ينقل الإشارات ويُبقي الزائر على المحتوى نفسه.</td></tr>
              <tr><td class="client">منتج توقف وله بديل قريب</td><td>{B('301')} إلى البديل أو إلى تصنيفه</td><td>ما زال يمكن تلبية نية الزائر.</td></tr>
              <tr><td class="client">صفحة حُذفت نهائيًا بلا بديل</td><td>{B('410')} أو {B('404')}</td><td>{B('410')} يقول «حُذفت عمدًا»، ويخرج من الفهرس أسرع قليلًا عادة.</td></tr>
              <tr><td class="client">منتج نفد مؤقتًا</td><td>أبقِ الصفحة {B('200')}</td><td>اكتب أنه غير متوفر واربط ببدائل، ولا تجعلها {B('404')}.</td></tr>
            </tbody>
          </table>
        </div>

        <h2 id="soft" dir="rtl">فخ «{B('404')} الناعم»</h2>
        <p dir="rtl">الـ{B('404')} الناعم صفحة تقول «غير موجودة» أو تكاد تكون فارغة لكنها تعيد {B('200')}، أو رابط ميت محوّل إلى صفحة لا علاقة لها به مثل الصفحة الرئيسية. يكتشفها جوجل ويعرضها في {B('Search Console')} باسم {B('Soft 404')}، وهي تهدر الزحف ولا تنقل شيئًا.</p>
        <p dir="rtl">السبب المعتاد إضافة أو قاعدة ترسل كل رابط مفقود إلى الصفحة الرئيسية. احذفها. الصفحة المفقودة إما أن تعيد {B('404')} حقيقيًا، وإما أن تتحول إلى صفحة تحل محلها فعلًا.</p>

        <h2 id="find" dir="rtl">كيف تجد صفحات {B('404')} التي تستحق الإصلاح</h2>
        <ol>
          <li dir="rtl"><strong>تقرير الصفحات في {B('Search Console')}، بند «لم يتم العثور عليها ({B('404')})».</strong> افتح القائمة وابدأ بما تعرفه: روابط المنتجات والمقالات القديمة هي التي تستحق العمل.</li>
          <li dir="rtl"><strong>افحص الروابط الخارجية.</strong> في أي أداة باك لينك، صفِّ الصفحات المستهدفة بحالة {B('404')}. الصفحة الميتة التي تربط إليها مواقع أخرى أعلى إصلاح قيمة.</li>
          <li dir="rtl"><strong>ازحف موقعك بنفسك.</strong> أداة زحف مثل {B('Screaming Frog')} تعرض كل رابط داخلي يشير إلى {B('404')}. أصلح الرابط من مصدره لا بالتحويل فقط.</li>
          <li dir="rtl"><strong>اقرأ التحليلات.</strong> صفحات الهبوط التي تحمل عنوان قالب {B('404')} تخبرك أي الروابط المعطلة يصل إليها الزوار فعلًا.</li>
        </ol>

        <aside class="inbody"><p class="inbody-h" dir="rtl">ذو صلة داخل الموقع</p><ul>
<li dir="rtl"><a href="/ar/services/technical-seo/">السيو التقني<span>الزحف والفهرسة والتحويلات</span></a></li>
<li dir="rtl"><a href="/ar/articles/sitemap/">خريطة الموقع<span>الروابط الميتة داخل الخريطة</span></a></li>
</ul></aside>

        <h2 id="redirects" dir="rtl">تحويل {B('301')} بالطريقة الصحيحة</h2>
        <ul>
          <li dir="rtl"><strong>قفزة واحدة.</strong> من الرابط القديم إلى الرابط النهائي مباشرة. سلاسل من ثلاثة أو أربعة تحويلات تبطئ الزحف وتُفقد الإشارات.</li>
          <li dir="rtl"><strong>من صفحة إلى ما يعادلها.</strong> التحويل إلى صفحة لا علاقة لها يُعامل معاملة الـ{B('404')} الناعم.</li>
          <li dir="rtl"><strong>حدّث الروابط الداخلية أيضًا.</strong> التحويلات للروابط الخارجية والمفضلة، أما قوائمك ومقالاتك وخريطة الموقع فتشير إلى الرابط النهائي مباشرة.</li>
          <li dir="rtl"><strong>أبقِها مدة كافية.</strong> سنة على الأقل للصفحات المهمة، ومدة أطول للصفحات التي لها روابط خارجية قوية.</li>
          <li dir="rtl"><strong>نقل الموقع يحتاج خريطة تحويلات.</strong> حين تتغير الروابط في الموقع كله، اربط كل رابط قديم بالجديد قبل الإطلاق. أغلب انخفاضات الزيارات بعد إعادة التصميم سببها خريطة تحويلات ناقصة.</li>
        </ul>

        <h2 id="page" dir="rtl">صفحة {B('404')} مفيدة</h2>
        <p dir="rtl">سيصل الزوار إلى صفحات معطلة مهما فعلت. صفحة {B('404')} الجيدة تعيد رمز {B('404')} الحقيقي، وتقول بوضوح إن الصفحة غير موجودة، وتعرض مربع بحث والتصنيفات الرئيسية ورابط تواصل، ولا تحوّل الزائر تلقائيًا بعد ثوانٍ.</p>

        <h2 id="platforms" dir="rtl">ملاحظات حسب المنصة</h2>
        <ul>
          <li dir="rtl"><strong>ووردبريس:</strong> استخدم إضافة تحويلات واحدة لا عدة إضافات، وأوقف أي خيار يحوّل كل صفحات {B('404')} إلى الرئيسية.</li>
          <li dir="rtl"><strong>شوبيفاي:</strong> التحويلات في قسم التنقل، ويمكن أن ينشئها تلقائيًا حين تغيّر رابط المنتج إذا فعّلت الخيار.</li>
          <li dir="rtl"><strong>سلة وزد:</strong> حذف المنتج يترك رابطه {B('404')}، فحوّله إلى التصنيف قبل الحذف حيث تسمح لوحة التحكم.</li>
          <li dir="rtl"><strong>المواقع الثابتة:</strong> الاستضافة هي التي تقرر. {B('GitHub Pages')} مثلًا تعرض ملف {B('404.html')} برمز {B('404')}، لكنها لا تدعم التحويلات من الخادم.</li>
        </ul>
""",
  "faq": [
   (f"هل تضر صفحات {B('404')} ترتيب الموقع كله؟", "لا. جوجل يُسقط الروابط المفقودة ويكمل. الخسارة هي قيمة تلك الروابط بعينها فقط: ترتيبها وروابطها الخارجية وزوارها."),
   (f"هل أحوّل كل صفحات {B('404')} إلى الصفحة الرئيسية؟", f"لا. جوجل يعدّ التحويل إلى صفحة لا علاقة لها {B('404')} ناعمًا، فلا تكسب شيئًا وتربك الزائر. حوّل فقط إلى صفحة تحل محل القديمة فعلًا."),
   (f"هل {B('410')} أفضل من {B('404')}؟", f"للصفحة المحذوفة عمدًا دون بديل، يقول {B('410')} ذلك بوضوح وقد يخرج من الفهرس أسرع قليلًا. عمليًا كلاهما يعمل، والقرار المهم هو: أحوّل أم لا."),
   (f"كم مدة إبقاء تحويل {B('301')}؟", "سنة على الأقل للصفحات العادية، ودون حد للصفحات التي ما زالت تصلها روابط خارجية على الرابط القديم."),
   (f"{B('Search Console')} يعرض آلاف صفحات {B('404')}، هل هذه كارثة؟", "غالبًا لا. أكثرها روابط عشوائية من روبوتات أو روابط قديمة. اعمل على الصفحات التي كانت لها زيارات أو روابط خارجية أو داخلية، وتجاهل الباقي."),
  ],
  "related": [("/ar/services/technical-seo/", "السيو التقني", "الزحف والفهرسة والتحويلات"),
              ("/ar/articles/product-pages-not-indexed/", "صفحات غير مفهرسة", "حين توجد الصفحة ويتركها جوجل خارج الفهرس"),
              ("/ar/audit/", "فحص مدفوع", "أهم عشر مشاكل مرتبة بالأولوية")],
  "read_next": 'إذا كنت تخطط لإعادة تصميم أو نقل المنصة، فصفحة <a href="/ar/services/technical-seo/">السيو التقني</a> تشرح كيف أبني خريطة التحويلات، و<a href="/ar/audit/">الفحص المدفوع</a> يحدد الروابط المعطلة التي تكلفك نقرات اليوم.',
 },
}
