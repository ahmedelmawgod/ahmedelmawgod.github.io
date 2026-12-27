# Salla and Zid store study: ready-to-insert text for planned articles

Data collected on 26 December 2026. Only totals are published; per-store data is kept privately and no store is named.

## Method (for every insert)

- **Frame:** store addresses found in Common Crawl. Zid: 149 store domains found through Zid's login links in crawl CC-MAIN-2026-47 (November 2026). Salla: 868 store addresses on `salla.sa/<store>` from crawls CC-MAIN-2026-34, -39, -43 and -47.
- **Checked:** 1,017 addresses. **Live stores with products: 209** (75 Salla, 134 Zid). Left out: 410 closed Salla stores, 328 with no products, 41 gone (404/410), 15 Salla developer demo stores, 11 not on the platform, 3 unreachable.
- **Per store:** the home page, robots.txt, the sitemap, one product and one category linked from the home page (random pick), the category with `?sort=price_asc`, and a made-up address for the 404 test. Public pages only, robots.txt respected, at least 2 seconds between requests to one host, generic user agent.
- **Limits:** one product and one category per store, so the figures describe a typical page, not every page. Zid stores in the frame all use their own domain; 52 of the 75 Salla stores do. Stores that Common Crawl found are not a random sample of all stores. Product description length is reported for Salla only, because Zid's structured data carries a shortened description. Main product photo alt is reported for Zid only, because Salla themes load the photo with JavaScript (found in only 18 Salla stores).
- **No store is named** anywhere.

Short method line to put under each table:

- EN: `<p class="note" style="font-size:14px;color:#5B6675">Source: Ahmed Abd-Elmawgoud's check of the public pages of 209 live Salla and Zid stores (75 Salla, 134 Zid) on 26 December 2026, chosen from store addresses in Common Crawl. One home, product and category page per store. No store is named.</p>`
- AR: `<p class="note" dir="rtl" style="font-size:14px;color:#5B6675">المصدر: فحص أجراه أحمد عبد الموجود للصفحات العامة لـ <bdi dir="ltr">209</bdi> متاجر نشطة على سلة وزد (<bdi dir="ltr">75</bdi> على سلة و<bdi dir="ltr">134</bdi> على زد) في 26 ديسمبر 2026، اختيرت من عناوين المتاجر في أرشيف <bdi dir="ltr">Common Crawl</bdi>. صفحة رئيسية وصفحة منتج وصفحة قسم من كل متجر، دون ذكر أسماء المتاجر.</p>`

Below, `{NOTE_EN}` and `{NOTE_AR}` mean that line.

---

## 1. google-indexing (A19, spec 13). At the end of section `reasons`

**EN**
```html
<h3 id="store-data">What we found in 209 Salla and Zid stores</h3>
<p>The technical basics of indexing were almost always in place:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Check</th><th scope="col">Stores</th></tr></thead>
  <tbody>
    <tr><th scope="row">robots.txt names the sitemap (own domain)</th><td>184 of 186 (99%)</td></tr>
    <tr><th scope="row">Sitemap opens and lists pages (own domain)</th><td>181 of 186 (97%)</td></tr>
    <tr><th scope="row">A missing page returns a real 404</th><td>209 of 209 (100%)</td></tr>
    <tr><th scope="row">Home page blocked with noindex</th><td>0 of 209</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>So when a product on Salla or Zid is not indexed, look first at the page itself: a thin or copied description, or a duplicate of another product.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">ماذا وجدنا في 209 متاجر على سلة وزد؟</h3>
<p dir="rtl">الأساسيات التقنية للأرشفة كانت موجودة في كل المتاجر تقريبًا:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">الفحص</th><th dir="rtl" scope="col">المتاجر</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row" style="white-space:normal">ملف <bdi dir="ltr">robots.txt</bdi> يذكر خريطة الموقع (نطاق خاص)</th><td dir="rtl"><bdi dir="ltr">184</bdi> من <bdi dir="ltr">186</bdi> (<bdi dir="ltr">99%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">خريطة الموقع تفتح وفيها صفحات (نطاق خاص)</th><td dir="rtl"><bdi dir="ltr">181</bdi> من <bdi dir="ltr">186</bdi> (<bdi dir="ltr">97%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">الصفحة غير الموجودة تُرجع <bdi dir="ltr">404</bdi> حقيقيًا</th><td dir="rtl"><bdi dir="ltr">209</bdi> من <bdi dir="ltr">209</bdi> (<bdi dir="ltr">100%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">الصفحة الرئيسية محجوبة بـ <bdi dir="ltr">noindex</bdi></th><td dir="rtl"><bdi dir="ltr">0</bdi> من <bdi dir="ltr">209</bdi></td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">فإذا لم يُؤرشف منتج على سلة أو زد، فابدأ بالصفحة نفسها: وصف قصير أو منسوخ، أو صفحة تكرر منتجًا آخر.</p>
```

