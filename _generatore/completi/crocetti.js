
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$;

  /* Le fasi di un cantiere: la foto segue il passo scelto */
  var casa = $('.casa');
  if (casa) {
    var im = $$('.quadro img', casa), pa = $$('.passi button', casa);
    pa.forEach(function (p, n) {
      p.addEventListener('click', function () {
        im.forEach(function (x, k) { x.classList.toggle('on', k === n); x.setAttribute('aria-hidden', k !== n); });
        pa.forEach(function (x, k) { x.setAttribute('aria-pressed', k === n); });
      });
    });
  }

  /* Registro dei lavori: tipo, comune e ricerca. La scelta resta nell'indirizzo, cosi si puo condividere */
  var reg = $('.registro');
  if (reg) {
    var voci = $$('[data-cat]', reg), cat = $$('.cat button', reg), com = $$('.mappa button', reg), sel = $('#comune'), q = $('#cerca');
    var senza = function (t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' '); };
    var par = new URLSearchParams(location.search), s = { t: par.get('tipo') || '', c: par.get('comune') || '', q: par.get('cerca') || '' };
    if (!cat.some(function (b) { return b.value === s.t; })) s.t = '';
    if (![].some.call(sel.options, function (o) { return o.value === s.c; })) s.c = '';
    voci.forEach(function (v) { v._t = senza(v.dataset.testo); });
    q.value = s.q;
    var va = function (salva) {
      var parole = senza(s.q).split(/\s+/).filter(Boolean), n = 0;
      var passa = function (v, t, c) { return (!t || v.dataset.cat === t) && (!c || v.dataset.comune === c) && parole.every(function (p) { return v._t.indexOf(p) > -1; }); };
      voci.forEach(function (v) { v.hidden = !passa(v, s.t, s.c); if (!v.hidden) n++; });
      cat.forEach(function (b) { b.setAttribute('aria-pressed', b.value === s.t); $('span', b).textContent = voci.filter(function (v) { return passa(v, b.value, s.c); }).length; });
      com.forEach(function (b) { b.setAttribute('aria-pressed', b.value === s.c); });
      sel.value = s.c;
      $('#quanti').textContent = n === 0 ? 'Nessun lavoro con questi criteri' : n === 1 ? '1 lavoro' : n + ' lavori';
      $('#azzera').hidden = !(s.t || s.c || s.q);
      $('.altri', reg).hidden = !$$('.altri li', reg).some(function (v) { return !v.hidden; });
      if (salva) {
        /* con meno risultati la pagina si accorcia: si torna all'inizio dell'elenco, su telefono i filtri stanno sopra e non serve */
        var st = $('.stato', reg); if (st.getBoundingClientRect().top < $('.testa').offsetHeight) scrollTo(0, scrollY + st.getBoundingClientRect().top - $('.testa').offsetHeight - 24);
        var u = new URLSearchParams(); if (s.t) u.set('tipo', s.t); if (s.c) u.set('comune', s.c); if (s.q) u.set('cerca', s.q);
        history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : ''));
      }
    };
    cat.forEach(function (b) { b.addEventListener('click', function () { s.t = b.value; va(1); }); });
    com.forEach(function (b) { b.addEventListener('click', function () { s.c = s.c === b.value ? '' : b.value; va(1); }); });
    sel.addEventListener('change', function () { s.c = sel.value; va(1); });
    q.addEventListener('input', function () { s.q = q.value.trim(); va(1); });
    $('#azzera').addEventListener('click', function () { s = { t: '', c: '', q: '' }; q.value = ''; va(1); q.focus(); });
    va();
  }

  /* Contatti: che cosa preparare, secondo il lavoro scelto */
  var pr = $('.prepara');
  if (pr) {
    var liste = JSON.parse($('#liste').textContent), rad = $$('input[name=lavoro]');
    var aggiorna = function () {
      var r = rad.filter(function (x) { return x.checked; })[0]; if (!r) return;
      $('ul', pr).innerHTML = ''; liste[r.value].forEach(function (t) { var li = document.createElement('li'); li.textContent = t; $('ul', pr).appendChild(li); });
    };
    var vuole = new URLSearchParams(location.search).get('lavoro');
    rad.forEach(function (r) { if (r.value === vuole) r.checked = true; r.addEventListener('change', aggiorna); }); aggiorna();
    var rif = new URLSearchParams(location.search).get('immobile');
    if (rif && /^[123]D$/.test(rif)) $('#messaggio').value = 'Vorrei informazioni sull\'appartamento ' + rif + ' a Montemaggiori, Castelfiorentino.';
  }
})();
