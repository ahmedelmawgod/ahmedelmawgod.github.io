/* Enlarge linked images in place instead of leaving the page.
   Any <a> whose href is an image and that wraps an <img> opens in an overlay.
   Close: the X button, a tap outside the image, Esc, or the phone's Back button. */
(function () {
  var IMG = /\.(png|webp|jpe?g|avif|gif)(\?.*)?$/i;
  var ar = (document.documentElement.lang || '').indexOf('ar') === 0;
  var css = document.createElement('style');
  css.textContent =
    'dialog.lb{padding:0;border:0;background:transparent;max-width:100vw;max-height:100vh;width:100vw;height:100vh;margin:0}' +
    'dialog.lb::backdrop{background:rgba(15,23,32,.88)}' +
    '.lb-wrap{box-sizing:border-box;width:100%;height:100%;display:flex;align-items:center;justify-content:center;padding:56px 12px 24px;overflow:auto}' +
    '.lb-wrap img{max-width:100%;max-height:100%;width:auto;height:auto;background:#fff;box-shadow:0 8px 40px rgba(0,0,0,.45);cursor:zoom-out}' +
    '.lb-x{position:fixed;top:12px;inset-inline-end:12px;width:44px;height:44px;border:0;border-radius:50%;background:#fff;color:#0F1720;font:600 26px/44px system-ui,sans-serif;cursor:pointer}' +
    '.lb-x:focus-visible{outline:3px solid #1A73E8;outline-offset:2px}' +
    'a.lb-link{cursor:zoom-in}';
  document.head.appendChild(css);

  var dlg, big, pushed = false;
  function build() {
    dlg = document.createElement('dialog');
    dlg.className = 'lb';
    dlg.setAttribute('aria-label', ar ? 'الصورة مكبّرة' : 'Enlarged image');
    var wrap = document.createElement('div'); wrap.className = 'lb-wrap';
    big = document.createElement('img'); big.decoding = 'async';
    var x = document.createElement('button');
    x.type = 'button'; x.className = 'lb-x'; x.textContent = '\u00D7';
    x.setAttribute('aria-label', ar ? 'إغلاق' : 'Close');
    wrap.appendChild(big); dlg.appendChild(x); dlg.appendChild(wrap);
    document.body.appendChild(dlg);
    x.addEventListener('click', close);
    dlg.addEventListener('click', function (e) { if (e.target !== x) close(); });
    dlg.addEventListener('close', function () {
      big.removeAttribute('src');
      if (pushed) { pushed = false; history.back(); }
    });
  }
  function open(a) {
    if (!dlg) build();
    var img = a.querySelector('img');
    big.src = a.href; big.alt = img ? img.alt : '';
    dlg.showModal();
    try { history.pushState({ lb: 1 }, ''); pushed = true; } catch (e) {}
  }
  function close() { if (dlg && dlg.open) dlg.close(); }
  window.addEventListener('popstate', function () {
    if (dlg && dlg.open) { pushed = false; dlg.close(); }
  });

  if (typeof HTMLDialogElement !== 'function') return; /* very old browsers: keep the plain link */
  var links = document.querySelectorAll('a[href]');
  for (var i = 0; i < links.length; i++) {
    var a = links[i];
    if (!IMG.test(a.getAttribute('href')) || !a.querySelector('img')) continue;
    a.classList.add('lb-link');
    a.addEventListener('click', function (e) {
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; /* new-tab clicks stay normal */
      e.preventDefault(); open(this);
    });
  }
})();