---

## 2. canonical-tag (A21, spec 22). Replace the "Salla and Zid" bullet in section `platforms`, then add the box after the list

**EN**
```html
<li><strong>Salla and Zid:</strong> the platform sets canonicals, and in our check it handled sorting well. The risk is in links that do not match the canonical.</li>
```
```html
<h3 id="store-data">What we found in Salla and Zid stores</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Check</th><th scope="col">Result</th></tr></thead>
  <tbody>
    <tr><th scope="row">A sorted category address points its canonical to the clean category</th><td>177 of 177 stores (100%)</td></tr>
    <tr><th scope="row">Salla: the home page links a product at a short address (/-/p…) that opens with 200 and a different canonical</th><td>27 of 69 Salla stores (39%)</td></tr>
    <tr><th scope="row">Salla: the product canonical carries <code>?lang=ar</code></th><td>13 of 70 (19%)</td></tr>
    <tr><th scope="row">Zid: product link and canonical differ</th><td>1 of 132</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>A canonical that disagrees with your own links is a weaker hint. On Salla, open a product from the home page, compare the address bar with the canonical in the source, and ask the theme developer or support to link the canonical address.</p>
```

**AR**
```html
<li dir="rtl"><strong>سلة وزد:</strong> تضبط المنصة الوسم، وفي فحصنا تعاملت جيدًا مع روابط الترتيب. الخطر في الروابط التي لا تطابق الكانونيكال.</li>
```
```html
<h3 id="store-data" dir="rtl">ماذا وجدنا في متاجر سلة وزد؟</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">الفحص</th><th dir="rtl" scope="col">النتيجة</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row" style="white-space:normal">رابط القسم بعد الترتيب يشير بالكانونيكال إلى القسم النظيف</th><td dir="rtl"><bdi dir="ltr">177</bdi> من <bdi dir="ltr">177</bdi> متجرًا (<bdi dir="ltr">100%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">سلة: الصفحة الرئيسية تربط المنتج برابط مختصر (<bdi dir="ltr">/-/p…</bdi>) يفتح بحالة <bdi dir="ltr">200</bdi> وكانونيكال مختلف</th><td dir="rtl"><bdi dir="ltr">27</bdi> من <bdi dir="ltr">69</bdi> متجرًا على سلة (<bdi dir="ltr">39%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">سلة: كانونيكال المنتج يحمل <code dir="ltr">?lang=ar</code></th><td dir="rtl"><bdi dir="ltr">13</bdi> من <bdi dir="ltr">70</bdi> (<bdi dir="ltr">19%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">زد: رابط المنتج يختلف عن الكانونيكال</th><td dir="rtl"><bdi dir="ltr">1</bdi> من <bdi dir="ltr">132</bdi></td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">الكانونيكال الذي تخالفه روابطك الداخلية تلميح أضعف. في سلة افتح منتجًا من الصفحة الرئيسية، وقارن الرابط في شريط العنوان بالكانونيكال في مصدر الصفحة، واطلب من مطور القالب أو الدعم أن تربط الصفحات بالرابط الأساسي.</p>
```

---

## 3. image-seo (A34, spec 31). At the end of section `alt`

