(function () {
  'use strict';
  var d = document, b = d.body, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var sito = b.dataset.sito, en = d.documentElement.lang === 'en';
  function leggi(k) { try { return localStorage.getItem(sito + ':' + k); } catch (e) { return null; } }
  function scrivi(k, v) { try { localStorage.setItem(sito + ':' + k, v); } catch (e) { /* memoria del browser spenta: la scelta vale per questa pagina */ } }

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

  /* Filmati: partono da soli quando si vedono. Chi li ferma li ritrova fermi in tutto il sito.
     Con il risparmio dati attivo resta l'immagine e il filmato si carica solo su richiesta. */
  var fermi = leggi('video') === 'fermi' || !!(navigator.connection && navigator.connection.saveData), video = [];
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
      fermi = !o.v.paused; scrivi('video', fermi ? 'fermi' : 'attivi');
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
  var S = window.SITO, $ = S.$, $$ = S.$$, nf = new Intl.NumberFormat(S.en ? 'en' : 'it', { useGrouping: 'always', maximumFractionDigits: 0 });
  var n1 = new Intl.NumberFormat(S.en ? 'en' : 'it', { maximumFractionDigits: 1 });
  function num(e) { return parseFloat(String(e.value).replace(',', '.')); }
  function conserva(k, v) { try { sessionStorage.setItem('agriserv:' + k, v); } catch (e) { /* senza memoria la richiesta si compila a mano */ } }
  function ripesca(k) { try { return sessionStorage.getItem('agriserv:' + k); } catch (e) { return null; } }

  /* Disegno del versante: la voce sotto accende il numero sul disegno */
  $$('.voci a').forEach(function (a) {
    var m = $('.spaccato [data-n="' + a.dataset.n + '"]'); if (!m) return;
    ['mouseenter', 'focus'].forEach(function (t) { a.addEventListener(t, function () { m.classList.add('su'); }); });
    ['mouseleave', 'blur'].forEach(function (t) { a.addEventListener(t, function () { m.classList.remove('su'); }); });
  });

  /* Quante barbatelle servono */
  var c = $('#calcolo-ceppi');
  if (c) {
    var fai = function () {
      var ha = num(c.ettari), f = num(c.file), p = num(c.ceppi), ok = ha > 0 && f >= .5 && p >= .2;
      $('#tot').textContent = ok ? nf.format(ha * 10000 / (f * p)) : '0';
      $('#perha').textContent = ok ? nf.format(10000 / (f * p)) : '0';
      $('#metri').textContent = ok ? nf.format(ha * 10000 / f) + ' m' : '0 m';
      $('#calcolo-err').textContent = ok ? '' : 'Inserisci una superficie maggiore di zero, almeno 0,5 m tra le file e 0,2 m tra i ceppi.';
      if (ok) conserva('ceppi', 'Superficie ' + n1.format(ha) + ' ha, sesto ' + String(f).replace('.', ',') + ' x ' + String(p).replace('.', ',') + ' m, circa ' + $('#tot').textContent + ' barbatelle');
    };
    c.addEventListener('input', fai); c.addEventListener('submit', function (e) { e.preventDefault(); }); fai();
  }

  /* Quanto pende il terreno */
  var q = $('#calcolo-pendenza');
  if (q) {
    var va = function () {
      var h = num(q.dislivello), l = num(q.lunghezza), ok = h >= 0 && l > 0, p = ok ? h / l * 100 : 0;
      $('#pend').textContent = n1.format(p) + '%';
      $('#gradi').textContent = n1.format(Math.atan(p / 100) * 180 / Math.PI) + '°';
      $('#profilo').setAttribute('d', 'M20 220H480V' + (220 - Math.min(p, 45) * 4.6) + 'Z');
      $('#consiglio').textContent = !ok ? 'Inserisci dislivello e lunghezza in metri.' : p < 25 ? 'Sotto il 25% di solito si lavora sulla regimazione delle acque: affossature, fognature e drenaggi, con il modellamento delle superfici.' : p <= 30 ? 'Tra il 25 e il 30% si entra nella fascia in cui, nel Chianti, si è sempre ragionato di terrazzamenti. Serve vedere il terreno.' : 'Oltre il 30% la strada tradizionale è il terrazzamento, oggi anche con i ripiani raccordati che lasciano passare le macchine.';
      if (ok) conserva('pendenza', 'Pendenza circa ' + n1.format(p) + '%');
    };
    q.addEventListener('input', va); q.addEventListener('submit', function (e) { e.preventDefault(); }); va();
  }

  /* I calcoli fatti passano nella richiesta solo se si arriva dal pulsante */
  var r = $('#messaggio');
  if (r && location.hash === '#calcolo') { var t = [ripesca('ceppi'), ripesca('pendenza')].filter(Boolean); if (t.length) r.value = t.join('\n') + '\n\n'; }

  /* Filtri di cloni e lavori */
  $$('.filtri').forEach(function (g) {
    var voci = $$('[data-tipo]'), conta = $('.conta');
    g.addEventListener('click', function (e) {
      var k = e.target.closest('button'); if (!k) return;
      $$('button', g).forEach(function (x) { x.setAttribute('aria-pressed', x === k); });
      var n = 0; voci.forEach(function (v) { v.hidden = k.value !== '' && v.dataset.tipo !== k.value; if (!v.hidden) n++; });
      if (conta) conta.textContent = n + ' in elenco';
    });
  });
})();
