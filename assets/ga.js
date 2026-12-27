/* GA4 event for every WhatsApp tap: which page, which button, which language.
   The page view itself is sent by the Google tag (GTM-PSQDC53V) loaded in each page's <head>. */
(function () {
  var spots = [
    ['.wa-fab', 'floating_button'], ['.site-head', 'header'], ['.site-foot', 'footer'],
    ['.hero', 'hero'], ['.article-cta', 'article_cta'], ['.wa-cta', 'wa_cta'],
    ['.tiers', 'pricing'], ['.contact', 'contact'], ['.tool', 'tool'], ['main', 'body']
  ];
  function where(a) {
    for (var i = 0; i < spots.length; i++) if (a.closest(spots[i][0])) return spots[i][1];
    return 'other';
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href*="wa.me/"], a[href*="whatsapp.com/"]');
    if (!a || typeof window.gtag !== 'function') return;
    var text = (a.getAttribute('aria-label') || a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 100);
    window.gtag('event', 'whatsapp_click', {
      link_location: where(a),
      link_text: text,
      page_language: document.documentElement.lang || '',
      transport_type: 'beacon'
    });
  }, true);
})();
