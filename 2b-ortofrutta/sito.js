/* Comportamento comune delle pagine: menu, video, moduli. */
(function () {
  'use strict';
  var d = document, calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu del telefono */
  var apri = d.querySelector('.apri'), menu = d.getElementById('menu');
  function mostra(si) {
    menu.hidden = !si; apri.setAttribute('aria-expanded', si); apri.setAttribute('aria-label', si ? 'Chiudi il menu' : 'Menu');
    apri.querySelector('path').setAttribute('d', si ? 'M5 5l14 14M19 5L5 19' : 'M3 7h18M3 12h18M3 17h18');
    d.body.style.overflow = si ? 'hidden' : '';
  }
  apri.addEventListener('click', function () { mostra(menu.hidden); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { mostra(false); apri.focus(); } });
  matchMedia('(min-width:1221px)').addEventListener('change', function (e) { if (e.matches) mostra(false); });

  /* Video: partono quando si vedono e si fermano quando escono, così non pesano */
  [].forEach.call(d.querySelectorAll('.vid'), function (box) {
    var v = box.querySelector('video'), b = box.querySelector('button'), fermato = calmo;
    function segna() { b.classList.toggle('fermo', v.paused); b.setAttribute('aria-label', v.paused ? 'Avvia il video' : 'Ferma il video'); }
    b.hidden = false; v.addEventListener('play', segna); v.addEventListener('pause', segna); segna();
    b.addEventListener('click', function () { if (v.paused) { fermato = false; v.play().catch(function () {}); } else { fermato = true; v.pause(); } });
    new IntersectionObserver(function (e) { if (e[e.length - 1].isIntersecting) { if (!fermato) v.play().catch(function () {}); } else v.pause(); }, { rootMargin: '80px' }).observe(box);
  });

  /* Moduli: controllano i campi e preparano l'email nel programma di posta di chi scrive */
  [].forEach.call(d.querySelectorAll('form[data-mail]'), function (f) {
    var esito = f.querySelector('.esito'); f.noValidate = true;
    function controlla(c) {
      var e = d.getElementById(c.id + '-e'), t = '';
      if (c.required && !c.value.trim()) t = 'Compilate questo campo.';
      else if (c.type === 'email' && c.value && !c.checkValidity()) t = 'Controllate l’indirizzo: manca qualcosa, per esempio la @.';
      if (e) e.textContent = t; c.setAttribute('aria-invalid', !!t); return !t;
    }
    f.addEventListener('change', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') controlla(e.target); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var campi = [].filter.call(f.elements, function (c) { return c.name && c.type !== 'checkbox'; }), male = campi.filter(function (c) { return !controlla(c); });
      if (male.length) { male[0].focus(); esito.textContent = ''; return; }
      var righe = campi.filter(function (c) { return c.value.trim(); }).map(function (c) { return c.name + ': ' + c.value.trim(); });
      [].forEach.call(f.querySelectorAll('fieldset[data-nome]'), function (g) {
        var s = [].map.call(g.querySelectorAll('input:checked'), function (c) { return c.value; }); if (s.length) righe.push(g.dataset.nome + ': ' + s.join(', '));
      });
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(righe.join('\n'));
      esito.textContent = 'Abbiamo preparato l’email nel vostro programma di posta: controllatela e premete Invia. Se non si apre, scrivete a ' + f.dataset.mail + '.';
    });
  });
})();

