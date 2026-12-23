(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, A = /*ANALISI*/[];
  function norma(t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  /* A: [nome, settore, indirizzo, gruppo e sinonimi]. Ogni parola cercata deve iniziare una parola della voce. */
  A.forEach(function (a) { a.t = ' ' + norma(a[0] + ' ' + a[1] + ' ' + a[3]).replace(/[^a-z0-9]+/g, ' '); });
  function trova(q) { var p = norma(q).replace(/[^a-z0-9]+/g, ' ').trim().split(' ').filter(function (x) { return x.length > 1 && !/^(di|la|il|le|in|per|da|del|dei|nel|un|su|analisi)$/.test(x); }); return function (a) { return p.every(function (x) { return a.t.indexOf(' ' + x) >= 0 || (x.length > 4 && a.t.indexOf(' ' + x.slice(0, -1)) >= 0); }); }; }

  /* Analisi scelte: restano finche la scheda del browser e aperta */
  var K = 'isvea:lista', scelte = [];
  try { scelte = JSON.parse(sessionStorage.getItem(K)) || []; } catch (e) { scelte = []; }
  function salva() { try { sessionStorage.setItem(K, JSON.stringify(scelte)); } catch (e) { /* senza memoria la lista vale per questa pagina */ } barra(); }
  var L = d.createElement('div');
  if (!S.en) {
    L.id = 'lista'; L.setAttribute('role', 'region'); L.setAttribute('aria-label', 'Analisi scelte');
    L.innerHTML = '<p role="status"></p><button type="button">Svuota</button><a class="btn" href="' + S.radice + 'contatti/#analisi">Vai alla richiesta</a>';
    d.body.appendChild(L);
    $('button', L).addEventListener('click', function () { scelte = []; salva(); });
  }
  function barra() {
    $$('.agg').forEach(function (b) { b.setAttribute('aria-pressed', scelte.indexOf(b.dataset.a) >= 0); });
    L.hidden = !scelte.length || !!$('#messaggio');
    if (!S.en) $('p', L).textContent = scelte.length === 1 ? '1 analisi scelta' : scelte.length + ' analisi scelte';
  }
  $$('.agg').forEach(function (b) { b.addEventListener('click', function () { var i = scelte.indexOf(b.dataset.a); if (i < 0) scelte.push(b.dataset.a); else scelte.splice(i, 1); salva(); }); });
  barra();
  var m = $('#messaggio');
  if (m && scelte.length && !m.value) m.value = 'Vorrei informazioni su queste analisi:\n' + scelte.map(function (x) { return '- ' + x; }).join('\n') + '\n\nNumero di campioni: ';
  if (m) $$('[data-reparto]').forEach(function (r) { if (location.hash === '#' + r.id.slice(2)) r.checked = true; });

  /* Suggerimenti in home */
  var h = $('#cerca-home');
  if (h) {
    var box = $('.sugg'), stato = $('#cerca-stato');
    var mostra = function () {
      var q = h.value.trim(); if (q.length < 2) { box.hidden = true; stato.textContent = ''; return; }
      var v = A.filter(trova(q)), n = v.length, k = norma(q).slice(0, 4);
      v.sort(function (a, b) { return (norma(b[0]).indexOf(k) >= 0) - (norma(a[0]).indexOf(k) >= 0); }); box.textContent = '';
      v.slice(0, 6).forEach(function (a) { var l = d.createElement('a'), s = d.createElement('span'), z = d.createElement('small'); l.href = S.radice + 'analisi/?q=' + encodeURIComponent(q); s.textContent = a[0]; z.textContent = a[1]; l.append(s, z); box.append(l); });
      if (!n) { var l = d.createElement('a'); l.href = S.radice + 'analisi/su-misura/'; l.textContent = 'Nessuna voce in elenco: chiedi un\u2019analisi su misura'; box.append(l); }
      box.hidden = false; stato.textContent = n === 1 ? '1 analisi trovata' : n + ' analisi trovate';
    };
    h.addEventListener('input', mostra); h.addEventListener('focus', mostra);
    h.closest('form').addEventListener('keydown', function (e) {
      var v = $$('a', box), i = v.indexOf(d.activeElement);
      if (e.key === 'Escape') { box.hidden = true; h.focus(); box.hidden = true; }
      if (box.hidden || !v.length) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); v[(i + 1) % v.length].focus(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); if (i > 0) v[i - 1].focus(); else h.focus(); }
    });
    d.addEventListener('click', function (e) { if (!e.target.closest('.cerca')) box.hidden = true; });
    h.closest('form').addEventListener('focusout', function (e) { if (e.relatedTarget && !e.relatedTarget.closest('.cerca')) box.hidden = true; });
  }

  /* Pagina di ricerca */
  var c = $('#cerca-analisi');
  if (c) {
    var sett = '', filtra = function () {
      var ok = trova(c.value), n = 0;
      $$('.setto').forEach(function (s) {
        var k = 0; $$('li', s).forEach(function (li) { var a = A[+li.dataset.i], v = (!sett || a[2] === sett) && ok(a); li.hidden = !v; if (v) k++; });
        s.hidden = !k; n += k;
      });
      $('#conta').textContent = n === 1 ? '1 analisi' : n + ' analisi'; $('#vuoto').hidden = n > 0;
    };
    $$('.mat button').forEach(function (b) { b.addEventListener('click', function () { sett = b.value; $$('.mat button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); filtra(); }); });
    $$('.sintomi button').forEach(function (b) { b.addEventListener('click', function () { c.value = b.value; $('.mat button').click(); $('#risultati').scrollIntoView({ block: 'start' }); }); });
    c.addEventListener('input', filtra);
    c.closest('form').addEventListener('submit', function (e) { e.preventDefault(); filtra(); $('#risultati').scrollIntoView({ block: 'start' }); });
    var q = new URLSearchParams(location.search).get('q'); if (q) c.value = q; filtra();
  }

  /* Giorni di ritiro per zona */
  var f = $('#giri');
  if (f) {
    var G = ['Lu', 'Ma', 'Me', 'Gi', 'Ve', 'Sa'], Z = /*ZONE*/[], tutti = 'Lu Ma Me Gi Ve';
    var agg = function () {
      var z = Z[f.zona.selectedIndex], v = f.periodo.value === 'v', w = v ? z[2] : z[1], g = w.g === '*' ? tutti : w.g;
      $$('.giorni li').forEach(function (li, i) { var si = g.indexOf(G[i]) >= 0, forse = i === 5 && w.s; li.className = si ? 'si' : forse ? 'forse' : ''; $('.st', li).textContent = si ? ' ritiro' : forse ? ' solo nelle aperture straordinarie' : ' nessun ritiro'; });
      $('#cadenza').textContent = w.g === '*' ? 'Ogni giorno' + (w.f ? ', dopo una verifica di fattibilità' : '') + (w.s ? ' e il sabato nelle aperture straordinarie' : '') : w.t;
      $('#termine').textContent = w.p || 'Entro le 22:00 online, entro le 18:00 del giorno lavorativo prima per telefono o email';
      $('#tempi').textContent = 'Entro ' + (w.o || 12) + ' ore dal ritiro';
    };
    f.addEventListener('change', agg); f.addEventListener('submit', function (e) { e.preventDefault(); }); agg();
  }
})();
