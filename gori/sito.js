/* Gori: le finestre della sede si accendono una alla volta */
(function () {
  'use strict';
  var root = document.querySelector('[data-luci]'); if (!root) return;
  var win = Array.prototype.slice.call(root.querySelectorAll('[data-win]')), btn = root.querySelector('[data-luce]');
  var off = root.querySelector('[data-spenta]'), reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, timers = [], on = false;
  // ordine: dall'ingresso verso i piani alti
  var ORDER = [8, 5, 12, 2, 11, 7, 4, 1, 10, 6, 3, 9, 0];
  function label() { btn.textContent = on ? btn.dataset.off : btn.dataset.on; root.classList.toggle('accesa', on); }
  function all(v) {
    timers.forEach(clearTimeout); timers = []; on = v; label();
    ORDER.forEach(function (n, i) {
      timers.push(setTimeout(function () { win[n].classList.toggle('on', v); }, reduce ? 0 : i * (v ? 120 : 45)));
    });
  }
  function start() {
    root.classList.add('attiva'); btn.hidden = false;
    if (reduce) { all(true); return; }
    label(); timers.push(setTimeout(function () { all(true); }, 700));
  }
  btn.addEventListener('click', function () { all(!on); });
  win.forEach(function (w) {
    w.addEventListener('click', function () { w.classList.toggle('on'); on = win.every(function (x) { return x.classList.contains('on'); }); label(); });
  });
  off.decode().catch(function () {}).then(start);
})();
