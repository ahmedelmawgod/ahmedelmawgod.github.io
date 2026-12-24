/* Free SEO tools. Everything runs in the browser; nothing typed here is sent anywhere. */
(function () {
  'use strict';
  var AR = document.documentElement.lang === 'ar';
  var T = function (en, ar) { return AR ? ar : en; };
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  function copyBtn(btn, getText) {
    if (!btn) return;
    btn.addEventListener('click', function () {
      var text = getText();
      var done = function () { var o = btn.textContent; btn.textContent = T('Copied', 'تم النسخ'); setTimeout(function () { btn.textContent = o; }, 1400); };
      if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(text).then(done, fallback); } else { fallback(); }
      function fallback() { var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); done(); } catch (e) {} document.body.removeChild(t); }
    });
  }
  function msgList(ul, items) {
    ul.innerHTML = items.map(function (m) { return '<li class="' + (m[0] || '') + '">' + m[1] + '</li>'; }).join('');
  }
  var num = function (n) { return AR ? Number(n).toLocaleString('ar-EG') : String(n); };

  /* ---------- 1. Google result preview ---------- */
  function serp() {
    var ti = $('sp-title'), de = $('sp-desc'), ur = $('sp-url'), nm = $('sp-name');
    if (!ti) return;
    var canvas = document.createElement('canvas'), ctx = canvas.getContext('2d');
    var width = function (text, px) { ctx.font = px + 'px Arial, Helvetica, sans-serif'; return Math.round(ctx.measureText(text).width); };
    var LIM = { title: 580, desc: 920, descMob: 680 };
    function cut(text, px, max) {
      if (width(text, px) <= max) return text;
      var lo = 0, hi = text.length;
      while (lo < hi) { var mid = (lo + hi + 1) >> 1; if (width(text.slice(0, mid) + ' ...', px) <= max) lo = mid; else hi = mid - 1; }
      return text.slice(0, lo).replace(/[\s,،.|:;\-–]+$/, '') + ' ...';
    }
    function meter(el, val, ok, max) {
      var pct = Math.min(100, Math.round(val / max * 100));
      el.style.width = pct + '%';
      el.className = val > max ? 'bad' : val < ok ? 'warn' : '';
    }
    function status(el, chars, px, max, minPx, kind) {
      var cls, txt;
      if (!chars) { cls = 'warn'; txt = T('Empty', 'فارغ'); }
      else if (px > max) { cls = 'bad'; txt = T('Too long: Google will cut it', 'أطول من اللازم: سيقصّه جوجل'); }
      else if (px < minPx) { cls = 'warn'; txt = kind === 't' ? T('Short: room for a benefit or brand', 'قصير: يتسع لميزة أو لاسم العلامة') : T('Short: add a concrete detail', 'قصير: أضف تفصيلًا محددًا'); }
      else { cls = 'ok'; txt = T('Good length', 'طول مناسب'); }
      el.innerHTML = '<b class="' + cls + '">' + txt + '</b> · ' + num(chars) + ' ' + T('characters', 'حرفًا') + ' · ' + num(px) + ' / ' + num(max) + ' ' + T('px', 'بكسل');
    }
    function render() {
      var mobile = $('sp-mobile').checked;
      var t = ti.value.trim(), d = de.value.trim(), u = ur.value.trim() || 'https://example.com/page/';
      var tpx = width(t, 20), dpx = width(d, 14), dmax = mobile ? LIM.descMob : LIM.desc;
      status($('sp-title-status'), t.length, tpx, LIM.title, 400, 't');
      status($('sp-desc-status'), d.length, dpx, dmax, mobile ? 400 : 600, 'd');
      meter($('sp-title-meter'), tpx, 400, LIM.title);
      meter($('sp-desc-meter'), dpx, mobile ? 400 : 600, dmax);
      var host = u, path = '';
      try { var p = new URL(/^https?:\/\//.test(u) ? u : 'https://' + u); host = p.hostname.replace(/^www\./, ''); path = decodeURI(p.pathname).replace(/\/$/, '').split('/').filter(Boolean).join(' › '); } catch (e) {}
      var box = $('sp-preview');
      box.className = 'serp' + (mobile ? ' mobile' : '');
      $('sp-p-name').textContent = nm.value.trim() || host;
      $('sp-p-url').textContent = 'https://' + host + (path ? ' › ' + path : '');
      $('sp-p-fav').textContent = (nm.value.trim() || host).charAt(0).toUpperCase();
      var pt = $('sp-p-title'), pd = $('sp-p-desc');
      pt.textContent = t ? cut(t, mobile ? 18 : 20, mobile ? 340 : LIM.title) : T('Your title appears here', 'سيظهر العنوان هنا');
      pd.textContent = d ? cut(d, 14, dmax) : T('Your description appears here.', 'سيظهر الوصف هنا.');
      var rtl = /[\u0600-\u06FF]/.test(t + d);
      pt.dir = pd.dir = rtl ? 'rtl' : 'ltr';
      box.querySelector('.serp-site').dir = rtl ? 'rtl' : 'ltr';
      var issues = [];
      if (t && d && t.toLowerCase() === d.toLowerCase()) issues.push(['bad', T('Title and description are identical.', 'العنوان والوصف متطابقان.')]);
      var words = t.toLowerCase().split(/[\s|,،:–\-]+/).filter(function (w) { return w.length > 3; });
      var seen = {}, dup = words.filter(function (w) { if (seen[w]) return true; seen[w] = 1; return false; });
      if (dup.length) issues.push(['', T('A word repeats in the title (' + esc(dup[0]) + '). Repetition often triggers a rewrite.', 'تتكرر كلمة في العنوان (' + esc(dup[0]) + '). التكرار يدفع جوجل غالبًا إلى إعادة كتابة العنوان.')]);
      if (/[A-Za-z]/.test(t) && /[\u0600-\u06FF]/.test(t) && /[\u0600-\u06FF][^|]*[A-Za-z]+[^|]*[\u0600-\u06FF]/.test(t)) issues.push(['', T('Latin words in the middle of an Arabic title can display out of order. Move them to the start or end.', 'الكلمات اللاتينية في منتصف عنوان عربي قد تظهر بترتيب خاطئ. انقلها إلى البداية أو النهاية.')]);
      if (t && t === t.toUpperCase() && /[A-Z]/.test(t)) issues.push(['', T('All capitals reads as shouting and is often rewritten.', 'الأحرف الكبيرة كلها تبدو صراخًا، وكثيرًا ما يعيد جوجل كتابتها.')]);
      msgList($('sp-msgs'), issues);
    }
    [ti, de, ur, nm, $('sp-mobile')].forEach(function (el) { el.addEventListener('input', render); el.addEventListener('change', render); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(render);
    render();
  }

  /* ---------- 2. robots.txt tester ---------- */
  function robots() {
    var src = $('rb-txt');
    if (!src) return;
    function parse(text) {
      var groups = [], cur = null, lastWasUA = false, sitemaps = [], lines = text.split(/\r?\n/);
      lines.forEach(function (raw, i) {
        var line = raw.replace(/#.*$/, '').trim();
        if (!line) return;
        var m = line.match(/^([A-Za-z-]+)\s*:\s*(.*)$/);
        if (!m) return;
        var key = m[1].toLowerCase(), val = m[2].trim();
        if (key === 'user-agent') {
          if (!cur || !lastWasUA) { cur = { agents: [], rules: [] }; groups.push(cur); }
          cur.agents.push(val.toLowerCase()); lastWasUA = true;
        } else if (key === 'allow' || key === 'disallow') {
          lastWasUA = false;
          if (cur) cur.rules.push({ type: key, path: val, line: i + 1, text: raw.trim() });
        } else if (key === 'sitemap') { sitemaps.push(val); }
        else { lastWasUA = false; }
      });
      return { groups: groups, sitemaps: sitemaps };
    }
    function toRegex(p) {
      var anchored = p.slice(-1) === '$';
      if (anchored) p = p.slice(0, -1);
      var r = p.split('*').map(function (s) { return s.replace(/[.+?^${}()|[\]\\]/g, '\\$&'); }).join('.*');
      return new RegExp('^' + r + (anchored ? '$' : ''));
    }
    function norm(path) {
      try { return encodeURI(decodeURI(path)); } catch (e) { return path; }
    }
    function test() {
      var parsed = parse(src.value), ua = ($('rb-ua').value === 'custom' ? $('rb-ua-custom').value : $('rb-ua').value).trim().toLowerCase() || '*';
      var raw = $('rb-url').value.trim() || '/';
      var path = raw;
      try { if (/^https?:\/\//i.test(raw)) { var u = new URL(raw); path = u.pathname + u.search; } } catch (e) {}
      if (path.charAt(0) !== '/') path = '/' + path;
      path = norm(path);
      // Google: the group with the most specific (longest) matching user-agent token; groups with the same token are merged; else '*'.
      var token = ua.split('/')[0];
      var best = '', rules = [];
      parsed.groups.forEach(function (g) { g.agents.forEach(function (a) { if (a !== '*' && token.indexOf(a) === 0 && a.length > best.length) best = a; }); });
      var key = best || '*';
      parsed.groups.forEach(function (g) { if (g.agents.indexOf(key) > -1) rules = rules.concat(g.rules); });
      var match = null;
      rules.forEach(function (r) {
        if (r.type === 'disallow' && r.path === '') return; // empty Disallow allows everything
        if (!r.path) return;
        if (toRegex(norm(r.path)).test(path)) {
          var len = r.path.replace(/\$$/, '').length;
          if (!match || len > match.len || (len === match.len && r.type === 'allow' && match.r.type === 'disallow')) match = { r: r, len: len };
        }
      });
      var allowed = !match || match.r.type === 'allow';
      var v = $('rb-verdict');
      v.className = 'verdict ' + (allowed ? 'allow' : 'block');
      v.textContent = allowed ? T('Allowed', 'مسموح بالزحف') : T('Blocked', 'محظور الزحف');
      var why;
      if (!parsed.groups.length) why = T('The file has no User-agent groups, so everything is allowed.', 'الملف لا يحوي أي مجموعة User-agent، لذا كل شيء مسموح.');
      else if (!rules.length && !best && !parsed.groups.some(function (g) { return g.agents.indexOf('*') > -1; })) why = T('No group applies to this crawler, so everything is allowed.', 'لا توجد مجموعة تنطبق على هذا الزاحف، لذا كل شيء مسموح.');
      else if (match) why = T('Matched by line ', 'طابقته القاعدة في السطر ') + num(match.r.line) + ': <code dir="ltr">' + esc(match.r.text) + '</code>';
      else why = T('No rule in the group "' + esc(key) + '" matches this path, so it is allowed.', 'لا توجد قاعدة في مجموعة "' + esc(key) + '" تطابق هذا المسار، لذا هو مسموح.');
      $('rb-why').innerHTML = why + '<br>' + T('Group used: ', 'المجموعة المطبقة: ') + '<code dir="ltr">User-agent: ' + esc(key) + '</code> · ' + T('Path tested: ', 'المسار المختبر: ') + '<code dir="ltr">' + esc(path) + '</code>';
      var notes = [];
      if (/^\s*noindex\s*:/im.test(src.value)) notes.push(['bad', T('"Noindex:" in robots.txt is not supported by Google since 2019. Use a meta robots tag instead.', 'قاعدة "Noindex:" في robots.txt لم يعد جوجل يدعمها منذ 2019. استخدم وسم meta robots بدلًا منها.')]);
      if (/^\s*crawl-delay\s*:/im.test(src.value)) notes.push(['', T('Google ignores Crawl-delay. Bing and Yandex respect it.', 'جوجل يتجاهل Crawl-delay، بينما يلتزم به Bing وYandex.')]);
      if (parsed.groups.some(function (g) { return g.rules.some(function (r) { return r.type === 'disallow' && r.path === '/'; }); }) && key === '*') notes.push(['bad', T('"Disallow: /" for all crawlers blocks the whole site.', 'القاعدة "Disallow: /" لكل الزواحف تحظر الموقع كله.')]);
      if (/\.(css|js)(\$|\*|$)/im.test(rules.filter(function (r) { return r.type === 'disallow'; }).map(function (r) { return r.path; }).join('\n'))) notes.push(['bad', T('CSS or JS files are blocked. Google needs them to render the page.', 'ملفات CSS أو JS محظورة، وجوجل يحتاجها ليعرض الصفحة كما يراها الزائر.')]);
      if (!parsed.sitemaps.length) notes.push(['', T('No Sitemap line. Adding one helps every crawler find your sitemap.', 'لا يوجد سطر Sitemap. إضافته تساعد كل الزواحف على العثور على خريطة الموقع.')]);
      else notes.push(['ok', T('Sitemaps listed: ', 'خرائط الموقع المذكورة: ') + parsed.sitemaps.map(function (s) { return '<code dir="ltr">' + esc(s) + '</code>'; }).join(', ')]);
      notes.push(['', T('Blocking a URL in robots.txt stops crawling, not indexing. A blocked URL can still appear in results if other pages link to it.', 'الحظر في robots.txt يمنع الزحف لا الفهرسة؛ فقد يظهر الرابط المحظور في النتائج إذا أشارت إليه صفحات أخرى.')]);
      msgList($('rb-msgs'), notes);
    }
    $('rb-ua').addEventListener('change', function () { $('rb-ua-custom').hidden = this.value !== 'custom'; test(); });
    [src, $('rb-url'), $('rb-ua-custom')].forEach(function (el) { el.addEventListener('input', test); });
    $('rb-test').addEventListener('click', test);
    test();
  }

  /* ---------- 3. Schema (JSON-LD) generator ---------- */
  function schema() {
    var typeSel = $('sc-type');
    if (!typeSel) return;
    var out = $('sc-out');
    function val(id) { var el = $(id); return el ? el.value.trim() : ''; }
    function clean(o) {
      if (Array.isArray(o)) { var a = o.map(clean).filter(function (x) { return x !== undefined; }); return a.length ? a : undefined; }
      if (o && typeof o === 'object') { var r = {}, any = false; Object.keys(o).forEach(function (k) { var v = clean(o[k]); if (v !== undefined) { r[k] = v; if (k.charAt(0) !== '@') any = true; } }); return any ? r : undefined; }
      return o === '' || o === null ? undefined : o;
    }
    function pairs(listId) {
      return Array.prototype.map.call(document.querySelectorAll('#' + listId + ' .row-inline'), function (row) {
        var f = row.querySelectorAll('input,textarea'); return [f[0].value.trim(), f[1].value.trim()];
      }).filter(function (p) { return p[0] || p[1]; });
    }
    function addPair(listId, a, b, ph1, ph2, area) {
      var row = document.createElement('div'); row.className = 'row-inline';
      var second = area ? '<textarea rows="2" placeholder="' + esc(ph2) + '"></textarea>' : '<input type="text" placeholder="' + esc(ph2) + '">';
      row.innerHTML = '<input type="text" placeholder="' + esc(ph1) + '">' + second + '<button type="button" class="tbtn x" aria-label="' + T('Remove', 'حذف') + '">×</button>';
      var f = row.querySelectorAll('input,textarea'); f[0].value = a || ''; f[1].value = b || '';
      row.querySelector('button').addEventListener('click', function () { row.remove(); build(); });
      row.addEventListener('input', build);
      $(listId).appendChild(row);
    }
    function build() {
      var t = typeSel.value, o;
      document.querySelectorAll('[data-type]').forEach(function (fs) { fs.hidden = fs.getAttribute('data-type').split(' ').indexOf(t) < 0; });
      var msgs = [];
      if (t === 'FAQPage') {
        var qa = pairs('sc-faq');
        o = { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: qa.map(function (p) { return { '@type': 'Question', name: p[0], acceptedAnswer: { '@type': 'Answer', text: p[1] } }; }) };
        msgs.push(['', T('Google now shows FAQ rich results mainly for government and health sites, but the markup still helps search engines and AI answers understand the page. Every question and answer must be visible on the page.', 'جوجل يعرض نتائج الأسئلة الشائعة المنسّقة الآن لمواقع الحكومة والصحة غالبًا، لكن الترميز ما زال يساعد محركات البحث وإجابات الذكاء الاصطناعي على فهم الصفحة. ويجب أن يظهر كل سؤال وجوابه في الصفحة نفسها.')]);
      } else if (t === 'LocalBusiness') {
        var hours = val('lb-hours');
        o = {
          '@context': 'https://schema.org', '@type': val('lb-sub') || 'LocalBusiness', name: val('lb-name'), url: val('lb-url'), telephone: val('lb-phone'), image: val('lb-image'), priceRange: val('lb-price'),
          address: { '@type': 'PostalAddress', streetAddress: val('lb-street'), addressLocality: val('lb-city'), addressRegion: val('lb-region'), postalCode: val('lb-zip'), addressCountry: val('lb-country') },
          geo: val('lb-lat') && val('lb-lng') ? { '@type': 'GeoCoordinates', latitude: Number(val('lb-lat')), longitude: Number(val('lb-lng')) } : undefined,
          openingHours: hours ? hours.split(/\n+/).map(function (s) { return s.trim(); }).filter(Boolean) : undefined,
          sameAs: val('lb-same') ? val('lb-same').split(/\s+/).filter(Boolean) : undefined
        };
        if (!val('lb-name') || !val('lb-street') || !val('lb-city')) msgs.push(['bad', T('Name, street and city are required for local business results.', 'الاسم والشارع والمدينة حقول مطلوبة لنتائج النشاط التجاري المحلي.')]);
        msgs.push(['', T('Use exactly the same name, address and phone as your Google Business Profile.', 'استخدم الاسم والعنوان والهاتف نفسها المسجلة في ملفك على Google Business Profile.')]);
      } else if (t === 'Organization') {
        o = { '@context': 'https://schema.org', '@type': 'Organization', name: val('og-name'), url: val('og-url'), logo: val('og-logo'), email: val('og-email'), telephone: val('og-phone'),
          sameAs: val('og-same') ? val('og-same').split(/\s+/).filter(Boolean) : undefined };
        if (!val('og-name') || !val('og-url')) msgs.push(['bad', T('Name and URL are required.', 'الاسم والرابط مطلوبان.')]);
      } else if (t === 'BreadcrumbList') {
        var bc = pairs('sc-bc');
        o = { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: bc.map(function (p, i) { return { '@type': 'ListItem', position: i + 1, name: p[0], item: p[1] }; }) };
        msgs.push(['', T('The last item may omit its URL; it is the current page.', 'يمكن ترك رابط العنصر الأخير فارغًا، فهو الصفحة الحالية.')]);
      } else if (t === 'Article') {
        o = { '@context': 'https://schema.org', '@type': 'Article', headline: val('ar-head'), description: val('ar-desc'), image: val('ar-image'), datePublished: val('ar-pub'), dateModified: val('ar-mod') || val('ar-pub'),
          inLanguage: val('ar-lang'), author: { '@type': 'Person', name: val('ar-author'), url: val('ar-author-url') }, publisher: { '@type': 'Organization', name: val('ar-pubname'), logo: val('ar-logo') ? { '@type': 'ImageObject', url: val('ar-logo') } : undefined },
          mainEntityOfPage: val('ar-url') };
        if (val('ar-head').length > 110) msgs.push(['', T('Headlines over 110 characters may be cut in some results.', 'العناوين التي تتجاوز 110 حروف قد تُقص في بعض النتائج.')]);
      } else if (t === 'Product') {
        o = { '@context': 'https://schema.org', '@type': 'Product', name: val('pr-name'), image: val('pr-image'), description: val('pr-desc'), sku: val('pr-sku'), brand: val('pr-brand') ? { '@type': 'Brand', name: val('pr-brand') } : undefined,
          offers: { '@type': 'Offer', url: val('pr-url'), price: val('pr-price'), priceCurrency: val('pr-cur'), availability: val('pr-avail') ? 'https://schema.org/' + val('pr-avail') : '' } };
        if (!val('pr-price') || !val('pr-cur')) msgs.push(['bad', T('Price and currency are required for product results.', 'السعر والعملة مطلوبان لنتائج المنتجات.')]);
        msgs.push(['', T('Only add ratings or reviews if they are real and shown on the page.', 'لا تضف تقييمات أو مراجعات إلا إذا كانت حقيقية وظاهرة في الصفحة.')]);
      }
      var json = JSON.stringify(clean(o) || {}, null, 2);
      out.textContent = '<script type="application/ld+json">\n' + json + '\n</' + 'script>';
      msgs.push(['ok', T('Check the result in Google\'s Rich Results Test before you publish.', 'افحص النتيجة في اختبار النتائج المنسّقة من جوجل (Rich Results Test) قبل النشر.')]);
      msgList($('sc-msgs'), msgs);
    }
    typeSel.addEventListener('change', build);
    document.querySelectorAll('[data-type] input, [data-type] textarea, [data-type] select').forEach(function (el) { el.addEventListener('input', build); el.addEventListener('change', build); });
    $('sc-faq-add').addEventListener('click', function () { addPair('sc-faq', '', '', T('Question', 'السؤال'), T('Answer', 'الجواب'), true); });
    $('sc-bc-add').addEventListener('click', function () { addPair('sc-bc', '', '', T('Name', 'الاسم'), 'https://', false); });
    addPair('sc-faq', T('How long does SEO take?', 'كم يستغرق السيو حتى تظهر نتائجه؟'), T('Usually three to six months for steady growth, depending on competition and the site\'s starting point.', 'عادة من ثلاثة إلى ستة أشهر لنمو ثابت، بحسب المنافسة وحالة الموقع عند البدء.'), T('Question', 'السؤال'), T('Answer', 'الجواب'), true);
    addPair('sc-faq', '', '', T('Question', 'السؤال'), T('Answer', 'الجواب'), true);
    addPair('sc-bc', T('Home', 'الرئيسية'), 'https://example.com/', T('Name', 'الاسم'), 'https://', false);
    addPair('sc-bc', T('Blog', 'المدونة'), 'https://example.com/blog/', T('Name', 'الاسم'), 'https://', false);
    addPair('sc-bc', T('This article', 'هذه المقالة'), '', T('Name', 'الاسم'), 'https://', false);
    copyBtn($('sc-copy'), function () { return out.textContent; });
    $('sc-test').addEventListener('click', function () { window.open('https://search.google.com/test/rich-results', '_blank', 'noopener'); });
    build();
  }

  /* ---------- 4. hreflang generator ---------- */
  function hreflang() {
    var list = $('hl-list');
    if (!list) return;
    var LANGS = 'aa ab af ak am an ar as av ay az ba be bg bh bi bm bn bo br bs ca ce ch co cr cs cu cv cy da de dv dz ee el en eo es et eu fa ff fi fj fo fr fy ga gd gl gn gu gv ha he hi ho hr ht hu hy hz ia id ie ig ii ik io is it iu ja jv ka kg ki kj kk kl km kn ko kr ks ku kv kw ky la lb lg li ln lo lt lu lv mg mh mi mk ml mn mr ms mt my na nb nd ne ng nl nn no nr nv ny oc oj om or os pa pi pl ps pt qu rm rn ro ru rw sa sc sd se sg si sk sl sm sn so sq sr ss st su sv sw ta te tg th ti tk tl tn to tr ts tt tw ty ug uk ur uz ve vi vo wa wo xh yi yo za zh zu'.split(' ');
    var FIX = { uk: 'GB', en: null };
    function addRow(code, url) {
      var row = document.createElement('div'); row.className = 'row-inline';
      row.innerHTML = '<input type="text" style="flex:0 0 9em" aria-label="' + T('Language-region code', 'رمز اللغة والمنطقة') + '" placeholder="ar-SA" dir="ltr"><input type="url" aria-label="' + T('Page URL', 'رابط الصفحة') + '" placeholder="https://example.com/ar/" dir="ltr"><button type="button" class="tbtn x" aria-label="' + T('Remove', 'حذف') + '">×</button>';
      var f = row.querySelectorAll('input'); f[0].value = code || ''; f[1].value = url || '';
      row.querySelector('button').addEventListener('click', function () { row.remove(); build(); });
      row.addEventListener('input', build);
      list.appendChild(row);
    }
    function build() {
      var rows = Array.prototype.map.call(list.querySelectorAll('.row-inline'), function (r) { var f = r.querySelectorAll('input'); return { code: f[0].value.trim(), url: f[1].value.trim() }; }).filter(function (r) { return r.code || r.url; });
      var xd = $('hl-xd'), prev = xd.value;
      xd.innerHTML = '<option value="">' + T('None', 'بلا') + '</option>' + rows.map(function (r, i) { return '<option value="' + i + '">' + esc(r.code || '?') + ' · ' + esc(r.url) + '</option>'; }).join('');
      if (prev && rows[prev]) xd.value = prev; else if (prev === '' && xd.dataset.init) xd.value = ''; else { xd.value = rows.length ? '0' : ''; }
      xd.dataset.init = '1';
      var msgs = [], seen = {};
      rows.forEach(function (r) {
        var m = r.code.match(/^([a-zA-Z]{2,3})(?:-([a-zA-Z]{4}))?(?:-([a-zA-Z]{2}|\d{3}))?$/);
        if (!m) { msgs.push(['bad', '<code dir="ltr">' + esc(r.code || T('(empty)', '(فارغ)')) + '</code> ' + T('is not a valid code. Use a language, optionally with a region: ar, ar-SA, en-GB.', 'ليس رمزًا صحيحًا. استخدم رمز اللغة وحده أو مع المنطقة: ar أو ar-SA أو en-GB.')]); }
        else {
          var lang = m[1].toLowerCase();
          if (LANGS.indexOf(lang) < 0 && lang.length === 2) msgs.push(['bad', '<code dir="ltr">' + esc(lang) + '</code> ' + T('is not an ISO 639-1 language code. A region alone (like "SA" or "eg") is not allowed; the language comes first.', 'ليس رمز لغة وفق ISO 639-1. لا يجوز رمز المنطقة وحده (مثل SA أو eg)، فاللغة تأتي أولًا.')]);
          if (m[3] && m[3].toUpperCase() === 'UK') msgs.push(['bad', '<code dir="ltr">' + esc(r.code) + '</code>: ' + T('the United Kingdom is "GB", not "UK". Use en-GB.', 'رمز المملكة المتحدة هو GB وليس UK. استخدم en-GB.')]);
          if (m[3] && m[3].toUpperCase() === 'EU') msgs.push(['bad', T('"EU" is not a country code. List each country, or use the language alone.', 'EU ليس رمز دولة. اذكر كل دولة على حدة أو استخدم رمز اللغة وحده.')]);
        }
        if (r.url && !/^https?:\/\//i.test(r.url)) msgs.push(['bad', '<code dir="ltr">' + esc(r.url) + '</code> ' + T('must be a full URL starting with https://.', 'يجب أن يكون رابطًا كاملًا يبدأ بـ https://.')]);
        var k = r.code.toLowerCase(); if (k && seen[k]) msgs.push(['bad', T('The code ', 'الرمز ') + '<code dir="ltr">' + esc(r.code) + '</code> ' + T('is used twice.', 'مستخدم مرتين.')]); seen[k] = 1;
      });
      function fmt(code) { var p = code.split('-'); return p.map(function (s, i) { return i === 0 ? s.toLowerCase() : s.length === 4 ? s.charAt(0).toUpperCase() + s.slice(1).toLowerCase() : s.toUpperCase(); }).join('-'); }
      var tags = rows.filter(function (r) { return r.code && r.url; }).map(function (r) { return '<link rel="alternate" hreflang="' + esc(fmt(r.code)) + '" href="' + esc(r.url) + '">'; });
      if (xd.value !== '' && rows[xd.value] && rows[xd.value].url) tags.push('<link rel="alternate" hreflang="x-default" href="' + esc(rows[xd.value].url) + '">');
      $('hl-out').textContent = tags.join('\n');
      var xml = rows.filter(function (r) { return r.code && r.url; }).map(function (r) {
        var alts = rows.filter(function (a) { return a.code && a.url; }).map(function (a) { return '    <xhtml:link rel="alternate" hreflang="' + esc(fmt(a.code)) + '" href="' + esc(a.url) + '"/>'; });
        if (xd.value !== '' && rows[xd.value]) alts.push('    <xhtml:link rel="alternate" hreflang="x-default" href="' + esc(rows[xd.value].url) + '"/>');
        return '  <url>\n    <loc>' + esc(r.url) + '</loc>\n' + alts.join('\n') + '\n  </url>';
      });
      $('hl-xml').textContent = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + xml.join('\n') + '\n</urlset>';
      if (rows.length === 1) msgs.push(['', T('Add at least one more version. hreflang links pages to each other.', 'أضف نسخة أخرى على الأقل؛ فوسم hreflang يربط الصفحات بعضها ببعض.')]);
      msgs.push(['', T('Put the same full set of tags on every version, including a tag pointing to the page itself. Missing return links are the most common hreflang error.', 'ضع المجموعة الكاملة نفسها من الوسوم في كل نسخة، ومنها وسم يشير إلى الصفحة نفسها. غياب الروابط المتبادلة هو أكثر أخطاء hreflang شيوعًا.')]);
      if (!msgs.some(function (m) { return m[0] === 'bad'; }) && rows.length > 1) msgs.unshift(['ok', T('No errors found in the codes and URLs.', 'لا أخطاء في الرموز والروابط.')]);
      msgList($('hl-msgs'), msgs);
    }
    $('hl-add').addEventListener('click', function () { addRow('', ''); });
    $('hl-xd').addEventListener('change', build);
    addRow('ar-EG', 'https://example.com/ar-eg/');
    addRow('ar-SA', 'https://example.com/ar-sa/');
    addRow('en', 'https://example.com/en/');
    copyBtn($('hl-copy'), function () { return $('hl-out').textContent; });
    copyBtn($('hl-copy-xml'), function () { return $('hl-xml').textContent; });
    build();
  }

  /* ---------- 5. UTM link builder ---------- */
  function utm() {
    var base = $('ut-url');
    if (!base) return;
    var ids = ['source', 'medium', 'campaign', 'content', 'term'];
    function build() {
      var u = base.value.trim(), msgs = [];
      if (!u) { $('ut-out').value = ''; msgList($('ut-msgs'), [['', T('Enter the page address first.', 'أدخل عنوان الصفحة أولًا.')]]); return; }
      var url;
      try { url = new URL(/^https?:\/\//i.test(u) ? u : 'https://' + u); } catch (e) { msgList($('ut-msgs'), [['bad', T('That is not a valid address.', 'هذا ليس عنوانًا صحيحًا.')]]); return; }
      var lower = $('ut-lower').checked;
      ids.forEach(function (k) {
        var v = $('ut-' + k).value.trim();
        if (lower) v = v.toLowerCase();
        v = v.replace(/\s+/g, '_');
        if (v) url.searchParams.set('utm_' + k, v); else url.searchParams.delete('utm_' + k);
      });
      if (!$('ut-source').value.trim() || !$('ut-medium').value.trim() || !$('ut-campaign').value.trim()) msgs.push(['bad', T('Source, medium and campaign should all be filled, or GA4 reports the visit incompletely.', 'املأ المصدر والوسيط والحملة كلها، وإلا ظهرت الزيارة في GA4 ناقصة.')]);
      var med = $('ut-medium').value.trim().toLowerCase();
      if (med && ['cpc', 'ppc', 'paid', 'email', 'social', 'organic_social', 'paid_social', 'referral', 'display', 'affiliate', 'sms', 'video', 'organic'].indexOf(med) < 0) msgs.push(['', T('GA4 groups channels by medium. Values like social, paid_social, email or cpc land in the right channel; "' + esc(med) + '" may fall into Unassigned.', 'يصنّف GA4 القنوات حسب الوسيط. القيم مثل social وpaid_social وemail وcpc تذهب إلى القناة الصحيحة، أما "' + esc(med) + '" فقد تُصنَّف Unassigned.')]);
      if (/[A-Z]/.test(ids.map(function (k) { return $('ut-' + k).value; }).join('')) && !lower) msgs.push(['', T('UTM values are case-sensitive: "LinkedIn" and "linkedin" become two sources.', 'قيم UTM حساسة لحالة الأحرف: "LinkedIn" و"linkedin" يُحسبان مصدرين مختلفين.')]);
      $('ut-out').value = url.toString();
      msgs.push(['', T('Never put UTM links on links inside your own site; they restart the session and overwrite the real source.', 'لا تستخدم روابط UTM في الروابط الداخلية لموقعك؛ فهي تبدأ جلسة جديدة وتمحو المصدر الحقيقي للزيارة.')]);
      msgList($('ut-msgs'), msgs);
    }
    document.querySelectorAll('#ut-form input').forEach(function (el) { el.addEventListener('input', build); el.addEventListener('change', build); });
    document.querySelectorAll('[data-preset]').forEach(function (b) {
      b.addEventListener('click', function () { var p = b.getAttribute('data-preset').split('|'); $('ut-source').value = p[0]; $('ut-medium').value = p[1]; build(); });
    });
    copyBtn($('ut-copy'), function () { return $('ut-out').value; });
    build();
  }

  serp(); robots(); schema(); hreflang(); utm();
})();
