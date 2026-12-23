(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, nf = new Intl.NumberFormat(S.en ? 'en' : 'it', { useGrouping: 'always', maximumFractionDigits: 0 });
  var n1 = new Intl.NumberFormat(S.en ? 'en' : 'it', { maximumFractionDigits: 1 });
  function num(e) { return parseFloat(String(e.value).replace(',', '.')); }
  function conserva(k, v) { try { sessionStorage.setItem('agriserv:' + k, v); } catch (e) { /* senza memoria la richiesta si compila a mano */ } }
  function ripesca(k) { try { return sessionStorage.getItem('agriserv:' + k); } catch (e) { return null; } }

  /* Disegno del versante: la voce sotto accende il numero sul disegno */
  $$('.voci a').forEach(function (a) {
    var m = $('.spaccato [data-n="' + a.dataset.n + '"]'); if (!m) return;
    ['mouseenter', 'focus'].forEach(function (t) { a.addEventListener(t, function () { m.classList.add('su'); }); });
    ['mouseleave', 'blur'].forEach(function (t) { a.addEventListener(t, function () { m.classList.remove('su'); }); });
  });

  /* Quante barbatelle servono */
  var c = $('#calcolo-ceppi');
  if (c) {
    var fai = function () {
      var ha = num(c.ettari), f = num(c.file), p = num(c.ceppi), ok = ha > 0 && f >= .5 && p >= .2;
      $('#tot').textContent = ok ? nf.format(ha * 10000 / (f * p)) : '0';
      $('#perha').textContent = ok ? nf.format(10000 / (f * p)) : '0';
      $('#metri').textContent = ok ? nf.format(ha * 10000 / f) + ' m' : '0 m';
      $('#calcolo-err').textContent = ok ? '' : 'Inserisci una superficie maggiore di zero, almeno 0,5 m tra le file e 0,2 m tra i ceppi.';
      if (ok) conserva('ceppi', 'Superficie ' + n1.format(ha) + ' ha, sesto ' + String(f).replace('.', ',') + ' x ' + String(p).replace('.', ',') + ' m, circa ' + $('#tot').textContent + ' barbatelle');
    };
    c.addEventListener('input', fai); c.addEventListener('submit', function (e) { e.preventDefault(); }); fai();
  }

  /* Quanto pende il terreno */
  var q = $('#calcolo-pendenza');
  if (q) {
    var va = function () {
      var h = num(q.dislivello), l = num(q.lunghezza), ok = h >= 0 && l > 0, p = ok ? h / l * 100 : 0;
      $('#pend').textContent = n1.format(p) + '%';
      $('#gradi').textContent = n1.format(Math.atan(p / 100) * 180 / Math.PI) + '°';
      $('#profilo').setAttribute('d', 'M20 220H480V' + (220 - Math.min(p, 45) * 4.6) + 'Z');
      $('#consiglio').textContent = !ok ? 'Inserisci dislivello e lunghezza in metri.' : p < 25 ? 'Sotto il 25% di solito si lavora sulla regimazione delle acque: affossature, fognature e drenaggi, con il modellamento delle superfici.' : p <= 30 ? 'Tra il 25 e il 30% si entra nella fascia in cui, nel Chianti, si è sempre ragionato di terrazzamenti. Serve vedere il terreno.' : 'Oltre il 30% la strada tradizionale è il terrazzamento, oggi anche con i ripiani raccordati che lasciano passare le macchine.';
      if (ok) conserva('pendenza', 'Pendenza circa ' + n1.format(p) + '%');
    };
    q.addEventListener('input', va); q.addEventListener('submit', function (e) { e.preventDefault(); }); va();
  }

  /* I calcoli fatti passano nella richiesta solo se si arriva dal pulsante */
  var r = $('#messaggio');
  if (r && location.hash === '#calcolo') { var t = [ripesca('ceppi'), ripesca('pendenza')].filter(Boolean); if (t.length) r.value = t.join('\n') + '\n\n'; }

  /* Filtri di cloni e lavori */
  $$('.filtri').forEach(function (g) {
    var voci = $$('[data-tipo]'), conta = $('.conta');
    g.addEventListener('click', function (e) {
      var k = e.target.closest('button'); if (!k) return;
      $$('button', g).forEach(function (x) { x.setAttribute('aria-pressed', x === k); });
      var n = 0; voci.forEach(function (v) { v.hidden = k.value !== '' && v.dataset.tipo !== k.value; if (!v.hidden) n++; });
      if (conta) conta.textContent = n + ' in elenco';
    });
  });
})();
