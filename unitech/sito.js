/* Unitech. Una camera bianca con dentro un metro cubo d'aria: ogni punto rosso vale mille particelle.
   Scorrendo la stanza passa da ISO 8 a ISO 5 e l'aria si pulisce davvero, con i limiti della ISO 14644-1. */
(function () {
  'use strict';
  var d = document, T = window.THREE, Palco = window.Palco, PI = Math.PI;
  var $ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var hero = d.querySelector('[data-camera]'), barra = d.querySelector('.nav'), ridotto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function su() { barra.classList.toggle('su', scrollY > hero.offsetHeight - 70); }
  addEventListener('scroll', su, { passive: true }); su();

  /* Che cosa facciamo per ogni ambito: la tabella del loro sito, letta una riga alla volta */
  (function () {
    var verbi = $('[data-verbo]'), voci = $('[data-ambito]'), frase = d.querySelector('[data-frase]'); if (!verbi.length) return;
    function scegli(b) {
      var si = b.dataset.verbo.split(''), n = 0; verbi.forEach(function (z) { z.setAttribute('aria-pressed', z === b); });
      voci.forEach(function (v, i) { var ok = si[i] === '1'; v.classList.toggle('no', !ok); if (ok) n++; });
      frase.textContent = b.textContent + ': ' + voci.filter(function (v, i) { return si[i] === '1'; }).map(function (v) { return v.textContent; }).join(', ') + '.';
    }
    verbi.forEach(function (b) { b.addEventListener('click', function () { scegli(b); }); if (matchMedia('(hover: hover) and (pointer: fine)').matches) b.addEventListener('pointerenter', function () { scegli(b); }); });
    scegli(verbi[0]);
  })();

  /* Le quattro classi: numero e pulsanti */
  var CLASSI = [[8, 3520000], [7, 352000], [6, 35200], [5, 3520]], num = d.querySelector('[data-numero]'), bt = $('[data-iso]'), ora = -1, st = null;
  function mostra(i, sub) { if (i === ora) return; ora = i; bt.forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); }); if (!sub) num.textContent = CLASSI[i][1].toLocaleString('it-IT', { useGrouping: 'always' }); }
  mostra(0);
  bt.forEach(function (b, k) { b.addEventListener('click', function () { if (!st) { mostra(k); return; } var y = st.start + (st.end - st.start) * [.02, .36, .6, .86][k]; scrollTo({ top: y, behavior: 'smooth' }); }); });

  if (!T) return;
  var P = Palco(hero, { fov: 34, ambiente: .62, esposizione: 1.02, sole: 1.5, ombra: 4.2, dove: [1.6, 7, 3.4], studio: { muro: '#dfe6e4', forza: 1, terra: '#b7c6c2' } }); if (!P) return;
  var L = Palco.liscio, mix = Palco.mix, S = new T.Group(); P.scena.background = new T.Color('#e9efed');
  function mat(c, r, m) { return new T.MeshStandardMaterial({ color: c, roughness: r === undefined ? .6 : r, metalness: m || 0 }); }
  function add(g, mm, x, y, z, padre) { var o = new T.Mesh(g, mm); o.position.set(x || 0, y || 0, z || 0); (padre || S).add(o); return o; }
  var bianco = mat('#f2f6f5', .42), fuga = mat('#c3cfcc', .8), pav = new T.MeshPhysicalMaterial({ color: '#b9cbc6', roughness: .24, clearcoat: .5, clearcoatRoughness: .25 }), inox = new T.MeshPhysicalMaterial({ color: '#d6dbdc', metalness: 1, roughness: .28 }), vetroF = new T.MeshPhysicalMaterial({ color: '#a9c4c4', roughness: .06, metalness: .1, clearcoat: 1 }), petrolio = mat('#12373a', .45);
  var X0 = -5.2, X1 = 4.6, Z0 = -2.6, H = 2.9;

  /* ---------- La stanza ---------- */
  add(new T.PlaneGeometry(16, 12), pav, 0, 0, 1).rotation.x = -PI / 2;
  add(new T.BoxGeometry(X1 - X0, H, .1), bianco, (X0 + X1) / 2, H / 2, Z0 - .05); add(new T.BoxGeometry(.1, H, 9), bianco, X1 + .05, H / 2, 1.8); add(new T.BoxGeometry(.1, H, 9), bianco, X0 - .05, H / 2, 1.8);
  /* sgusce tonde tra pavimento e parete, come si fanno davvero */
  function sguscia(l) { var s = new T.Shape(), r = .16; s.moveTo(0, 0); s.lineTo(r, 0); s.absarc(r, r, r, -PI / 2, -PI, true); s.closePath(); return new T.ExtrudeGeometry(s, { depth: l, bevelEnabled: false, curveSegments: 14 }); }
  var g1 = add(sguscia(X1 - X0), pav, X0, 0, Z0); g1.rotation.y = PI / 2; g1.scale.x = -1; g1.position.set(X0, 0, Z0); g1.rotation.set(0, PI / 2, 0); g1.scale.set(-1, 1, 1);
  for (var x = X0 + 1.2; x < X1; x += 1.2) add(new T.BoxGeometry(.008, H, .004), fuga, x, H / 2, Z0 + .002);
  for (var z = Z0 + 1.2; z < 5; z += 1.2) add(new T.BoxGeometry(.004, H, .008), fuga, X1 - .002, H / 2, z);
  /* porta con oblò */
  add(new T.BoxGeometry(1.06, 2.2, .03), inox, 3.35, 1.1, Z0 + .012); add(new T.BoxGeometry(.98, 2.14, .03), mat('#e3ebe9', .35), 3.35, 1.08, Z0 + .024); add(new T.RoundedBoxGeometry(.36, .66, .012, 5, .006), vetroF, 3.35, 1.52, Z0 + .044); add(new T.BoxGeometry(.03, .3, .05), inox, 2.98, 1.05, Z0 + .06);
  /* griglie di ripresa in basso */
  [-3.6, 1.72].forEach(function (x) { add(new T.BoxGeometry(.9, .42, .03), inox, x, .42, Z0 + .012); for (var i = 0; i < 9; i++) add(new T.BoxGeometry(.82, .012, .02), petrolio, x, .26 + i * .04, Z0 + .03); });
  /* quadro differenziale di pressione accanto alla porta */
  add(new T.RoundedBoxGeometry(.2, .3, .04, 4, .012), mat('#ffffff', .3), 2.5, 1.55, Z0 + .02); add(new T.BoxGeometry(.13, .08, .01), petrolio, 2.5, 1.62, Z0 + .044);

  /* controsoffitto: pannelli, luci e filtri */
  var luce = new T.MeshBasicMaterial({ color: '#ffffff' }), griglia = new T.MeshBasicMaterial({ color: '#c6d3d0' }), CX = 1.35, CZ = -.2;
  var sof = add(new T.BoxGeometry(X1 - X0, .06, 9), new T.MeshBasicMaterial({ color: '#dbe5e3' }), (X0 + X1) / 2, H + .03, 1.8); sof.userData.senza = true;
  for (var i = 0; i < 8; i++) for (var j = 0; j < 4; j++) { var lx = X0 + .6 + i * 1.2, lz = Z0 + .6 + j * 1.2; if (Math.abs(lx - CX) < 1.1 && Math.abs(lz - CZ) < 1.1) continue; var o = add(new T.BoxGeometry((i + j) % 2 ? 1.0 : .56, .012, (i + j) % 2 ? .26 : .56), (i + j) % 2 ? luce : griglia, lx, H - .006, lz); o.userData.senza = true; }

  /* ---------- Il metro cubo sotto il flusso laminare ---------- */
  add(new T.BoxGeometry(1.62, .16, 1.62), inox, CX, H - .08, CZ); var bocca = add(new T.BoxGeometry(1.46, .012, 1.46), new T.MeshBasicMaterial({ color: '#f7fffd' }), CX, H - .168, CZ); bocca.userData.senza = true;
  for (i = 0; i <= 12; i++) { var q = -.73 + i * 1.46 / 12; add(new T.BoxGeometry(.006, .01, 1.46), inox, CX + q, H - .178, CZ); add(new T.BoxGeometry(1.46, .01, .006), inox, CX, H - .178, CZ + q); }
  var Y0 = .92, tav = .06; add(new T.BoxGeometry(1.24, .035, 1.24), inox, CX, Y0 - .03, CZ); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (k) { add(new T.CylinderGeometry(.022, .022, Y0 - .05, 20), inox, CX + k[0] * .57, (Y0 - .05) / 2, CZ + k[1] * .57); }); [-1, 1].forEach(function (k) { add(new T.BoxGeometry(1.14, .024, .024), inox, CX, .22, CZ + k * .57); add(new T.BoxGeometry(.024, .024, 1.14), inox, CX + k * .57, .22, CZ); });
  var cubo = new T.Group(); cubo.position.set(CX, Y0 + .5, CZ); S.add(cubo);
  var spigolo = mat('#12373a', .4), a, b2, c; [-1, 1].forEach(function (a) { [-1, 1].forEach(function (b2) { [[0, a, b2, 1.012, .012, .012], [a, 0, b2, .012, 1.012, .012], [a, b2, 0, .012, .012, 1.012]].forEach(function (k) { add(new T.BoxGeometry(k[3], k[4], k[5]), spigolo, k[0] * .5, k[1] * .5, k[2] * .5, cubo); }); }); });
  var vetro = add(new T.BoxGeometry(.996, .996, .996), new T.MeshPhysicalMaterial({ color: '#ffffff', transparent: true, opacity: .09, roughness: .05, clearcoat: 1, side: T.DoubleSide, depthWrite: false }), 0, 0, 0, cubo); vetro.userData.senza = true;

  /* 3.520 punti: uno ogni mille particelle. Quando la classe scende, l'aria li porta giù e via */
  var N = 3520, pos = new Float32Array(N * 3), rk = new Float32Array(N * 2); for (i = 0; i < N; i++) { pos[i * 3] = (Math.random() - .5) * .95; pos[i * 3 + 1] = (Math.random() - .5) * .95; pos[i * 3 + 2] = (Math.random() - .5) * .95; rk[i * 2] = Math.log10(i + .6); rk[i * 2 + 1] = Math.random(); }
  var gp = new T.BufferGeometry(); gp.setAttribute('position', new T.BufferAttribute(pos, 3)); gp.setAttribute('k', new T.BufferAttribute(rk, 2));
  var mp = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: 0 }, n: { value: 3.547 }, q: { value: 1 }, e: { value: 0 } },
    vertexShader: 'attribute vec2 k;uniform float t,n,q,e;varying float a;void main(){vec3 p=position;float f=t*.5+k.y*40.;p+=.02*vec3(sin(f+p.y*9.),sin(f*1.3+p.z*8.),cos(f*.9+p.x*9.));p=clamp(p,-.485,.485);float u=clamp((k.x-n)*4.+(k.y-.5)*.3,0.,1.);p.y-=u*u*1.25;a=(1.-smoothstep(.55,1.,u))*smoothstep(k.y*.8,k.y*.8+.2,e);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);gl_PointSize=q*(.8+.5*k.y)/gl_Position.w;}',
    fragmentShader: 'varying float a;void main(){float r=length(gl_PointCoord-.5);if(r>.5||a<.01)discard;gl_FragColor=vec4(.898,.188,.122,a*smoothstep(.5,.4,r));}' });
  var punti = new T.Points(gp, mp); punti.frustumCulled = false; cubo.add(punti);
  /* fili d'aria che scendono dal filtro */
  var F = 220, fp = new Float32Array(F * 6), fk = new Float32Array(F * 4); for (i = 0; i < F; i++) { var fx = (Math.random() - .5) * 1.4, fz = (Math.random() - .5) * 1.4, s0 = Math.random(); for (j = 0; j < 2; j++) { fp[i * 6 + j * 3] = fx; fp[i * 6 + j * 3 + 1] = 0; fp[i * 6 + j * 3 + 2] = fz; fk[i * 4 + j * 2] = s0; fk[i * 4 + j * 2 + 1] = j; } }
  var gf = new T.BufferGeometry(); gf.setAttribute('position', new T.BufferAttribute(fp, 3)); gf.setAttribute('k', new T.BufferAttribute(fk, 2));
  var mf = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: 0 }, v: { value: 0 } }, vertexShader: 'attribute vec2 k;uniform float t,v;varying float a;void main(){float e=fract(k.x+t*(.18+fract(k.x*7.)*.08));vec3 p=position;p.y=2.7-e*2.3-k.y*(.1+.32*v);p.xz*=1.+.16*smoothstep(1.3,.4,p.y);a=(1.-k.y)*smoothstep(0.,.1,e)*smoothstep(1.,.8,e)*v;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}', fragmentShader: 'varying float a;void main(){gl_FragColor=vec4(.07,.36,.38,a*.55);}' });
  var fili = new T.LineSegments(gf, mf); fili.position.set(CX, 0, CZ); fili.frustumCulled = false; S.add(fili);

  /* ---------- Arredi: serbatoio mobile e carrello ---------- */
  (function () {
    var g = new T.Group(), p = [[0, .3], [.1, .31], [.26, .37], [.3, .46], [.3, 1.0], [.31, 1.02], [.31, 1.05], [.3, 1.06], [.24, 1.13], [.1, 1.18], [0, 1.185]].map(function (q) { return new T.Vector2(q[0], q[1]); }); add(new T.LatheGeometry(p, 64), inox, 0, 0, 0, g);
    add(new T.CylinderGeometry(.045, .045, .12, 24), inox, 0, 1.24, 0, g); add(new T.CylinderGeometry(.075, .075, .02, 24), inox, 0, 1.3, 0, g); add(new T.CylinderGeometry(.02, .02, .24, 16), inox, .16, 1.24, .05, g); add(new T.TorusGeometry(.055, .008, 10, 30), petrolio, .16, 1.37, .05, g).rotation.x = PI / 2;
    for (var i = 0; i < 4; i++) { var a = PI / 4 + i * PI / 2, l = add(new T.CylinderGeometry(.014, .014, .42, 14), inox, Math.cos(a) * .27, .28, Math.sin(a) * .27, g); var r = add(new T.CylinderGeometry(.05, .05, .03, 24), petrolio, Math.cos(a) * .27, .05, Math.sin(a) * .27, g); r.rotation.x = PI / 2; } var an = add(new T.TorusGeometry(.27, .012, 10, 60), inox, 0, .2, 0, g); an.rotation.x = PI / 2;
    add(new T.TorusGeometry(.2, .011, 10, 40, PI), inox, -.3, .9, 0, g).rotation.set(0, PI / 2, PI / 2); g.position.set(3.55, 0, -.9); S.add(g);
  })();
  P.ombre(S); fili.castShadow = punti.castShadow = false; P.scena.add(S);
  /* luce dall'alto del modulo filtrante */
  var faro = new T.PointLight('#eafffb', 3.2, 5, 1.6); faro.position.set(CX, 2.55, CZ + .1); S.add(faro);

  var s = { q: 0, entra: 0, mx: 0 }, mostrato = 0;
  P.trascina(.55);
  P.quadro = function (t) {
    P.slancio(); var q = s.q, f = P.stretto, cl = L(.16, .3, q) + L(.42, .54, q) + L(.66, .8, q), n = 3.547 - cl, entra = L(.05, .9, q);
    mp.uniforms.t.value = t; mp.uniforms.n.value = n; mp.uniforms.e.value = s.entra; mf.uniforms.t.value = t; mf.uniforms.v.value = Math.min(1, .25 + cl * .3);
    mp.uniforms.q.value = P.h * P.r.getPixelRatio() * (f ? .024 : .02);
    var v = +(3520000 * Math.pow(10, -cl)).toPrecision(3); if (v !== mostrato) { mostrato = v; num.textContent = v.toLocaleString('it-IT', { useGrouping: 'always' }); } mostra(Math.round(cl), true);
    var tx = f ? CX : mix(CX - 1.05, CX - .62, entra), ty = f ? 1.45 : mix(1.42, 1.44, entra), dist = f ? mix(7.6, 5.2, entra) : mix(6.3, 3.5, entra) * Math.max(1, 1.62 / P.cam.aspect), an = mix(-.2, .24, entra) + P.giro * .8 + s.mx * .04 + (1 - s.entra) * -.25;
    P.cam.position.set(tx + Math.sin(an) * dist, mix(1.62, 1.72, entra) + P.inc * 2, CZ + Math.cos(an) * dist); P.cam.lookAt(tx, ty, CZ);
    P.sposta(f ? 0 : .0, f ? mix(-.06, -.01, entra) : 0);
  };
  hero.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') gsap.to(s, { mx: e.clientX / innerWidth - .5, duration: .9, ease: 'power2.out', overwrite: 'auto' }); });
  P.pronto(); gsap.to(s, { entra: 1, duration: 2.2, ease: 'power2.out', delay: .1 });
  var tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom bottom', scrub: .4 } }), passi = $('[data-passo]', hero); st = tl.scrollTrigger;
  tl.to(s, { q: 1, duration: 1 }, 0).to(passi[0], { autoAlpha: 0, y: -40, duration: .05 }, .09).fromTo(passi[1], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, .16).to(passi[1], { autoAlpha: 0, y: -40, duration: .05 }, .6).fromTo(passi[2], { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: .05 }, .68);
  ScrollTrigger.refresh();
})();
