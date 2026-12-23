/* Comportamento comune delle pagine: menu, video, moduli. */
(function () {
  'use strict';
  var d = document, calmo = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu del telefono */
  var apri = d.querySelector('.apri'), menu = d.getElementById('menu');
  function mostra(si) {
    [].forEach.call(d.querySelectorAll('main, footer, .barra'), function (x) { x.inert = si; });
    menu.hidden = !si; apri.setAttribute('aria-expanded', si); apri.setAttribute('aria-label', si ? 'Chiudi il menu' : 'Menu');
    apri.querySelector('path').setAttribute('d', si ? 'M5 5l14 14M19 5L5 19' : 'M3 7h18M3 12h18M3 17h18');
    d.body.style.overflow = si ? 'hidden' : '';
  }
  apri.addEventListener('click', function () { mostra(menu.hidden); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { mostra(false); apri.focus(); } });
  matchMedia('(min-width:1261px)').addEventListener('change', function (e) { if (e.matches) mostra(false); });

  /* Video: partono quando si vedono e si fermano quando escono, così non pesano */
  [].forEach.call(d.querySelectorAll('.vid'), function (box) {
    var v = box.querySelector('video'), b = box.querySelector('button'), fermato = calmo;
    function segna() { b.classList.toggle('fermo', v.paused); b.setAttribute('aria-label', v.paused ? 'Avvia il video' : 'Ferma il video'); }
    b.hidden = false; v.addEventListener('play', segna); v.addEventListener('pause', segna); segna();
    b.addEventListener('click', function () { if (v.paused) { fermato = false; v.play().catch(function () {}); } else { fermato = true; v.pause(); } });
    new IntersectionObserver(function (e) { if (e[e.length - 1].isIntersecting) { if (!fermato) v.play().catch(function () {}); } else v.pause(); }, { rootMargin: '80px' }).observe(box);
  });

  /* Moduli: controllano i campi e preparano l'email nel programma di posta di chi scrive */
  [].forEach.call(d.querySelectorAll('form[data-mail]'), function (f) {
    var esito = f.querySelector('.esito'); f.noValidate = true;
    function controlla(c) {
      var e = d.getElementById(c.id + '-e'), t = '';
      if (c.required && !c.value.trim()) t = 'Compilate questo campo.';
      else if (c.type === 'email' && c.value && !c.checkValidity()) t = 'Controllate l’indirizzo: manca qualcosa, per esempio la @.';
      if (e) e.textContent = t; c.setAttribute('aria-invalid', !!t); return !t;
    }
    f.addEventListener('change', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') controlla(e.target); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var campi = [].filter.call(f.elements, function (c) { return c.name && c.type !== 'checkbox'; }), male = campi.filter(function (c) { return !controlla(c); });
      if (male.length) { male[0].focus(); esito.textContent = ''; return; }
      var righe = campi.filter(function (c) { return c.value.trim(); }).map(function (c) { var v = c.value.trim(); return c.name + (v.indexOf('\n') > -1 ? ':\n' : ': ') + v; });
      [].forEach.call(f.querySelectorAll('fieldset[data-nome]'), function (g) {
        var s = [].map.call(g.querySelectorAll('input:checked'), function (c) { return c.value; }); if (s.length) righe.push(g.dataset.nome + ': ' + s.join(', '));
      });
      location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(righe.join('\n').replace(/\r?\n/g, '\r\n'));
      esito.textContent = 'Abbiamo preparato l’email nel vostro programma di posta: controllatela e premete Invia. Se non si apre, copiate il testo e mandatelo a ' + f.dataset.mail + '.';
      if (navigator.clipboard) {
        var k = d.createElement('button'); k.type = 'button'; k.className = 'copia'; k.textContent = 'Copia il testo'; esito.appendChild(k);
        k.addEventListener('click', function () { navigator.clipboard.writeText(righe.join('\n')).then(function () { k.textContent = 'Testo copiato'; }, function () { k.textContent = 'Copia non riuscita'; }); });
      }
    });
  });
})();

/* Mappa delle zone e calcolo del volume */
(function () {
  'use strict';
  var d = document, mappa = d.querySelector('[data-mappa]');
  if (mappa) {
    var ZONE = JSON.parse(d.getElementById('zone').textContent), scelta = d.getElementById('regione'), vie = [].slice.call(mappa.querySelectorAll('path')), prev = mappa.querySelector('[data-prev]'), base = prev.getAttribute('href');
    var mostra = function (k) {
      var r = ZONE[k], ul = mappa.querySelector('.lista'); scelta.value = k;
      vie.forEach(function (p) { var si = p.dataset.regione === k; p.classList.toggle('si', si); p.setAttribute('aria-pressed', si); });
      mappa.querySelector('.nome').textContent = r[0]; mappa.querySelector('.conta').textContent = r[1].length === 1 ? 'Una zona unica' : r[1].length + ' zone';
      ul.textContent = ''; ul.hidden = r[1].length === 1; r[1].forEach(function (z) { var li = d.createElement('li'); li.textContent = z; ul.appendChild(li); });
      prev.setAttribute('href', base + '?regione=' + encodeURIComponent(r[0]));
    };
    vie.forEach(function (p) {
      p.addEventListener('click', function () { mostra(p.dataset.regione); });
      p.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); mostra(p.dataset.regione); } });
    });
    scelta.addEventListener('change', function () { mostra(scelta.value); }); mostra('tuscany');
  }

  var arrivo = d.getElementById('regione'), chiesta = new URLSearchParams(location.search).get('regione');
  if (!mappa && arrivo && chiesta) [].forEach.call(arrivo.options, function (o) { if (o.text === chiesta) arrivo.value = o.value; });

  var vol = d.querySelector('[data-volume]');
  if (vol) {
    var righe = vol.querySelector('.righe'), NOMI = ['Lungh.', 'Largh.', 'Alt.', 'Pezzi'];
    var numero = function (v) { return parseFloat(String(v).replace(',', '.')) || 0; };
    var conta = function () {
      var tot = 0, testo = [];
      [].forEach.call(righe.children, function (r) { var n = [].map.call(r.querySelectorAll('input'), function (i) { return numero(i.value); }), m = n[0] * n[1] * n[2] * n[3] / 1e6; if (m > 0) { tot += m; testo.push(n[3] + ' da ' + n.slice(0, 3).join(' x ') + ' cm'); } });
      var t = tot.toLocaleString('it-IT', { maximumFractionDigits: 2 }) + ' m³';
      vol.querySelector('.totale').textContent = t; vol.querySelector('[name=Colli]').value = testo.join('; '); vol.querySelector('[name="Volume totale"]').value = tot ? t : '';
    };
    var aggiungi = function (fuoco) {
      var r = d.createElement('div'); r.className = 'riga';
      NOMI.forEach(function (n, i) { var l = d.createElement('label'), c = d.createElement('input'); l.textContent = n; c.type = 'text'; c.inputMode = 'decimal'; if (i === 3) c.value = '1'; l.appendChild(c); r.appendChild(l); });
      var b = d.createElement('button'); b.type = 'button'; b.textContent = '×'; b.setAttribute('aria-label', 'Togli questo collo');
      b.onclick = function () { if (righe.children.length > 1) r.remove(); else [].forEach.call(r.querySelectorAll('input'), function (c, i) { c.value = i === 3 ? '1' : ''; }); conta(); };
      r.appendChild(b); righe.appendChild(r); if (fuoco) r.querySelector('input').focus();
    };
    vol.hidden = false; aggiungi(); righe.addEventListener('input', conta); vol.querySelector('.agg').addEventListener('click', function () { aggiungi(true); });
  }
})();
