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
  function stato(o, va) { o.btn.classList.toggle('fermo', !va); o.btn.setAttribute('aria-label', va ? (en ? 'Pause video' : d.documentElement.lang === 'de' ? 'Video anhalten' : 'Ferma il filmato') : (en ? 'Play video' : d.documentElement.lang === 'de' ? 'Video abspielen' : 'Avvia il filmato')); }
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
  var $ = SITO.$, $$ = SITO.$$, nf = new Intl.NumberFormat('it-IT');
  function num(i, d) { var v = parseFloat(String(i.value).replace(/\./g, '').replace(',', '.')); return isFinite(v) && v > 0 ? v : d; }

  /* Stima della forza di chiusura: area proiettata per pressione tipica del materiale */
  var fp = $('#pressa');
  if (fp) {
    var K = { pp: [.28, .56], abs: [.42, .70], pa: [.56, 1.12], tec: [.56, 1.12] };   /* tonnellate per cm2, vedi nota in pagina */
    var calcola = function () {
      var a = num($('#lun', fp), 0) * num($('#lar', fp), 0) / 100 * num($('#pieno', fp), 100) / 100 * num($('#imp', fp), 1), k = K[$('#mat', fp).value];
      var lo = a * k[0], hi = a * k[1], t = function (x) { return x < 10 ? Math.max(1, Math.round(x)) : Math.round(x / 5) * 5; };
      $('#p-val').textContent = a ? nf.format(t(lo)) + '–' + nf.format(t(hi)) + ' t' : 'Inserisci le misure';
      $('#p-area').textContent = nf.format(Math.round(a)) + ' cm²';
      var pos = function (x) { return Math.min(100, Math.max(0, (x - 100) / 17)); };
      var b = $('#p-barra'); b.style.left = Math.min(98, pos(lo)) + '%'; b.style.width = Math.max(2, pos(hi) - pos(lo)) + '%'; b.style.visibility = hi < 100 || lo > 1800 || !a ? 'hidden' : 'visible';
      $('#p-esito').textContent = !a ? '' : lo > 1800 ? 'Oltre il nostro parco presse. Sentiamoci lo stesso: a volte basta rivedere la geometria o il numero di impronte.' : hi > 1800 ? 'Al limite alto del nostro parco presse: il dato va verificato sul modello 3D.' : hi < 100 ? 'Pezzo piccolo: di solito si aumentano le impronte per sfruttare una pressa da 100 tonnellate.' : 'Rientra nel nostro parco presse, da 100 a 1800 tonnellate.';
    };
    fp.addEventListener('input', calcola); fp.addEventListener('submit', function (e) { e.preventDefault(); }); calcola();
  }

  /* Customer lead time: consegne e scorta tenuta in magazzino */
  var fl = $('#scorta');
  if (fl) {
    var conta = function () {
      var m = num($('#mese', fl), 0), c = Math.min(30, Math.round(num($('#cons', fl), 1))), s = num($('#sic', fl), 0);
      if (String($('#sic', fl).value).trim() === '0') s = 0;
      var per = Math.ceil(m / c), sic = Math.round(m / 4.33 * s);
      $('#s-val').textContent = nf.format(per) + ' pezzi';
      $('#s-ogni').textContent = c === 1 ? 'una volta al mese' : 'ogni ' + nf.format(Math.round(21 / c * 10) / 10) + ' giorni lavorativi';
      $('#s-sic').textContent = nf.format(sic) + ' pezzi';
      $('#s-max').textContent = nf.format(sic + m) + ' pezzi';
      var g = $('#s-col'), n = Math.max(1, c), h = ''; for (var i = 0; i < n; i++) h += '<i style="height:' + Math.round(((sic + m - per * i) / (sic + m || 1)) * 100) + '%"></i>'; g.innerHTML = h;
    };
    fl.addEventListener('input', conta); fl.addEventListener('submit', function (e) { e.preventDefault(); }); conta();
  }

  /* Materiali: evidenzia quelli adatti alle esigenze scelte */
  var fm = $('#esigenze');
  if (fm) {
    var tasti = $$('button', fm), righe = $$('#materiali tbody tr');
    fm.addEventListener('click', function (e) {
      var t = e.target.closest('button'); if (!t) return; t.setAttribute('aria-pressed', t.getAttribute('aria-pressed') !== 'true');
      var q = tasti.filter(function (x) { return x.getAttribute('aria-pressed') === 'true'; }).map(function (x) { return x.dataset.q; }), si = [];
      righe.forEach(function (r) { var ok = q.every(function (k) { return r.dataset.q.split(' ').indexOf(k) >= 0; }); r.classList.toggle('no', !ok); if (ok) si.push(r.dataset.nome); });
      $('#m-esito').textContent = !q.length ? 'Scegli una o più esigenze per restringere la scelta.' : si.length ? 'Da valutare per primi: ' + si.join(', ') + '.' : 'Nessun materiale di base le copre tutte: di solito si passa a un tecnopolimero caricato o a due materiali insieme.';
    });
  }

  /* Dal calcolatore al modulo: porta con sé i dati inseriti */
  var q = new URLSearchParams(location.search), nota = $('#messaggio');
  if (nota && q.get('n') && !nota.value) nota.value = q.get('n').slice(0, 600);
  var porta = $('#porta'); if (porta && fp) porta.addEventListener('click', function () { porta.href = porta.href.split('?')[0] + '?n=' + encodeURIComponent('Pezzo di ' + $('#lun').value + ' x ' + $('#lar').value + ' mm, ' + $('#mat').selectedOptions[0].textContent + ', ' + $('#imp').value + ($('#imp').value.trim() === '1' ? ' impronta' : ' impronte') + '. Stima indicativa della forza di chiusura: ' + $('#p-val').textContent + '.'); });
})();
