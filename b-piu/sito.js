/* B Più. Apertura: il laser taglia una lamiera, il pezzo si stacca, si piega e diventa il vassoio che B Più produce davvero.
   Più avanti Eclettica, la loro scala richiudibile, si apre e si chiude con un cursore. */
(function () {
  'use strict';
  var d = document, T = window.THREE, Palco = window.Palco, L = Palco.liscio, mix = Palco.mix, PI = Math.PI;
  var BLU = '#1c4a96';

  /* Barra: chiara sopra le sezioni chiare */
  var barra = d.querySelector('.nav'), hero = d.querySelector('[data-taglio]');
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Spessori: quali materiali si tagliano */
  (function () {
    var c = d.getElementById('spessore'), lastra = d.querySelector('[data-lastra]'), n = d.querySelector('[data-mm]'), voci = [].slice.call(d.querySelectorAll('[data-max]')), esito = d.querySelector('[data-esito]');
    function aggiorna() {
      var v = +c.value, si = [];
      n.textContent = v; lastra.style.transform = 'scaleY(' + v / 15 + ')';
      voci.forEach(function (x) { var ok = v <= +x.dataset.max; x.classList.toggle('no', !ok); if (ok) si.push(x.dataset.nome); });
      esito.textContent = 'A ' + v + ' millimetri tagliamo ' + si.slice(0, -1).join(', ') + ' e ' + si[si.length - 1] + '.';
    }
    c.addEventListener('input', aggiorna); aggiorna();
  })();

  if (!T) return;
  var METALLI = { inox: ['#cdd2d6', .3], ferro: ['#5d6166', .5], alluminio: ['#e4e8ea', .46], ottone: ['#d8a93f', .3], rame: ['#cf7850', .3] };

  /* ---------- Taglio e piega ---------- */
  (function () {
    var P = Palco(hero, { fov: 26, ambiente: 1.35, sole: 2.6, ombra: 5, dove: [-3, 8, 3.5], studio: { muro: '#c9d2de', forza: 1.1, terra: '#5f7fb8' } }); if (!P) return;
    P.scena.background = new T.Color(BLU);
    var W = 2.1, D = 1.35, F = .34, S = .022, sat = Palco.satinato(1, .3);
    var metallo = new T.MeshPhysicalMaterial({ color: METALLI.inox[0], metalness: 1, roughness: METALLI.inox[1], roughnessMap: sat, side: T.DoubleSide });
    var foglio = metallo.clone();

    function asola(cx, cy, l, a) { var r = a / 2, h = l / 2 - r, p = []; for (var i = 0; i <= 8; i++) { var t = -PI / 2 + PI * i / 8; p.push([cx + h + Math.cos(t) * r, cy + Math.sin(t) * r]); } for (i = 0; i <= 8; i++) { t = PI / 2 + PI * i / 8; p.push([cx - h + Math.cos(t) * r, cy + Math.sin(t) * r]); } return p; }
    function forma(pt, K) { var s = new (K || T.Shape)(); pt.forEach(function (q, i) { i ? s.lineTo(q[0], q[1]) : s.moveTo(q[0], q[1]); }); s.closePath(); return s; }
    function lastra(sh) { var g = new T.ExtrudeGeometry(sh, { depth: S, bevelEnabled: false, curveSegments: 6 }), u = g.attributes.uv, i; g.rotateX(-PI / 2); for (i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * .4, u.getY(i) * .4); return g; }
    var asole = [], righe = 9, col = 7;
    for (var j = 0; j < righe; j++) for (var i = 0; i < col - (j % 2); i++) asole.push(asola((i - (col - 1) / 2 + (j % 2) / 2) * .27, (j - (righe - 1) / 2) * .128, .19, .062));
    /* Presa sui due lati corti */
    var presa = [1, -1].map(function (k) { return asola(0, 0, .42, .11).map(function (q) { return [k * (W / 2 + F * .55) + q[1], q[0]]; }); });
    var bordo = [[-W / 2, -D / 2 - F], [W / 2, -D / 2 - F], [W / 2, -D / 2], [W / 2 + F, -D / 2], [W / 2 + F, D / 2], [W / 2, D / 2], [W / 2, D / 2 + F], [-W / 2, D / 2 + F], [-W / 2, D / 2], [-W / 2 - F, D / 2], [-W / 2 - F, -D / 2], [-W / 2, -D / 2]];

    /* Il pezzo: fondo e quattro bordi incernierati */
    var pezzo = new T.Group(), sh = forma([[-W / 2, -D / 2], [W / 2, -D / 2], [W / 2, D / 2], [-W / 2, D / 2]]);
    asole.forEach(function (a) { sh.holes.push(forma(a, T.Path)); }); pezzo.add(new T.Mesh(lastra(sh), metallo));
    function ala(x, z, rot, larg, buco) {
      var g = new T.Group(), s = forma([[-larg / 2, 0], [larg / 2, 0], [larg / 2, F], [-larg / 2, F]]);
      if (buco) s.holes.push(forma(asola(0, F * .55, .42, .11), T.Path));
      g.add(new T.Mesh(lastra(s), metallo)); var base = new T.Group(); base.position.set(x, 0, z); base.rotation.y = rot; base.add(g); pezzo.add(base); return g;
    }
    var ali = [ala(0, -D / 2, 0, W), ala(0, D / 2, PI, W), ala(W / 2, 0, -PI / 2, D, 1), ala(-W / 2, 0, PI / 2, D, 1)];

    /* La lamiera da cui esce, con altri pezzi già tagliati attorno */
    var letto = new T.Group(), X0 = -2.62, X1 = 2.3, Z0 = -1.55, Z1 = 1.55, sf = forma([[X0, Z0], [X1, Z0], [X1, Z1], [X0, Z1]]);
    sf.holes.push(forma(bordo, T.Path));
    [[-2.05, .8], [-2.05, 0], [-2.05, -.8]].forEach(function (c) {
      var p = []; for (var k = 0; k < 48; k++) { var a = k / 48 * PI * 2, r = .28 + .035 * Math.cos(a * 3); p.push([c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r]); }
      sf.holes.push(forma(p, T.Path)); });
    letto.add(new T.Mesh(lastra(sf), foglio));
    for (i = 0; i < 17; i++) { var b = new T.Mesh(new T.BoxGeometry(.02, .3, 3.1), new T.MeshStandardMaterial({ color: '#2b3442', metalness: .8, roughness: .6 })); b.position.set(X0 + .15 + i * .295, -.16, 0); letto.add(b); }

    /* I tondini delle asole cadono appena il taglio si chiude */
    var tondino = new T.InstancedMesh(lastra(forma(asola(0, 0, .185, .058))), foglio, asole.length), M = new T.Matrix4(); letto.add(tondino); tondino.userData.senza = true;
    var centri = asole.map(function (a) { var x = 0, y = 0; a.forEach(function (q) { x += q[0]; y += q[1]; }); return [x / a.length, y / a.length]; });

    /* Percorso del laser: prima le asole, poi il contorno */
    var giri = asole.concat(presa, [bordo]), tratti = [], tot = 0, fine = [], ultimo = null;
    giri.forEach(function (p) {
      if (ultimo) { var s0 = Math.hypot(p[0][0] - ultimo[0], p[0][1] - ultimo[1]) * .25; tratti.push([ultimo, p[0], tot, s0, 0]); tot += s0; }
      for (var k = 0; k < p.length; k++) { var a = p[k], z = p[(k + 1) % p.length], l = Math.hypot(z[0] - a[0], z[1] - a[1]); if (l < 1e-5) continue; tratti.push([a, z, tot, l, 1]); tot += l; }
      ultimo = p[0]; fine.push(tot);
    });
    var pos = [], eta = [];
    tratti.forEach(function (t) {
      if (!t[4]) return; var dx = (t[1][0] - t[0][0]) / t[3], dy = (t[1][1] - t[0][1]) / t[3], w = .0065, y = S + .003;
      var A = [t[0][0] - dy * w - dx * w, y, -(t[0][1] + dx * w - dy * w)], B = [t[0][0] + dy * w - dx * w, y, -(t[0][1] - dx * w - dy * w)], C = [t[1][0] + dy * w + dx * w, y, -(t[1][1] - dx * w + dy * w)], E = [t[1][0] - dy * w + dx * w, y, -(t[1][1] + dx * w + dy * w)];
      [A, B, C, A, C, E].forEach(function (v, k) { pos.push(v[0], v[1], v[2]); eta.push(k === 0 || k === 1 || k === 3 ? t[2] : t[2] + t[3]); });
    });
    var gt = new T.BufferGeometry(); gt.setAttribute('position', new T.BufferAttribute(new Float32Array(pos), 3)); gt.setAttribute('eta', new T.BufferAttribute(new Float32Array(eta), 1));
    var mt = new T.ShaderMaterial({ transparent: true, side: T.DoubleSide, uniforms: { p: { value: 0 }, k: { value: 1 } }, vertexShader: 'attribute float eta;varying float e;void main(){e=eta;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader: 'uniform float p,k;varying float e;void main(){if(e>p)discard;float c=exp(-(p-e)*1.5);vec3 o=mix(vec3(.05,.07,.1),vec3(1.,.36,.06),smoothstep(0.,.35,c));o=mix(o,vec3(1.,.93,.75),smoothstep(.6,1.,c));gl_FragColor=vec4(o,k);}' });
    var segno = new T.Mesh(gt, mt); segno.userData.senza = true; segno.frustumCulled = false;

    /* Testa di taglio */
    var testa = new T.Group(), nero = new T.MeshPhysicalMaterial({ color: '#14181e', roughness: .35, clearcoat: .6 }), ott = new T.MeshStandardMaterial({ color: '#d9a94a', metalness: 1, roughness: .25 });
    function pz(g, m, y) { var x = new T.Mesh(g, m); x.position.y = y; testa.add(x); return x; }
    pz(new T.CylinderGeometry(.05, .012, .13, 32), ott, .14); pz(new T.CylinderGeometry(.085, .06, .1, 32), new T.MeshStandardMaterial({ color: '#d8dde2', metalness: 1, roughness: .2 }), .25);
    pz(new T.RoundedBoxGeometry(.3, .62, .3, 5, .05), nero, .62); pz(new T.RoundedBoxGeometry(.31, .07, .31, 4, .02), new T.MeshStandardMaterial({ color: '#e8ecf0', roughness: .4 }), .5); pz(new T.CylinderGeometry(.1, .1, 2.4, 32), nero, 2);
    var raggio = pz(new T.CylinderGeometry(.007, .007, .1, 8), new T.MeshBasicMaterial({ color: '#fff3d6' }), .05); raggio.userData.senza = true;
    var luce = new T.PointLight('#ff9a3d', 5, 2.6, 1.6); luce.position.y = .1; testa.add(luce);

    /* Scintille */
    var N = 260, seme = new Float32Array(N * 4); for (i = 0; i < N * 4; i++) seme[i] = Math.random();
    var gs = new T.BufferGeometry(); gs.setAttribute('position', new T.BufferAttribute(new Float32Array(N * 3), 3)); gs.setAttribute('s', new T.BufferAttribute(seme, 4));
    var ms = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: { t: { value: 0 }, c: { value: new T.Vector3() }, k: { value: 1 }, q: { value: 1 } },
      vertexShader: 'attribute vec4 s;uniform float t,q;uniform vec3 c;varying float a;void main(){float v=.35+s.w*.5,e=fract(t/v+s.x);a=1.-e;float g=s.y*6.283;float su=step(.72,s.z);vec3 d=vec3(cos(g),mix(-.7-s.w,.55+s.w*.8,su),sin(g))*(.6+s.z*1.5);vec3 p=c+d*e*v*1.7;p.y-=2.6*e*e*v;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);gl_PointSize=q*(1.2+2.6*a*s.w)/gl_Position.w*9.;}',
      fragmentShader: 'uniform float k;varying float a;void main(){float r=length(gl_PointCoord-.5);float f=smoothstep(.5,.05,r);gl_FragColor=vec4(mix(vec3(1.,.32,.05),vec3(1.,.9,.6),a),1.)*f*a*k;}' });
    var scint = new T.Points(gs, ms); scint.frustumCulled = false;

    var tutto = new T.Group(); letto.add(segno); tutto.add(letto, pezzo, testa, scint); P.ombre(tutto); P.scena.add(tutto);
    var terra = P.pavimento(-.75, .3);

    var s = { scorri: 0, meta: METALLI.inox[1] }, corsa = 0, durata = 15;
    function punta(p) { var a = 0, b = tratti.length - 1; while (a < b) { var m = (a + b + 1) >> 1; if (tratti[m][2] <= p) a = m; else b = m - 1; } var t = tratti[a], k = t[3] ? Math.min(1, (p - t[2]) / t[3]) : 0; return [mix(t[0][0], t[1][0], k), mix(t[0][1], t[1][1], k), t[4]]; }
    P.trascina();
    P.quadro = function (t, dt) {
      var q = s.scorri, f = P.stretto;
      corsa = Math.max(corsa + dt / durata, L(.02, .26, q) * 1.02); if (corsa > 1.02) corsa = 1.02; if (P.slancio) P.slancio();
      var p = Math.min(1, corsa) * tot, x = punta(p), su = L(1, 1.02, corsa), stacca = L(.27, .42, q), piega1 = L(.42, .56, q), piega2 = L(.54, .68, q), mostra = L(.66, .84, q);
      mt.uniforms.p.value = p; mt.uniforms.k.value = 1 - L(.27, .31, q);
      testa.position.set(x[0], S + .02 + su * .5 + stacca * 4 + (stacca > .98 ? 40 : 0), -x[1]); var acceso = x[2] && corsa < 1 ? 1 : 0;
      raggio.visible = !!acceso; luce.intensity = acceso * (4.5 + Math.sin(t * 60) * 1.2); ms.uniforms.k.value = acceso; ms.uniforms.t.value = t; ms.uniforms.c.value.set(x[0], S, -x[1]); ms.uniforms.q.value = P.h / 100 * P.r.getPixelRatio() * .5;
      for (var i = 0; i < asole.length; i++) { var g = Math.max(0, (p - fine[i]) / tot * durata), y = -4.2 * g * g; M.makeRotationX(Math.min(1.2, g * 3)); M.setPosition(centri[i][0], Math.max(-9, y), -centri[i][1]); tondino.setMatrixAt(i, M); } tondino.instanceMatrix.needsUpdate = true;
      letto.position.y = -5 * stacca * stacca; letto.visible = stacca < .99; pezzo.position.y = .25 * stacca;
      var g1 = PI / 2 * piega1, g2 = PI / 2 * piega2; ali[0].rotation.x = g1; ali[1].rotation.x = g1; ali[2].rotation.x = g2; ali[3].rotation.x = g2;
      pezzo.rotation.set(mostra * .1, mostra * -.5 + P.giro * L(.3, .45, q), 0);
      terra.position.y = mix(-.75, .1, stacca);
      var a = mix(.46, -.12, L(.27, .6, q)) + (1 - stacca) * P.giro * .4, e = mix(.62, .74, stacca) - mostra * .24 + P.inc, dist = (f ? 14 : 8.1) * mix(1, f ? .96 : .84, mostra) * (f ? 1 : Math.max(1, 1.62 / P.cam.aspect));
      P.cam.position.set(Math.sin(a) * Math.cos(e) * dist, Math.sin(e) * dist + .1, Math.cos(a) * Math.cos(e) * dist); P.cam.lookAt(0, .1, 0);
      P.sposta(f ? 0 : mix(.24, .2, stacca), f ? .17 : mix(.13, .05, stacca));
    };
    [].forEach.call(d.querySelectorAll('[data-metallo]'), function (b) {
      b.addEventListener('click', function () {
        [].forEach.call(d.querySelectorAll('[data-metallo]'), function (z) { z.setAttribute('aria-pressed', z === b); });
        var m = METALLI[b.dataset.metallo], c = new T.Color(m[0]); gsap.to(metallo.color, { r: c.r, g: c.g, b: c.b, duration: .45, ease: 'power2.out', onUpdate: P.sporca }); gsap.to(metallo, { roughness: m[1], duration: .45 });
      });
    });
    P.pronto();
    var passi = [].slice.call(hero.querySelectorAll('[data-passo]')), tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .5 } });
    tl.to(s, { scorri: 1, duration: 1 }, 0).to(passi[0], { autoAlpha: 0, y: -40, duration: .05 }, .07);
    [[.14, .3], [.43, .62], [.76, 2]].forEach(function (z, k) { tl.fromTo(passi[k + 1], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, z[0]); if (z[1] < 1) tl.to(passi[k + 1], { autoAlpha: 0, y: -40, duration: .05 }, z[1]); });
    ScrollTrigger.refresh();
  })();

  /* ---------- Eclettica ---------- */
  (function () {
    var box = d.querySelector('[data-scala]'), P = Palco(box, { fov: 24, ambiente: .85, sole: 2.6, ombra: 4.6, dove: [-4, 7, 5], studio: { muro: '#a7a9ab' } }); if (!P) return;
    var bronzo = new T.MeshPhysicalMaterial({ color: '#3a2c25', metalness: .55, roughness: .42, clearcoat: .35, clearcoatRoughness: .4 }), fronte = new T.MeshPhysicalMaterial({ color: '#8d857c', metalness: .75, roughness: .36 }), acciaio = new T.MeshStandardMaterial({ color: '#d5d9dc', metalness: 1, roughness: .22 });
    var N = 12, H = .235, R = 1.12, A = .62, gradini = [], scala = new T.Group();
    function spicchio(r0, r1, a) { var s = new T.Shape(); s.moveTo(Math.cos(-a / 2) * r0, Math.sin(-a / 2) * r0); s.lineTo(Math.cos(-a / 2) * r1, Math.sin(-a / 2) * r1); s.absarc(0, 0, r1, -a / 2, a / 2, false); s.lineTo(Math.cos(a / 2) * r0, Math.sin(a / 2) * r0); s.absarc(0, 0, r0, a / 2, -a / 2, true); return s; }
    var gc = new T.ExtrudeGeometry(spicchio(.1, R, A), { depth: H - .045, bevelEnabled: true, bevelSize: .008, bevelThickness: .008, bevelSegments: 2, curveSegments: 14 }); gc.rotateX(-PI / 2);
    var gp = new T.ExtrudeGeometry(spicchio(.07, R + .035, A + .05), { depth: .022, bevelEnabled: true, bevelSize: .006, bevelThickness: .006, bevelSegments: 2, curveSegments: 14 }); gp.rotateX(-PI / 2);
    for (var i = 0; i < N; i++) {
      var g = new T.Group(), k = new T.Mesh(gc, bronzo), t = new T.Mesh(gp, bronzo), y = i * H; t.position.y = H - .036; g.add(k, t); g.position.y = y;
      /* frontale del cassetto con il pomello, sul fianco della scala */
      var f = new T.Mesh(new T.RoundedBoxGeometry(R - .24, H - .075, .018, 3, .006), fronte), rr = (R + .16) / 2; f.position.set(Math.cos(A / 2) * rr, (H - .045) / 2, -Math.sin(A / 2) * rr - .01); f.rotation.y = A / 2; g.add(f);
      var p = new T.Mesh(new T.SphereGeometry(.017, 16, 12), acciaio); p.position.set(Math.cos(A / 2) * rr - Math.sin(A / 2) * .028, (H - .045) / 2, -Math.sin(A / 2) * rr - .034); g.add(p);
      scala.add(g); gradini.push(g);
    }
    var palo = new T.Mesh(new T.CylinderGeometry(.052, .052, N * H + .5, 32), acciaio); palo.position.y = N * H / 2 + .2; scala.add(palo);
    var piede = new T.Mesh(new T.CylinderGeometry(.24, .24, .03, 48), acciaio); piede.position.y = -.005; scala.add(piede);
    P.ombre(scala); scala.position.y = -1.42; P.scena.add(scala); P.pavimento(-1.43, .26);
    var c = d.getElementById('apri'), s = { v: 0 }, toccata = false; c.value = 0;
    P.trascina();
    P.quadro = function () {
      P.slancio();
      for (var i = 0; i < N; i++) gradini[i].rotation.y = s.v * i * .47;
      scala.rotation.y = -2.2 + P.giro - s.v * .75; var dist = P.stretto ? 10.4 : 8.8, e = mix(.16, .34, s.v) + P.inc;
      P.cam.position.set(0, Math.sin(e) * dist, Math.cos(e) * dist); P.cam.lookAt(0, .02, 0);
    };
    c.addEventListener('input', function () { toccata = true; gsap.to(s, { v: c.value / 100, duration: .35, ease: 'power2.out', overwrite: true }); });
    P.pronto();
    ScrollTrigger.create({ trigger: box, start: 'top 55%', once: true, onEnter: function () { if (!toccata) gsap.to(s, { v: 1, duration: 2.6, ease: 'power2.inOut', onUpdate: function () { if (!toccata) c.value = s.v * 100; } }); } });
  })();
})();
