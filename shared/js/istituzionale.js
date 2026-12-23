/* Comportamento comune dei siti istituzionali a più pagine: menu, video, moduli via email.
   Niente librerie. Con le animazioni spente (classe "calmo", vedi moto.js) i video partono solo con il pulsante. */
(function () {
  'use strict';
  var d = document, h = d.documentElement, calmo = h.classList.contains('calmo');
  var $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };

  /* La scelta "ferma/attiva le animazioni" vale per tutte le pagine del sito */
  d.addEventListener('click', function (ev) {
    if (ev.target.closest && ev.target.closest('.moto')) try { localStorage.setItem('moto:' + d.body.dataset.sito, calmo ? '1' : '0'); } catch (x) {}
  }, true);

  /* Menu */
  var nav = $('.nav'), apri = $('.nav-apri'), menu = $('#menu');
  function chiudiVoci(tranne) { $$('.voce-b[aria-expanded="true"]').forEach(function (b) { if (b !== tranne) b.setAttribute('aria-expanded', 'false'); }); }
  function chiudi() { nav.classList.remove('aperta'); h.classList.remove('bloccato'); if (apri) apri.setAttribute('aria-expanded', 'false'); chiudiVoci(); }
  if (apri) apri.addEventListener('click', function () {
    var a = !nav.classList.contains('aperta');
    nav.classList.toggle('aperta', a); h.classList.toggle('bloccato', a); apri.setAttribute('aria-expanded', a); apri.setAttribute('aria-label', a ? 'Chiudi il menu' : 'Apri il menu');
  });
  $$('.voce-b').forEach(function (b) {
    b.addEventListener('click', function () { var a = b.getAttribute('aria-expanded') !== 'true'; chiudiVoci(b); b.setAttribute('aria-expanded', a); });
  });
  d.addEventListener('click', function (ev) { if (menu && !ev.target.closest('.nav')) chiudiVoci(); });
  d.addEventListener('keydown', function (ev) {
    if (ev.key !== 'Escape') return;
    var b = $('.voce-b[aria-expanded="true"]');
    if (b) { chiudiVoci(); b.focus(); } else if (nav && nav.classList.contains('aperta')) { chiudi(); apri.focus(); }
  });
  if (nav && window.matchMedia) matchMedia('(min-width:1100px)').addEventListener('change', chiudi);
  if (nav) { var alto = function () { nav.classList.toggle('scorsa', scrollY > 8); }; alto(); addEventListener('scroll', alto, { passive: true }); }

  /* Video: si caricano quando servono, nella misura giusta per lo schermo */
  var IC = { pausa: 'M3 2h3v10H3zM8 2h3v10H8z', via: 'M3 1.5v11l9-5.5z' };
  var piccolo = innerWidth * Math.min(devicePixelRatio || 1, 2) < 1100;
  $$('.vid').forEach(function (box) {
    var v = $('video', box), b = $('.vid-b', box), fermo = calmo, dentro = false;
    function segna() { var g = !v.paused; $('path', b).setAttribute('d', g ? IC.pausa : IC.via); b.setAttribute('aria-label', g ? 'Metti in pausa il video' : 'Fai partire il video'); }
    function via() { if (!v.src) v.src = piccolo ? v.dataset.piccolo : v.dataset.src; v.muted = true; var p = v.play(); if (p) p.catch(function () { segna(); }); }
    v.addEventListener('play', segna); v.addEventListener('pause', segna); segna();
    b.addEventListener('click', function (ev) { ev.preventDefault(); if (v.paused) { fermo = false; via(); } else { fermo = true; v.pause(); } });
    box.vaia = function (si) { dentro = si; if (si && !fermo) via(); else if (!si) v.pause(); };
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
      var si = es[es.length - 1].isIntersecting && !box.closest('[hidden]'); if (si !== dentro) box.vaia(si);
    }, { rootMargin: '120px' }).observe(box);
  });

  /* Moduli: compongono un'email già scritta nel programma di posta di chi visita */
  $$('form[data-mail]').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var r = []; $$('input[name],select[name],textarea[name]', f).forEach(function (c) {
        if ((c.type === 'radio' || c.type === 'checkbox') && !c.checked) return;
        if (c.value.trim()) r.push(c.name + ': ' + c.value.trim());
      });
      var extra = f.testoExtra ? f.testoExtra() : '';
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent((extra ? extra + '\n\n' : '') + r.join('\n'));
      $('.esito', f).textContent = 'Si apre il tuo programma di posta con il messaggio già scritto. Se non succede, scrivi a ' + f.dataset.mail + '.';
    });
  });

  window.SITO = { $: $, $$: $$, calmo: calmo, radice: d.body.dataset.radice };
})();
