/* Header menu for narrow screens.
   The panel is a normal part of the header markup; this only opens and closes it. */
(function () {
  var head = document.querySelector('.site-head');
  if (!head) return;
  var btn = head.querySelector('.nav-toggle');
  var panel = head.querySelector('.head-right');
  if (!btn || !panel) return;

  function setOpen(open) {
    head.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  btn.addEventListener('click', function () {
    setOpen(!head.classList.contains('menu-open'));
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.keyCode === 27) setOpen(false);
  });

  panel.addEventListener('click', function (e) {
    if (e.target && e.target.closest && e.target.closest('a')) setOpen(false);
  });

  var wide = window.matchMedia('(min-width:1101px)');
  function onViewport() {
    if (wide.matches) setOpen(false);
  }
  if (wide.addEventListener) wide.addEventListener('change', onViewport);
  else if (wide.addListener) wide.addListener(onViewport);
})();
