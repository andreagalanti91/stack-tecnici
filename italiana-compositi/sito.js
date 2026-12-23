/* Officine Italiana Compositi: un telo di carbonio che diventa pezzo mentre si scorre. */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, stretto = matchMedia('(max-width: 960px)');
  var sc = document.querySelector('.percorso'), tela = sc.querySelector('canvas'), passi = [].slice.call(sc.querySelectorAll('[data-passo]'));

  /* ---------- il pezzo entra in autoclave? ---------- */
  var L = document.getElementById('lung'), H = document.getElementById('larg');
  if (L) { var esito = document.querySelector('[data-esito]'), pz = [].slice.call(document.querySelectorAll('[data-pezzo]')), outL = document.querySelector('[data-l]'), outH = document.querySelector('[data-h]');
    var AU = [[5500, 2100], [3300, 1300]], prova = function () {
      var l = +L.value, h = +H.value, ok = AU.map(function (a) { return l <= a[0] && h <= a[1]; });
      outL.textContent = (l / 1000).toLocaleString('it-IT', { minimumFractionDigits: 1 }) + ' m'; outH.textContent = (h / 1000).toLocaleString('it-IT', { minimumFractionDigits: 1 }) + ' m';
      pz.forEach(function (r, i) { r.setAttribute('transform', 'translate(' + AU[i][0] / 2 + ' ' + AU[i][1] / 2 + ') scale(' + l / 1000 + ' ' + h / 1000 + ')'); r.classList.toggle('no', !ok[i]); });
      esito.textContent = ok[1] ? 'Entra in tutte e due le autoclavi.' : ok[0] ? 'Entra nell’autoclave grande.' : 'È più grande delle nostre autoclavi: parliamone, si può dividere in più parti.';
    }; [L, H].forEach(function (i) { i.addEventListener('input', prova); }); prova(); }

  var gl = tela.getContext('webgl2', { antialias: true, alpha: false }); if (!gl || !window.Tre) { sc.classList.add('fermo'); return; }
  var NX = 170, NY = 110, v = [], ix = [], i, j;
  for (j = 0; j <= NY; j++) for (i = 0; i <= NX; i++) v.push(i / NX * 2 - 1, j / NY * 2 - 1);
  for (j = 0; j < NY; j++) for (i = 0; i < NX; i++) { var a = j * (NX + 1) + i; ix.push(a, a + 1, a + NX + 2, a, a + NX + 2, a + NX + 1); }
  /* s: scena da 0 a 4. g: numero dello strato */
  var COM = 'uniform float s,t,g;uniform vec2 m;float R(float a,float b){return smoothstep(a,b,s);}' +
    'float mz(float x){return .98-.2*(x+1.7)/3.4-.1*smoothstep(.9,1.7,x);}' +
    'float forma(vec2 q){float h=mz(q.x),y=q.y/h;float c=pow(max(1.-y*y*.96,0.),.62);float z=.62*c*(.55+.45*cos((q.x-.1)*.95));z+=.075*exp(-pow((abs(q.y)-.34+.06*q.x)*9.,2.))*smoothstep(-1.5,-.9,q.x)*smoothstep(1.6,1.,q.x);' +
    'float d=smoothstep(-.75,.75,q.x);float w=.03+.2*d*d;z-=.2*d*(1.-smoothstep(w-.03,w+.035,abs(q.y)))*step(q.x,.78);return z;}' +
    'vec3 pos(vec2 k){vec2 q=k*vec2(1.95,1.3);float libero=1.-R(.55,1.05),strati=R(1.45,2.)*(1.-R(2.35,2.95)),fo=R(2.5,3.05);' +
    'float w=.17*sin(q.x*2.1+t*.9)+.11*sin(q.y*2.7-t*.7+q.x)+.05*sin(q.x*4.6+q.y*3.1+t*1.3);w+=.28*exp(-3.*dot(q-m,q-m))*sin(length(q-m)*7.-t*3.);w+=.32*smoothstep(.6,1.9,q.x)*sin(q.y*1.5+t*.6);' +
    'float z=w*libero*(1.+.4*libero);z+=(g-2.)*.34*strati+.012*(g-2.)*(1.-strati)*step(.01,s-1.4);z+=forma(q)*fo-.18*fo;return vec3(q,z);}';
  var VS = 'in vec2 a;uniform mat4 V,P;out vec3 p,N;out vec2 q;' + COM + 'void main(){vec3 c=pos(a);float e=.006;vec3 x=pos(a+vec2(e,0.))-c,y=pos(a+vec2(0.,e))-c;N=normalize(cross(x,y));p=c;q=c.xy;gl_Position=P*V*vec4(c,1.);}';
  var FS = 'in vec3 p,N;in vec2 q;uniform vec3 E,bg;uniform float ang;out vec4 o;' + COM +
    'float sag(vec2 q){float h=mz(q.x)-.03;vec2 d=vec2(abs(q.x)-1.7,abs(q.y)-h)+.3;return length(max(d,0.))+min(max(d.x,d.y),0.)-.3;}' +
    'vec3 stu(vec3 r){float f=smoothstep(.35,.62,r.z)*smoothstep(-.5,-.3,r.x)*(1.-smoothstep(.1,.3,r.x));float g=smoothstep(.55,.63,r.x)*(1.-smoothstep(.76,.84,r.x));float h=smoothstep(.62,.7,r.y)*(1.-smoothstep(.84,.95,r.y));return bg*(.35+.5*max(r.y*.5+r.z*.5,0.))+vec3(1.)*(f*1.7+g*1.1+h*.8);}' +
    'void main(){vec3 v=normalize(E-p),n=normalize(N);if(dot(n,v)<0.)n=-n;float d=sag(q),tg=R(.72,1.32);' +
    /* taglio: la linea corre lungo la sagoma, poi lo sfrido sparisce */
    'float an=atan(q.y,q.x)/6.28318+.5,co=smoothstep(.0,.012,tg*1.05-an);float via=R(1.32,1.6);if(d>0.&&via>.001){if(d<via*3.)discard;}' +
    'float linea=(1.-smoothstep(.006,.016,abs(d)))*co*(1.-R(1.5,1.8));' +
    'if(s>1.4&&d>0.)discard;' +
    'float c=cos(ang),k=sin(ang);vec2 w=mat2(c,-k,k,c)*q*17.;vec2 id=floor(w),f=fract(w)-.5;float su=step(mod(id.x-id.y,4.),1.5);' +
    'vec2 td=su>.5?vec2(c,k):vec2(-k,c);vec2 nd=vec2(-td.y,td.x);float ac=su>.5?f.y:f.x;float fw=max(fwidth(w.x),fwidth(w.y)),det=1.-smoothstep(.35,.9,fw);' +
    'vec3 T=normalize(vec3(td,0.)-n*dot(vec3(td,0.),n)),B=cross(n,T);vec3 nn=normalize(n+B*ac*.9*det*(su>.5?1.:-1.));' +
    'vec3 L1=normalize(vec3(-.5,.75,.9)),L2=normalize(vec3(.9,.1,.55));float sp=0.;vec3 H1=normalize(L1+v),H2=normalize(L2+v);float a1=dot(T,H1),a2=dot(T,H2);' +
    'sp=pow(max(1.-a1*a1,0.),46.)*max(dot(nn,L1),0.)*.62+pow(max(1.-a2*a2,0.),40.)*max(dot(nn,L2),0.)*.3;' +
    'float fili=.86+.14*sin((su>.5?w.y:w.x)*44.)*det;vec3 col=vec3(.012,.014,.017)+vec3(.62,.66,.7)*sp*fili;col*=1.-.55*det*smoothstep(.38,.5,abs(ac));' +
    /* resina: opaca prima della cura, lucida alla fine */
    'float lu=R(3.35,3.95);vec3 r=reflect(-v,n);float fr=.04+.96*pow(1.-max(dot(n,v),0.),5.);col*=1.-.55*lu;col+=stu(r)*fr*mix(.12,1.15,lu)+lu*.16*max(stu(r)-bg*.8,0.);col+=vec3(1.,.28,.1)*R(2.6,3.05)*(1.-R(3.3,3.7))*(.05+.55*pow(1.-max(dot(n,v),0.),2.));' +
    'float bo=1.-smoothstep(.0,.022,-d);col=mix(col,vec3(.5),bo*.35*R(1.4,1.7)*(1.-lu*.7));col=mix(col,vec3(.9,.05,.06),linea);' +
    'o=vec4(pow(col/(1.+col*.12),vec3(1./2.2)),1.);}';
  var A; try { A = Tre.prog(gl, VS, FS, ['a']); } catch (e) { console.error(e); sc.classList.add('fermo'); return; }
  var vao = gl.createVertexArray(); gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ix), gl.STATIC_DRAW);
  var S = 0, SV = 0, mx = 0, my = 0, tx = 0, ty = 0, mou = [9, 9], visto = true, t0 = performance.now(), u = A.u, sfo = [.846, .874, .892];
  function meta() { /* scena dalla posizione dei passi nella finestra */
    var c = innerHeight * .5, best = 0; for (var i = 0; i < passi.length; i++) { var r = passi[i].getBoundingClientRect(), y = r.top + r.height / 2; if (y <= c) best = i + (i < passi.length - 1 ? Math.min(1, (c - y) / ((passi[i + 1].getBoundingClientRect().top + passi[i + 1].getBoundingClientRect().height / 2) - y)) : 0); }
    return best;
  }
  function mix(a, b, k) { return a + (b - a) * k; }
  function lisc(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  function disegna() {
    Tre.misura(tela, 1.6); var w = tela.width, h = tela.height, asp = w / h, str = stretto.matches; gl.viewport(0, 0, w, h); gl.clearColor(Math.pow(sfo[0], 1 / 2.2), Math.pow(sfo[1], 1 / 2.2), Math.pow(sfo[2], 1 / 2.2), 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
    var t = reduce ? 1.4 : (performance.now() - t0) / 1000, s = S, k1 = lisc(.5, 1, s), k2 = lisc(1.4, 2, s), k3 = lisc(2.4, 3.1, s), k4 = lisc(3.2, 4, s);
    var az = mix(-.5, 0, k1), el = mix(.55, 1.12, k1), D = mix(5.3, 6.3, k1); az = mix(az, -.62, k2); el = mix(el, .42, k2); D = mix(D, 6.9, k2); az = mix(az, -.35, k3); el = mix(el, .62, k3); D = mix(D, 6.1, k3); az = mix(az, .75, k4); el = mix(el, .5, k4);
    az += mx * .35 + (k4 ? Math.sin(t * .3) * .18 * k4 : 0); el += my * .2; if (str) D *= 1.62;
    var E = [Math.sin(az) * Math.cos(el) * D, -Math.cos(az) * Math.cos(el) * D, Math.sin(el) * D], V = Tre.guarda(E, [0, 0, 0], [0, 0, 1]);
    var dx = str ? 0 : mix(.56, .34, k1), dy = str ? mix(.16, .42, k1) : mix(-.02, 0, k1), P = Tre.lente(.62, asp, dx, dy);
    gl.useProgram(A.p); gl.bindVertexArray(vao); gl.uniformMatrix4fv(u.V, false, V); gl.uniformMatrix4fv(u.P, false, P); gl.uniform1f(u.s, s); gl.uniform1f(u.t, t); gl.uniform2fv(u.m, mou); gl.uniform3fv(u.E, E); gl.uniform3fv(u.bg, sfo);
    var str5 = s > 1.44 && s < 3.02 ? [0, 1, 2, 3, 4] : [2], AN = [0, Math.PI / 4, 0, -Math.PI / 4, Math.PI / 2];
    str5.forEach(function (g) { gl.uniform1f(u.g, g); gl.uniform1f(u.ang, AN[g]); gl.drawElements(gl.TRIANGLES, ix.length, gl.UNSIGNED_SHORT, 0); });
  }
  if (matchMedia('(pointer: fine)').matches) sc.addEventListener('pointermove', function (e) { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; });
  function giro() { requestAnimationFrame(giro); if (!visto) return; SV = meta(); S += (SV - S) * .12; mx += (tx - mx) * .05; my += (ty - my) * .05; mou[0] = (mx - .12) * 4.4; mou[1] = -my * 3.2; disegna(); }
  new IntersectionObserver(function (x) { visto = x[0].isIntersecting; }).observe(sc);
  sc.classList.add('vivo');
  if (reduce) { var fermo = function () { S = Math.round(meta()); disegna(); }; fermo(); addEventListener('scroll', fermo, { passive: true }); addEventListener('resize', fermo); } else giro();
})();
