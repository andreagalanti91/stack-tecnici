/* Pettini: la polvere segue il puntatore e viene aspirata dal gomito della foto. */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var AR = window.ARIA, hero = document.querySelector('.aria'), foto = hero.querySelector('.fondo img'), tela = hero.querySelector('canvas'), x = tela.getContext('2d');
  var btns = $('[data-aria]', hero), scheda = hero.querySelector('[data-scheda]'), ora = 0, toccato = false;
  function scegli(i) {
    ora = i; var a = AR[i]; btns.forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); });
    scheda.querySelector('img').src = 'img/' + a.img + '.webp'; scheda.querySelector('b').textContent = a.prod; scheda.querySelector('p').textContent = a.testo;
    var l = scheda.querySelector('a'); l.dataset.oggetto = 'Devo aspirare: ' + a.nome.toLowerCase() + '. La mia officina: ';
    if (!reduce && scheda.animate && toccato) scheda.animate([{ opacity: .2, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.23,1,.32,1)' });
  }
  btns.forEach(function (b, i) { b.addEventListener('click', function () { toccato = true; scegli(i); }); }); scegli(0);

  if (!reduce) {
    var W, H, q, bocca = [0, 0, 60], N = 0, P = [], mouse = null, visto = true;
    var dim = function () {
      q = Math.min(devicePixelRatio || 1, 1.5); W = hero.clientWidth; H = hero.clientHeight; tela.width = W * q; tela.height = H * q; x.setTransform(q, 0, 0, q, 0, 0);
      /* posizione della bocca del gomito nella foto ritagliata */
      var r = foto.getBoundingClientRect(), h = hero.getBoundingClientRect(), nw = foto.naturalWidth || 1207, nh = foto.naturalHeight || 904, s = Math.max(r.width / nw, r.height / nh), op = getComputedStyle(foto).objectPosition.split(' ').map(parseFloat);
      bocca = [r.left - h.left + (r.width - nw * s) * op[0] / 100 + .895 * nw * s, r.top - h.top + (r.height - nh * s) * op[1] / 100 + .635 * nh * s, .075 * nw * s];
      N = Math.min(1500, Math.round(W * H / 900)); while (P.length < N) P.push(nasci({}, true)); P.length = N;
    };
    var nasci = function (p, primo) {
      var a = AR[ora];
      if (mouse && Math.random() < .45 && !primo) { p.x = mouse[0] + (Math.random() - .5) * 90; p.y = mouse[1] + (Math.random() - .5) * 90; }
      else if (primo) { p.x = Math.random() * W; p.y = Math.random() * H; }
      else { var l = Math.random(); if (l < .6) { p.x = -10; p.y = Math.random() * H; } else { p.x = Math.random() * W * .8; p.y = H + 10; } }
      p.vx = Math.random() * 1.5; p.vy = (Math.random() - .5) * 1.5; p.r = a.r[0] + Math.random() * Math.random() * (a.r[1] - a.r[0]); p.g = Math.random() * 6.28; p.s = (Math.random() - .5) * .3; p.c = a.col[Math.random() * a.col.length | 0]; p.f = a.forma; p.e = 0; return p;
    };
    var passo = function (t) {
      requestAnimationFrame(passo); if (!visto) return; t *= .001; x.clearRect(0, 0, W, H); var a = AR[ora], bx = bocca[0], by = bocca[1], br = bocca[2];
      for (var i = 0; i < N; i++) {
        var p = P[i], dx = bx - p.x, dy = by - p.y, d = Math.hypot(dx, dy) || 1, k = Math.min(3.2, 170 / d + .32) * a.v, tu = Math.sin(p.x * .008 + t * .9) + Math.cos(p.y * .011 - t * .7), sw = Math.min(1, 160 / d) * .8;
        p.vx += (dx / d * k - dy / d * sw) * .09 + Math.cos(tu * 2.4) * a.tu * .05; p.vy += (dy / d * k + dx / d * sw) * .09 + Math.sin(tu * 2.4) * a.tu * .05 - a.su * .012;
        p.vx *= .965; p.vy *= .965; p.x += p.vx; p.y += p.vy; p.g += p.s; p.e++;
        if (d < br * .62 || p.x > W + 60 || p.y < -80 || p.y > H + 60) { nasci(p); continue; }
        var z = Math.min(1, d / (br * 2.4)), al = Math.min(1, p.e / 30) * (.25 + .75 * z) * a.al, v = Math.hypot(p.vx, p.vy); x.globalAlpha = al; x.fillStyle = x.strokeStyle = p.c;
        if (p.f === 'scia') { x.lineWidth = p.r * z; x.beginPath(); x.moveTo(p.x, p.y); x.lineTo(p.x - p.vx * 5, p.y - p.vy * 5); x.stroke(); }
        else if (p.f === 'ricciolo') { x.lineWidth = Math.max(.8, p.r * .34); x.beginPath(); x.arc(p.x, p.y, p.r * z + .4, p.g, p.g + 3.9); x.stroke(); }
        else if (p.f === 'fumo') { x.beginPath(); x.arc(p.x, p.y, p.r * (z + .15), 0, 6.283); x.fill(); }
        else { var c = Math.cos(p.g) * p.r * z, s = Math.sin(p.g) * p.r * z; x.beginPath(); x.moveTo(p.x + c, p.y + s); x.lineTo(p.x - s * .7, p.y + c * .7); x.lineTo(p.x - c, p.y - s); x.lineTo(p.x + s * .7, p.y - c * .7); x.fill(); }
      }
      x.globalAlpha = 1;
    };
    var avvia = function () { dim(); requestAnimationFrame(passo); }; if (foto.complete) avvia(); else foto.addEventListener('load', avvia); addEventListener('resize', dim);
    hero.addEventListener('pointermove', function (e) { var r = hero.getBoundingClientRect(); mouse = [e.clientX - r.left, e.clientY - r.top]; }); hero.addEventListener('pointerleave', function () { mouse = null; });
    new IntersectionObserver(function (e) { visto = e[0].isIntersecting; }).observe(hero);
  }

  /* impianto: le voci accendono il tratto corrispondente sulla foto */
  var imp = document.querySelector('[data-impianto]'), voci = $('[data-tratto]', imp), punti = $('[data-punto]', imp), vai = function (k) { voci.forEach(function (v) { v.setAttribute('aria-pressed', v.dataset.tratto === k); }); punti.forEach(function (p) { p.classList.toggle('on', p.dataset.punto === k); }); };
  voci.forEach(function (v) { v.addEventListener('click', function () { vai(v.dataset.tratto); }); }); punti.forEach(function (p) { p.addEventListener('click', function () { vai(p.dataset.punto); }); }); vai('ciclone');

  if (window.gsap && window.ScrollTrigger && !reduce) {
    /* la storia scorre in orizzontale su schermi larghi */
    gsap.matchMedia().add('(min-width: 961px)', function () {
      var s = document.querySelector('.storia'), n = s.querySelector('.nastro'); s.classList.add('corre');
      gsap.to(n, { x: function () { return -(n.scrollWidth - innerWidth); }, ease: 'none', scrollTrigger: { trigger: s, start: 'top top', end: function () { return '+=' + (n.scrollWidth - innerWidth); }, pin: true, scrub: .4, invalidateOnRefresh: true, anticipatePin: 1 } });
      return function () { s.classList.remove('corre'); };
    });
  }
})();