**EN**
```html
<h3 id="store-data">Alt text in Saudi and Egyptian stores</h3>
<p>We looked at the main product photo on one product page in each of 126 Zid stores:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Main product photo</th><th scope="col">Stores</th></tr></thead>
  <tbody>
    <tr><th scope="row">Empty alt text</th><td>28 (22%)</td></tr>
    <tr><th scope="row">A file name or "None" as alt text</th><td>7 (6%)</td></tr>
    <tr><th scope="row">Product name followed by "photo 1"</th><td>27 (21%)</td></tr>
  </tbody>
</table></div>
<p>Across all 209 stores, 31% of the image tags on the pages we checked had no alt text, logos and icons included.</p>
{NOTE_EN}
<p>Most of these come from photos uploaded without an alt text, so the fix is in the product's image settings, one photo at a time, starting with the best sellers.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">النص البديل في المتاجر السعودية والمصرية</h3>
<p dir="rtl">فحصنا صورة المنتج الرئيسية في صفحة منتج واحدة من كل متجر في <bdi dir="ltr">126</bdi> متجرًا على زد:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">صورة المنتج الرئيسية</th><th dir="rtl" scope="col">المتاجر</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row" style="white-space:normal">بلا نص بديل</th><td dir="rtl"><bdi dir="ltr">28</bdi> (<bdi dir="ltr">22%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">اسم ملف أو كلمة <bdi dir="ltr">None</bdi> بدل النص البديل</th><td dir="rtl"><bdi dir="ltr">7</bdi> (<bdi dir="ltr">6%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">اسم المنتج متبوعًا بـ «صورة 1»</th><td dir="rtl"><bdi dir="ltr">27</bdi> (<bdi dir="ltr">21%</bdi>)</td></tr>
  </tbody>
</table></div>
<p dir="rtl">وفي المتاجر الـ <bdi dir="ltr">209</bdi> كلها، كان <bdi dir="ltr">31%</bdi> من وسوم الصور في الصفحات التي فحصناها بلا نص بديل، بما فيها الشعارات والأيقونات.</p>
{NOTE_AR}
<p dir="rtl">ومعظم ذلك من صور رُفعت دون نص بديل، فالإصلاح في إعدادات صور المنتج، صورة صورة، بدءًا بالمنتجات الأكثر مبيعًا.</p>
```

---

## 4. product-description (B26, spec 62). At the end of section `seo`

**EN**
```html
<h3 id="store-data">How long are product descriptions on Salla?</h3>
<p>We measured the description of one product, picked at random from those linked on the home page, in each of 68 Salla stores:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Description length</th><th scope="col">Stores</th></tr></thead>
  <tbody>
    <tr><th scope="row">Empty</th><td>6 (9%)</td></tr>
    <tr><th scope="row">Under 20 words</th><td>13 (19%)</td></tr>
    <tr><th scope="row">Under 50 words</th><td>31 (46%)</td></tr>
    <tr><th scope="row">150 words or more</th><td>27 (40%)</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>Nearly half the stores gave a product fewer than 50 words, which is rarely enough to answer the buyer's questions about size, material and use.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">كم يبلغ طول وصف المنتج في متاجر سلة؟</h3>
<p dir="rtl">قسنا وصف منتج واحد، اخترناه عشوائيًا من المنتجات المرتبطة في الصفحة الرئيسية، في كل متجر من <bdi dir="ltr">68</bdi> متجرًا على سلة:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">طول الوصف</th><th dir="rtl" scope="col">المتاجر</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row">فارغ</th><td dir="rtl"><bdi dir="ltr">6</bdi> (<bdi dir="ltr">9%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">أقل من <bdi dir="ltr">20</bdi> كلمة</th><td dir="rtl"><bdi dir="ltr">13</bdi> (<bdi dir="ltr">19%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">أقل من <bdi dir="ltr">50</bdi> كلمة</th><td dir="rtl"><bdi dir="ltr">31</bdi> (<bdi dir="ltr">46%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row"><bdi dir="ltr">150</bdi> كلمة أو أكثر</th><td dir="rtl"><bdi dir="ltr">27</bdi> (<bdi dir="ltr">40%</bdi>)</td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">قرابة نصف المتاجر كتبت للمنتج أقل من <bdi dir="ltr">50</bdi> كلمة، وهذا نادرًا ما يكفي للإجابة عن أسئلة المشتري عن المقاس والخامة والاستخدام.</p>
```

---

## 5. category-pages (B33, spec 77). At the end of section `platforms`

