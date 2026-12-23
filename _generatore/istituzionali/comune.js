/* Parti comuni: menu, video, moduli. */
(function () {
  'use strict';
  var d = document, fermo = d.documentElement.classList.contains('calmo'), en = d.documentElement.lang === 'en';

  /* Menu su schermi stretti */
  var apri = d.querySelector('.apri'), pan = d.querySelector('.pannello'), barra = d.querySelector('.nav');
  if (apri) {
    var metti = function (si) {
      apri.setAttribute('aria-expanded', si); pan.hidden = !si; barra.classList.toggle('aperta', si);
      d.body.style.overflow = si ? 'hidden' : '';
      [].forEach.call(d.querySelectorAll('main,footer'), function (e) { e.inert = si; });
    };
    apri.addEventListener('click', function () { metti(apri.getAttribute('aria-expanded') !== 'true'); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pan.hidden) { metti(false); apri.focus(); } });
    matchMedia('(min-width:1180px)').addEventListener('change', function (e) { if (e.matches) metti(false); });
  }

  /* Video: il file si scarica quando serve, nella misura giusta per lo schermo */
  function prepara(v) {
    if (v.src) return;
    var s = v.dataset, px = v.clientWidth * Math.min(devicePixelRatio || 1, 2);
    v.src = s.m && px <= 1000 ? s.m : (s.xl && px > 2100 ? s.xl : s.src);
  }
  var visti = [].map.call(d.querySelectorAll('.vid'), function (box) {
    var v = box.querySelector('video'), b = box.querySelector('.pausa'), o = { box: box, voluto: !fermo, visibile: false };
    b.hidden = false;
    o.agg = function () {
      b.classList.toggle('ferma', !o.voluto); b.setAttribute('aria-label', b.dataset[o.voluto ? 'ferma' : 'avvia']);
      if (o.voluto && o.visibile) { prepara(v); var p = v.play(); if (p) p.catch(function (e) { if (e.name === 'NotAllowedError') { o.voluto = false; o.agg(); } }); }
      else if (v.src) v.pause();
    };
    v.addEventListener('playing', function () { box.classList.add('va'); });
    b.addEventListener('click', function () { o.voluto = !o.voluto; o.agg(); });
    o.agg(); return o;
  });
  if (window.IntersectionObserver) {
    var oss = new IntersectionObserver(function (l) {
      l.forEach(function (e) { visti.forEach(function (o) { if (o.box === e.target) { o.visibile = e.isIntersecting; o.agg(); } }); });
    }, { rootMargin: '80px' });
    visti.forEach(function (o) { oss.observe(o.box); });
  }

  /* Moduli: il testo si prepara nella pagina. Con data-mail si apre il programma di posta, altrimenti si copia. */
  [].forEach.call(d.querySelectorAll('form.modulo'), function (f) {
    f.noValidate = true;
    function controlla(c) {
      var t = '', e = d.getElementById(c.id + '-e'); if (!e) return true;
      if (c.required && (c.type === 'checkbox' ? !c.checked : !c.value.trim())) t = c.dataset.vuoto || (en ? 'Please fill in this field.' : 'Compila questo campo.');
      else if (c.type === 'email' && c.value && !/^\S+@\S+\.\S+$/.test(c.value)) t = en ? 'Check the email address: something is missing.' : 'Controlla l’indirizzo email: manca qualcosa.';
      e.textContent = t; if (t) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid');
      return !t;
    }
    f.addEventListener('change', function (e) { if (e.target.getAttribute('aria-invalid')) controlla(e.target); });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var sbagliati = [].filter.call(f.elements, function (c) { return c.id && !controlla(c); });
      if (sbagliati.length) { sbagliati[0].focus(); return; }
      var righe = [];
      [].forEach.call(f.elements, function (c) {
        if (!c.name || !c.value || (c.type === 'radio' && !c.checked) || c.type === 'checkbox') return;
        var l = c.dataset.nome || (c.labels && c.labels[0] ? c.labels[0].textContent.trim() : c.name);
        righe.push(l + ': ' + (c.tagName === 'SELECT' ? c.options[c.selectedIndex].text : c.value.trim()));
      });
      var testo = righe.join('\n'), es = f.querySelector('.esito'), mail = f.dataset.mail, scelta = f.querySelector('[data-destinatario]');
      if (scelta) mail = scelta.options[scelta.selectedIndex].dataset.mail || mail;
      es.textContent = '';
      var p = d.createElement('p'), pre = d.createElement('pre'), b = d.createElement('button');
      p.textContent = mail
        ? (en ? 'Your email program is opening with the text ready. If nothing opens, copy it and send it to ' : 'Si apre il tuo programma di posta con il testo pronto. Se non succede nulla, copialo e invialo a ') + mail + '.'
        : f.dataset.pronto;
      pre.textContent = testo; b.type = 'button'; b.className = 'bt'; b.textContent = en ? 'Copy the text' : 'Copia il testo';
      b.addEventListener('click', function () { navigator.clipboard.writeText(testo).then(function () { b.textContent = en ? 'Text copied' : 'Testo copiato'; }, function () { getSelection().selectAllChildren(pre); }); });
      es.append(p, pre, b); es.tabIndex = -1; es.focus();
      if (mail) location.href = 'mailto:' + mail + '?subject=' + encodeURIComponent(f.dataset.oggetto || '') + '&body=' + encodeURIComponent(testo);
    });
  });

  /* Pulsante di stampa */
  [].forEach.call(d.querySelectorAll('[data-stampa]'), function (b) { b.addEventListener('click', function () { print(); }); });
})();