/* Stagione, catalogo e richiesta */
(function () {
  'use strict';
  var d = document, MESI = ["Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno", "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"], CHIAVE = '2b:richiesta';
  function tutti(q, r) { return [].slice.call((r || d).querySelectorAll(q)); }
  function premi(gruppo, scelto) { gruppo.forEach(function (b) { b.setAttribute('aria-pressed', b === scelto); }); }
  function leggi() { try { return JSON.parse(localStorage.getItem(CHIAVE)) || []; } catch (e) { return []; } }
  function salva(l) { try { localStorage.setItem(CHIAVE, JSON.stringify(l)); } catch (e) {} }
  function centra(b) { var c = b.parentNode; c.scrollLeft = b.offsetLeft - c.offsetLeft - (c.clientWidth - b.offsetWidth) / 2; }

  /* Home: i prodotti del mese, a partire da quello in corso */
  var st = d.querySelector('[data-stagione]');
  if (st) {
    var bm = tutti('.mesi button', st), mostra = function (b) {
      var m = b.dataset.mese, n = 0; premi(bm, b); centra(b);
      tutti('.prod', st).forEach(function (p) { var si = p.dataset.mesi.split(' ').indexOf(m) > -1; if (si) n++; p.hidden = !si || n > 8; });
      st.querySelector('[data-nome-mese]').textContent = MESI[m - 1].toLowerCase(); st.querySelector('[data-conta]').textContent = n;
    };
    bm.forEach(function (b) { b.addEventListener('click', function () { mostra(b); }); }); mostra(bm[new Date().getMonth()]);
  }

  /* Catalogo: filtro per mese e tipo, scelta dei prodotti */
  var cat = d.querySelector('[data-catalogo]');
  if (cat) {
    var mb = tutti('.mesi button', cat), tb = tutti('.tipi button', cat), mese = '0', tipo = '', barra = d.querySelector('[data-barra]');
    var filtra = function () {
      var n = 0; tutti('.prod', cat).forEach(function (p) { var si = (mese === '0' || p.dataset.mesi.split(' ').indexOf(mese) > -1) && (!tipo || p.dataset.tipo === tipo); p.hidden = !si; if (si) n++; });
      cat.querySelector('[data-conta]').textContent = n;
    };
    var sali = function () { var y = cat.getBoundingClientRect().top + scrollY - 78; if (scrollY > y) scrollTo(0, y); };
    mb.forEach(function (b) { b.addEventListener('click', function () { mese = b.dataset.mese; premi(mb, b); centra(b); filtra(); sali(); }); });
    tb.forEach(function (b) { b.addEventListener('click', function () { tipo = b.dataset.tipo; premi(tb, b); filtra(); sali(); }); });
    var segna = function () {
      var l = leggi(); barra.hidden = !l.length; barra.querySelector('p').textContent = l.length === 1 ? '1 prodotto nella richiesta' : l.length + ' prodotti nella richiesta';
      tutti('.agg', cat).forEach(function (b) { var si = l.indexOf(b.dataset.agg) > -1; b.hidden = false; b.setAttribute('aria-pressed', si); b.textContent = si ? 'Aggiunto' : 'Aggiungi'; b.setAttribute('aria-label', b.textContent + ': ' + b.dataset.agg); });
    };
    cat.addEventListener('click', function (e) { var b = e.target.closest('.agg'); if (!b) return; var l = leggi(), i = l.indexOf(b.dataset.agg); if (i > -1) l.splice(i, 1); else l.push(b.dataset.agg); salva(l); segna(); });
    segna(); addEventListener('pageshow', segna);
    var s = d.querySelector('[data-stampa]'); s.hidden = false; s.addEventListener('click', function () { print(); });
  }

  /* Contatti: i prodotti scelti entrano nel modulo */
  var sc = d.querySelector('[data-scelti]');
  if (sc) {
    var area = d.getElementById('prodotti'), scritto = '';
    var disegna = function (primo) {
      var l = leggi(), ul = sc.querySelector('ul'); sc.hidden = !l.length; ul.textContent = '';
      l.forEach(function (n) { var li = d.createElement('li'), b = d.createElement('button'); li.textContent = n; b.type = 'button'; b.textContent = '×'; b.setAttribute('aria-label', 'Togli ' + n); b.onclick = function () { salva(leggi().filter(function (x) { return x !== n; })); disegna(); }; li.appendChild(b); ul.appendChild(li); });
      if (primo || area.value === scritto) { scritto = l.map(function (n) { return n + ': '; }).join('\n'); area.value = scritto; area.rows = Math.min(12, Math.max(4, l.length + 1)); }
    };
    disegna(true);
  }
})();