**EN**
```html
<h3 id="store-data">What we found in Salla and Zid categories</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Check</th><th scope="col">Result</th></tr></thead>
  <tbody>
    <tr><th scope="row">Zid: page title is only the category name, the same as the H1</th><td>89 of 118 (75%)</td></tr>
    <tr><th scope="row">The category linked from the home page opens through a redirect</th><td>37 of 182 (20%)</td></tr>
    <tr><th scope="row">Category has a meta description (often filled in by the platform)</th><td>182 of 182 (100%)</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>Three in four Zid categories kept the default title. Writing a search title such as "Women's abayas | Store name" is the quickest gain on these pages.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">ماذا وجدنا في أقسام متاجر سلة وزد؟</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">الفحص</th><th dir="rtl" scope="col">النتيجة</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row" style="white-space:normal">زد: عنوان الصفحة هو اسم القسم فقط، مثل <bdi dir="ltr">H1</bdi></th><td dir="rtl"><bdi dir="ltr">89</bdi> من <bdi dir="ltr">118</bdi> (<bdi dir="ltr">75%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">رابط القسم في الصفحة الرئيسية يمر بتحويل</th><td dir="rtl"><bdi dir="ltr">37</bdi> من <bdi dir="ltr">182</bdi> (<bdi dir="ltr">20%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">للقسم وصف ميتا (تملؤه المنصة غالبًا)</th><td dir="rtl"><bdi dir="ltr">182</bdi> من <bdi dir="ltr">182</bdi> (<bdi dir="ltr">100%</bdi>)</td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">ثلاثة من كل أربعة أقسام على زد تركت العنوان الافتراضي. كتابة عنوان للبحث مثل «عبايات نسائية | اسم المتجر» أسرع مكسب في هذه الصفحات.</p>
```

---

## 6. url-structure (B47, spec 90). At the end of section `arabic`

**EN**
```html
<h3 id="store-data">What Salla and Zid stores actually use</h3>
<p>The product address in the canonical tag of 201 stores:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Product address</th><th scope="col">Salla (69)</th><th scope="col">Zid (132)</th><th scope="col">All</th></tr></thead>
  <tbody>
    <tr><th scope="row">Arabic words</th><td>47 (68%)</td><td>93 (70%)</td><td>140 (70%)</td></tr>
    <tr><th scope="row">English words</th><td>14 (20%)</td><td>39 (30%)</td><td>53 (26%)</td></tr>
    <tr><th scope="row">No words, only the ID</th><td>8 (12%)</td><td>0</td><td>8 (4%)</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>Seven in ten stores use Arabic addresses, usually built from the Arabic product name. That is fine for search; just check how the link looks before you paste it into an advert.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">ماذا تستخدم متاجر سلة وزد فعلًا؟</h3>
<p dir="rtl">رابط المنتج في وسم الكانونيكال في <bdi dir="ltr">201</bdi> متجر:</p>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">رابط المنتج</th><th dir="rtl" scope="col">سلة (<bdi dir="ltr">69</bdi>)</th><th dir="rtl" scope="col">زد (<bdi dir="ltr">132</bdi>)</th><th dir="rtl" scope="col">الكل</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row">كلمات عربية</th><td dir="rtl"><bdi dir="ltr">47</bdi> (<bdi dir="ltr">68%</bdi>)</td><td dir="rtl"><bdi dir="ltr">93</bdi> (<bdi dir="ltr">70%</bdi>)</td><td dir="rtl"><bdi dir="ltr">140</bdi> (<bdi dir="ltr">70%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">كلمات إنجليزية</th><td dir="rtl"><bdi dir="ltr">14</bdi> (<bdi dir="ltr">20%</bdi>)</td><td dir="rtl"><bdi dir="ltr">39</bdi> (<bdi dir="ltr">30%</bdi>)</td><td dir="rtl"><bdi dir="ltr">53</bdi> (<bdi dir="ltr">26%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">بلا كلمات، رقم فقط</th><td dir="rtl"><bdi dir="ltr">8</bdi> (<bdi dir="ltr">12%</bdi>)</td><td dir="rtl"><bdi dir="ltr">0</bdi></td><td dir="rtl"><bdi dir="ltr">8</bdi> (<bdi dir="ltr">4%</bdi>)</td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">سبعة من كل عشرة متاجر تستخدم روابط عربية، تُبنى غالبًا من اسم المنتج العربي. لا مشكلة في ذلك للبحث، لكن انظر إلى شكل الرابط قبل أن تضعه في إعلان.</p>
```

