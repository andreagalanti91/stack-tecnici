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
  var $ = SITO.$, $$ = SITO.$$, q = new URLSearchParams(location.search);
  function n1(v) { return v.toLocaleString('it-IT', { minimumFractionDigits: 1, maximumFractionDigits: 1 }); }

  /* Sezione in scala: distanza tra la chioma e il conduttore (1 metro = 16 unità) */
  var sc = $('.scala');
  if (sc) {
    var M = 16, SU = 440, FX = 330, dis = $('svg', sc), D = JSON.parse(sc.dataset.tensioni);
    var att = function (s, o) { var e = $(s, dis); Object.keys(o).forEach(function (k) { e.setAttribute(k, o[k]); }); return e; };
    var disegna = function () {
      var t = D[$('[name=tensione]:checked', sc).value], h = +$('#s-alt').value, d = +$('#s-dis').value;
      var y = SU - t[1] * M, x = FX + d * M, ry = h * 0.36 * M, rx = h * 0.23 * M, cy = SU - h * M + ry;
      var best = [1e9, 0, 0];
      for (var a = 0; a < 360; a += 1) { var px = x + rx * Math.cos(a * Math.PI / 180), py = cy + ry * Math.sin(a * Math.PI / 180), g = Math.hypot(px - FX, py - y); if (g < best[0]) best = [g, px, py]; }
      var dentro = Math.pow((FX - x) / rx, 2) + Math.pow((y - cy) / ry, 2) <= 1, dist = dentro ? 0 : best[0] / M, no = dist < t[0];
      att('.fascia-r', { cx: FX, cy: y, r: t[0] * M }); att('.filo', { cx: FX, cy: y });
      att('#palo', { d: 'M250 ' + SU + 'V' + (y - 14) + 'M' + (250 - 70) + ' ' + (y - 14) + 'H' + FX + 'V' + y });
      $('#traliccio', dis).style.display = t[1] > 12 ? '' : 'none';
      att('#traliccio', { d: 'M222 ' + SU + 'L250 ' + (y - 40) + 'L278 ' + SU + 'M' + [0.2, 0.4, 0.6, 0.8].map(function (f) { var w = 28 * (1 - f), yy = SU - (SU - y + 40) * f; return (250 - w) + ' ' + yy + 'H' + (250 + w); }).join('M') });
      att('.chioma', { cx: x, cy: cy, rx: rx, ry: ry }); att('.tronco', { x: x - Math.max(3, h * 0.28), y: cy + ry * 0.7, width: Math.max(6, h * 0.56), height: Math.max(0, SU - cy - ry * 0.7) });
      att('.quota', { x1: FX, y1: y, x2: best[1], y2: best[2] }).style.display = dentro ? 'none' : '';
      var tx = $('#t-dist', dis); tx.textContent = dentro ? 'contatto' : n1(dist) + ' m'; tx.setAttribute('x', (FX + best[1]) / 2 + 6); tx.setAttribute('y', (y + best[2]) / 2 - 12);
      $('#t-min', dis).textContent = 'minimo ' + n1(t[0]) + ' m'; $('#t-min', dis).setAttribute('y', y - t[0] * M - 12);
      sc.classList.toggle('troppo', no);
      $('#o-alt').textContent = h + ' m'; $('#o-dis').textContent = d + ' m';
      var v = $('.verd', sc); v.classList.toggle('no', no);
      $('b', v).textContent = dentro ? 'La chioma tocca la linea' : no ? 'Dentro la distanza minima' : 'Oltre la distanza minima';
      $('span', v).textContent = (dentro ? 'La pianta è a contatto con il conduttore. ' : 'La chioma dista ' + n1(dist) + ' metri, il limite è ' + n1(t[0]) + '. ') + (no ? 'Servono procedure specifiche e personale qualificato, oppure la linea fuori tensione.' : 'Si può programmare il taglio prima che la pianta cresca.');
    };
    sc.addEventListener('input', disegna); disegna();
  }

  /* Commesse: regione, lavoro, solo in corso */
  var co = $('#commesse');
  if (co) {
    var righe = $$('tbody tr', co), sr = $('#f-reg'), st = $('#f-tipo'), so = $('#f-ora'), anno = new Date().getFullYear(), tutte = $('#f-tutte'), LIM = 20, aperto = false;
    var filtra = function () {
      var n = 0; righe.forEach(function (r) { var ok = (!sr.value || r.dataset.r.split(' ').indexOf(sr.value) > -1) && (!st.value || r.dataset.t === st.value) && (!so.checked || +r.dataset.f >= anno); if (ok) n++; r.hidden = !ok || (!aperto && n > LIM); });
      tutte.hidden = aperto || n <= LIM; tutte.textContent = 'Mostra tutte le ' + n + ' commesse';
      $('#f-n').textContent = n === 1 ? '1 commessa' : n + ' commesse';
      $$('.italia path').forEach(function (p) { p.classList.toggle('sel', p.dataset.r === sr.value); });
    };
    [sr, st, so].forEach(function (e) { e.addEventListener('change', filtra); });
    $$('.italia path.c').forEach(function (p) { p.addEventListener('click', function () { sr.value = sr.value === p.dataset.r ? '' : p.dataset.r; filtra(); }); });
    tutte.addEventListener('click', function () { aperto = true; filtra(); righe.filter(function (r) { return !r.hidden; })[LIM].setAttribute('tabindex', '-1'); righe.filter(function (r) { return !r.hidden; })[LIM].focus(); });
    $('#f-via').addEventListener('click', function () { sr.value = st.value = ''; so.checked = false; filtra(); });
    if (q.get('regione')) sr.value = q.get('regione'); filtra();
  }

  /* Certificati: scaduto o valido, alla data di oggi */
  $$('[data-scade]').forEach(function (s) { if (new Date(s.dataset.scade) < new Date()) { s.classList.remove('stato'); s.textContent = 'In rinnovo'; } });

  /* Fascicolo per le gare */
  var tu = $('#tutti'); if (tu) tu.addEventListener('click', function () { var i = $$('.fasc input'), v = i.some(function (x) { return !x.checked; }); i.forEach(function (x) { x.checked = v; }); tu.textContent = v ? 'Togli la selezione' : 'Seleziona tutti'; });

  var mo = q.get('motivo'); if (mo) $$('form input[data-motivo]').forEach(function (i) { if (i.dataset.motivo === mo) i.checked = true; });
})();
