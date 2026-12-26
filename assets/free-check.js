/* Free check form (/free-check/ and /ar/free-check/).
   The site is static, so the form has two ways to deliver a request:
   - If the form carries data-endpoint (a Google Apps Script web app URL), the
     request is posted there and the visitor sees a thank-you message.
   - Otherwise, the visitor picks WhatsApp or email and the message opens
     ready to send, with every field already written in. */
(function () {
  var form = document.getElementById('free-check-form');
  if (!form) return;
  var ar = document.documentElement.lang === 'ar';
  var endpoint = (form.getAttribute('data-endpoint') || '').trim();
  var status = document.getElementById('fc-status');
  var started = Date.now();

  var T = ar ? {
    url: 'رابط الموقع', market: 'السوق', problem: 'المشكلة أو الهدف', name: 'الاسم',
    email: 'البريد', phone: 'واتساب', page: 'الصفحة',
    intro: 'مرحبًا أحمد، أريد الفحص المجاني: ثلاث مشاكل في موقعي.',
    subject: 'فحص مجاني: ثلاث مشاكل في موقعي',
    needContact: 'اكتب بريدك أو رقم واتساب لأرد عليك.',
    badUrl: 'اكتب رابط الموقع كاملًا، مثل example.com',
    sending: 'جارٍ الإرسال…',
    sent: 'وصلني طلبك. أرد عليك بالمشاكل الثلاث على البريد أو واتساب الذي كتبته.',
    failed: 'لم يُرسل الطلب. جرّب واتساب أو البريد من الزرين بالأسفل.',
    opened: 'فتحت الرسالة جاهزة. اضغط إرسال هناك ليصلني الطلب.'
  } : {
    url: 'Site', market: 'Market', problem: 'Problem or goal', name: 'Name',
    email: 'Email', phone: 'WhatsApp', page: 'Page',
    intro: 'Hello Ahmed, I would like the free check: three problems in my site.',
    subject: 'Free check: three problems in my site',
    needContact: 'Add your email or WhatsApp number so I can reply.',
    badUrl: 'Enter the full site address, like example.com',
    sending: 'Sending…',
    sent: 'Got it. I will reply with the three problems on the email or WhatsApp number you gave.',
    failed: 'The request did not go through. Use WhatsApp or email with the buttons below.',
    opened: 'The message is open and ready. Press send there so it reaches me.'
  };

  function val(name) {
    var el = form.elements[name];
    return el ? String(el.value || '').trim() : '';
  }
  function say(msg, kind) {
    status.textContent = msg;
    status.className = 'fc-status' + (kind ? ' ' + kind : '');
    status.hidden = !msg;
  }
  function normaliseUrl(u) {
    if (!u) return '';
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(u)) u = 'https://' + u;
    try {
      var p = new URL(u);
      if (!/\./.test(p.hostname)) return '';
      return p.href;
    } catch (e) { return ''; }
  }
  function marketLabel() {
    var el = form.elements.market;
    var opt = el && el.options[el.selectedIndex];
    return opt && opt.value ? opt.text : '';
  }
  function collect() {
    return {
      url: normaliseUrl(val('url')),
      market: marketLabel(),
      problem: val('problem'),
      name: val('name'),
      email: val('email'),
      phone: val('phone'),
      lang: ar ? 'ar' : 'en',
      page: location.href.split('#')[0]
    };
  }
  function validate(d) {
    var urlEl = form.elements.url;
    urlEl.setCustomValidity(val('url') && !d.url ? T.badUrl : '');
    var contactEl = form.elements.email;
    contactEl.setCustomValidity(!d.email && !d.phone ? T.needContact : '');
    if (!form.checkValidity()) { form.reportValidity(); return false; }
    return true;
  }
  function asText(d) {
    var lines = [T.intro, '', T.url + ': ' + d.url];
    if (d.market) lines.push(T.market + ': ' + d.market);
    if (d.problem) lines.push(T.problem + ': ' + d.problem);
    if (d.name) lines.push(T.name + ': ' + d.name);
    if (d.email) lines.push(T.email + ': ' + d.email);
    if (d.phone) lines.push(T.phone + ': ' + d.phone);
    return lines.join('\n');
  }
  function track(method) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', 'generate_lead', { form_name: 'free_check', method: method, language: ar ? 'ar' : 'en' });
    }
  }

  // Clear custom messages as soon as the visitor edits the fields again.
  ['url', 'email', 'phone'].forEach(function (n) {
    var el = form.elements[n];
    if (el) el.addEventListener('input', function () {
      form.elements.url.setCustomValidity('');
      form.elements.email.setCustomValidity('');
    });
  });

  var sendBox = form.querySelector('.fc-send');
  var direct = sendBox.querySelector('button');
  var routes = form.querySelector('.fc-routes');
  if (endpoint) { sendBox.hidden = false; routes.hidden = true; }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var d = collect();
    if (!validate(d)) return;
    var via = (ev.submitter && ev.submitter.value) || 'form';
    if (via === 'form' && !endpoint) via = 'whatsapp';

    // Bots fill the hidden field, or submit within a second of the page loading.
    if (val('company_site') || Date.now() - started < 1500) { say(T.sent, 'ok'); return; }

    if (via === 'whatsapp') {
      window.open('https://wa.me/201146441648?text=' + encodeURIComponent(asText(d)), '_blank', 'noopener');
      track('whatsapp'); say(T.opened, 'ok'); return;
    }
    if (via === 'email') {
      location.href = 'mailto:ahmedelmawgod@gmail.com?subject=' + encodeURIComponent(T.subject) +
        '&body=' + encodeURIComponent(asText(d).replace(/\n/g, '\r\n'));
      track('email'); say(T.opened, 'ok'); return;
    }

    // Direct send. Apps Script does not return CORS headers, so the response
    // is opaque: a network error is the only failure the page can see.
    direct.disabled = true;
    say(T.sending);
    fetch(endpoint, {
      method: 'POST',
      mode: 'no-cors',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify(d)
    }).then(function () {
      track('form');
      form.reset();
      say(T.sent, 'ok');
    }).catch(function () {
      direct.disabled = false;
      routes.hidden = false;
      say(T.failed, 'err');
    });
  });
})();
