/* Hides the floating WhatsApp button while the inline WhatsApp block is on screen,
   so the button never sits on top of the same message it points at. */
(function () {
  var fab = document.querySelector('.wa-fab');
  var cta = document.querySelector('.article-cta, .wa-cta');
  if (!fab || !cta || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (entries) {
    fab.classList.toggle('is-hidden', entries[0].isIntersecting);
  }, { rootMargin: '0px 0px -72px 0px', threshold: 0 }).observe(cta);
})();
