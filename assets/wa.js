/* Hide the floating WhatsApp button while either the inline CTA or article TOC is visible. */
(function () {
  var fab = document.querySelector('.wa-fab');
  var targets = document.querySelectorAll('.article-cta, .wa-cta, .side .sticky > ul:first-of-type');
  if (!fab || !targets.length || !('IntersectionObserver' in window)) return;

  var visible = new Set();
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) visible.add(entry.target);
      else visible.delete(entry.target);
    });
    fab.classList.toggle('is-hidden', visible.size > 0);
  }, { rootMargin: '0px 0px -72px 0px', threshold: 0 });

  targets.forEach(function (target) { observer.observe(target); });
})();
