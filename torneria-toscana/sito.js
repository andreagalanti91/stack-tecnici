/* Torneria Toscana: il disco in lavorazione cambia metallo; il preventivo propone la macchina */
(function () {
  'use strict';
  var d = document, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var h = d.querySelector('[data-metalli]');
  if (h) {
    var v = h.querySelector('video'), btns = Array.prototype.slice.call(h.querySelectorAll('[data-metallo]')), stop = h.querySelector('[data-ferma]'), fermo = reduce;
    var lab = function () { stop.textContent = v.paused ? 'Fate girare il pezzo' : 'Fermate il pezzo'; };
    stop.hidden = false; lab(); v.addEventListener('play', lab); v.addEventListener('pause', lab);
    stop.addEventListener('click', function () { if (v.paused) { fermo = false; v.play(); } else { fermo = true; v.pause(); } });
    new IntersectionObserver(function (e) { if (e[0].isIntersecting && !fermo) { var p = v.play(); p && p.catch(function () {}); } else if (!v.paused) v.pause(); }).observe(v);
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        h.dataset.metalli = b.dataset.metallo;
        btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        var s = d.getElementById('p-mat'); if (s) { s.value = b.textContent.trim(); s.dispatchEvent(new Event('change', { bubbles: true })); }
      });
    });
  }
  var f = d.querySelector('[data-preventivo]');
  if (f) {
    var g = function (id) { return d.getElementById(id); }, out = f.querySelector('[data-esito]'), a = f.querySelector('a.btn');
    var calc = function () {
      var dia = parseFloat(g('p-dia').value) || 0, t = g('p-tipo').value, mat = g('p-mat').value, q = parseInt(g('p-qta').value, 10) || 0, m;
      if (t === 'fresato') m = q >= 100 ? 'Centro di lavoro verticale con cambio pallet: mentre una serie si lavora, l’altra si prepara.' : 'Centro di lavoro verticale con tavola girevole.';
      else if (dia > 70) m = 'Oltre i 70 mm non lavoriamo da barra. Mandateci il disegno e vediamo insieme come fare.';
      else if (dia > 68) m = 'Tornio Gildemeister, passaggio barra fino a 70 mm.';
      else if (dia > 20) m = 'Tornio CNC Biglia, con utensili motorizzati e contromandrino: il pezzo esce finito.';
      else if (dia > 0) m = 'Tornio Gildemeister a fantina mobile, fatto per i pezzi piccoli e sottili.';
      else m = 'Indicate il diametro.';
      out.textContent = m;
      a.dataset.oggetto = 'Pezzo ' + t + ' in ' + mat.toLowerCase() + (dia ? ', diametro ' + dia + ' mm' : '') + (q ? ', quantità ' + q : '') + '. Vi mandiamo il disegno.';
    };
    f.addEventListener('input', calc); f.addEventListener('change', calc); f.addEventListener('submit', function (e) { e.preventDefault(); }); calc();
  }
})();
