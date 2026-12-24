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
  function piano(t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function el(n, c, t) { var e = document.createElement(n); if (c) e.className = c; if (t) e.textContent = t; return e; }

  /* Filmati YouTube: il collegamento a YouTube parte solo al clic */
  $$('.yt').forEach(function (b) {
    b.addEventListener('click', function () {
      var c = el('div', 'yt'), f = el('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(b.dataset.yt) + '?autoplay=1&rel=0'; f.title = b.dataset.titolo;
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
      c.appendChild(f); b.replaceWith(c); f.focus();
    });
  });

  /* Catalogo: lavoro, luogo e parole */
  var cat = $('#catalogo');
  if (cat) {
    var voci = $$('li', cat), scelto = { lavoro: q.get('lavoro') || '', settore: q.get('settore') || '' }, testo = $('#cerca-a'), conta = $('#conta'), vuoto = $('#vuoto');
    var filtra = function () {
      var t = piano(testo.value.trim()), n = 0;
      voci.forEach(function (v) {
        var ok = (!scelto.lavoro || v.dataset.lavoro.split(' ').indexOf(scelto.lavoro) > -1) && (!scelto.settore || v.dataset.settore.split(' ').indexOf(scelto.settore) > -1) && (!t || t.split(/\s+/).every(function (p) { return piano(v.textContent + ' ' + v.dataset.parole).indexOf(p) > -1; }));
        v.hidden = !ok; if (ok) n++;
      });
      conta.textContent = n === 1 ? '1 attrezzo' : n + ' attrezzi'; vuoto.hidden = n > 0;
      $$('.chip[data-f]').forEach(function (c) { c.setAttribute('aria-pressed', scelto[c.dataset.f] === c.dataset.v); });
      var u = new URLSearchParams(); Object.keys(scelto).forEach(function (k) { if (scelto[k]) u.set(k, scelto[k]); });
      history.replaceState(null, '', u.toString() ? '?' + u : location.pathname);
    };
    $$('.chip[data-f]').forEach(function (c) { c.addEventListener('click', function () { scelto[c.dataset.f] = c.dataset.v; filtra(); }); });
    testo.addEventListener('input', filtra);
    $('#azzera').addEventListener('click', function () { scelto = { lavoro: '', settore: '' }; testo.value = ''; filtra(); testo.focus(); });
    filtra();
  }

  /* Autonomia: le batterie che alimentano tutti gli attrezzi scelti */
  var st = $('#autonomia');
  if (st) {
    var D = JSON.parse($('#dati-autonomia').textContent), out = $('#esito-a'), avv = $('#avviso-a');
    var barra = function (nome, v) {
      var r = el('div', 'barra'), a = el('div', 'asta'), hi = Math.min(100, v[2] / 8 * 100), lo = Math.min(100, v[1] / 8 * 100);
      a.style.setProperty('--a', lo + '%'); a.style.setProperty('--b', hi + '%'); if (hi < 46) a.classList.add('corta');
      a.appendChild(el('i')); a.appendChild(el('i')); a.appendChild(el('span', '', v[0])); r.appendChild(el('b', '', nome)); r.appendChild(a); return r;
    };
    var calcola = function () {
      var s = $$('input:checked', st).map(function (i) { return i.value; }); out.textContent = '';
      if (!s.length) { avv.textContent = 'Scegli almeno un attrezzo per vedere le batterie adatte.'; return; }
      var b = D.batterie.filter(function (x) { return s.every(function (a) { return D.autonomia[a][x[0]]; }); });
      avv.textContent = b.length ? (b.length === 1 ? 'Una batteria alimenta ' : b.length + ' batterie alimentano ') + (s.length > 1 ? 'tutti gli attrezzi scelti.' : D.nomi[s[0]] + '.') : 'Nessuna batteria è comune a tutti gli attrezzi scelti. Togline uno, oppure prevedi due batterie.';
      b.forEach(function (x) {
        var c = el('div', 'batt'), h = el('h3', '', x[1]); h.appendChild(el('small', '', x[2])); c.appendChild(h);
        var g = el('div', 'barre'); s.forEach(function (a) { g.appendChild(barra(D.nomi[a], D.autonomia[a][x[0]])); }); c.appendChild(g); out.appendChild(c);
      });
    };
    var ini = q.get('attrezzi'); if (ini) { var l = ini.split(','); $$('input', st).forEach(function (i) { i.checked = l.indexOf(i.value) > -1; }); }
    st.addEventListener('change', calcola); calcola();
  }

  /* Costi: benzina e batteria, con i numeri di chi legge */
  var ca = $('#costi');
  if (ca) {
    var num = function (id) { var v = parseFloat(String($('#' + id).value).replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; };
    var euro = function (n) { return n.toLocaleString('it-IT', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0, useGrouping: 'always' }); };
    var conti = function () {
      var ore = num('c-ore') * num('c-macc'), be = ore * num('c-lh') * num('c-pb'), el_ = ore * num('c-kwh') * num('c-pe'), mb = num('c-macc') * num('c-mb'), me = num('c-macc') * num('c-me');
      var d = be + mb - el_ - me, co = ore * num('c-lh') * 2.3 - ore * num('c-kwh') * 0.25;
      $('#r-diff').textContent = euro(Math.abs(d)); $('#r-testo').textContent = d >= 0 ? 'in meno ogni anno con la batteria' : 'in più ogni anno con la batteria, con questi valori';
      $('#r-ben').textContent = euro(be + mb); $('#r-bat').textContent = euro(el_ + me); $('#r-co').textContent = Math.max(0, Math.round(co)).toLocaleString('it-IT', { useGrouping: 'always' }) + ' kg';
    };
    ca.addEventListener('input', conti); conti();
  }

  /* Calendario: il mese in corso */
  var cal = $('.cal'); if (cal) $$('[data-m="' + (new Date().getMonth() + 1) + '"]', cal).forEach(function (c) { c.classList.add('qui'); });

  /* Rete vendita */
  var re = $('#regione');
  if (re) {
    var R = JSON.parse($('#dati-rete').textContent);
    var zona = function (k) {
      re.value = k; $$('.italia path').forEach(function (p) { p.classList.toggle('sel', !!k && R[p.dataset.r].a === R[k].a); });
      var a = $('#agente'); a.hidden = !k; if (!k) return;
      $('.chi', a).textContent = R[k].a; $('.dove', a).textContent = R[k].z;
      $('.scrivi-a', a).href = 'mailto:info@pellencitalia.com?subject=' + encodeURIComponent('Richiesta dalla regione ' + R[k].n + ', per ' + R[k].a);
    };
    re.addEventListener('change', function () { zona(re.value); });
    $$('.italia path').forEach(function (p) { p.addEventListener('click', function () { zona(p.dataset.r); }); });
    zona(re.value);
  }

  /* Prova sul campo: attrezzo già scelto dalla scheda */
  var pr = q.get('attrezzo'); if (pr) $$('form input[data-slug]').forEach(function (i) { if (i.dataset.slug === pr) i.checked = true; });

  /* Contatti: motivo già scelto dal collegamento */
  var mo = q.get('motivo'); if (mo) $$('form input[data-motivo]').forEach(function (i) { if (i.dataset.motivo === mo) i.checked = true; });

  /* Ricerca nel sito */
  var ce = $('#cerca-s');
  if (ce) {
    var righe = $$('.trova li'), c2 = $('#conta-s');
    var cerca = function () { var t = piano(ce.value.trim()), n = 0; righe.forEach(function (r) { var ok = !t || t.split(/\s+/).every(function (p) { return piano(r.textContent + ' ' + (r.dataset.parole || '')).indexOf(p) > -1; }); r.hidden = !ok; if (ok) n++; }); c2.textContent = n ? (n === 1 ? '1 pagina' : n + ' pagine') : 'Nessuna pagina con queste parole. Prova con il nome di un attrezzo o di un lavoro.'; };
    ce.value = q.get('q') || ''; ce.addEventListener('input', cerca); $('#modulo-s').addEventListener('submit', function (e) { e.preventDefault(); cerca(); }); cerca();
  }
})();
