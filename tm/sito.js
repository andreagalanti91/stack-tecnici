/* T.M.: si attraversa la virola e si arriva agli alambicchi */
(function () {
  'use strict';
  var s = document.querySelector('[data-virola]');
  if (!s || !window.gsap || !window.ScrollTrigger || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  s.classList.add('guidata');
  var q = function (x) { return s.querySelector(x); };
  gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: s, start: 'top top', end: 'bottom bottom', scrub: 0.35 } })
    .to(q('[data-anello]'), { scale: 5.4, duration: 0.72, ease: 'power2.in' }, 0)
    .fromTo(q('[data-dentro]'), { scale: matchMedia('(min-width: 961px)').matches ? 1.9 : 1.08 }, { scale: 1, duration: 0.8 }, 0)
    .to(q('[data-uno]'), { opacity: 0, y: -40, duration: 0.2 }, 0.06)
    .set(q('[data-uno]'), { visibility: 'hidden' }, 0.27)
    .to(q('[data-anello]'), { opacity: 0, duration: 0.12 }, 0.62)
    .fromTo(q('[data-due]'), { opacity: 0, y: 34 }, { opacity: 1, y: 0, duration: 0.14, ease: 'power2.out' }, 0.72)
    .to({}, { duration: 0.14 });
})();
