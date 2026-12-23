/* Cosmec: la fila di macchine scorre con la pagina, il materiale indica le macchine adatte */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sec = d.querySelector('[data-fila]'), track = sec && sec.querySelector('[data-track]'), wide = matchMedia('(min-width: 961px)');

  if (sec && window.gsap && window.ScrollTrigger && !reduce) {
    gsap.matchMedia().add('(min-width: 961px)', function () {
      sec.classList.add('guidata'); track.scrollLeft = 0;
      var dist = function () { return Math.max(0, track.scrollWidth - innerWidth); };
      var tw = gsap.to(track, {
        x: function () { return -dist(); }, ease: 'none',
        scrollTrigger: { trigger: sec, start: 'top top', end: function () { return '+=' + dist(); }, pin: true, scrub: 0.4, anticipatePin: 1, invalidateOnRefresh: true }
      });
      // chi naviga con la tastiera porta la macchina sullo schermo
      function onFocus(e) {
        var li = e.target.closest('li'); if (!li) return;
        var st = tw.scrollTrigger; scrollTo(0, st.start + Math.min(dist(), Math.max(0, li.offsetLeft - innerWidth * 0.3)));
      }
      track.addEventListener('focusin', onFocus);
      return function () { sec.classList.remove('guidata'); track.removeEventListener('focusin', onFocus); gsap.set(track, { clearProps: 'transform' }); };
    });
  }

  var m = d.querySelector('[data-abbina]');
  if (m) {
    var btns = Array.prototype.slice.call(m.querySelectorAll('[data-mat]')), items = Array.prototype.slice.call(m.querySelectorAll('[data-per]')), out = m.querySelector('[data-quante]');
    var ask = m.querySelector('[data-chiedi]');
    var pick = function (b) {
      var k = b.dataset.mat, n = 0;
      btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      items.forEach(function (i) { var ok = i.dataset.per.split(' ').indexOf(k) > -1; i.classList.toggle('no', !ok); if (ok) n++; });
      out.textContent = (n === 1 ? 'Una macchina adatta' : n + ' macchine adatte') + ' per ' + b.dataset.nome + '.';
      ask.dataset.oggetto = 'Lavoriamo ' + b.dataset.nome + '. Vorremmo capire quale macchina fa per noi.';
      if (window.ScrollTrigger && !wide.matches) ScrollTrigger.refresh();
    };
    btns.forEach(function (b) { b.addEventListener('click', function () { pick(b); }); });
    pick(btns[0]);
  }
})();
