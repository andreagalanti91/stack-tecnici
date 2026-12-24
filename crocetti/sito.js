(function () {
  'use strict';
  var d = document, b = d.body, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var en = d.documentElement.lang === 'en';

  /* Menu: tendine su computer, pannello su telefono */
  var menu = $('#menu'), burger = $('.burger'), tend = $$('.tendina>button');
  function chiudi(tranne) { tend.forEach(function (t) { if (t !== tranne) t.setAttribute('aria-expanded', 'false'); }); }
  tend.forEach(function (t) { t.addEventListener('click', function () { chiudi(t); t.setAttribute('aria-expanded', t.getAttribute('aria-expanded') !== 'true'); }); });
  function pannello(apri) { menu.classList.toggle('aperto', apri); burger.setAttribute('aria-expanded', apri); d.documentElement.classList.toggle('fermo', apri); }
  burger.addEventListener('click', function () { pannello(burger.getAttribute('aria-expanded') !== 'true'); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) pannello(false); });
  d.addEventListener('click', function (e) { if (!e.target.closest('.tendina')) chiudi(); });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var a = tend.filter(function (t) { return t.getAttribute('aria-expanded') === 'true'; })[0];
    if (a) { chiudi(); a.focus(); } else if (menu.classList.contains('aperto')) { pannello(false); burger.focus(); }
  });
  matchMedia('(min-width:1121px)').addEventListener('change', function () { pannello(false); chiudi(); });

  /* Filmati: partono da soli quando si vedono. Il pulsante su ciascuno li ferma nella pagina aperta.
     Con dispositivi vecchi o risparmio dati (classe "calmo", vedi moto.js) resta l'immagine e il filmato si carica solo su richiesta. */
  var fermi = d.documentElement.classList.contains('calmo'), video = [];
  function stato(o, va) { o.btn.classList.toggle('fermo', !va); o.btn.setAttribute('aria-label', va ? (en ? 'Pause video' : 'Ferma il filmato') : (en ? 'Play video' : 'Avvia il filmato')); }
  function avvia(o) {
    if (!o.v.src) o.v.src = o.src + (innerWidth * Math.min(devicePixelRatio, 2) > 1400 ? '' : '-m') + '.mp4';
    var p = o.v.play(); if (p) p.catch(function () { stato(o, false); });
  }
  var oss = 'IntersectionObserver' in window && new IntersectionObserver(function (es) {
    es.forEach(function (e) { var o = video[e.target.dataset.n]; o.vista = e.isIntersecting; if (!o.vista) o.v.pause(); else if (!fermi) avvia(o); });
  }, { rootMargin: '80px' });
  $$('[data-video]').forEach(function (x, n) {
    var o = { v: $('video', x), btn: $('button', x), src: x.dataset.video }; video.push(o); x.dataset.n = n;
    o.v.muted = true; o.btn.hidden = false; stato(o, false);
    o.v.addEventListener('playing', function () { stato(o, true); });
    o.v.addEventListener('pause', function () { stato(o, false); });
    o.btn.addEventListener('click', function () {
      fermi = !o.v.paused;
      if (fermi) video.forEach(function (k) { k.v.pause(); }); else avvia(o);
    });
    if (oss) oss.observe(x);
  });

  /* Foto a tutto schermo */
  var foto = $$('button.foto');
  if (foto.length) {
    var L = d.createElement('dialog'), ora = 0; L.id = 'lente'; L.setAttribute('aria-label', 'Foto ingrandita');
    var fr = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
    L.innerHTML = '<img alt=""><p aria-live="polite"></p><button type="button" class="prima" aria-label="Foto precedente">' + fr + '</button><button type="button" class="dopo" aria-label="Foto successiva">' + fr + '</button><button type="button" class="x" aria-label="Chiudi"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>';
    b.appendChild(L);
    var viste = function () { return foto.filter(function (f) { return f.offsetParent; }); };
    var mostra = function (n) { var v = viste(); ora = (n + v.length) % v.length; var i = $('img', v[ora]); $('img', L).src = i.src; $('img', L).alt = i.alt; $('p', L).textContent = i.alt; };
    foto.forEach(function (f) { f.addEventListener('click', function () { mostra(viste().indexOf(f)); L.showModal(); }); });
    $('.x', L).addEventListener('click', function () { L.close(); });
    $('.prima', L).addEventListener('click', function () { mostra(ora - 1); });
    $('.dopo', L).addEventListener('click', function () { mostra(ora + 1); });
    L.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') mostra(ora - 1); if (e.key === 'ArrowRight') mostra(ora + 1); });
    L.addEventListener('click', function (e) { if (e.target === L || e.target.tagName === 'IMG') L.close(); });
  }

  /* Moduli: controllo dei campi e messaggio pronto nel programma di posta */
  $$('form[data-mail]').forEach(function (f) {
    f.noValidate = true;
    function prova(c) {
      var v = c.value.trim(), m = '';
      if (c.required && !v) m = en ? 'Please fill in this field.' : 'Compila questo campo.';
      else if (c.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = en ? 'Check the email address, for example name@company.com.' : "Controlla l'indirizzo, per esempio nome@azienda.it.";
      var e = d.getElementById(c.id + '-e'); if (e) e.textContent = m;
      if (m) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid');
      return !m;
    }
    var campi = $$('.campo input,.campo textarea', f);
    campi.forEach(function (c) {
      c.addEventListener('input', function () { if (c.hasAttribute('aria-invalid')) prova(c); });
      /* poco dopo l'uscita dal campo: un avviso che compare subito sposterebbe il pulsante sotto il dito */
      c.addEventListener('blur', function () { if (c.value) setTimeout(function () { prova(c); }, 200); });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var no = campi.filter(function (c) { return !prova(c); }); if (no.length) { no[0].focus(); return; }
      var r = [];
      $$('fieldset', f).forEach(function (s) { var v = $$(':checked', s).map(function (i) { return i.value; }); if (v.length) r.push(s.dataset.nome + ': ' + v.join(', ')); });
      campi.forEach(function (c) { if (c.value.trim()) r.push((c.dataset.nome || $('label', c.closest('.campo')).firstChild.textContent.trim()) + ': ' + c.value.trim()); });
      var a = f.dataset.mail, dest = $('[data-reparto]:checked', f); if (dest) a = dest.dataset.reparto;
      location.href = 'mailto:' + a + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(r.join('\n'));
      $('.esito', f).textContent = en ? 'Your email program is opening with the message ready to send. If it does not open, write to ' + a + '.' : 'Si apre il tuo programma di posta con il messaggio già pronto da inviare. Se non si apre, scrivi a ' + a + '.';
    });
  });
  window.SITO = { $: $, $$: $$, radice: b.dataset.radice, en: en };
})();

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
