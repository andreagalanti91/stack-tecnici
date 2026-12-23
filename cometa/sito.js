/* CoMETA: interblocco spiegato, colori, confronto, scelta guidata, ricerca. Usa window.SITO da istituzionale.js */
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, R = S.radice;
  function el(t, a, x) { var n = document.createElement(t); for (var k in a || {}) n.setAttribute(k, a[k]); if (x != null) n.textContent = x; return n; }
  function scrivi(par) { var q = par.toString(); history.replaceState(null, '', location.pathname + (q ? '?' + q : '') + location.hash); }
  var URLP = new URLSearchParams(location.search);

  /* Interblocco */
  var T = {
    1: ['La porta esterna è chiusa, quella interna anche. La persona chiede di entrare.', 'Si apre solo la porta esterna. Quella interna resta bloccata, qualunque cosa succeda.', 'Le due porte sono chiuse. La cabina verifica che ci sia una sola persona, eventuali metalli e, se previsto, l’identità.', 'Il controllo è andato bene: si apre la porta interna. L’esterna non può aprirsi.'],
    2: ['Due persone si presentano insieme alla porta esterna.', 'La porta esterna si apre ed entrano tutte e due.', 'Il peso o i sensori dicono che nella cabina c’è più di una persona. La porta interna resta chiusa.', 'Si riapre la porta esterna: devono uscire e rientrare una alla volta.']
  };
  $$('.inter').forEach(function (b) {
    var d = $('.inter-d', b), s = $('.inter-s', b), bt = $$('.passi button', b);
    function mostra(p) {
      d.dataset.passo = p; s.textContent = T[d.dataset.chi][p];
      bt.forEach(function (x, i) { x.setAttribute('aria-pressed', i === p); });
    }
    bt.forEach(function (x, i) { x.addEventListener('click', function () { mostra(i); }); });
    $$('input', b).forEach(function (i) { i.addEventListener('change', function () { d.dataset.chi = i.value; mostra(0); }); });
    s.textContent = T[1][0];
  });

  /* Colori della scheda */
  $$('.colori input').forEach(function (i) {
    i.addEventListener('change', function () {
      var f = $('.sch-i'), n = new Image();
      n.onload = function () { f.src = n.src; f.width = n.naturalWidth; f.height = n.naturalHeight; f.alt = $('h1').textContent + ', colore ' + i.value.toLowerCase(); };
      n.src = R + 'img/' + i.dataset.img + '.webp';
      $('.colori output').textContent = i.value;
    });
  });

  /* Pannelli Co170 */
  var ca = $('#calc');
  if (ca) {
    var conta = function () {
      var l = parseFloat($('#k-l').value.replace(',', '.')), v = $('#k-c').value.split(','), o = $('output', ca);
      if (!(l > 0)) { o.textContent = 'Scrivi una lunghezza in metri.'; return; }
      var n = Math.ceil(l / .3 - 1e-6);
      o.textContent = n + (n === 1 ? ' pannello' : ' pannelli') + ', circa ' + (n * v[1]).toLocaleString('it-IT') + ' kg in totale';
    };
    ca.addEventListener('input', conta); ca.addEventListener('submit', function (e) { e.preventDefault(); }); conta();
  }

  /* Contatti: prodotto già scritto */
  var arg = $('#c-argomento');
  if (arg && URLP.get('prodotto')) arg.value = URLP.get('prodotto').slice(0, 240);

  var dati = $('#dati') ? JSON.parse($('#dati').textContent) : [], per = {};
  dati.forEach(function (x) { per[x.id] = x; });
  function ingombro(x) { return x.tondo ? 'Ø ' + x.L + ' mm' : x.L + ' × ' + x.P + ' mm'; }

  /* Confronto */
  if ($('#conf-t')) {
    var sel = [$('#s0'), $('#s1'), $('#s2')], K = ['a', 'b', 'c'], da = K.map(function (k) { return URLP.get(k); });
    if (!da.some(function (x) { return per[x]; })) da = ['co135', 'co138', 'co146'];
    else if (!da[1]) da[1] = da[0] === 'co138' ? 'co135' : 'co138';
    sel.forEach(function (s, i) { s.value = per[da[i]] ? da[i] : ''; });
    var righe = [['Tipo', function (x) { return x.t; }], ['Ingombro', ingombro], ['Altezza', function (x) { return x.H + ' mm'; }], ['Passaggio utile', function (x) { return x.id === 'co156' ? 'da 900 a 1200 mm' : x.w + ' mm'; }],
      ['Protezione del vetro', function (x) { return x.v; }], ['Classe antieffrazione', function (x) { return x.rc || 'Non indicata'; }], ['Passaggio da 90 cm', function (x) { return x.sedia ? 'Sì' : 'No'; }],
      ['Persone all’ora', function (x) { return x.ora ? 'Fino a ' + x.ora : 'Non indicato'; }], ['Pavimento', function (x) { return x.pav || 'Non indicato'; }], ['Peso', function (x) { return x.kg === '—' ? 'Non indicato' : x.kg + ' kg'; }], ['Si monta in parti', function (x) { return x.smonta ? 'Sì' : 'Non indicato'; }]];
    var disegna = function () {
      var v = sel.map(function (s) { return per[s.value]; }).filter(Boolean), p = $('#conf-p'), t = $('#conf-t');
      p.textContent = ''; t.textContent = '';
      var q = new URLSearchParams(); v.forEach(function (x, i) { q.set(K[i], x.id); }); scrivi(q);
      if (!v.length) { p.append(el('p', {}, 'Scegli almeno un modello per vedere pianta e dati.')); return; }
      t.style.setProperty('--n', v.length); p.style.gridTemplateColumns = 'repeat(' + v.length + ',minmax(0,1fr))';
      v.forEach(function (x) {
        var d = el('div'), im = el('img', { src: R + 'img/' + x.img + '.webp', alt: x.n }); d.append(im);
        d.insertAdjacentHTML('beforeend', x.pianta); p.append(d);
      });
      var larg = Math.max.apply(null, v.map(function (x) { return x.L; })) + 80, w = p.firstChild.clientWidth, pad = parseFloat(getComputedStyle(p.firstChild).paddingLeft) * 2;
      p.style.setProperty('--s', Math.min(.2, (w - pad) / larg).toFixed(4) + 'px');
      var h = t.createTHead().insertRow(); h.append(el('th', { scope: 'col' }, ''));
      v.forEach(function (x) { var c = el('th', { scope: 'col' }), a = el('a', { href: R + 'prodotti/' + x.id + '/' }, x.n); c.append(a); h.append(c); });
      var b = t.createTBody();
      righe.forEach(function (r) {
        var tr = b.insertRow(), val = v.map(r[1]); tr.append(el('th', { scope: 'row' }, r[0]));
        if (val.some(function (z) { return z !== val[0]; })) tr.className = 'div';
        val.forEach(function (z) { tr.append(el('td', {}, z)); });
      });
    };
    sel.forEach(function (s) { s.addEventListener('change', disegna); }); disegna();
    var att; addEventListener('resize', function () { clearTimeout(att); att = setTimeout(disegna, 150); });
    $('#copia').addEventListener('click', function () {
      var e = $('.conf .esito'), ok = function () { e.textContent = 'Link copiato.'; }, no = function () { e.textContent = 'Copia il link dalla barra degli indirizzi.'; };
      if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(ok, no); else no();
    });
  }

  /* Scelta guidata */
  var tr = $('#trova');
  if (tr) {
    ['uso', 'sedia', 'rc'].forEach(function (k) { var i = $('input[name="' + k + '"][value="' + (URLP.get(k) || '').replace(/[^a-z0-9]/g, '') + '"]', tr); if (i) i.checked = true; });
    var la = $('#largh'); if (+URLP.get('largh') >= 100 && +URLP.get('largh') < 260) la.value = +URLP.get('largh');
    var lib = function (x) { return x.bat || x.roto; };
    var calcola = function () {
      var u = $('[name=uso]:checked', tr).value, se = $('[name=sedia]:checked', tr).value, rc = +$('[name=rc]:checked', tr).value, l = +la.value, tutto = l >= 260;
      $('.slitta output').textContent = tutto ? 'Oltre 2,50 m' : (l / 100).toFixed(2).replace('.', ',') + ' m';
      var q = new URLSearchParams(); if (u) q.set('uso', u); if (se) q.set('sedia', se); if (rc) q.set('rc', rc); if (!tutto) q.set('largh', l); scrivi(q);
      var detto = $$('fieldset', tr).map(function (z) { var c = $('input:checked', z); return c && c.value ? c.nextElementSibling.textContent : ''; }).filter(Boolean); if (!tutto) detto.push('larghezza ' + $('.slitta output').textContent);
      var inv = $('.chiusa .btn'); inv.href = inv.href.split('?')[0] + (detto.length ? '?prodotto=' + encodeURIComponent(detto.join(', ')) : '');
      var si = [], no = [];
      dati.forEach(function (x) {
        var m = [], p = 0, n = '', cl = +((x.rc.match(/RC(\d)/) || [])[1] || 0), gir = x.id === 'co146', L = gir && !tutto && l < 180 ? 1600 : x.L;
        if (u === 'bussola') { if (x.fam === 'bussole') { m.push('una persona alla volta'); p += 3; } else if (gir) { m.push('ferma chi si accoda'); p += 1; } else n = 'non controlla la presenza singola'; }
        if (u === 'flusso') { if (gir) { m.push('passaggio continuo'); p += 4; } else if (x.ora) { m.push('fino a ' + x.ora + ' persone all’ora'); p += 2; } else if (x.roto) { m.push('apre l’intero varco'); p += 2; } else n = 'pensata per flussi ridotti'; }
        if (u === 'uscita') { if (x.id === 'co156') { m.push('maniglione antipanico EN 1125'); p += 4; } else if (x.id === 'co158') { m.push('conforme all’uso come uscita di emergenza'); p += 3; } else n = 'non è un’uscita di emergenza'; }
        if (u === 'chiuso') { if (x.id === 'co155') { m.push('porta cieca con 11 punti di chiusura'); p += 4; } else if (x.id === 'filtro-biometrico') { m.push('verifica l’identità prima di aprire'); p += 3; } else if (x.id === 'co156' || x.id === 'ct484' || x.id === 'ct496') { m.push('adatta ai locali tecnici'); p += 2; } else n = 'nata per ingressi con pubblico'; }
        if (!n && se) { if (x.w >= 900) { m.push('passaggio da ' + (x.id === 'co156' ? '900 a 1200' : x.w) + ' mm'); p += 1; } else n = 'passaggio di soli ' + x.w + ' mm'; }
        if (!n && rc) { if (cl >= rc) { m.push('classe ' + x.rc.replace(/^RC/, 'RC')); p += /opzione/.test(x.rc) ? 1 : 2; } else n = 'classe ' + (cl ? 'RC' + cl : 'RC non indicata'); }
        if (!n && !tutto) { if (L <= l * 10) m.push('entra in ' + (l / 100).toFixed(2).replace('.', ',') + ' m' + (L !== x.L ? ' con il diametro 1600' : '')); else n = 'larga ' + L + ' mm'; }
        if (n) no.push([x, n]); else si.push([x, m, p]);
      });
      si.sort(function (a, b) { return b[2] - a[2]; });
      $('#tr-n').textContent = si.length ? (si.length === 1 ? 'Un modello adatto' : si.length + ' modelli adatti') : 'Nessun modello di serie risponde a tutte le richieste. Prova ad allargare un criterio oppure scrivici: valutiamo una soluzione su misura.';
      $('.tr-vai .btn').textContent = si.length === 1 ? 'Vedi il modello adatto' : si.length ? 'Vedi i ' + si.length + ' modelli adatti' : 'Nessun modello: vedi perché';
      var ul = $('#tr-l'); ul.textContent = '';
      si.forEach(function (r) {
        var x = r[0], li = el('li'), a = el('a', { href: R + 'prodotti/' + x.id + '/' }), d = el('div');
        a.append(el('img', { src: R + 'img/' + x.img + '.webp', alt: '', loading: 'lazy' }));
        d.append(el('b', {}, x.n), el('span', {}, x.f)); if (r[1].length) { var t = r[1].join(', '); d.append(el('span', { 'class': 'perche' }, t.charAt(0).toUpperCase() + t.slice(1))); }
        a.append(d); li.append(a); ul.append(li);
      });
      var nl = $('#tr-no ul'); nl.textContent = ''; $('#tr-no').hidden = !no.length;
      no.forEach(function (r) { var li = el('li'); li.append(el('b', {}, r[0].n), ': ' + r[1]); nl.append(li); });
    };
    tr.addEventListener('input', calcola); tr.addEventListener('submit', function (e) { e.preventDefault(); }); calcola();
  }

  /* Ricerca */
  var q = $('#q');
  if (q) {
    var ind = null, norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' '); };
    var cerca = function () {
      var t = norm(q.value).trim(), n = $('#ce-n'), ul = $('#ce-l'); ul.textContent = '';
      var pr = new URLSearchParams(); if (t) pr.set('q', q.value.trim()); scrivi(pr);
      if (t.length < 2) { n.textContent = 'Prova con una sigla, per esempio Co156, oppure con una parola come caveau.'; return; }
      var w = t.split(/\s+/).map(function (z) { return z.length > 5 ? z.replace(/[aeio]$/, '') : z; }), out = [];
      ind.forEach(function (x) {
        var a = norm(x[0]), b = norm(x[1] + ' ' + x[4] + ' ' + x[3]), p = 0;
        for (var i = 0; i < w.length; i++) { if (a.indexOf(w[i]) === 0) p += 6; else if (a.indexOf(w[i]) > -1) p += 4; else if (b.indexOf(w[i]) > -1) p += 1; else return; }
        out.push([p, x]);
      });
      out.sort(function (a, b) { return b[0] - a[0]; });
      n.textContent = out.length ? (out.length === 1 ? 'Un risultato' : out.length + ' risultati') : 'Nessun risultato. Controlla la sigla o prova con una parola più generale.';
      out.slice(0, 30).forEach(function (r) { var x = r[1], li = el('li'), a = el('a', { href: R + x[2] }); a.append(el('b', {}, x[0]), el('i', {}, x[3]), el('span', {}, x[1])); li.append(a); ul.append(li); });
    };
    $('#cerca').addEventListener('submit', function (e) { e.preventDefault(); });
    fetch(R + 'indice.json').then(function (r) { return r.json(); }).then(function (j) { ind = j; q.value = URLP.get('q') || ''; cerca(); q.addEventListener('input', cerca); if (!q.value && matchMedia('(pointer:fine)').matches) q.focus(); })
      .catch(function () { $('#ce-n').textContent = 'La ricerca non è disponibile in questo momento. Usa il menu Prodotti.'; });
  }
})();
