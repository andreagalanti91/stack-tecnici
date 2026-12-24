/* Italnoleggi: lista cantiere, filtri del catalogo, ricerca con suggerimenti, confronto, patentino. */
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, R = SITO.radice, CH = 'italnoleggi-lista', indice = null;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function dati() { return indice || (indice = fetch(R + 'indice.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(function (e) { indice = null; throw e; })); }
  function semplice(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function foto(m) { var i = el('img', m.ft ? 'piena' : 'scont'); i.src = R + 'img/m/' + m.i + '-s.webp'; i.width = m.s[0]; i.height = m.s[1]; i.alt = ''; return i; }

  /* ---- Lista cantiere: [{i, n, q, m}] nella memoria del browser */
  function leggi() { try { var l = JSON.parse(localStorage.getItem(CH)); return Array.isArray(l) ? l : []; } catch (e) { return []; } }
  function scrivi(l) { try { localStorage.setItem(CH, JSON.stringify(l)); } catch (e) {} segna(); }
  function segna() {
    var l = leggi(), n = l.reduce(function (a, x) { return a + x.q; }, 0);
    $$('.lista-n').forEach(function (s) { s.textContent = n; s.hidden = !n; });
    var b = $('.lista-b'); if (b) b.setAttribute('aria-label', n ? 'Lista cantiere, ' + n + (n === 1 ? ' macchina' : ' macchine') : 'Lista cantiere');
    $$('.agg,.agg-g').forEach(function (p) {
      var si = l.some(function (x) { return x.i === p.dataset.id; }), t = si ? 'Nella lista' : 'Aggiungi alla lista';
      p.setAttribute('aria-pressed', si); ($('span', p) || p).textContent = t;
      if (p.classList.contains('agg')) p.setAttribute('aria-label', (si ? 'Togli ' : 'Aggiungi ') + p.dataset.nome + (si ? ' dalla lista cantiere' : ' alla lista cantiere'));
    });
  }
  document.addEventListener('click', function (ev) {
    var p = ev.target.closest('.agg,.agg-g'); if (!p) return;
    var l = leggi(), k = l.findIndex(function (x) { return x.i === p.dataset.id; });
    if (k >= 0) l.splice(k, 1); else l.push({ i: p.dataset.id, n: p.dataset.nome, q: 1, m: 'Noleggio' });
    scrivi(l);
  });
  addEventListener('storage', function (e) { if (e.key === CH) { segna(); if ($('#lista')) disegna(); } });
  segna();

  var ul = $('#lista');
  function disegna() {
    var l = leggi(); ul.textContent = ''; $('#lista-v').hidden = !!l.length; $('#lista-z').hidden = !l.length;
    l.forEach(function (x, k) {
      var li = el('li'), p = el('span', 'palco'), i = el('img', 'scont'), t = el('div'), a = el('a', '', x.n), o = el('div', 'lista-o'), s = el('select'), q = el('span', 'qta'), out = el('output', '', x.q), via = el('button', 'togli', '×');
      i.src = R + 'img/m/' + x.i + '-s.webp'; i.alt = ''; p.append(i); a.href = R + 'macchine/' + x.i + '/';
      s.setAttribute('aria-label', 'Noleggio o acquisto, ' + x.n);
      ['Noleggio', 'Acquisto', 'Da valutare'].forEach(function (v) { var op = el('option', '', v); op.selected = v === x.m; s.append(op); });
      s.addEventListener('change', function () { var w = leggi(); w[k].m = s.value; scrivi(w); });
      [['−', -1, 'Una in meno, '], ['+', 1, 'Una in più, ']].forEach(function (v, j) {
        var b = el('button', '', v[0]); b.type = 'button'; b.setAttribute('aria-label', v[2] + x.n);
        b.addEventListener('click', function () { var w = leggi(); w[k].q = Math.max(1, Math.min(99, w[k].q + v[1])); out.textContent = w[k].q; scrivi(w); });
        q.append(b); if (!j) q.append(out);
      });
      via.type = 'button'; via.setAttribute('aria-label', 'Togli ' + x.n);
      via.addEventListener('click', function () { var w = leggi(); w.splice(k, 1); scrivi(w); disegna(); var f = $('.togli', ul) || $('#lista-v a'); if (f) f.focus(); });
      o.append(q, s); t.append(a, o); li.append(p, t, via); ul.append(li);
    });
  }
  if (ul) {
    disegna();
    $('#svuota').addEventListener('click', function () { scrivi([]); disegna(); $('#lista-v a').focus(); });
    var ml = $('#m-lista');
    ml.testoExtra = function () { var l = leggi(); return l.length ? 'Macchine richieste:\n' + l.map(function (x) { return '- ' + x.q + ' x ' + x.n + ' (' + x.m.toLowerCase() + ')'; }).join('\n') : ''; };
    var dal = $('input[name="Dal"]', ml), al = $('input[name="Al"]', ml);
    dal.min = new Date().toISOString().slice(0, 10);
    dal.addEventListener('change', function () { al.min = dal.value; if (al.value && al.value < dal.value) al.value = dal.value; });
  }

  /* ---- Filtri del catalogo */
  var ff = $('#filtri');
  if (ff) {
    var macs = $('#macs'), voci = $$('.mac', macs), PASSO = 36, limite = PASSO, base = voci.slice(), NOMI = ['q', 'fam', 'g', 'marca', 'peso', 'kv', 'ord', 'nol', 'el'];
    voci.forEach(function (v) { v._t = semplice([v.dataset.marca, $('.mac-n', v).textContent, v.dataset.g, v.dataset.fam.replace(/-/g, ' ')].join(' ')); v._t += ' ' + v._t.replace(/[\s-]/g, ''); });
    var campo = function (n) { return ff.elements[n]; }, val = function (n) { var c = campo(n); return !c ? '' : c.type === 'checkbox' ? (c.checked ? '1' : '') : c.type === 'range' ? (+c.value ? c.value : '') : c.value.trim(); };
    if (innerWidth <= 760) $('details', ff).open = false;
    var qs = new URLSearchParams(location.search);
    NOMI.forEach(function (n) { var c = campo(n), v = qs.get(n); if (!c || !v) return; if (c.type === 'checkbox') c.checked = v === '1'; else c.value = v; });
    var filtra = function (tieni) {
      if (tieni !== true) limite = PASSO;
      var v = {}; NOMI.forEach(function (n) { v[n] = val(n); });
      var parole = semplice(v.q).split(/\s+/).filter(function (p) { return p && !/^(da|di|per|con|a|in|e|tonnellate|tonnellata|t|metri|metro|m)$/.test(p); });
      var num = v.q.match(/(\d+(?:[.,]\d+)?)\s*(t\b|tonnellat|m\b|metri)/i), nv = num ? parseFloat(num[1].replace(',', '.')) : 0, nt = num && /^t/i.test(num[2]);
      if (num) parole = parole.filter(function (p) { return !/^\d+(?:[.,]\d+)?(t|m)?$/.test(p); });
      var ok = voci.filter(function (c) {
        var d = c.dataset, ps = +d.peso, k = +d.kv;
        return parole.every(function (p) { var r = p.length > 4 ? p.slice(0, -1) : p; return c._t.indexOf(r) >= 0; })
          && (!nv || (nt ? ps >= nv * 700 && ps <= nv * 1400 : k >= nv * .85 && k <= nv * 1.35))
          && (!v.fam || d.fam === v.fam) && (!v.g || d.g === v.g) && (!v.marca || d.marca === v.marca) && (!v.peso || (ps && ps <= +v.peso)) && (!v.kv || k >= +v.kv) && (!v.nol || d.nol === '1') && (!v.el || d.el === '1');
      });
      var ord = { su: function (a, b) { return (+a.dataset.peso || 1e9) - (+b.dataset.peso || 1e9); }, giu: function (a, b) { return b.dataset.peso - a.dataset.peso; }, nome: function (a, b) { return a._t < b._t ? -1 : 1; } }[v.ord];
      var tutte = ord ? base.slice().sort(ord) : base;
      if (macs._o !== v.ord) { macs._o = v.ord; macs.append.apply(macs, tutte); }
      var n = 0; tutte.forEach(function (c) { var si = ok.indexOf(c) >= 0; if (si) n++; c.hidden = !si || n > limite; });
      $('#conta').textContent = n === 1 ? '1 macchina' : n + ' macchine'; $('#nessuna').hidden = !!n;
      var al = $('#altre'); al.hidden = n <= limite; al.textContent = 'Mostra altre ' + Math.min(PASSO, n - limite) + ' di ' + n;
      var kv = campo('kv'); if (kv) $('#kv-o').textContent = kv.value.replace('.', ',') + ' ' + kv.dataset.u;
      var o = new URLSearchParams(); NOMI.forEach(function (x) { if (v[x]) o.set(x, v[x]); });
      $('#azzera').hidden = !String(o); history.replaceState(null, '', (String(o) ? '?' + o : location.pathname) + location.hash);
    };
    macs._o = ''; ff.addEventListener('input', filtra); ff.addEventListener('submit', function (e) { e.preventDefault(); });
    ff.addEventListener('reset', function () { setTimeout(filtra); }); filtra();
    $('#altre').addEventListener('click', function () { var prima = $$('.mac:not([hidden])', macs).length; limite += PASSO; filtra(true); var x = $$('.mac:not([hidden]) > a', macs)[prima]; if (x) x.focus({ preventScroll: true }); });
    if (location.hash === '#cerca') $('#cerca').focus();
  }

  /* ---- Suggerimenti: usati in home (apre la scheda) e nel confronto (aggiunge) */
  function suggerisci(inp, box, scegli, stato) {
    var t, ora = -1;
    function chiudi() { box.hidden = true; ora = -1; }
    function cerca() {
      var p = semplice(inp.value).split(/\s+/).filter(Boolean); if (p.join('').length < 2) return chiudi();
      dati().then(function (l) {
        if (semplice(inp.value).split(/\s+/).filter(Boolean).join() !== p.join()) return;
        var r = l.filter(function (m) { var s = semplice(m.n + ' ' + m.g + ' ' + m.f); s += ' ' + s.replace(/[\s-]/g, ''); return p.every(function (x) { return s.indexOf(x) >= 0; }); }).slice(0, 6);
        box.textContent = ''; ora = -1;
        r.forEach(function (m) {
          var a = el(scegli ? 'button' : 'a'); if (scegli) { a.type = 'button'; a.addEventListener('click', function () { inp.value = ''; chiudi(); scegli(m); }); } else a.href = R + 'macchine/' + m.i + '/';
          var tx = el('span', '', m.n); tx.append(el('small', '', m.g)); a.append(foto(m), tx); box.append(a);
        });
        box.hidden = !r.length; if (stato) stato.textContent = r.length ? r.length + ' suggerimenti' : '';
      }).catch(chiudi);
    }
    inp.addEventListener('input', function () { clearTimeout(t); t = setTimeout(cerca, 120); });
    inp.addEventListener('focus', function () { dati().catch(function () {}); if (inp.value) cerca(); });
    inp.form.addEventListener('keydown', function (e) {
      var v = $$('a,button', box); if (e.key === 'Escape' && !box.hidden) { chiudi(); inp.focus(); }
      if (box.hidden || !v.length || (e.key !== 'ArrowDown' && e.key !== 'ArrowUp')) return;
      e.preventDefault(); ora = document.activeElement === inp ? (e.key === 'ArrowDown' ? 0 : v.length - 1) : v.indexOf(document.activeElement) + (e.key === 'ArrowDown' ? 1 : -1);
      if (ora < 0 || ora >= v.length) inp.focus(); else v[ora].focus();
    });
    document.addEventListener('click', function (e) { if (!inp.form.contains(e.target)) chiudi(); });
    inp.form.addEventListener('focusout', function (e) { if (e.relatedTarget && !inp.form.contains(e.relatedTarget)) chiudi(); });
    return function () { var b = $('button', box); if (!box.hidden && b) b.click(); };
  }
  if ($('.cerca-g')) suggerisci($('#q'), $('.sugg'), null, $('#sugg-t'));

  /* ---- Confronto */
  var cf = $('#cf');
  if (cf) {
    var ids = (new URLSearchParams(location.search).get('m') || '').split(',').filter(Boolean).slice(0, 3), vuoto = cf.innerHTML;
    var mostra = function () {
      history.replaceState(null, '', ids.length ? '?m=' + ids.join(',') : location.pathname); $('#cf-es').hidden = !!ids.length;
      if (!ids.length) { cf.innerHTML = vuoto; return; }
      dati().then(function (l) {
        var ms = ids.map(function (i) { return l.find(function (m) { return m.i === i; }); }).filter(Boolean); ids = ms.map(function (m) { return m.i; });
        var w = el('div', 'cf-t'), t = el('table'), h = el('thead'), r = el('tr'), b = el('tbody'); w.tabIndex = 0; w.setAttribute('role', 'region'); w.setAttribute('aria-label', 'Tabella di confronto'); t.style.setProperty('--n', ms.length);
        r.append(el('td'));
        ms.forEach(function (m) {
          var th = el('th'), p = el('span', 'palco'), a = el('a', '', m.n), x = el('button', 'link', 'Togli'); th.scope = 'col'; p.append(foto(m)); a.href = R + 'macchine/' + m.i + '/'; x.type = 'button'; x.setAttribute('aria-label', 'Togli ' + m.n);
          x.addEventListener('click', function () { ids = ids.filter(function (i) { return i !== m.i; }); mostra(); $('#cf-q').focus(); }); th.append(p, a, x); r.append(th);
        });
        h.append(r);
        var campi = [['Tipo', function (m) { return m.g; }], ['Marca', function (m) { return m.m; }], ['Noleggio', function (m) { return m.nol ? 'In catalogo noleggio' : 'Su richiesta'; }], ['Alimentazione elettrica', function (m) { return m.el ? 'Sì' : 'No'; }]], visti = {};
        ms.forEach(function (m) { m.d.forEach(function (d) { var k = d[0]; if (!visti[k]) { visti[k] = 1; campi.push([k, function (x) { var y = x.d.find(function (z) { return z[0] === k; }); return y ? y[1] : null; }]); } }); });
        campi.forEach(function (c) {
          var v = ms.map(c[1]), tr = el('tr'), th = el('th', '', c[0]), div = ms.length > 1 && v.some(function (x) { return x !== v[0]; }); th.scope = 'row'; tr.append(th);
          v.forEach(function (x) { tr.append(el('td', x == null ? 'manca' : div ? 'div' : '', x == null ? 'non indicato' : x)); }); b.append(tr);
        });
        t.append(h, b); w.append(t); cf.textContent = ''; cf.append(w);
        if (ids.length === 3) cf.append(el('p', 'mini', 'Puoi confrontare fino a tre macchine. Togline una per cambiarla.'));
      }).catch(function () { cf.textContent = 'Non riusciamo a caricare i dati. Controlla la connessione e ricarica la pagina.'; });
    };
    var primo = suggerisci($('#cf-q'), $('.sugg', $('#cf-cerca')), function (m) { if (ids.indexOf(m.i) < 0) { if (ids.length === 3) ids.pop(); ids.push(m.i); } mostra(); });
    $('#cf-cerca').addEventListener('submit', function (e) { e.preventDefault(); primo(); });
    mostra();
  }

  /* ---- Patentino */
  var pat = $('#pat');
  if (pat) {
    var PT = { 'escavatori': ['Sì, serve. Il corso per escavatori dura 10 ore. Dal 2025 vale anche per i mini.', 'mmt'], 'pale-e-terne': ['Sì, per pale gommate e terne. Ogni corso dura 10 ore. Per le mini pale chiamaci: dipende dal modello.', 'mmt'],
      'dumper': ['Dipende dal peso. Per i cingolati grandi serve il corso autoribaltabili, 10 ore. Per i mini dumper basta la formazione sul mezzo.', 'mmt'], 'piattaforme-aeree': ['Sì, sempre. Il corso dura 8 ore, oppure 10 se vuoi usare sia quelle con stabilizzatori sia quelle senza.', 'ple'],
      'carrelli-elevatori': ['Sì, se l\'operatore è a bordo. Il corso parte da 12 ore. Per i transpallet con operatore a terra basta la formazione sul mezzo.', 'carrelli'] };
    pat.addEventListener('change', function () {
      var r = $('.pat-r'), x = PT[pat.value]; r.textContent = !pat.value ? 'Ti diciamo se serve il patentino e quante ore dura il corso.' : x ? x[0] + ' ' : 'Non è prevista un\'abilitazione specifica. Il datore di lavoro deve comunque formare e addestrare chi usa la macchina.';
      if (x) { var a = el('a', '', 'Vedi il corso'); a.href = '#' + x[1]; r.append(a); }
    });
  }

  /* ---- Fila in scala: frecce */
  var fila = $('.fila');
  if (fila) {
    var fb = $$('.fila-b'), agg = function () { fb[0].disabled = fila.scrollLeft < 8; fb[1].disabled = fila.scrollLeft + fila.clientWidth > fila.scrollWidth - 8; };
    fb.forEach(function (b) { b.addEventListener('click', function () { fila.scrollBy({ left: b.dataset.d * fila.clientWidth * .75, behavior: SITO.calmo ? 'auto' : 'smooth' }); }); });
    fila.addEventListener('scroll', agg, { passive: true }); addEventListener('resize', agg); agg();
  }

  /* ---- Nome della macchina già scritto nei moduli, se si arriva da una scheda */
  var mid = new URLSearchParams(location.search).get('macchina'), cm = $('input[name="Macchina"]');
  if (mid && cm) dati().then(function (l) { var m = l.find(function (x) { return x.i === mid; }); if (m && !cm.value) cm.value = m.n; }).catch(function () {});
})();
