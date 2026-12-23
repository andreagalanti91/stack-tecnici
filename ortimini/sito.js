/* Ortimini: il metallo riempie lo stampo, si raffredda e diventa la parola fusa */
(function () {
  'use strict';
  var d = document, s = d.querySelector('[data-stampo]'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (s && !reduce) {
    var v = s.querySelector('video'), b = d.querySelector('[data-cola]'), t = [];
    var go = function () {
      t.forEach(clearTimeout); s.classList.remove('colato', 'freddo'); void s.offsetWidth;
      v.currentTime = 3; var p = v.play(); p && p.catch(function () {});
      t = [setTimeout(function () { s.classList.add('colato'); }, 350), setTimeout(function () { s.classList.add('freddo'); }, 3500), setTimeout(function () { v.pause(); }, 6200)];
    };
    s.classList.add('pronto'); b.hidden = false; b.addEventListener('click', go);
    Promise.all(Array.prototype.map.call(s.querySelectorAll('img'), function (i) { return i.decode ? i.decode().catch(function () {}) : 0; })).then(go);
  }
  /* Come volete il getto: le scelte finiscono nella richiesta */
  var f = d.querySelector('[data-consegna]');
  if (f) {
    var box = Array.prototype.slice.call(f.querySelectorAll('input')), out = f.querySelector('[data-frase]'), a = f.querySelector('a');
    var say = function () {
      var x = box.filter(function (i) { return i.checked; }).map(function (i) { return i.value; });
      var txt = x.length ? 'Getti ' + (x.length > 1 ? x.slice(0, -1).join(', ') + ' e ' : '') + x[x.length - 1] : 'Getti grezzi, così come escono dalla fonderia';
      out.textContent = txt + '.'; a.dataset.oggetto = 'Vorremmo un’offerta. ' + txt + '.';
    };
    f.addEventListener('change', say); say();
  }
})();
