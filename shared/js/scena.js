/* Movimento e interazioni dei siti semprucci, 2c-macchine e silla.
   GSAP + ScrollTrigger per le sequenze, Lenis per lo scroll. Senza JavaScript, o con
   "riduci movimento", le pagine restano complete e leggibili. */
(function () {
  'use strict';
  var d = document, RM = '(prefers-reduced-motion: reduce)', reduce = matchMedia(RM).matches, acceso;

  /* Chi ha "riduci movimento" sul dispositivo vede la pagina ferma, ma può accendere le animazioni per quella visita.
     Il pulsante sta nella barra in alto. Le pagine che ne hanno già uno proprio (.moto) non vengono toccate. */
  try { acceso = sessionStorage.getItem('moto'); } catch (e) { /* memoria del browser non disponibile */ }
  if (reduce && !d.querySelector('.moto')) {
    if (acceso) {
      var vero = matchMedia.bind(window); reduce = false;
      window.matchMedia = function (q) { return q === RM ? vero('not all') : vero(q); };
      d.querySelectorAll('style').forEach(function (e) { e.textContent = e.textContent.replace(/\(prefers-reduced-motion:\s*reduce\)/g, 'not all').replace(/\(prefers-reduced-motion:\s*no-preference\)/g, '(min-width:0)'); });
    } else {
      var logo = d.querySelector('.nav .logo'), b = d.createElement('button'), en = d.documentElement.lang === 'en', st = d.createElement('style');
      st.textContent = '.moto{display:inline-flex;align-items:center;gap:9px;flex:none;min-height:44px;padding:0 18px 0 15px;margin-left:8px;border:0;border-radius:22px;background:color-mix(in srgb,currentColor 14%,transparent);color:inherit;font:600 16px/1 var(--font,inherit);white-space:nowrap;cursor:pointer}' +
        '@media (max-width:1279px){.moto{width:44px;padding:0;justify-content:center}.moto span{display:none}}.nav.aperta .moto{visibility:hidden}';
      b.type = 'button'; b.className = 'moto'; b.title = en ? 'Turn on animations' : 'Attiva le animazioni'; b.setAttribute('aria-label', b.title);
      b.innerHTML = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5v11l9-5.5z" fill="currentColor"/></svg><span>' + b.title + '</span>';
      b.addEventListener('click', function () { try { sessionStorage.setItem('moto', 1); } catch (e) { return; } scrollTo(0, 0); location.reload(); });
      if (logo) { d.head.appendChild(st); logo.after(b); }
    }
  }
  var $ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var T = Object.assign({ pause: 'Ferma il video', play: 'Riproduci il video', required: 'Compilate questo campo.', email: 'Controllate l’indirizzo email: manca qualcosa.', sent: 'Abbiamo preparato la richiesta nel vostro programma di posta. Premete Invia da lì. Se non si apre nulla, scrivete a ' }, window.SITE_TEXT || {});
  var lenis = null, hasGsap = !!(window.gsap && window.ScrollTrigger);

  /* Scroll morbido, collegato a ScrollTrigger */
  if (hasGsap) {
    gsap.registerPlugin(ScrollTrigger);
    if (!reduce && window.Lenis && matchMedia('(pointer: fine)').matches) {
      lenis = new Lenis({ lerp: 0.12 });
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
    }
  }
  function scrollToEl(el) {
    var y = el.getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(el).scrollMarginTop || 0);
    if (lenis) lenis.scrollTo(y, { duration: 0.9 }); else scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
  }

  /* Pannello di navigazione su telefono */
  var menu = d.getElementById('menu'), burger = d.querySelector('[data-menu]'), segno = burger && burger.querySelector('svg'), righe = segno && segno.innerHTML;
  function setMenu(open) {
    menu.classList.toggle('open', open); burger.setAttribute('aria-expanded', open);
    var testa = burger.closest('.nav');
    if (testa) { testa.classList.toggle('aperta', open); testa.style.color = open && getComputedStyle(testa).getPropertyValue('--sulmenu') ? getComputedStyle(menu).color : ''; }   /* la barra prende il colore del pannello, se no non si vede come chiuderlo */
    segno.innerHTML = open ? '<path d="M18 6L6 18M6 6L18 18"/>' : righe;
    menu.inert = !open; d.documentElement.style.overflow = open ? 'hidden' : '';
    if (lenis) lenis[open ? 'stop' : 'start']();
    if (open) { var a = menu.querySelector('a'); a && a.focus({ preventScroll: true }); }
  }
  if (menu && burger) {
    menu.inert = true;
    burger.addEventListener('click', function () { setMenu(!menu.classList.contains('open')); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); burger.focus(); } });
    matchMedia('(min-width: 961px)').addEventListener('change', function () { setMenu(false); });
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a) return;
    var el = d.getElementById(a.getAttribute('href').slice(1)); if (!el) return;
    e.preventDefault();
    if (menu && menu.classList.contains('open')) setMenu(false);
    var dlg = a.closest('dialog'); if (dlg) dlg.close();
    if (a.dataset.oggetto) { var f = d.querySelector('[name="messaggio"]'); if (f && !f.value) f.value = a.dataset.oggetto; }
    scrollToEl(el); history.replaceState(null, '', a.getAttribute('href'));
    if (!el.hasAttribute('tabindex')) el.tabIndex = -1;
    el.focus({ preventScroll: true });
  });

  /* Testo diviso in parole: chi usa un lettore di schermo sente la frase intera */
  function split(el) {
    var text = el.textContent.replace(/\s+/g, ' ').trim();
    var sr = d.createElement('span'); sr.className = 'sr'; sr.textContent = text;
    var vis = d.createElement('span'); vis.setAttribute('aria-hidden', 'true');
    text.split(' ').forEach(function (w, i) {
      if (i) vis.appendChild(d.createTextNode(' '));
      var s = d.createElement('span'); s.className = 'w'; s.textContent = w; vis.appendChild(s);
    });
    el.textContent = ''; el.appendChild(sr); el.appendChild(vis);
    return $('.w', vis);
  }

  if (hasGsap && !reduce) {
    /* Apertura: una sola sequenza, il pulsante è attivo da subito */
    $('[data-intro]').forEach(function (el) {
      gsap.from(split(el), { yPercent: 45, opacity: 0, duration: 0.8, ease: 'power4.out', stagger: 0.045 });
    });
    $('[data-intro-media]').forEach(function (el) { gsap.from(el, { scale: 1.07, duration: 1.6, ease: 'power3.out' }); });
    /* Titoli di sezione, parola per parola */
    $('[data-split]').forEach(function (el) {
      var w = split(el);
      gsap.from(w, { yPercent: 30, opacity: 0, duration: 0.6, ease: 'power3.out', stagger: 0.03, scrollTrigger: { trigger: el, start: 'top 86%', once: true } });
    });
    /* Frase che si accende mentre si legge */
    $('[data-bright]').forEach(function (el) {
      gsap.fromTo(split(el), { opacity: 0.22 }, { opacity: 1, stagger: 0.1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 78%', end: 'bottom 45%', scrub: true } });
    });
    $('[data-drift]').forEach(function (el) {
      gsap.fromTo(el, { yPercent: -5 }, { yPercent: 5, ease: 'none', scrollTrigger: { trigger: el.parentNode, start: 'top bottom', end: 'bottom top', scrub: true } });
    });
    /* Taglio del pannello: la lama scende, le due metà si aprono sulla foto */
    $('[data-cut]').forEach(function (sec) {
      sec.classList.add('driven');
      gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: sec, start: 'top top', end: '+=130%', pin: true, scrub: 0.3, anticipatePin: 1 } })
        .fromTo(sec.querySelector('[data-blade]'), { scaleY: 0 }, { scaleY: 1, duration: 0.34 })
        .to(sec.querySelector('[data-half="a"]'), { xPercent: -101, duration: 0.5, ease: 'power1.in' }, 0.36)
        .to(sec.querySelector('[data-half="b"]'), { xPercent: 101, duration: 0.5, ease: 'power1.in' }, 0.36)
        .to(sec.querySelector('[data-blade]'), { opacity: 0, duration: 0.03 }, 0.36)
        .fromTo(sec.querySelector('[data-behind]'), { scale: 1.1 }, { scale: 1, duration: 0.6, ease: 'power1.out' }, 0.36)
        .to({}, { duration: 0.1 });
    });
    addEventListener('load', function () { ScrollTrigger.refresh(); });
    if (d.fonts) d.fonts.ready.then(function () { ScrollTrigger.refresh(); });
  }

  /* Finitura: la copia in ottone si scopre lungo la barra. La transizione è in CSS, così si può interrompere */
  $('[data-finish]').forEach(function (root) {
    var over = root.querySelector('[data-over]'), btns = $('[data-set]', root), touched = false;
    function set(v) {
      over.classList.toggle('on', v === 'b');
      btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.set === v); });
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { touched = true; set(b.dataset.set); }); });
    var img = over.tagName === 'IMG' ? over : over.querySelector('img');
    if (!reduce) img.decode().catch(function () {}).then(function () { setTimeout(function () { if (!touched) set('b'); }, 900); });
  });

  /* Cassone del dumper: ruota sul suo perno e il pistone lo segue */
  $('[data-dumper]').forEach(function (root) {
    var skip = root.querySelector('[data-skip]'), ram = root.querySelector('[data-ram]'), btn = root.querySelector('[data-toggle]');
    var P = [80, 787], base = [249, 898], att = [195, 697], DOWN = 67, s = { a: 0 }, up = true, tw;
    var l0 = Math.hypot(att[0] - base[0], att[1] - base[1]), t0 = Math.atan2(att[1] - base[1], att[0] - base[0]);
    function draw() {
      var r = s.a * Math.PI / 180, x = att[0] - P[0], y = att[1] - P[1];
      var ax = P[0] + x * Math.cos(r) - y * Math.sin(r) - base[0], ay = P[1] + x * Math.sin(r) + y * Math.cos(r) - base[1];
      skip.style.transform = 'rotate(' + s.a + 'deg)';
      ram.style.transform = 'rotate(' + Math.atan2(ay, ax) + 'rad) scaleX(' + Math.hypot(ax, ay) / l0 + ') rotate(' + -t0 + 'rad)';
    }
    function go(v) {
      up = v; btn.textContent = up ? btn.dataset.down : btn.dataset.up;
      if (tw) tw.kill();
      if (reduce || !hasGsap) { s.a = up ? 0 : DOWN; draw(); return; }
      tw = gsap.to(s, { a: up ? 0 : DOWN, duration: 1.7, ease: 'power2.inOut', onUpdate: draw });
    }
    btn.hidden = false; btn.addEventListener('click', function () { go(!up); });
    if (!reduce && hasGsap) {
      s.a = DOWN; draw();
      skip.decode().catch(function () {}).then(function () { setTimeout(function () { if (!tw) go(true); }, 500); });
    }
  });

  /* Selettore: un elenco di pulsanti che cambia pannello */
  $('[data-picker]').forEach(function (root) {
    var btns = $('[data-pick]', root), panels = $('[data-panel]', root);
    function pick(id) {
      btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.pick === id); });
      panels.forEach(function (p) { p.classList.toggle('on', p.dataset.panel === id); });
    }
    btns.forEach(function (b) {
      b.addEventListener('click', function () { pick(b.dataset.pick); });
      if (root.dataset.picker !== 'click' && matchMedia('(hover: hover) and (pointer: fine)').matches) b.addEventListener('pointerenter', function () { pick(b.dataset.pick); });
    });
    pick(root.dataset.start || btns[0].dataset.pick);
  });

  /* Filtri del catalogo */
  $('[data-filter-group]').forEach(function (root) {
    var out = root.querySelector('[data-count]');
    function apply(v) {
      var n = 0;
      $('[data-filter]', root).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filter === v); });
      $('[data-cat]', root).forEach(function (c) { var ok = v === '*' || c.dataset.cat === v; c.hidden = !ok; if (ok) n++; });
      if (out) out.textContent = n + ' ' + (n === 1 ? out.dataset.one : out.dataset.many);
      if (hasGsap) ScrollTrigger.refresh();
    }
    $('[data-filter]', root).forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.filter); }); });
    apply((root.querySelector('[data-filter][aria-pressed="true"]') || { dataset: { filter: '*' } }).dataset.filter);
  });

  /* Schede in finestra */
  $('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () { var g = d.getElementById(b.dataset.open); if (!g) return; g.showModal(); if (lenis) lenis.stop(); });
  });
  $('dialog').forEach(function (g) {
    g.addEventListener('close', function () { if (lenis) lenis.start(); });
    g.addEventListener('click', function (e) { if (e.target === g || e.target.closest('[data-close]')) g.close(); });
  });

  /* Video: parte solo quando è visibile, si può sempre fermare */
  $('[data-video]').forEach(function (box) {
    var v = box.querySelector('video'), b = box.querySelector('button'), stopped = reduce;
    function label() { b.setAttribute('aria-label', v.paused ? T.play : T.pause); b.classList.toggle('paused', v.paused); }
    b.hidden = false; label();
    v.addEventListener('play', label); v.addEventListener('pause', label);
    b.addEventListener('click', function () { if (v.paused) { stopped = false; v.play(); } else { stopped = true; v.pause(); } });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
      if (es[0].isIntersecting && !stopped) { var p = v.play(); p && p.catch(function () {}); } else if (!v.paused) v.pause();
    }, { threshold: 0.2 }).observe(v);
  });

  /* Modulo: apre l'email già compilata */
  $('form[data-mail]').forEach(function (f) {
    var out = f.querySelector('[role="status"]');
    f.noValidate = true;
    function check(i) {
      var bad = i.required && !i.value.trim() ? T.required : (i.type === 'email' && i.value && !i.validity.valid ? T.email : '');
      var e = d.getElementById(i.id + '-e');
      i.setAttribute('aria-invalid', !!bad); if (e) e.textContent = bad; return !bad;
    }
    var fields = $('input,textarea,select', f);
    fields.forEach(function (i) { i.addEventListener('blur', function () { if (i.value || i.getAttribute('aria-invalid') === 'true') check(i); }); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = fields.filter(function (i) { return !check(i); });
      if (bad.length) { bad[0].focus(); out.textContent = ''; return; }
      var body = fields.filter(function (i) { return i.value; }).map(function (i) { return f.querySelector('label[for="' + i.id + '"]').textContent.trim() + ': ' + i.value; }).join('\n');
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.subject) + '&body=' + encodeURIComponent(body);
      out.textContent = T.sent + f.dataset.mail + '.';
    });
  });
})();