---

## 7. out-of-stock-products (B45, spec 92). At the end of section `schema`

**EN**
```html
<p><strong>From our check of 209 Salla and Zid stores:</strong> 32 of 200 randomly picked product pages (16%) were out of stock. All 32 still opened with status 200, were not blocked from indexing, and were marked <code>OutOfStock</code> in their structured data. The platforms handle this well, so the mistake to avoid is deleting the product.</p>
{NOTE_EN}
```

**AR**
```html
<p dir="rtl"><strong>من فحصنا لـ <bdi dir="ltr">209</bdi> متاجر على سلة وزد:</strong> كانت <bdi dir="ltr">32</bdi> من <bdi dir="ltr">200</bdi> صفحة منتج اخترناها عشوائيًا (<bdi dir="ltr">16%</bdi>) نافدة. وكلها ظلت تفتح بحالة <bdi dir="ltr">200</bdi>، غير محجوبة عن الأرشفة، ومعلَّمة <code dir="ltr">OutOfStock</code> في بياناتها المنظمة. المنصتان تتعاملان مع ذلك جيدًا، فالخطأ الذي يجب تجنبه هو حذف المنتج.</p>
{NOTE_AR}
```

---

## 8. faceted-navigation (B46, spec 89). Under the "Salla and Zid" bullet in section `platforms`

**EN**
```html
<p><strong>From our check of Salla and Zid stores:</strong> when we added a sort parameter to a category address, all 177 stores we could test pointed the canonical back to the clean category. Only 5 of 182 blocked sorting in robots.txt. So on these platforms the canonical does the work for sorting. We tested sorting only; check your filter addresses the same way.</p>
{NOTE_EN}
```

**AR**
```html
<p dir="rtl"><strong>من فحصنا لمتاجر سلة وزد:</strong> حين أضفنا معامل الترتيب إلى رابط قسم، أشار الكانونيكال إلى القسم النظيف في المتاجر الـ <bdi dir="ltr">177</bdi> التي أمكن اختبارها كلها، ولم يحجب الترتيب في <bdi dir="ltr">robots.txt</bdi> إلا <bdi dir="ltr">5</bdi> من <bdi dir="ltr">182</bdi>. أي أن الكانونيكال يؤدي المهمة في الترتيب على هاتين المنصتين. اختبرنا الترتيب فقط، فافحص روابط الفلاتر في متجرك بالطريقة نفسها.</p>
{NOTE_AR}
```

---

## 9. google-shopping (B13, spec 50). At the end of section `page`

**EN**
```html
<h3 id="store-data">Product markup on Salla and Zid</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">On the product page</th><th scope="col">Salla</th><th scope="col">Zid</th></tr></thead>
  <tbody>
    <tr><th scope="row">Product structured data</th><td>68 of 70 (97%)</td><td>132 of 132 (100%)</td></tr>
    <tr><th scope="row">Price in the markup</th><td>65 of 68 (96%)</td><td>132 of 132 (100%)</td></tr>
    <tr><th scope="row">Brand in the markup</th><td>16 of 68 (24%)</td><td>96 of 132 (73%)</td></tr>
    <tr><th scope="row">Rating in the markup</th><td>18 of 68 (26%)</td><td>11 of 132 (8%)</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>The platform supplies the markup; the store has to fill the fields. Brand is the one most often left empty, especially on Salla.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">بيانات المنتج المنظمة في سلة وزد</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">في صفحة المنتج</th><th dir="rtl" scope="col">سلة</th><th dir="rtl" scope="col">زد</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row">بيانات <bdi dir="ltr">Product</bdi> المنظمة</th><td dir="rtl"><bdi dir="ltr">68</bdi> من <bdi dir="ltr">70</bdi> (<bdi dir="ltr">97%</bdi>)</td><td dir="rtl"><bdi dir="ltr">132</bdi> من <bdi dir="ltr">132</bdi> (<bdi dir="ltr">100%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">السعر</th><td dir="rtl"><bdi dir="ltr">65</bdi> من <bdi dir="ltr">68</bdi> (<bdi dir="ltr">96%</bdi>)</td><td dir="rtl"><bdi dir="ltr">132</bdi> من <bdi dir="ltr">132</bdi> (<bdi dir="ltr">100%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">العلامة التجارية</th><td dir="rtl"><bdi dir="ltr">16</bdi> من <bdi dir="ltr">68</bdi> (<bdi dir="ltr">24%</bdi>)</td><td dir="rtl"><bdi dir="ltr">96</bdi> من <bdi dir="ltr">132</bdi> (<bdi dir="ltr">73%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row">التقييم</th><td dir="rtl"><bdi dir="ltr">18</bdi> من <bdi dir="ltr">68</bdi> (<bdi dir="ltr">26%</bdi>)</td><td dir="rtl"><bdi dir="ltr">11</bdi> من <bdi dir="ltr">132</bdi> (<bdi dir="ltr">8%</bdi>)</td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">المنصة توفر البيانات المنظمة، وعلى المتجر أن يملأ الحقول. والعلامة التجارية أكثر حقل يُترك فارغًا، خصوصًا في سلة.</p>
```

