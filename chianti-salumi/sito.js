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

  var en = d.documentElement.lang === 'en';
  var st = $('[data-stampa]'); if (st) st.addEventListener('click', function () { print(); });

  /* Etichetta sulla vaschetta */
  var et = $('[data-etichetta]');
  if (et) {
    var tav = $('[data-tavolo]'), scelto = function (n) { return $('input[name="' + n + '"]:checked', et); };
    var metti = function (cls, t) {
      var e = $('.' + cls, tav), c = +e.dataset.corpo; e.textContent = t; e.setAttribute('font-size', c);
      var w = e.getComputedTextLength(); if (w > +e.dataset.largo) e.setAttribute('font-size', (c * e.dataset.largo / w).toFixed(1));
    };
    var immagine = $('image[data-salume]', tav), base = immagine.getAttribute('href').replace(/[^/]+$/, '');
    var mostra = function () {
      tav.style.setProperty('--c', scelto('colore').value); tav.dataset.stile = scelto('stile').value;
      metti('n', $('#e-nome').value.trim() || (en ? 'Your brand' : 'Il tuo marchio')); metti('p', $('#e-prodotto').value);
      immagine.setAttribute('href', base + ($('#e-prodotto').value === 'Prosciutto' ? 'vaschetta-prosciutto' : 'vaschetta-salame') + '.webp');
    };
    et.addEventListener('input', mostra); et.addEventListener('change', mostra); mostra();
    if (d.fonts) d.fonts.ready.then(mostra);
    window.testoEtichetta = function () {
      var c = scelto('colore');
      return (en ? 'Style: ' : 'Stile: ') + scelto('stile').nextElementSibling.textContent + '\n' + (en ? 'Colour: ' : 'Colore: ') + c.dataset.nome + ' (' + c.value + ')\n' + (en ? 'Tray: ' : 'Vaschetta: ') + scelto('vaschetta').value;
    };
  }

  /* Richiesta: il salume scelto nella pagina prodotti arriva già segnato */
  var ri = $('[data-richiesta]');
  if (ri) {
    var p = new URLSearchParams(location.search).get('p');
    $$('input[name="salumi"]', ri).forEach(function (c) { if (c.dataset.p === p) c.checked = true; });
    window.testoSalumi = function () {
      var s = $$('input[name="salumi"]:checked', ri).map(function (c) { return c.value; });
      return (en ? 'Products: ' : 'Salumi: ') + (s.length ? s.join(', ') : en ? 'to be decided' : 'da decidere');
    };
  }

})();
