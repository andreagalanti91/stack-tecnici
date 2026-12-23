/* Attrezzi minimi per le scene WebGL2 dei siti: programmi, matrici, forme. */
window.Tre = (function () {
  'use strict';
  function prog(gl, vs, fs, attr) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(function (x) {
      var s = gl.createShader(x[0]); gl.shaderSource(s, '#version 300 es\nprecision highp float;\n' + x[1]); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(p, s);
    });
    (attr || ['a', 'n', 'u']).forEach(function (a, i) { gl.bindAttribLocation(p, i, a); });
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    var u = {}; for (var i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { var k = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[k] = gl.getUniformLocation(p, k); }
    return { p: p, u: u };
  }
  function mul(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) for (var k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; }
  function lente(f, asp, dx, dy, n, z) { n = n || .05; z = z || 80; var t = 1 / Math.tan(f / 2); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, -(dx || 0), -(dy || 0), (z + n) / (n - z), -1, 0, 0, 2 * z * n / (n - z), 0]); }
  function nor(v) { var l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  function cro(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function guarda(e, c, su) {
    var z = nor([e[0] - c[0], e[1] - c[1], e[2] - c[2]]), x = nor(cro(su, z)), y = cro(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]);
  }
  /* Accumula triangoli: posizione, normale, tre valori liberi */
  function Forma() { this.v = []; }
  Forma.prototype.tri = function (a, b, c, na, nb, nc, ua, ub, uc) {
    var q = this.v; [[a, na, ua], [b, nb, ub], [c, nc, uc]].forEach(function (x) { q.push(x[0][0], x[0][1], x[0][2], x[1][0], x[1][1], x[1][2], x[2][0], x[2][1], x[2][2]); });
  };
  Forma.prototype.quad = function (a, b, c, d, n, u) {
    var N = Array.isArray(n[0]) ? n : [n, n, n, n], U = Array.isArray(u[0]) ? u : [u, u, u, u];
    this.tri(a, b, c, N[0], N[1], N[2], U[0], U[1], U[2]); this.tri(a, c, d, N[0], N[2], N[3], U[0], U[2], U[3]);
  };
  /* Tubo lungo una curva f(t) -> [x,y,z] */
  Forma.prototype.tubo = function (f, r, passi, lati, m) {
    var giri = [], i, j;
    for (i = 0; i <= passi; i++) {
      var t = i / passi, p = f(t), e = 1e-3, q = f(t + e), o = f(t - e), d = nor([q[0] - o[0], q[1] - o[1], q[2] - o[2]]);
      var s = nor(cro(d, Math.abs(d[1]) > .98 ? [1, 0, 0] : [0, 1, 0])), w = cro(s, d), g = [];
      for (j = 0; j <= lati; j++) { var a = j / lati * Math.PI * 2, c = Math.cos(a), k = Math.sin(a), n = [s[0] * c + w[0] * k, s[1] * c + w[1] * k, s[2] * c + w[2] * k]; g.push([[p[0] + n[0] * r, p[1] + n[1] * r, p[2] + n[2] * r], n, [m, t, j / lati]]); }
      giri.push(g);
    }
    for (i = 0; i < passi; i++) for (j = 0; j < lati; j++) { var A = giri[i][j], B = giri[i][j + 1], C = giri[i + 1][j + 1], D = giri[i + 1][j]; this.quad(A[0], B[0], C[0], D[0], [A[1], B[1], C[1], D[1]], [A[2], B[2], C[2], D[2]]); }
  };
  Forma.prototype.conta = function () { return this.v.length / 9; };
  Forma.prototype.carica = function (gl) {
    var o = gl.createVertexArray(), b = gl.createBuffer(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(this.v), gl.STATIC_DRAW);
    for (var i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12); }
    gl.bindVertexArray(null); var n = this.conta(); this.v = null; return { o: o, n: n };
  };
  function misura(tela, max) { var q = Math.min(devicePixelRatio || 1, max || 1.75), w = Math.round(tela.clientWidth * q), h = Math.round(tela.clientHeight * q); if (tela.width !== w || tela.height !== h) { tela.width = w; tela.height = h; } }
  return { prog: prog, mul: mul, lente: lente, guarda: guarda, nor: nor, cro: cro, dot: dot, Forma: Forma, misura: misura };
})();