---

## 10. start-online-store (B01, spec 46). At the end of section `launch`

**EN**
```html
<h3 id="store-data">Three settings most stores skip</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th scope="col">Home page</th><th scope="col">Stores</th></tr></thead>
  <tbody>
    <tr><th scope="row">Title is only the store name (3 words or fewer)</th><td>63 of 209 (30%)</td></tr>
    <tr><th scope="row">Zid: default "| Online Store" or "| متجر إلكتروني" left in the title</th><td>42 of 134 (31%)</td></tr>
    <tr><th scope="row">Meta description longer than 160 characters</th><td>68 of 209 (33%)</td></tr>
  </tbody>
</table></div>
{NOTE_EN}
<p>Before launch, write a home page title that says what you sell and where, such as "Arabic oud and perfumes in Riyadh | Store name", and a description of about 150 characters.</p>
```

**AR**
```html
<h3 id="store-data" dir="rtl">ثلاثة إعدادات تتجاهلها متاجر كثيرة</h3>
<div class="ex-scroll"><table class="stat-table" style="min-width:440px">
  <thead><tr><th dir="rtl" scope="col">الصفحة الرئيسية</th><th dir="rtl" scope="col">المتاجر</th></tr></thead>
  <tbody>
    <tr><th dir="rtl" scope="row" style="white-space:normal">العنوان هو اسم المتجر فقط (ثلاث كلمات أو أقل)</th><td dir="rtl"><bdi dir="ltr">63</bdi> من <bdi dir="ltr">209</bdi> (<bdi dir="ltr">30%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">زد: بقيت عبارة «| متجر إلكتروني» أو <bdi dir="ltr">| Online Store</bdi> الافتراضية في العنوان</th><td dir="rtl"><bdi dir="ltr">42</bdi> من <bdi dir="ltr">134</bdi> (<bdi dir="ltr">31%</bdi>)</td></tr>
    <tr><th dir="rtl" scope="row" style="white-space:normal">وصف الميتا أطول من <bdi dir="ltr">160</bdi> حرفًا</th><td dir="rtl"><bdi dir="ltr">68</bdi> من <bdi dir="ltr">209</bdi> (<bdi dir="ltr">33%</bdi>)</td></tr>
  </tbody>
</table></div>
{NOTE_AR}
<p dir="rtl">قبل الإطلاق، اكتب للصفحة الرئيسية عنوانًا يقول ماذا تبيع وأين، مثل «عود وعطور عربية في الرياض | اسم المتجر»، ووصفًا في حدود <bdi dir="ltr">150</bdi> حرفًا.</p>
```

---

## Notes for the article session

- Each insert is independent. Keep the source line under every table: it is what makes the figure citable.
- If two inserts land in one article's same `id`, rename `store-data` (for example `store-data-2`).
- Recheck nothing on publish day: these are fixed figures dated 26 Dec 2026. If an article is published after June 2027, say "in December 2026" in the lead sentence.
- Follow-up studies that this data can support later: hreflang on bilingual stores (all 178 stores with hreflang had x-default, but we did not test the targets), page weight and speed (needs a browser test), and duplicate product descriptions across stores.
