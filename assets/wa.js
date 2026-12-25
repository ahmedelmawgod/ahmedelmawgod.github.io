/* Hide the floating WhatsApp button while another contact route, or an article contents list, is on screen. */
(function () {
  var fab = document.querySelector('.wa-fab');
  var tocToggle = document.querySelector('.side .toc-toggle');
  var tocList = tocToggle && document.getElementById(tocToggle.getAttribute('aria-controls'));
  var routes = '.article-cta, .wa-cta, .hero .actions, .contact .actions, .tiers, .tool, .site-foot';
  var inArticle = /\/articles\/./.test(location.pathname);
  var targets = document.querySelectorAll(inArticle ? routes + ', .side .sticky > ul:first-of-type' : routes);
  if (tocToggle && tocList && window.matchMedia) {
    var mobile = window.matchMedia('(max-width: 640px)');
    function applyViewport() {
      var isMobile = mobile.matches;
      tocToggle.hidden = !isMobile;
      tocToggle.disabled = !isMobile;
      tocList.hidden = isMobile;
      tocToggle.setAttribute('aria-expanded', isMobile ? 'false' : 'true');
    }
    applyViewport();
    if (mobile.addEventListener) mobile.addEventListener('change', applyViewport);
    else if (mobile.addListener) mobile.addListener(applyViewport);
    tocToggle.addEventListener('click', function () {
      var expanded = tocToggle.getAttribute('aria-expanded') === 'true';
      tocToggle.setAttribute('aria-expanded', expanded ? 'false' : 'true');
      tocList.hidden = expanded;
    });
  }
  if (!fab || !targets.length || !('IntersectionObserver' in window)) return;
  var visible = new Set();
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) visible.add(entry.target);
      else visible.delete(entry.target);
    });
    fab.classList.toggle('is-hidden', visible.size > 0);
  }, { rootMargin: '0px', threshold: 0 });
  targets.forEach(function (target) { observer.observe(target); });
})();
