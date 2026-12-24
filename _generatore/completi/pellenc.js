
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, q = new URLSearchParams(location.search);
  function piano(t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function el(n, c, t) { var e = document.createElement(n); if (c) e.className = c; if (t) e.textContent = t; return e; }

  /* Filmati YouTube: il collegamento a YouTube parte solo al clic */
  $$('.yt').forEach(function (b) {
    b.addEventListener('click', function () {
      var c = el('div', 'yt'), f = el('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(b.dataset.yt) + '?autoplay=1&rel=0'; f.title = b.dataset.titolo;
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
      c.appendChild(f); b.replaceWith(c); f.focus();
    });
  });

  /* Catalogo: lavoro, luogo e parole */
  var cat = $('#catalogo');
  if (cat) {
    var voci = $$('li', cat), scelto = { lavoro: q.get('lavoro') || '', settore: q.get('settore') || '' }, testo = $('#cerca-a'), conta = $('#conta'), vuoto = $('#vuoto');
    var filtra = function () {
      var t = piano(testo.value.trim()), n = 0;
      voci.forEach(function (v) {
        var ok = (!scelto.lavoro || v.dataset.lavoro.split(' ').indexOf(scelto.lavoro) > -1) && (!scelto.settore || v.dataset.settore.split(' ').indexOf(scelto.settore) > -1) && (!t || t.split(/\s+/).every(function (p) { return piano(v.textContent + ' ' + v.dataset.parole).indexOf(p) > -1; }));
        v.hidden = !ok; if (ok) n++;
      });
      conta.textContent = n === 1 ? '1 attrezzo' : n + ' attrezzi'; vuoto.hidden = n > 0;
      $$('.chip[data-f]').forEach(function (c) { c.setAttribute('aria-pressed', scelto[c.dataset.f] === c.dataset.v); });
      var u = new URLSearchParams(); Object.keys(scelto).forEach(function (k) { if (scelto[k]) u.set(k, scelto[k]); });
      history.replaceState(null, '', u.toString() ? '?' + u : location.pathname);
    };
    $$('.chip[data-f]').forEach(function (c) { c.addEventListener('click', function () { scelto[c.dataset.f] = c.dataset.v; filtra(); }); });
    testo.addEventListener('input', filtra);
    $('#azzera').addEventListener('click', function () { scelto = { lavoro: '', settore: '' }; testo.value = ''; filtra(); testo.focus(); });
    filtra();
  }

  /* Autonomia: le batterie che alimentano tutti gli attrezzi scelti */
  var st = $('#autonomia');
  if (st) {
    var D = JSON.parse($('#dati-autonomia').textContent), out = $('#esito-a'), avv = $('#avviso-a');
    var barra = function (nome, v) {
      var r = el('div', 'barra'), a = el('div', 'asta'), hi = Math.min(100, v[2] / 8 * 100), lo = Math.min(100, v[1] / 8 * 100);
      a.style.setProperty('--a', lo + '%'); a.style.setProperty('--b', hi + '%'); if (hi < 46) a.classList.add('corta');
      a.appendChild(el('i')); a.appendChild(el('i')); a.appendChild(el('span', '', v[0])); r.appendChild(el('b', '', nome)); r.appendChild(a); return r;
    };
    var calcola = function () {
      var s = $$('input:checked', st).map(function (i) { return i.value; }); out.textContent = '';
      if (!s.length) { avv.textContent = 'Scegli almeno un attrezzo per vedere le batterie adatte.'; return; }
      var b = D.batterie.filter(function (x) { return s.every(function (a) { return D.autonomia[a][x[0]]; }); });
      avv.textContent = b.length ? (b.length === 1 ? 'Una batteria alimenta ' : b.length + ' batterie alimentano ') + (s.length > 1 ? 'tutti gli attrezzi scelti.' : D.nomi[s[0]] + '.') : 'Nessuna batteria è comune a tutti gli attrezzi scelti. Togline uno, oppure prevedi due batterie.';
      b.forEach(function (x) {
        var c = el('div', 'batt'), h = el('h3', '', x[1]); h.appendChild(el('small', '', x[2])); c.appendChild(h);
        var g = el('div', 'barre'); s.forEach(function (a) { g.appendChild(barra(D.nomi[a], D.autonomia[a][x[0]])); }); c.appendChild(g); out.appendChild(c);
      });
    };
    var ini = q.get('attrezzi'); if (ini) { var l = ini.split(','); $$('input', st).forEach(function (i) { i.checked = l.indexOf(i.value) > -1; }); }
    st.addEventListener('change', calcola); calcola();
  }

  /* Costi: benzina e batteria, con i numeri di chi legge */
  var ca = $('#costi');
  if (ca) {
    var num = function (id) { var v = parseFloat(String($('#' + id).value).replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; };
    var euro = function (n) { return n.toLocaleString('it-IT', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0, useGrouping: 'always' }); };
    var conti = function () {
      var ore = num('c-ore') * num('c-macc'), be = ore * num('c-lh') * num('c-pb'), el_ = ore * num('c-kwh') * num('c-pe'), mb = num('c-macc') * num('c-mb'), me = num('c-macc') * num('c-me');
      var d = be + mb - el_ - me, co = ore * num('c-lh') * 2.3 - ore * num('c-kwh') * 0.25;
      $('#r-diff').textContent = euro(Math.abs(d)); $('#r-testo').textContent = d >= 0 ? 'in meno ogni anno con la batteria' : 'in più ogni anno con la batteria, con questi valori';
      $('#r-ben').textContent = euro(be + mb); $('#r-bat').textContent = euro(el_ + me); $('#r-co').textContent = Math.max(0, Math.round(co)).toLocaleString('it-IT', { useGrouping: 'always' }) + ' kg';
    };
    ca.addEventListener('input', conti); conti();
  }

  /* Calendario: il mese in corso */
  var cal = $('.cal'); if (cal) $$('[data-m="' + (new Date().getMonth() + 1) + '"]', cal).forEach(function (c) { c.classList.add('qui'); });

  /* Rete vendita */
  var re = $('#regione');
  if (re) {
    var R = JSON.parse($('#dati-rete').textContent);
    var zona = function (k) {
      re.value = k; $$('.italia path').forEach(function (p) { p.classList.toggle('sel', !!k && R[p.dataset.r].a === R[k].a); });
      var a = $('#agente'); a.hidden = !k; if (!k) return;
      $('.chi', a).textContent = R[k].a; $('.dove', a).textContent = R[k].z;
      $('.scrivi-a', a).href = 'mailto:info@pellencitalia.com?subject=' + encodeURIComponent('Richiesta dalla regione ' + R[k].n + ', per ' + R[k].a);
    };
    re.addEventListener('change', function () { zona(re.value); });
    $$('.italia path').forEach(function (p) { p.addEventListener('click', function () { zona(p.dataset.r); }); });
    zona(re.value);
  }

  /* Prova sul campo: attrezzo già scelto dalla scheda */
  var pr = q.get('attrezzo'); if (pr) $$('form input[data-slug]').forEach(function (i) { if (i.dataset.slug === pr) i.checked = true; });

  /* Contatti: motivo già scelto dal collegamento */
  var mo = q.get('motivo'); if (mo) $$('form input[data-motivo]').forEach(function (i) { if (i.dataset.motivo === mo) i.checked = true; });

  /* Ricerca nel sito */
  var ce = $('#cerca-s');
  if (ce) {
    var righe = $$('.trova li'), c2 = $('#conta-s');
    var cerca = function () { var t = piano(ce.value.trim()), n = 0; righe.forEach(function (r) { var ok = !t || t.split(/\s+/).every(function (p) { return piano(r.textContent + ' ' + (r.dataset.parole || '')).indexOf(p) > -1; }); r.hidden = !ok; if (ok) n++; }); c2.textContent = n ? (n === 1 ? '1 pagina' : n + ' pagine') : 'Nessuna pagina con queste parole. Prova con il nome di un attrezzo o di un lavoro.'; };
    ce.value = q.get('q') || ''; ce.addEventListener('input', cerca); $('#modulo-s').addEventListener('submit', function (e) { e.preventDefault(); cerca(); }); cerca();
  }
})();
