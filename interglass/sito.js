/* Interglass: lista campioni, catalogo con filtri e confronto in scala, configuratore del fiasco, calcolo del vetro. */
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, R = SITO.radice, CH = 'interglass-campioni';
  function leggi() { try { return JSON.parse(localStorage.getItem(CH)) || []; } catch (e) { return []; } }
  function scrivi(l) { try { localStorage.setItem(CH, JSON.stringify(l)); } catch (e) {} conta(); }
  function conta() { var n = leggi().length; $$('.lista-n').forEach(function (s) { s.textContent = n; s.hidden = !n; }); }
  function aggiungi(v) { var l = leggi(); if (!l.some(function (x) { return x.t === v.t; })) l.push(v); scrivi(l); }
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x) n.textContent = x; return n; }
  conta();
  var dati = $('#dati') ? JSON.parse($('#dati').textContent) : null;
  var file = function (i) { return R + 'img/b' + ('0' + i).slice(-2) + '.webp'; };

  /* Scaffale: il nome della bottiglia sotto il puntatore */
  $$('.scaffale').forEach(function (s) {
    var d = s.nextElementSibling && $('.scaffale-t', s.nextElementSibling); if (!d) return; var base = d.textContent;
    $$('a', s).forEach(function (a) {
      ['pointerenter', 'focus'].forEach(function (k) { a.addEventListener(k, function () { d.textContent = a.dataset.t; }); });
      ['pointerleave', 'blur'].forEach(function (k) { a.addEventListener(k, function () { d.textContent = base; }); });
    });
  });

  /* Settori in home: la voce indicata mostra il suo video */
  var voci = $$('.sett-l a');
  voci.forEach(function (a) {
    function su() {
      if (a.classList.contains('su')) return;
      voci.forEach(function (x) { x.classList.toggle('su', x === a); });
      $$('.sett-m').forEach(function (m) {
        var si = m.dataset.i === a.dataset.i; m.hidden = !si; var v = $('.vid', m); if (v && v.vaia) v.vaia(si);
      });
    }
    a.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') su(); }); a.addEventListener('focus', su);
  });

  /* Catalogo */
  var ff = $('#filtri');
  if (ff) {
    var arts = $$('.art'), det = $('details', ff);
    if (innerWidth <= 1000) det.open = false;
    var q = new URLSearchParams(location.search);
    ['uso', 'cap', 'colore', 'peso'].forEach(function (k) { (q.get(k) || '').split(',').forEach(function (v) { var c = v && $('input[name="' + k + '"][value="' + CSS.escape(v) + '"]', ff); if (c) c.checked = true; }); });
    if (q.get('q')) $('#cerca').value = q.get('q');
    var CAP = { 33: [0, 33], 50: [34, 50], 75: [51, 75], 100: [76, 100], 150: [101, 200], 300: [201, 999] }, PE = { a: [0, 400], b: [401, 600], c: [601, 9999] };
    var scelti = function (k) { return $$('input[name="' + k + '"]:checked', ff).map(function (c) { return c.value; }); };
    var fra = function (n, l, m) { return !l.length || l.some(function (v) { return n >= m[v][0] && n <= m[v][1]; }); };
    var filtra = function () {
      var u = scelti('uso'), c = scelti('cap'), t = scelti('colore'), p = scelti('peso'), s = $('#cerca').value.trim().toLowerCase(), n = 0;
      arts.forEach(function (a) {
        var d = a.dataset, si = (!u.length || u.indexOf(d.uso) >= 0) && fra(+d.cl, c, CAP) && fra(+d.g, p, PE) && (!t.length || t.some(function (x) { return d.col.split(' ').indexOf(x) >= 0; })) && (!s || d.n.indexOf(s) >= 0);
        a.hidden = !si; if (si) n++;
      });
      $('#conta').textContent = n === 1 ? '1 bottiglia' : n + ' bottiglie'; $('#nessuna').hidden = !!n;
      var o = new URLSearchParams(); [['uso', u], ['cap', c], ['colore', t], ['peso', p]].forEach(function (x) { if (x[1].length) o.set(x[0], x[1].join(',')); }); if (s) o.set('q', s);
      var url = String(o).replace(/%2C/g, ','); history.replaceState(null, '', url ? '?' + url : location.pathname);
    };
    ff.addEventListener('input', filtra); ff.addEventListener('submit', function (e) { e.preventDefault(); });
    ff.addEventListener('reset', function () { setTimeout(filtra); }); filtra();
    $$('[data-vista]').forEach(function (b) { b.addEventListener('click', function () { $$('[data-vista]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); $('#arts').classList.toggle('scala', b.dataset.vista === 'scala'); }); });

    /* Confronto: fino a quattro bottiglie, stessa scala */
    var sel = [], barra = $('#confr-b'), dlg = $('#confr-d'), MAX = innerWidth < 640 ? 3 : 4;
    var segna = function () {
      $$('[data-confronta]').forEach(function (b) { var si = sel.indexOf(b.dataset.confronta) >= 0; b.setAttribute('aria-pressed', si); b.textContent = si ? 'Nel confronto, togli' : 'Confronta'; });
      barra.hidden = !sel.length; $('#confr-n').textContent = sel.length === 1 ? '1 scelta, aggiungine un\'altra' : sel.length + ' bottiglie' + (sel.length === MAX ? ', il massimo' : ''); $('#confr-a').disabled = sel.length < 2;
    };
    $('#arts').addEventListener('click', function (e) {
      var b = e.target.closest('[data-confronta]'); if (!b) return; var i = b.dataset.confronta, p = sel.indexOf(i);
      if (p >= 0) sel.splice(p, 1); else { if (sel.length === MAX) sel.shift(); sel.push(i); } segna();
    });
    $('#confr-v').addEventListener('click', function () { sel = []; segna(); });
    $('[data-chiudi]', dlg).addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    $('#confr-a').addEventListener('click', function () {
      var c = $('#confr-c'); c.textContent = '';
      var s = el('div', 'confr-s'), r = el('div', 'righello'); s.appendChild(r);
      var alta = Math.max.apply(null, sel.map(function (i) { return dati[i].mm; }));
      for (var n = 100; n < alta; n += 100) { var l = el('i'); l.style.setProperty('--mm', n); l.appendChild(el('b', '', n)); r.appendChild(l); }
      s.style.setProperty('--k', Math.min(.95, innerHeight * .46 / alta) + 'px');
      sel.forEach(function (i) { var d = el('div'), m = new Image(); m.src = file(i); m.alt = dati[i].n + ' da ' + dati[i].cl; m.style.setProperty('--mm', dati[i].mm); d.appendChild(m); s.appendChild(d); }); c.appendChild(s);
      var t = el('table'); [['Modello', function (d) { return d.n; }], ['Capacità', function (d) { return d.cl; }], ['Altezza', function (d) { return d.h ? d.h + ' mm' : 'da confermare'; }], ['Peso', function (d) { return d.g + ' g'; }], ['Colori', function (d) { return d.c.join(', '); }]].forEach(function (x) {
        var tr = el('tr'), th = el('th', '', x[0]); th.scope = 'row'; tr.appendChild(th); sel.forEach(function (i) { tr.appendChild(el('td', '', x[1](dati[i]))); }); t.appendChild(tr);
      }); c.appendChild(t); dlg.showModal();
    });
  }

  /* Scheda modello */
  var ag = $('[data-aggiungi]');
  if (ag) {
    var fb = $$('.formati [data-f]'), cb = $$('.formati [data-c]'), corr = (fb.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; })[0] || fb[0]).dataset.f;
    var agg = function () {
      fb.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === corr); }); $$('.mod-f figure').forEach(function (f) { f.hidden = f.dataset.f !== corr; });
      var ok = dati[corr].c; cb.forEach(function (b) { b.hidden = ok.indexOf(b.dataset.k) < 0; });
      if (!cb.some(function (b) { return !b.hidden && b.getAttribute('aria-pressed') === 'true'; })) { var p = cb.filter(function (b) { return !b.hidden; })[0]; cb.forEach(function (b) { b.setAttribute('aria-pressed', b === p); }); }
    };
    fb.forEach(function (b) { b.addEventListener('click', function () { corr = b.dataset.f; agg(); }); });
    cb.forEach(function (b) { b.addEventListener('click', function () { cb.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); }); }); agg();
    ag.addEventListener('click', function () {
      var c = cb.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; })[0], d = dati[corr];
      aggiungi({ t: d.n + ', ' + d.cl + ', ' + c.dataset.c.toLowerCase(), i: corr });
      var es = $('#agg'); es.textContent = 'Aggiunta: ' + d.n + ' da ' + d.cl + ', ' + c.dataset.c.toLowerCase() + '. '; var a = el('a', '', 'Apri la lista'); a.href = R + 'lista-campioni/'; es.appendChild(a);
    });
  }

  /* Lista campioni */
  var ul = $('#lista');
  if (ul) {
    var disegna = function () {
      var l = leggi(); ul.textContent = ''; $('#lista-0').hidden = !!l.length;
      l.forEach(function (x, k) {
        var li = el('li'), m = new Image(), d = el('div'), b = el('button', 'link', 'Togli'); m.src = file(x.i); m.alt = ''; d.appendChild(el('b', '', x.t)); b.type = 'button'; b.setAttribute('aria-label', 'Togli ' + x.t);
        b.addEventListener('click', function () { l.splice(k, 1); scrivi(l); disegna(); }); li.appendChild(m); li.appendChild(d); li.appendChild(b); ul.appendChild(li);
      });
    }; disegna();
    $('form[data-mail]').testoExtra = function () { var l = leggi(); return l.length ? 'Vorrei ricevere i campioni di:\n' + l.map(function (x) { return '- ' + x.t; }).join('\n') : ''; };
  }

  /* Contatti: riprende il modello o il settore da cui si arriva */
  var ms = $('#c-messaggio');
  if (ms) { var pr = new URLSearchParams(location.search), mo = pr.get('modello'); if (mo && /^[a-z0-9-]{2,40}$/.test(mo)) ms.value = 'Vorrei un preventivo per il modello ' + mo.replace(/-/g, ' ').replace(/^./, function (c) { return c.toUpperCase(); }) + '.\n'; }

  /* Fiasco su misura */
  var cp = $('#comp');
  if (cp) {
    var mar = $('#marchio'), sc = function (n) { return $('input[name="' + n + '"]:checked', cp); };
    var mostra = function () {
      var f = sc('Capacità').dataset.f, p = sc('Paglia').dataset.t, t = mar.value.toUpperCase();
      $$('.cf', cp).forEach(function (c) {
        c.hidden = c.dataset.f !== f; if (c.hidden) return; $('.cf-p', c).style.background = p === 'none' ? 'transparent' : p;
        var m = $('.cf-m', c); m.textContent = t; m.style.fontSize = Math.min(c.clientWidth * .13, c.clientWidth * .98 / Math.max(t.length, 1)) + 'px';
      });
    };
    var testo = function () { return 'fiasco ' + [sc('Capacità').value, 'lavorazione ' + sc('Lavorazione').value.toLowerCase(), 'corda ' + sc('Corda').value.toLowerCase(), 'paglia ' + sc('Paglia').value.toLowerCase()].join(', ') + (mar.value.trim() ? ', marchio ' + mar.value.trim().toUpperCase() : ''); };
    cp.addEventListener('input', mostra); addEventListener('resize', mostra); mostra(); if (document.fonts) document.fonts.ready.then(mostra);
    cp.addEventListener('submit', function (e) {
      e.preventDefault(); var n = $('#quanti').value;
      location.href = 'mailto:info@itglass.it?subject=' + encodeURIComponent('Fiasco su misura') + '&body=' + encodeURIComponent('Vorrei informazioni su questo prodotto:\n' + testo() + (n ? '\nQuantità indicativa: ' + n : ''));
      $('.esito', cp).textContent = 'Si apre il tuo programma di posta con il messaggio già scritto. Se non succede, scrivi a info@itglass.it.';
    });
    $('#comp-l').addEventListener('click', function () { var t = testo(); aggiungi({ t: t[0].toUpperCase() + t.slice(1), i: sc('Capacità').dataset.f }); $('.esito', cp).textContent = 'Aggiunto alla lista campioni.'; });
  }

  /* Quanto vetro in meno */
  var ca = $('#calc');
  if (ca) {
    var fa = function () {
      var d = +$('#ca').value - +$('#cb').value, n = Math.max(0, +$('#cq').value || 0), k = Math.round(d * n / 1000), it = function (x) { return x.toLocaleString('it-IT'); };
      $('#cr').textContent = !n ? 'Scrivi quante bottiglie usi in un anno.' : d === 0 ? 'Le due bottiglie pesano uguale.' : it(Math.abs(k)) + ' kg di vetro in ' + (d > 0 ? 'meno' : 'più') + ' all\'anno, ' + it(Math.abs(d)) + ' g a bottiglia.';
    };
    ca.addEventListener('input', fa); ca.addEventListener('submit', function (e) { e.preventDefault(); }); fa();
  }
})();
