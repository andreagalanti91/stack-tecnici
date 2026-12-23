/* Decide se la pagina si anima, prima che partano gli altri script. Va caricato senza defer, subito dopo gli stili.
   - Le animazioni partono da sole, anche se sul dispositivo è attivo "riduci movimento": in quel caso accanto al logo c'è il pulsante per fermarle.
   - Restano spente se browser o computer sono troppo vecchi. Le pagine con scene 3D (data-3d sullo script) chiedono anche WebGL2
     con scheda grafica vera e, se nei primi secondi vanno a scatti, si ricaricano ferme.
   - La scelta fatta con il pulsante vale per quel sito e viene ricordata.
   Tutto il resto (CSS e script) continua a chiedere "prefers-reduced-motion": qui si cambia solo la risposta. */
(function () {
  'use strict';
  var d = document, h = d.documentElement, me = d.currentScript, in3d = !!me && me.hasAttribute('data-3d');
  if (!window.matchMedia) return;
  var vero = window.matchMedia.bind(window), chiave = 'moto:' + location.pathname.replace(/index\.html$/, ''), RE = /\(\s*prefers-reduced-motion\s*(?::\s*(reduce|no-preference)\s*)?\)/g;
  function leggi(m) { try { return window[m].getItem(chiave); } catch (e) { return null; } }
  function scrivi(m, v) { try { window[m].setItem(chiave, v); return true; } catch (e) { return false; } }

  function vecchio() {
    if (!window.IntersectionObserver || !window.ResizeObserver || !window.CSS || !CSS.supports || !CSS.supports('aspect-ratio', '1')) return true;
    if (navigator.connection && navigator.connection.saveData) return true;
    var pochi = navigator.hardwareConcurrency <= 2, poca = navigator.deviceMemory <= 2;
    if (in3d ? pochi || poca : pochi && poca) return true;
    if (!in3d) return false;
    try {
      var gl = d.createElement('canvas').getContext('webgl2', { failIfMajorPerformanceCaveat: true });
      if (!gl) return true;
      var i = gl.getExtension('WEBGL_debug_renderer_info'), nome = String(gl.getParameter(i ? i.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
      var x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext();
      return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(nome);   /* grafica disegnata dal processore */
    } catch (e) { return true; }
  }

  var ridotto = vero('(prefers-reduced-motion: reduce)').matches, scelta = leggi('localStorage'), lento = leggi('sessionStorage') === 'lento';
  var debole = scelta === null && (lento || vecchio()), acceso = scelta === null ? !debole : scelta === '1';

  if (acceso === ridotto) {   /* la risposta del dispositivo non è quella che serve */
    var cambia = function (q) { return String(q).replace(RE, function (_, v) { return (v === 'no-preference') === acceso ? '(min-width:0px)' : '(max-width:0px)'; }); };
    window.matchMedia = function (q) { return vero(cambia(q)); };
    [].forEach.call(d.querySelectorAll('style'), function (s) { var t = cambia(s.textContent); if (t !== s.textContent) s.textContent = t; });
  }
  h.classList.toggle('calmo', !acceso);

  function ricarica() { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; location.reload(); }

  /* Il pulsante serve a chi ha chiesto meno movimento, a chi vede la pagina ferma e a chi ha già scelto */
  function pulsante() {
    var logo = d.querySelector('.nav .logo, .nav .brand'); if (!logo) return;
    var en = h.lang === 'en', testo = acceso ? (en ? 'Stop animations' : 'Ferma le animazioni') : (en ? 'Turn on animations' : 'Attiva le animazioni');
    var st = d.createElement('style'), b = d.createElement('button');
    st.textContent = '.nav .logo,.nav .brand{margin-right:0}.moto{display:inline-flex;align-items:center;justify-content:center;gap:9px;flex:none;width:44px;height:44px;padding:0;margin:0 auto 0 10px;border:0;border-radius:22px;background:color-mix(in srgb,currentColor 14%,transparent);color:inherit;font:600 16px/1 var(--font,inherit);white-space:nowrap;cursor:pointer}.moto span,.nav a[hidden]{display:none}' +
      '@media (min-width:1280px){.calmo .moto{width:auto;padding:0 18px 0 15px}.calmo .moto span{display:inline}}.nav.aperta .moto{visibility:hidden}';
    b.type = 'button'; b.className = 'moto'; b.title = testo; b.setAttribute('aria-label', testo);
    b.innerHTML = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="' + (acceso ? 'M3 2h3v10H3zM8 2h3v10H8z' : 'M3 1.5v11l9-5.5z') + '" fill="currentColor"/></svg><span>' + testo + '</span>';
    b.addEventListener('click', function () { if (scrivi('localStorage', acceso ? '0' : '1')) ricarica(); });
    d.head.appendChild(st); logo.parentNode.insertBefore(b, logo.nextSibling);

    /* Se con il pulsante la barra non ci sta più, si toglie qualche voce dall'inizio: le sezioni si raggiungono comunque scorrendo */
    var barra = logo.closest('.nav'), voci = [].slice.call(barra.querySelectorAll('nav a, ul:not(details ul) a')), fatto = 0;
    function misura() {
      var fine = 0; [].forEach.call(barra.querySelectorAll('a,button'), function (e) { fine = Math.max(fine, e.getBoundingClientRect().right); });
      return [barra.offsetHeight, voci.reduce(function (n, a) { return n + Math.max(0, a.getClientRects().length - 1); }, 0), Math.max(fine, innerWidth)];
    }
    function adatta() {
      if (innerWidth === fatto || barra.classList.contains('aperta')) return;
      voci.forEach(function (a) { a.hidden = false; }); b.style.display = 'none';
      var senza = misura(); b.style.display = '';
      for (var i = 0; i < voci.length - 1 && misura().some(function (v, k) { return v > senza[k] + 1; }); i++) voci[i].hidden = true;
      fatto = innerWidth;
    }
    function rifai() { fatto = 0; adatta(); }
    adatta(); addEventListener('resize', adatta); addEventListener('load', rifai); if (d.fonts) d.fonts.ready.then(rifai);
  }
  if (ridotto || !acceso || scelta !== null) { if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', pulsante); else pulsante(); }

  /* Computer lento: si misurano 40 fotogrammi a pagina caricata e in primo piano. Sotto i 20 al secondo si passa alla versione ferma. */
  if (acceso && in3d && scelta === null) addEventListener('load', function () {
    setTimeout(function () {
      var tempi = [], prima = 0;
      requestAnimationFrame(function giro(t) {
        if (d.hidden || !d.hasFocus()) prima = 0;
        else { if (prima) tempi.push(t - prima); prima = t; }
        if (tempi.length < 40) { requestAnimationFrame(giro); return; }
        tempi.sort(function (a, b) { return a - b; });
        if (tempi[20] > 50 && scrollY < innerHeight && scrivi('sessionStorage', 'lento')) ricarica();
      });
    }, 1500);
  });
})();
