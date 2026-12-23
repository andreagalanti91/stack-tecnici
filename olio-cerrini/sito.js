(function () {
  'use strict';
  var d = document, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu del telefono */
  var nav = $('.nav'), burger = $('.burger'), menu = $('#menu');
  function apri(si) {
    nav.classList.toggle('aperta', si); menu.classList.toggle('open', si); menu.inert = !si; burger.setAttribute('aria-expanded', si);
    d.documentElement.style.overflow = si ? 'hidden' : ''; $$('main,footer').forEach(function (x) { x.inert = si; });
  }
  if (burger) {
    menu.inert = true;
    burger.addEventListener('click', function () { apri(!menu.classList.contains('open')); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) apri(false); });
    matchMedia('(min-width:1101px)').addEventListener('change', function (m) { if (m.matches) apri(false); });
  }
  /* Tendine della barra: una aperta alla volta, si chiudono con Esc o cliccando fuori */
  var tendine = $$('.nav details');
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (menu && menu.classList.contains('open')) { apri(false); burger.focus(); }
    tendine.forEach(function (t) { if (t.open) { t.open = false; $('summary', t).focus(); } });
  });
  d.addEventListener('click', function (e) { tendine.forEach(function (t) { if (t.open && (!t.contains(e.target) || e.target.closest('a'))) t.open = false; }); });
  tendine.forEach(function (t) { t.addEventListener('focusout', function (e) { if (e.relatedTarget && !t.contains(e.relatedTarget)) t.open = false; }); });

  /* Video: si caricano vicino allo schermo, vanno solo quando si vedono */
  var piccolo = innerWidth * Math.min(devicePixelRatio || 1, 2) < 1100;
  $$('[data-video]').forEach(function (box) {
    var v = $('video', box), b = $('button', box), voluto = !calmo;
    v.muted = true; b.hidden = false;
    function stato() { b.classList.toggle('ferma', v.paused); b.setAttribute('aria-label', v.paused ? b.dataset.avvia : b.dataset.ferma); }
    function carica() { if (!v.src) v.src = box.dataset.video + (piccolo ? '-m' : '') + '.mp4'; }
    function vai() { carica(); var p = v.play(); if (p) p.catch(stato); }
    v.addEventListener('play', stato); v.addEventListener('pause', stato); stato();
    b.addEventListener('click', function () { voluto = v.paused; if (voluto) vai(); else v.pause(); });
    new IntersectionObserver(function (x) { if (x[0].isIntersecting) { if (voluto) vai(); } else if (!v.paused) v.pause(); }, { rootMargin: '80px' }).observe(box);
  });

  /* Moduli: controllo dei campi e preparazione dell'email */
  var T = d.documentElement.lang === 'en' ? { vuoto: 'Fill in this field.', mail: 'Check the address: something like name@company.com.', ok: 'Your email app is opening with the message ready. If nothing happens, copy the message and send it to ', copia: 'Copy the message', fatto: 'Copied' }
    : { vuoto: 'Compila questo campo.', mail: 'Controlla l’indirizzo: serve qualcosa come nome@azienda.it.', ok: 'Si apre il tuo programma di posta con il messaggio pronto. Se non succede nulla, copia il messaggio e mandalo a ', copia: 'Copia il messaggio', fatto: 'Copiato' };
  function errore(c) {
    var t = c.required && !c.value.trim() ? T.vuoto : c.type === 'email' && c.value && !/^\S+@\S+\.\S{2,}$/.test(c.value) ? T.mail : '', s = d.getElementById(c.id + '-e');
    if (s) s.textContent = t; if (t) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid'); return t;
  }
  $$('form[data-mail]').forEach(function (f) {
    f.noValidate = true;
    f.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid')) errore(e.target); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var campi = $$('input[id],select[id],textarea[id]', f), male = campi.filter(errore);
      if (male.length) { male[0].focus(); return; }
      var righe = campi.filter(function (c) { return c.value.trim(); }).map(function (c) { return $('label[for="' + c.id + '"]', f).textContent.replace(/\s*\(.*\)/, '') + ': ' + c.value.trim(); });
      if (f.dataset.allegato && window[f.dataset.allegato]) righe.push('', window[f.dataset.allegato]());
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(righe.join('\n'));
      $('.stato', f).textContent = T.ok + f.dataset.mail + '.';
      /* Chi usa la posta dal browser non ha un programma che si apre: può copiare tutto */
      var c = $('.copia', f); if (!c) { c = d.createElement('button'); c.type = 'button'; c.className = 'copia'; f.appendChild(c); }
      c.textContent = T.copia; c.hidden = !navigator.clipboard;
      c.onclick = function () { navigator.clipboard.writeText(righe.join('\n')).then(function () { c.textContent = T.fatto; }); };
    });
  });

  /* Richiesta di offerta: resta nel browser di chi visita */
  var D = {"109": ["Toscano IGP", "Bottiglia Marasca", "0,50 l", 0.5, 12, "toscano-igp", "#e4dfce"], "109 PRE": ["Toscano IGP", "Bottiglia Preziosa", "0,50 l", 0.5, 12, "toscano-igp", "#e4dfce"], "100": ["Toscano IGP", "Bottiglia Marasca", "0,75 l", 0.75, 12, "toscano-igp", "#e4dfce"], "93 PRE": ["Evo Bio", "Bottiglia Preziosa", "0,50 l", 0.5, 12, "evo-bio", "#dbe5b9"], "97": ["Evo Bio", "Bottiglia Rita", "1 l", 1, 12, "evo-bio", "#dbe5b9"], "102": ["Giglio Oro Fruttato", "Bottiglia Marasca", "0,25 l", 0.25, 12, "giglio-oro", "#e6e4de"], "18": ["Giglio Oro Fruttato", "Bottiglia Marasca", "0,50 l", 0.5, 12, "giglio-oro", "#e6e4de"], "22": ["Giglio Oro Fruttato", "Bottiglia Marasca", "0,75 l", 0.75, 12, "giglio-oro", "#e6e4de"], "26": ["Giglio Oro Fruttato", "Bottiglia Marasca", "1 l", 1, 12, "giglio-oro", "#e6e4de"], "62": ["Giglio Oro Fruttato", "Lattina in alluminio", "5 l", 5, 4, "giglio-oro", "#e6e4de"], "102/D": ["Donnina", "Bottiglia Marasca", "0,25 l", 0.25, 12, "donnina", "#dce4e1"], "18/D": ["Donnina", "Bottiglia Marasca", "0,50 l", 0.5, 12, "donnina", "#dce4e1"], "22/D": ["Donnina", "Bottiglia Marasca", "0,75 l", 0.75, 12, "donnina", "#dce4e1"], "2": ["Donnina", "Bottiglia in vetro", "1 l", 1, 12, "donnina", "#dce4e1"], "60": ["Donnina", "Lattina in alluminio", "5 l", 5, 4, "donnina", "#dce4e1"], "3": ["Orcioro", "Bottiglia in vetro", "1 l", 1, 12, "orcioro", "#eee2b4"], "17": ["Orcioro", "Dama in vetro", "3 l", 3, 4, "orcioro", "#eee2b4"], "14": ["Orcioro", "Dama in vetro", "5 l", 5, 4, "orcioro", "#eee2b4"], "18/COM": ["Selezione Oro", "Bottiglia Marasca", "0,50 l", 0.5, 12, "selezione-oro", "#eadba0"], "22/COM": ["Selezione Oro", "Bottiglia Marasca", "0,75 l", 0.75, 12, "selezione-oro", "#eadba0"], "151": ["Selezione Oro", "Bottiglia in vetro", "1 l", 1, 12, "selezione-oro", "#eadba0"], "152": ["Selezione Oro", "Lattina in alluminio", "5 l", 5, 4, "selezione-oro", "#eadba0"], "5": ["Donnina Comunitario", "Bottiglia in vetro", "1 l", 1, 12, "donnina-comunitario", "#d3e0cb"], "24": ["Donnina Comunitario", "Lattina in alluminio", "5 l", 5, 4, "donnina-comunitario", "#d3e0cb"], "7": ["Oleum Naturale", "Bottiglia in vetro", "1 l", 1, 12, "oleum-naturale", "#e8e59d"], "15": ["Oleum Naturale", "Lattina in alluminio", "5 l", 5, 4, "oleum-naturale", "#e8e59d"], "15 PET": ["Oleum Naturale", "PET", "5 l", 5, 4, "oleum-naturale", "#e8e59d"], "19": ["Olio di oliva", "Bottiglia in vetro", "1 l", 1, 12, "olio-di-oliva", "#f5c498"], "21": ["Olio di oliva", "Lattina in alluminio", "5 l", 5, 4, "olio-di-oliva", "#f5c498"], "21 PET": ["Olio di oliva", "PET", "5 l", 5, 4, "olio-di-oliva", "#f5c498"], "25": ["Olio di sansa di oliva", "Lattina in alluminio", "5 l", 5, 4, "olio-di-sansa", "#cfe1d7"], "25 PET": ["Olio di sansa di oliva", "PET", "5 l", 5, 4, "olio-di-sansa", "#cfe1d7"], "28": ["Olio di semi di arachide", "PET", "1 l", 1, 12, "semi-di-arachide", "#f0dca4"], "29": ["Olio di semi di arachide", "PET", "5 l", 5, 4, "semi-di-arachide", "#f0dca4"], "35": ["Olio di semi di arachide", "PET", "10 l", 10, 2, "semi-di-arachide", "#f0dca4"], "30": ["Olio di semi di arachide", "Latta", "25 l", 25, null, "semi-di-arachide", "#f0dca4"], "31": ["Olio di semi di girasole", "PET", "1 l", 1, 12, "semi-di-girasole", "#f8e788"], "32": ["Olio di semi di girasole", "PET", "5 l", 5, 4, "semi-di-girasole", "#f8e788"], "34": ["Olio di semi di girasole", "PET", "10 l", 10, 2, "semi-di-girasole", "#f8e788"], "33": ["Olio di semi di girasole", "Latta", "25 l", 25, null, "semi-di-girasole", "#f8e788"], "37": ["Girasole alto oleico", "PET", "5 l", 5, 4, "girasole-alto-oleico", "#f3d676"], "36": ["Girasole alto oleico", "PET", "10 l", 10, 2, "girasole-alto-oleico", "#f3d676"], "38": ["Girasole alto oleico Martini", "Tanica in PET", "10 l", 10, null, "girasole-martini", "#eee3dc"], "52": ["Palma bifrazionato", "PET", "5 l", 5, 4, "palma-bifrazionato", "#f5b8a6"], "51": ["Fritop", "PET", "5 l", 5, 4, "fritop", "#f3a693"], "27": ["Olio di semi di mais", "PET", "1 l", 1, 12, "semi-di-mais", "#f8ef9f"], "41": ["Olio di semi di soia", "PET", "10 l", 10, 2, "semi-di-soia", "#ebefab"], "203": ["Al tartufo", "Bottiglia Marasca", "0,25 l", 0.25, 12, "tartufo", "#dcd6cc"], "207": ["Al peperoncino", "Bottiglia Marasca", "0,25 l", 0.25, 12, "peperoncino", "#f4b9ad"], "506": ["Balsamico Cerrini", "Bottiglia Marasca", "0,25 l", 0.25, 6, "balsamico-cerrini", "#dccbd3"], "510": ["Villa Lanfranca", "Bottiglia Marasca", "0,50 l", 0.5, 6, "balsamico-villa-lanfranca", "#d5d6cf"], "507": ["Mengazzoli spray", "Bordolese spray", "0,25 l", 0.25, 12, "balsamico-spray", "#dde0c4"], "404": ["San Michele", "Bottiglia in vetro", "0,25 l", 0.25, 12, "balsamico-san-michele", "#e3dcc0"], "512": ["Castelli Quercia Argento", "Bottiglia in vetro", "0,50 l", 0.5, 8, "balsamico-quercia-argento", "#dadde0"], "508": ["Crema di balsamico", "Flacone squeeze", "320 g", null, 6, "crema-di-balsamico", "#dfd3d3"], "509": ["Crema di balsamico", "Flacone squeeze", "540 g", null, 12, "crema-di-balsamico", "#dfd3d3"], "416": ["Nicol", "Bottiglia in vetro", "0,25 l", 0.25, 12, "condimento-bianco-nicol", "#f2e4b8"], "511": ["Condimento balsamico mela", "Bottiglia in vetro", "0,50 l", 0.5, 8, "condimento-mela", "#eadfa9"], "503": ["Aceto di vino classico", "Marasca, rosso", "0,25 l", 0.25, 6, "aceto-di-vino-classico", "#f0d5cd"], "504": ["Aceto di vino classico", "Marasca, rosso", "0,50 l", 0.5, 6, "aceto-di-vino-classico", "#f0d5cd"], "501": ["Aceto di vino classico", "Marasca, bianco", "0,25 l", 0.25, 6, "aceto-di-vino-classico", "#f0d5cd"], "502": ["Aceto di vino classico", "Marasca, bianco", "0,50 l", 0.5, 6, "aceto-di-vino-classico", "#f0d5cd"], "505": ["Aceto di vino con la madre", "Bottiglia in vetro", "0,50 l", 0.5, 6, "aceto-madre", "#efcfc6"], "C504": ["Rosso Castelli", "Bottiglia in vetro", "0,50 l", 0.5, 8, "aceto-rosso-castelli", "#ecc9c6"], "C502": ["Bianco Castelli", "Bottiglia in vetro", "0,50 l", 0.5, 8, "aceto-bianco-castelli", "#efe9c6"]}, CHIAVE = 'cerrini-richiesta', R = {};
  try { R = JSON.parse(localStorage.getItem(CHIAVE)) || {}; } catch (e) { R = {}; }
  Object.keys(R).forEach(function (k) { if (!D[k] || !(R[k] > 0)) delete R[k]; });
  var base = (($('script[src$="sito.js"]') || {}).getAttribute ? $('script[src$="sito.js"]').getAttribute('src').replace('sito.js', '') : '');
  function salva() { try { localStorage.setItem(CHIAVE, JSON.stringify(R)); } catch (e) { /* navigazione privata: la lista vale solo per questa pagina */ } conta(); }
  function conta() { $$('[data-conta]').forEach(function (n) { n.textContent = Object.keys(R).length; }); }
  function unita(k, q) { return D[k][4] ? q + (q === 1 ? ' cartone' : ' cartoni') : q + (q === 1 ? ' pezzo' : ' pezzi'); }
  function litri(k) { return (D[k][3] || 0) * (D[k][4] || 1) * R[k]; }
  function num(n) { return n.toLocaleString('it-IT', { maximumFractionDigits: 1 }); }
  function aggiungi(k, q) {
    R[k] = Math.min(999, (R[k] || 0) + (q || 1)); salva();
    var l = $('.lista'); if (l) { l.classList.remove('su'); void l.offsetWidth; l.classList.add('su'); }
  }
  conta();
  addEventListener('storage', function (e) { if (e.key === CHIAVE) { try { R = JSON.parse(e.newValue) || {}; } catch (x) { R = {}; } conta(); disegna(); } });
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-codice]'); if (!b) return;
    var k = b.dataset.codice; aggiungi(k);
    b.textContent = 'Aggiunto'; b.classList.add('fatto'); clearTimeout(b._t);
    b._t = setTimeout(function () { b.textContent = 'Aggiungi'; b.classList.remove('fatto'); }, 1600);
    var a = $('[data-avviso]'); if (a && b.closest('.sch')) a.textContent = D[k][0] + ', ' + D[k][1].toLowerCase() + ' ' + D[k][2] + ': ' + unita(k, R[k]) + ' nella tua richiesta.';
  });
  window.testoRichiesta = function () {
    var k = Object.keys(R); if (!k.length) return 'Nessun prodotto in elenco.';
    return 'Prodotti:\n' + k.map(function (c) { return '- ' + unita(c, R[c]) + ', ' + D[c][0] + ', ' + D[c][1] + ' ' + D[c][2] + ' (cod. ' + c + ')'; }).join('\n');
  };
  var lista = $('[data-lista]'), piu = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 6v12M6 12h12"/></svg>', meno = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 12h12"/></svg>';
  function disegna() {
    if (!lista) return;
    var k = Object.keys(R); $('[data-lista-vuota]').hidden = !!k.length;
    lista.innerHTML = k.map(function (c) {
      var x = D[c], n = x[0] + ', ' + x[1] + ' ' + x[2];
      return '<div class="riga" data-riga="' + c + '"><span class="pf" style="--t:' + x[6] + '"><img src="' + base + 'img/prodotti/' + x[5] + '-m.webp" alt="" width="500" height="500"></span><div><a href="' + base + 'prodotti/' + x[5] + '/">' + x[0] + '</a><span>' + x[1] + ' ' + x[2] + '</span><small>' + (x[4] ? 'cartone da ' + x[4] : 'a pezzo') + ', cod. ' + c + '</small></div><div class="qta"><button type="button" data-meno aria-label="Uno in meno: ' + n + '">' + meno + '</button><input type="number" min="1" max="999" inputmode="numeric" value="' + R[c] + '" aria-label="Quantità: ' + n + '"><button type="button" data-piu aria-label="Uno in più: ' + n + '">' + piu + '</button></div><button type="button" class="togli" aria-label="Togli ' + n + '">Togli</button></div>';
    }).join('') + (k.length ? '<div class="tot" role="status"></div>' : '');
    totale();
  }
  function totale() {
    var t = lista && $('.tot', lista); if (!t) return;
    var k = Object.keys(R), l = k.reduce(function (s, c) { return s + litri(c); }, 0), c = k.reduce(function (s, x) { return s + (D[x][4] ? R[x] : 0); }, 0), p = k.reduce(function (s, x) { return s + (D[x][4] ? 0 : R[x]); }, 0);
    t.textContent = 'In tutto ' + [c && c + (c === 1 ? ' cartone' : ' cartoni'), p && p + (p === 1 ? ' pezzo sfuso' : ' pezzi sfusi'), l && 'circa ' + num(l) + ' litri'].filter(Boolean).join(', ') + '.';
  }
  if (lista) {
    lista.addEventListener('click', function (e) {
      var r = e.target.closest('[data-riga]'), b = e.target.closest('button'); if (!r || !b) return; var c = r.dataset.riga;
      if (b.classList.contains('togli')) { delete R[c]; salva(); disegna(); var f = $('.togli', lista) || $('[data-lista-vuota] a'); f.focus(); return; }
      R[c] = Math.max(1, Math.min(999, R[c] + (b.hasAttribute('data-piu') ? 1 : -1))); $('input', r).value = R[c]; salva(); totale();
    });
    lista.addEventListener('change', function (e) { var r = e.target.closest('[data-riga]'); if (!r) return; R[r.dataset.riga] = Math.max(1, Math.min(999, parseInt(e.target.value, 10) || 1)); e.target.value = R[r.dataset.riga]; salva(); totale(); });
    disegna();
  }

  /* Formati: piccolo fino a 1 litro, medio 3 e 5, grande da 10 in su */
  function ha(p, f) { return p.dataset.l.split(' ').some(function (x) { x = +x; return f === 'piccolo' ? x <= 1 : f === 'medio' ? x > 1 && x < 10 : x >= 10; }); }

  /* Ricerca a frase nella home */
  var trova = $('[data-trova]');
  if (trova) {
    var tutti = $$('[data-trovati] .pro'), cerca = function () {
      var u = $('#uso').value, f = $('#formato').value, n = 0, tot = 0;
      tutti.forEach(function (p) { var ok = p.dataset.uso.split(' ').indexOf(u) > -1 && ha(p, f); if (ok) tot++; p.hidden = !(ok && n < 4); if (ok) n++; });
      $('[data-esito]').textContent = !tot ? 'In questo formato non c’è un olio adatto: prova una misura diversa, oppure chiamaci allo 055 8077780.' : tot > 4 ? 'Eccone quattro, in tutto sono ' + tot + '.' : tot === 1 ? 'Ce n’è uno che fa per te.' : 'Ce ne sono ' + tot + ' che fanno per te.';
    };
    trova.addEventListener('change', cerca); trova.addEventListener('submit', function (e) { e.preventDefault(); }); cerca();
  }

  /* Filtri del catalogo */
  var filtri = $('[data-filtri]');
  if (filtri) {
    var filtra = function () {
      var q = $('#q').value.trim().toLowerCase(), u = $('#f-uso').value, o = $('#f-origine').value, f = $('#f-formato').value, n = 0;
      $$('.linea').forEach(function (s) {
        var m = 0;
        $$('.pro', s).forEach(function (p) {
          var ok = (!q || q.split(/\s+/).every(function (w) { return p.dataset.testo.indexOf(w) > -1; })) && (!u || p.dataset.uso.split(' ').indexOf(u) > -1) && (!o || p.dataset.origine === o) && (!f || ha(p, f));
          p.hidden = !ok; if (ok) m++;
        });
        s.hidden = !m; n += m;
      });
      /* I filtri restano nell'indirizzo: tornando indietro da un prodotto si ritrovano */
      var i = new URLSearchParams(); [['q', q], ['uso', u], ['origine', o], ['formato', f]].forEach(function (x) { if (x[1]) i.set(x[0], x[1]); });
      var s = i.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + (s ? '' : location.hash));
      $('[data-conto]').textContent = n + (n === 1 ? ' prodotto' : ' prodotti'); $('[data-vuoto]').hidden = !!n;
    };
    var ini = new URLSearchParams(location.search);
    [['q', '#q'], ['uso', '#f-uso'], ['origine', '#f-origine'], ['formato', '#f-formato']].forEach(function (x) { if (ini.get(x[0])) $(x[1]).value = ini.get(x[0]); });
    if (location.search) filtra();
    filtri.addEventListener('input', filtra); filtri.addEventListener('change', filtra);
    var azzera = function () { $$('input,select', filtri).forEach(function (c) { c.value = ''; }); filtra(); };
    $('[data-azzera]').addEventListener('click', function () { azzera(); $('#q').focus(); });
    /* Una linea scelta dal menu si deve vedere anche se un filtro la nascondeva */
    addEventListener('hashchange', function () { var s = location.hash && d.getElementById(location.hash.slice(1)); if (s && s.hidden) { azzera(); s.scrollIntoView(); } });
  }
  var st = $('[data-stampa]'); if (st) st.addEventListener('click', function () { print(); });

  /* Calcolo dei cartoni */
  var calc = $('[data-calcola]');
  if (calc) {
    var conto = function () {
      var k = $('#c-olio').value, x = D[k], l = Math.max(0, +$('#c-litri').value || 0), a = x[3] * (x[4] || 1), n = Math.max(1, Math.ceil(l / a - 1e-9));
      $('[data-risultato]').textContent = l ? unita(k, n) + ' al mese, cioè ' + num(n * a) + ' litri' + (x[4] ? ' in ' + n * x[4] + ' pezzi da ' + x[2] : '') + '.' : 'Scrivi quanti litri usi al mese.';
      return l ? n : 0;
    };
    calc.addEventListener('input', conto); conto();
    calc.addEventListener('submit', function (e) { e.preventDefault(); var n = conto(), k = $('#c-olio').value; if (!n) return; aggiungi(k, n); $('[data-avviso]', calc).textContent = 'Aggiunto: ' + D[k][0] + ', ' + unita(k, n) + '.'; });
  }

  /* Etichetta personalizzata */
  var et = $('[data-etichetta]');
  if (et) {
    var tav = $('[data-tavolo]'), val = function (n) { return $('input[name="' + n + '"]:checked', et).value; };
    var scriviTesto = function (cls, t) {
      $$('.' + cls, tav).forEach(function (e) {
        e.textContent = t; var c = +e.dataset.corpo; e.setAttribute('font-size', c);
        if (e.closest('[hidden]') || !t) return;
        var w = e.getComputedTextLength(); if (w > +e.dataset.largo) e.setAttribute('font-size', (c * e.dataset.largo / w).toFixed(1));
      });
    };
    var mostra = function () {
      var f = val('forma'); tav.style.setProperty('--c', val('colore')); tav.dataset.stile = val('stile');
      $$('[data-forma]', tav).forEach(function (g) { if (g.dataset.forma === f) g.removeAttribute('hidden'); else g.setAttribute('hidden', ''); });
      $('[data-solo]', et).hidden = f !== 'bottiglia';
      scriviTesto('e-nome', $('#e-nome').value.trim() || 'La tua bottega'); scriviTesto('e-riga', $('#e-riga').value.trim() || ($('#e-nome').value.trim() ? '' : 'Siena'));
      scriviTesto('e-tipo', $('#e-tipo').value); scriviTesto('e-mis', f === 'bottiglia' ? $('#e-misura').value : '5 l');
    };
    et.addEventListener('input', mostra); et.addEventListener('change', mostra); mostra();
    if (d.fonts) d.fonts.ready.then(mostra);
    window.testoEtichetta = function () {
      var c = $('input[name="colore"]:checked', et);
      return 'Contenitore: ' + (val('forma') === 'latta' ? 'latta da 5 litri' : 'bottiglia Marasca') + '\nStile: ' + val('stile') + '\nColore: ' + c.dataset.nome + ' (' + c.value + ')';
    };
  }

})();
