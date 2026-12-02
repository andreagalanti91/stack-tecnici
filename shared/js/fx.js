/* Motion layer for the generated sites (opt-in). Needs shared/js/motion.min.js (Motion, motion.dev).
   Ports of KokonutUI ideas to plain JS: Dynamic Text, Marker Text, Slide Text / Magnet Button,
   Background Paths, Momentum Rail, Lightbox Grid, Scroll Index.
   Only transform, opacity and clip-path move. Reduced motion: fades only, nothing travels. */
(function () {
  var root = document.documentElement;
  var M = window.Motion;
  if (!M) { root.classList.remove('mo'); return; }
  window.MotionFX = true;

  var animate = M.animate, inView = M.inView, scroll = M.scroll, stagger = M.stagger;
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE = matchMedia('(hover: hover) and (pointer: fine)').matches;
  var SMALL = matchMedia('(max-width: 760px)').matches;
  var EASE = [0.23, 1, 0.32, 1];
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return [].slice.call((c || document).querySelectorAll(s)); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

  /* Reveal a group when its container scrolls in: fade + rise, 70ms stagger. */
  function reveal(container, items, o) {
    o = o || {};
    items = (items || []).filter(Boolean);
    if (!container || !items.length) return;
    items.forEach(function (el) { el.classList.add('pre'); el.classList.remove('rv'); });
    inView(container, function () {
      var kf = RM ? { opacity: [0, 1] } : { opacity: [0, 1], transform: [o.from || 'translateY(' + (o.y || 28) + 'px)', 'none'] };
      items.forEach(function (el, i) {
        el.classList.remove('pre');
        var a = animate(el, kf, { duration: RM ? 0.4 : (o.d || 0.8), ease: EASE, delay: (o.delay || 0) + i * (o.s || 0.07) });
        if (a && a.finished) a.finished.then(function () { el.style.transform = ''; el.style.opacity = ''; });
      });
    }, { amount: o.amount || 0.2 });
  }

  /* Count a number up from 0 (keeps prefix/suffix text). */
  function countUp(el, delay) {
    var m = /^(\D*)(\d+)(.*)$/.exec(el.firstChild && el.firstChild.nodeValue || '');
    if (!m || RM) return;
    var node = el.firstChild, to = +m[2], start;
    node.nodeValue = m[1] + '0' + m[3];
    setTimeout(function () {
      function tick(t) {
        if (!start) start = t;
        var p = clamp((t - start) / 1400, 0, 1), e = 1 - Math.pow(1 - p, 4);
        node.nodeValue = m[1] + Math.round(to * e) + m[3];
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    }, delay || 0);
  }

  /* ---------- page chrome ---------- */
  var bar = document.createElement('div');
  bar.className = 'fx-progress';
  document.body.appendChild(bar);
  scroll(animate(bar, { transform: ['scaleX(0)', 'scaleX(1)'] }, { ease: 'linear' }));

  var nav = $('.nav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('scrolled', scrollY > 8); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  /* Buttons: slide text on hover, magnet on the main calls to action (desktop only). */
  if (FINE && !RM) {
    $$('.btn').forEach(function (b) {
      if (b.children.length) return;
      var t = b.textContent;
      b.innerHTML = '<span class="bt"><span>' + t + '</span><span aria-hidden="true">' + t + '</span></span>';
    });
    $$('.hero .btn-main, .nav .btn-main, .contact .btn-main').forEach(function (b) {
      b.classList.add('magnet');
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
        b.style.transform = 'translate(' + (dx * 0.22).toFixed(1) + 'px,' + (dy * 0.35).toFixed(1) + 'px)';
      });
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    });
  }

  /* ---------- hero ---------- */
  var hero = $('.hero');
  if (hero) {
    $$('.facts b', hero).forEach(function (b, i) { countUp(b, 900 + i * 120); });
    if (!RM) {
      var media = $$('.poster, video', hero);
      var heroWrap = $('.wrap', hero);
      var opts = { target: hero, offset: ['start start', 'end start'] };
      media.forEach(function (m) {
        // the poster has a CSS entrance zoom; start parallax after it so they don't fight
        setTimeout(function () { scroll(animate(m, { transform: ['scale(1) translateY(0)', 'scale(1.12) translateY(6%)'] }, { ease: 'linear' }), opts); }, m.tagName === 'IMG' ? 2400 : 0);
      });
      scroll(animate(heroWrap, { transform: ['translateY(0)', 'translateY(-70px)'], opacity: [1, 0.15] }, { ease: 'linear' }), { target: hero, offset: ['start start', 'end 20%'] });
    }
    // rotating word
    var em = $('em[data-words]', hero);
    if (em) {
      var words = em.getAttribute('data-words').split('|');
      var sr = document.createElement('span'); sr.className = 'sr'; sr.textContent = words[0];
      var rot = document.createElement('span'); rot.className = 'fx-rot'; rot.setAttribute('aria-hidden', 'true');
      em.textContent = ''; em.appendChild(sr); em.appendChild(rot);
      var setWord = function (w) {
        rot.innerHTML = w.split('').map(function (c) { return '<span class="ch">' + c + '</span>'; }).join('');
        return $$('.ch', rot);
      };
      setWord(words[0]);
      if (!RM && words.length > 1) {
        var idx = 0, timer = null;
        var next = function () {
          var old = $$('.ch', rot);
          var out = old.map(function (c, i) { return animate(c, { opacity: [1, 0], transform: ['none', 'translateY(-.35em) rotateX(70deg)'] }, { duration: 0.22, delay: i * 0.025, ease: EASE }); });
          (out[out.length - 1] || { finished: Promise.resolve() }).finished.then(function () {
            idx = (idx + 1) % words.length;
            setWord(words[idx]).forEach(function (c, i) {
              animate(c, { opacity: [0, 1], transform: ['translateY(.45em) rotateX(-80deg)', 'none'] }, { duration: 0.5, delay: i * 0.035, ease: EASE });
            });
          });
        };
        // pause when the hero is off screen or the tab is hidden
        inView(hero, function () { timer = setInterval(next, 2800); return function () { clearInterval(timer); }; }, { amount: 0.3 });
      }
    }
  }

  /* ---------- statement: words light up as you read, marker draws itself ---------- */
  $$('.statement').forEach(function (sec) {
    var h2 = $('h2', sec);
    if (h2) {
      h2.classList.remove('rv');
      var walk = function (node) {
        [].slice.call(node.childNodes).forEach(function (n) {
          if (n.nodeType === 3) {
            var frag = document.createDocumentFragment();
            n.nodeValue.split(/(\s+)/).forEach(function (part) {
              if (!part) return;
              if (/^\s+$/.test(part)) frag.appendChild(document.createTextNode(part));
              else { var s = document.createElement('span'); s.className = 'wd'; s.textContent = part; frag.appendChild(s); }
            });
            n.parentNode.replaceChild(frag, n);
          } else if (n.nodeType === 1 && n.tagName !== 'MARK') walk(n);
          else if (n.nodeType === 1) { n.classList.add('wd'); }
        });
      };
      walk(h2);
      var wds = $$('.wd', h2);
      if (!RM) {
        wds.forEach(function (w) { w.style.opacity = 0.18; });
        scroll(function (p) {
          var n = wds.length, f = p * (n + 2);
          for (var i = 0; i < n; i++) wds[i].style.opacity = (0.18 + 0.82 * clamp(f - i, 0, 1)).toFixed(3);
        }, { target: h2, offset: ['start 90%', 'end 50%'] });
      }
      $$('mark.mk', h2).forEach(function (mk) {
        inView(mk, function () {
          animate(mk, { backgroundSize: ['0% 34%', '100% 34%'] }, { duration: RM ? 0.01 : 1.1, delay: RM ? 0 : 0.2, ease: [0.77, 0, 0.175, 1] })
            .finished.then(function () { mk.style.backgroundSize = '100% 34%'; });
        }, { amount: 1, margin: '0px 0px -25% 0px' });
      });
    }
    var fig = $('figure', sec);
    if (fig) {
      fig.classList.remove('rv');
      var img = $('img', fig);
      if (!RM) {
        img.style.clipPath = 'inset(14% 10% 14% 10% round 22px)';
        inView(fig, function () {
          animate(img, { clipPath: ['inset(14% 10% 14% 10% round 22px)', 'inset(0% 0% 0% 0% round 22px)'], transform: ['scale(1.12)', 'scale(1)'] }, { duration: 1.2, ease: EASE });
        }, { amount: 0.3 });
      }
    }
    reveal($('.copy', sec), $$('.copy > *', sec), { delay: 0.1 });
  });

  /* ---------- service tiles ---------- */
  $$('.services').forEach(function (sec) {
    reveal($('.sec-head', sec), $$('.sec-head > *', sec));
    var tiles = $$('.tile', sec);
    tiles.forEach(function (t, i) {
      t.insertAdjacentHTML('beforeend', '<span class="go" aria-hidden="true">→</span>');
      reveal(t, [t], { y: 48, delay: SMALL ? 0 : (i % 2) * 0.1, d: 0.9 });
      if (FINE && !RM) {
        t.addEventListener('pointermove', function (e) {
          var r = t.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
          t.style.setProperty('--mx', (x * 100).toFixed(1) + '%'); t.style.setProperty('--my', (y * 100).toFixed(1) + '%');
          t.style.transform = 'perspective(1000px) rotateX(' + ((0.5 - y) * 6).toFixed(2) + 'deg) rotateY(' + ((x - 0.5) * 8).toFixed(2) + 'deg)';
        });
        t.addEventListener('pointerleave', function () { t.style.transform = ''; });
      }
    });
  });

  /* ---------- video bands: parallax + cards ---------- */
  $$('.band').forEach(function (b) {
    var v = $('video', b);
    if (v && !RM) {
      v.style.transform = 'scale(1.18)';
      scroll(animate(v, { transform: ['translateY(-7%) scale(1.18)', 'translateY(7%) scale(1.18)'] }, { ease: 'linear' }), { target: b, offset: ['start end', 'end start'] });
    }
    reveal($('.wrap', b), [$('.eyebrow', b), $('h2', b), $('.wrap > p', b)]);
    var cards = $$('.pv-types > div', b);
    reveal($('.pv-types', b), cards, { y: 30, s: 0.09 });
  });

  /* ---------- split sections ---------- */
  $$('.split').forEach(function (s) {
    var media = $('.media', s);
    if (media) {
      media.classList.remove('rv');
      if (!RM) {
        var inner = $('img, video', media);
        media.style.clipPath = 'inset(0 0 100% 0 round 22px)';
        inView(media, function () {
          animate(media, { clipPath: ['inset(0% 0% 100% 0% round 22px)', 'inset(0% 0% 0% 0% round 22px)'] }, { duration: 1.1, ease: [0.77, 0, 0.175, 1] });
          if (inner) animate(inner, { transform: ['scale(1.25)', 'scale(1)'] }, { duration: 1.6, ease: EASE });
        }, { amount: 0.25 });
      }
    }
    var txt = media ? media.nextElementSibling : null;
    if (txt) reveal(txt, [$('.eyebrow', txt), $('h2', txt), $('.lead', txt)]);
    var lis = $$('.checks li', s);
    if (lis.length) reveal($('.checks', s), lis, { from: 'translateX(-16px)', s: 0.06, d: 0.6 });
  });

  /* ---------- metric: count + flowing lines ---------- */
  $$('.metric').forEach(function (sec) {
    var num = $('.num', sec);
    if (num) {
      num.classList.remove('rv');
      var m = /^(\D*)(\d+)$/.exec(num.firstChild.nodeValue.trim());
      if (m && !RM) {
        var node = num.firstChild, to = +m[2];
        node.nodeValue = m[1] + '0';
        inView(num, function () {
          var start;
          function tick(t) {
            if (!start) start = t;
            var p = clamp((t - start) / 1600, 0, 1), e = 1 - Math.pow(1 - p, 4);
            node.nodeValue = m[1] + Math.round(to * e);
            if (p < 1) requestAnimationFrame(tick);
          }
          requestAnimationFrame(tick);
        }, { amount: 0.6 });
      }
    }
    reveal($('.wrap', sec), $$('.wrap > div:last-child > *', sec), { delay: 0.15 });
    paths(sec);
  });

  function paths(sec) {
    var cv = document.createElement('canvas');
    cv.className = 'fx-paths'; cv.setAttribute('aria-hidden', 'true');
    sec.insertBefore(cv, sec.firstChild);
    var ctx = cv.getContext('2d'); if (!ctx) return;
    var W = 0, H = 0, dpr = Math.min(devicePixelRatio || 1, SMALL ? 1.5 : 2);
    var COUNT = SMALL ? 14 : 26, t0 = performance.now(), drawStart = 0, raf = 0, last = 0;
    var ptr = { x: 0, y: 0, amt: 0, on: false };
    var c1 = '', c3 = '';
    function colors() { var cs = getComputedStyle(root); c1 = cs.getPropertyValue('--c1').trim(); c3 = cs.getPropertyValue('--c3').trim(); }
    function size() { var r = sec.getBoundingClientRect(); W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function lineY(s, u, t, phase) {
      var x = u * W, band = H * 0.7;
      var center = H * 0.55 - 0.12 * (x - W / 2) + band * 0.1 * Math.sin(Math.PI * 2 * (0.75 * u + 0.1) + phase + t * 0.35);
      var turn = 0.22 + 0.09 * Math.sin(t * 0.21 + phase);
      var breathe = 0.3 * Math.sin(t * 0.5 + s * 4 + phase);
      var y = center + s * 0.9 * band * Math.cos(Math.PI * (u - turn) + s * (0.6 + breathe) + phase);
      if (ptr.amt > 0.001) {
        var dx = x - ptr.x, dy = y - ptr.y, f = Math.exp(-(dx * dx + dy * dy) / 22500);
        y += (dy / (Math.abs(dy) + 24)) * 56 * f * ptr.amt;
      }
      return y;
    }
    function draw(now) {
      var t = (now - t0) / 1000;
      ptr.amt += ((ptr.on ? 1 : 0) - ptr.amt) * 0.08;
      ctx.clearRect(0, 0, W, H);
      var since = drawStart ? now - drawStart : 1e9;
      for (var i = 0; i < COUNT; i++) {
        var s = i / (COUNT - 1) - 0.5, layer = i % 3;
        var drawn = clamp((since - i * 40) / 1400, 0, 1); drawn = 1 - Math.pow(1 - drawn, 3);
        if (drawn <= 0) continue;
        ctx.beginPath();
        var N = 48, end = Math.ceil(N * drawn);
        for (var k = 0; k <= end; k++) {
          var u = -0.06 + (k / N) * 1.12, y = lineY(s, u, RM ? 0 : t * (0.7 + layer * 0.15), layer * 0.3);
          k ? ctx.lineTo(u * W, y) : ctx.moveTo(u * W, y);
        }
        ctx.strokeStyle = i % 4 === 0 ? c3 : c1;
        ctx.globalAlpha = [0.1, 0.16, 0.24][layer];
        ctx.lineWidth = 1 + layer * 0.25;
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }
    function loop(now) {
      raf = requestAnimationFrame(loop);
      if (now - last < (SMALL ? 33 : 16)) return; // ~30fps on phones
      last = now; draw(now);
    }
    colors(); size();
    addEventListener('resize', function () { size(); if (RM) draw(performance.now()); });
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () { colors(); });
    if (FINE && !RM) {
      sec.addEventListener('pointermove', function (e) { var r = sec.getBoundingClientRect(); ptr.x = e.clientX - r.left; ptr.y = e.clientY - r.top; ptr.on = true; });
      sec.addEventListener('pointerleave', function () { ptr.on = false; });
    }
    inView(sec, function () {
      if (!drawStart) drawStart = RM ? -1e9 : performance.now();
      if (RM) { draw(performance.now()); return; }
      raf = requestAnimationFrame(loop);
      return function () { cancelAnimationFrame(raf); };
    }, { amount: 0.05 });
  }

  /* ---------- incentives ---------- */
  $$('.incent').forEach(function (sec) {
    reveal($('.wrap', sec), [$('.eyebrow', sec), $('h2', sec)]);
    var cards = $$('.row > div', sec);
    reveal($('.row', sec), cards, { y: 36, s: 0.1 });
    if (FINE) cards.forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
  });

  /* ---------- chips → marquee ---------- */
  $$('.acts').forEach(function (sec) {
    reveal(sec, [$('.eyebrow', sec), $('h2', sec)]);
    var chips = $('.chips', sec);
    if (!chips || RM) return;
    var items = $$('span', chips).map(function (s) { return s.textContent; });
    var half = Math.ceil(items.length / 2);
    var rows = [items.slice(0, half), items.slice(half)];
    var mq = document.createElement('div'); mq.className = 'fx-marquee'; mq.setAttribute('aria-hidden', 'true');
    rows.forEach(function (row, i) {
      var tr = document.createElement('div'); tr.className = 'fx-track' + (i ? ' r' : '');
      tr.style.setProperty('--dur', (row.length * (SMALL ? 4.2 : 5)) + 's');
      var html = row.map(function (t) { return '<span>' + t.replace(/</g, '&lt;') + '</span>'; }).join('');
      tr.innerHTML = html + html;
      mq.appendChild(tr);
    });
    chips.classList.add('sr');
    chips.parentNode.insertBefore(mq, chips.nextSibling);
    mq.classList.add('pre');
    inView(mq, function () { mq.classList.remove('pre'); animate(mq, { opacity: [0, 1] }, { duration: 0.8, ease: EASE }); });
  });

  /* ---------- steps ---------- */
  $$('.process').forEach(function (sec) {
    sec.classList.add('fx-steps');
    var steps = $$('.steps > div', sec);
    var lines = steps.map(function (d) { d.insertAdjacentHTML('afterbegin', '<span class="ln" aria-hidden="true"></span>'); return d.firstChild; });
    reveal($('.steps', sec), steps, { y: 24, s: 0.12, delay: 0.15 });
    inView($('.steps', sec), function () {
      lines.forEach(function (l, i) { animate(l, { transform: ['scaleX(0)', 'scaleX(1)'] }, { duration: RM ? 0.01 : 0.9, delay: RM ? 0 : i * 0.12, ease: [0.77, 0, 0.175, 1] }); });
    }, { amount: 0.3 });
  });

  /* ---------- gallery: depth rail + lightbox ---------- */
  $$('.gallery').forEach(function (g) {
    var rail = $('.rail', g), figs = $$('figure', rail);
    reveal($('.sec-head', g), $$('.sec-head > *', g));
    reveal(rail, figs.slice(0, 4), { from: 'translateX(60px)', s: 0.08, d: 0.9 });
    if (!RM) {
      var depth = function () {
        var rr = rail.getBoundingClientRect(), mid = rr.left + rr.width / 2;
        figs.forEach(function (f) {
          var r = f.getBoundingClientRect();
          var d = clamp(((r.left + r.width / 2) - mid) / (rr.width / 2 + r.width / 2), -1, 1);
          var img = f.firstElementChild;
          img.style.transform = 'rotateY(' + (-d * 14).toFixed(2) + 'deg) scale(' + (1 - Math.abs(d) * 0.08).toFixed(3) + ')';
          img.style.filter = 'brightness(' + (1 - Math.abs(d) * 0.18).toFixed(3) + ')';
        });
      };
      scroll(depth, { container: rail, axis: 'x' });
      addEventListener('resize', depth); depth();
    }
    lightbox(g, figs);
  });

  function lightbox(g, figs) {
    var lb = document.createElement('div');
    lb.className = 'lb'; lb.hidden = true;
    lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Foto dei lavori');
    lb.innerHTML = '<div class="bg"></div><img alt=""><p class="cap"></p>'
      + '<button type="button" class="x" aria-label="Chiudi">✕</button>'
      + '<button type="button" class="pv" aria-label="Foto precedente">←</button>'
      + '<button type="button" class="nx" aria-label="Foto successiva">→</button>';
    document.body.appendChild(lb);
    var big = $('img', lb), cap = $('.cap', lb), bg = $('.bg', lb), cur = -1, opener = null;
    function src(f) { var i = f.querySelector('img'); return i.getAttribute('src'); }
    function rect(el) { return el.getBoundingClientRect(); }
    // FLIP: the big image starts where the thumbnail is and grows into place
    function flipFrom(thumb, dur) {
      var a = rect(thumb), b = rect(big);
      if (!b.width) return;
      var t = 'translate(' + (a.left - b.left) + 'px,' + (a.top - b.top) + 'px) scale(' + (a.width / b.width) + ',' + (a.height / b.height) + ')';
      return animate(big, { transform: [t, 'none'] }, { duration: dur, ease: EASE });
    }
    function show(i, from) {
      cur = (i + figs.length) % figs.length;
      var f = figs[cur];
      big.src = src(f); big.alt = f.querySelector('img').alt; cap.textContent = f.querySelector('figcaption') ? f.querySelector('figcaption').textContent : '';
      if (from === 'open') {
        var go = function () {
          animate(bg, { opacity: [0, 1] }, { duration: 0.3 });
          if (RM) animate(big, { opacity: [0, 1] }, { duration: 0.25 }); else flipFrom(f.querySelector('img'), 0.5);
        };
        big.complete ? go() : big.addEventListener('load', go, { once: true });
      } else if (!RM) {
        animate(big, { opacity: [0, 1], transform: ['translateX(' + (from * 40) + 'px)', 'none'] }, { duration: 0.35, ease: EASE });
      }
    }
    function open(i) {
      opener = figs[i]; lb.hidden = false; document.body.style.overflow = 'hidden';
      show(i, 'open'); $('.x', lb).focus();
    }
    function close() {
      var thumb = figs[cur].querySelector('img');
      var done = function () { lb.hidden = true; big.style.transform = ''; big.style.opacity = ''; document.body.style.overflow = ''; if (opener) opener.focus(); };
      if (RM) { done(); return; }
      figs[cur].scrollIntoView({ block: 'nearest', inline: 'nearest' });
      var a = rect(thumb), b = rect(big);
      var t = 'translate(' + (a.left - b.left) + 'px,' + (a.top - b.top) + 'px) scale(' + (a.width / b.width) + ',' + (a.height / b.height) + ')';
      animate(bg, { opacity: 0 }, { duration: 0.25 });
      animate(big, { transform: t }, { duration: 0.35, ease: EASE }).finished.then(done);
    }
    figs.forEach(function (f, i) {
      f.tabIndex = 0; f.setAttribute('role', 'button');
      f.setAttribute('aria-label', 'Apri foto: ' + (f.querySelector('figcaption') || {}).textContent);
      f.addEventListener('click', function () { open(i); });
      f.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(i); } });
    });
    $('.x', lb).addEventListener('click', close);
    bg.addEventListener('click', close);
    $('.pv', lb).addEventListener('click', function () { show(cur - 1, -1); });
    $('.nx', lb).addEventListener('click', function () { show(cur + 1, 1); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(cur + 1, 1);
      if (e.key === 'ArrowLeft') show(cur - 1, -1);
      if (e.key === 'Tab') { // keep focus inside
        var bs = $$('button', lb), first = bs[0], last = bs[bs.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    // swipe left/right to browse, drag down to close
    var sx = 0, sy = 0, dragging = false;
    big.addEventListener('pointerdown', function (e) { dragging = true; sx = e.clientX; sy = e.clientY; big.setPointerCapture(e.pointerId); });
    big.addEventListener('pointermove', function (e) {
      if (!dragging || RM) return;
      var dx = e.clientX - sx, dy = Math.max(0, e.clientY - sy);
      big.style.transform = 'translate(' + (Math.abs(dx) > dy ? dx : 0) + 'px,' + (Math.abs(dx) > dy ? 0 : dy) + 'px) scale(' + (1 - Math.min(dy, 300) / 1500) + ')';
      bg.style.opacity = 1 - Math.min(dy, 300) / 450;
    });
    big.addEventListener('pointerup', function (e) {
      if (!dragging) return; dragging = false;
      var dx = e.clientX - sx, dy = e.clientY - sy;
      if (dy > 110 && dy > Math.abs(dx)) { close(); return; }
      bg.style.opacity = '';
      if (Math.abs(dx) > 60 && Math.abs(dx) > dy) { big.style.transform = ''; show(cur + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1); return; }
      if (big.style.transform) animate(big, { transform: 'none' }, { duration: 0.3, ease: EASE }).finished.then(function () { big.style.transform = ''; });
    });
  }

  /* ---------- certs, contact ---------- */
  $$('.certs').forEach(function (s) { reveal(s, [$('.eyebrow', s), $('h2', s)]); reveal($('ul', s), $$('li', s), { y: 20, s: 0.06 }); });
  $$('.contact').forEach(function (s) {
    var cols = $$('.wrap > *', s);
    if (cols[0]) reveal(cols[0], [].slice.call(cols[0].children));
    if (cols[1]) reveal(cols[1], [cols[1]], { y: 40, d: 0.9, delay: 0.15 });
    var v = $('video', s);
    if (v && !RM) { v.style.transform = 'scale(1.15)'; scroll(animate(v, { transform: ['translateY(-6%) scale(1.15)', 'translateY(6%) scale(1.15)'] }, { ease: 'linear' }), { target: s, offset: ['start end', 'end start'] }); }
  });

  /* ---------- section index (large screens) ---------- */
  (function () {
    var secs = $$('main > section').filter(function (s) { return s.querySelector('.eyebrow') && !s.classList.contains('hero'); });
    if (secs.length < 4) return;
    var ix = document.createElement('nav'); ix.className = 'fx-index'; ix.setAttribute('aria-label', 'Sezioni della pagina');
    secs.forEach(function (s, i) {
      if (!s.id) s.id = 'sez-' + (i + 1);
      var label = s.querySelector('.eyebrow').textContent;
      var a = document.createElement('a'); a.href = '#' + s.id; a.innerHTML = '<span></span><i></i>'; a.firstChild.textContent = label;
      ix.appendChild(a);
      inView(s, function () { $$('a', ix).forEach(function (x) { x.classList.toggle('act', x === a); }); }, { margin: '-45% 0px -45% 0px' });
    });
    document.body.appendChild(ix);
    if (hero) inView(hero, function () { ix.classList.remove('on'); return function () { ix.classList.add('on'); }; }, { amount: 0.4 });
    else ix.classList.add('on');
  })();
})();
