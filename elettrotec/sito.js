/* Elettro.Tec.: si entra nel quadro elettrico, un componente alla volta */
(function () {
  'use strict';
  var s = document.querySelector('[data-quadro]');
  if (!s || !window.gsap || !window.ScrollTrigger || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var pic = s.querySelector('[data-foto]'), notes = Array.prototype.slice.call(s.querySelectorAll('[data-tappa]')), stage = s.querySelector('[data-scena]');
  s.classList.add('guidata');
  function at(n, k) { // posizione della foto quando il punto n è al centro della parte libera
    var W = pic.offsetWidth, H = pic.offsetHeight, w = stage.clientWidth, hh = stage.clientHeight, wide = w > 960;
    if (!n) return { x: (w - W) / 2, y: (hh - H) / 2, scale: 1 }[k];
    var px = n.dataset.x / 100, py = n.dataset.y / 100, z = +n.dataset.z * (wide ? 1 : 0.8);
    if (k === 'scale') return z;
    if (k === 'x') return Math.min(0, Math.max(w - W * z, w * (wide ? 0.64 : 0.5) - px * W * z));
    return Math.min(0, Math.max(hh - H * z, hh * (wide ? 0.5 : 0.36) - py * H * z));
  }
  function f(n, k) { return function () { return at(n, k); }; }
  gsap.set(pic, { x: f(null, 'x'), y: f(null, 'y'), scale: 1, transformOrigin: '0 0' });
  var tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: s, start: 'top top', end: 'bottom bottom', scrub: 0.4, invalidateOnRefresh: true } });
  notes.forEach(function (n, i) {
    tl.to(pic, { x: f(n, 'x'), y: f(n, 'y'), scale: f(n, 'scale'), duration: 1, ease: 'power2.inOut' }, i * 1.7);
    tl.fromTo(n, { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.25, ease: 'power2.out' }, i * 1.7 + 0.72);
    if (i < notes.length - 1) tl.to(n, { autoAlpha: 0, y: -16, duration: 0.2 }, i * 1.7 + 1.6);
  });
  tl.to({}, { duration: 0.5 });
})();
