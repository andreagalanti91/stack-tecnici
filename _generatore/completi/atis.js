
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, nf = new Intl.NumberFormat('it-IT');
  function num(i, d) { var v = parseFloat(String(i.value).replace(/\./g, '').replace(',', '.')); return isFinite(v) && v > 0 ? v : d; }

  /* Stima della forza di chiusura: area proiettata per pressione tipica del materiale */
  var fp = $('#pressa');
  if (fp) {
    var K = { pp: [.28, .56], abs: [.42, .70], pa: [.56, 1.12], tec: [.56, 1.12] };   /* tonnellate per cm2, vedi nota in pagina */
    var calcola = function () {
      var a = num($('#lun', fp), 0) * num($('#lar', fp), 0) / 100 * num($('#pieno', fp), 100) / 100 * num($('#imp', fp), 1), k = K[$('#mat', fp).value];
      var lo = a * k[0], hi = a * k[1], t = function (x) { return x < 10 ? Math.max(1, Math.round(x)) : Math.round(x / 5) * 5; };
      $('#p-val').textContent = a ? nf.format(t(lo)) + '–' + nf.format(t(hi)) + ' t' : 'Inserisci le misure';
      $('#p-area').textContent = nf.format(Math.round(a)) + ' cm²';
      var pos = function (x) { return Math.min(100, Math.max(0, (x - 100) / 17)); };
      var b = $('#p-barra'); b.style.left = Math.min(98, pos(lo)) + '%'; b.style.width = Math.max(2, pos(hi) - pos(lo)) + '%'; b.style.visibility = hi < 100 || lo > 1800 || !a ? 'hidden' : 'visible';
      $('#p-esito').textContent = !a ? '' : lo > 1800 ? 'Oltre il nostro parco presse. Sentiamoci lo stesso: a volte basta rivedere la geometria o il numero di impronte.' : hi > 1800 ? 'Al limite alto del nostro parco presse: il dato va verificato sul modello 3D.' : hi < 100 ? 'Pezzo piccolo: di solito si aumentano le impronte per sfruttare una pressa da 100 tonnellate.' : 'Rientra nel nostro parco presse, da 100 a 1800 tonnellate.';
    };
    fp.addEventListener('input', calcola); fp.addEventListener('submit', function (e) { e.preventDefault(); }); calcola();
  }

  /* Customer lead time: consegne e scorta tenuta in magazzino */
  var fl = $('#scorta');
  if (fl) {
    var conta = function () {
      var m = num($('#mese', fl), 0), c = Math.min(30, Math.round(num($('#cons', fl), 1))), s = num($('#sic', fl), 0);
      if (String($('#sic', fl).value).trim() === '0') s = 0;
      var per = Math.ceil(m / c), sic = Math.round(m / 4.33 * s);
      $('#s-val').textContent = nf.format(per) + ' pezzi';
      $('#s-ogni').textContent = c === 1 ? 'una volta al mese' : 'ogni ' + nf.format(Math.round(21 / c * 10) / 10) + ' giorni lavorativi';
      $('#s-sic').textContent = nf.format(sic) + ' pezzi';
      $('#s-max').textContent = nf.format(sic + m) + ' pezzi';
      var g = $('#s-col'), n = Math.max(1, c), h = ''; for (var i = 0; i < n; i++) h += '<i style="height:' + Math.round(((sic + m - per * i) / (sic + m || 1)) * 100) + '%"></i>'; g.innerHTML = h;
    };
    fl.addEventListener('input', conta); fl.addEventListener('submit', function (e) { e.preventDefault(); }); conta();
  }

  /* Materiali: evidenzia quelli adatti alle esigenze scelte */
  var fm = $('#esigenze');
  if (fm) {
    var tasti = $$('button', fm), righe = $$('#materiali tbody tr');
    fm.addEventListener('click', function (e) {
      var t = e.target.closest('button'); if (!t) return; t.setAttribute('aria-pressed', t.getAttribute('aria-pressed') !== 'true');
      var q = tasti.filter(function (x) { return x.getAttribute('aria-pressed') === 'true'; }).map(function (x) { return x.dataset.q; }), si = [];
      righe.forEach(function (r) { var ok = q.every(function (k) { return r.dataset.q.split(' ').indexOf(k) >= 0; }); r.classList.toggle('no', !ok); if (ok) si.push(r.dataset.nome); });
      $('#m-esito').textContent = !q.length ? 'Scegli una o più esigenze per restringere la scelta.' : si.length ? 'Da valutare per primi: ' + si.join(', ') + '.' : 'Nessun materiale di base le copre tutte: di solito si passa a un tecnopolimero caricato o a due materiali insieme.';
    });
  }

  /* Dal calcolatore al modulo: porta con sé i dati inseriti */
  var q = new URLSearchParams(location.search), nota = $('#messaggio');
  if (nota && q.get('n') && !nota.value) nota.value = q.get('n').slice(0, 600);
  var porta = $('#porta'); if (porta && fp) porta.addEventListener('click', function () { porta.href = porta.href.split('?')[0] + '?n=' + encodeURIComponent('Pezzo di ' + $('#lun').value + ' x ' + $('#lar').value + ' mm, ' + $('#mat').selectedOptions[0].textContent + ', ' + $('#imp').value + ($('#imp').value.trim() === '1' ? ' impronta' : ' impronte') + '. Stima indicativa della forza di chiusura: ' + $('#p-val').textContent + '.'); });
})();
