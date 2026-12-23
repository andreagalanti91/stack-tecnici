(function () {
  'use strict';
  var d = document, b = d.body, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var sito = b.dataset.sito, en = d.documentElement.lang === 'en';
  function leggi(k) { try { return localStorage.getItem(sito + ':' + k); } catch (e) { return null; } }
  function scrivi(k, v) { try { localStorage.setItem(sito + ':' + k, v); } catch (e) { /* memoria del browser spenta: la scelta vale per questa pagina */ } }

  /* Menu: tendine su computer, pannello su telefono */
  var menu = $('#menu'), burger = $('.burger'), tend = $$('.tendina>button');
  function chiudi(tranne) { tend.forEach(function (t) { if (t !== tranne) t.setAttribute('aria-expanded', 'false'); }); }
  tend.forEach(function (t) { t.addEventListener('click', function () { chiudi(t); t.setAttribute('aria-expanded', t.getAttribute('aria-expanded') !== 'true'); }); });
  function pannello(apri) { menu.classList.toggle('aperto', apri); burger.setAttribute('aria-expanded', apri); d.documentElement.classList.toggle('fermo', apri); }
  burger.addEventListener('click', function () { pannello(burger.getAttribute('aria-expanded') !== 'true'); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) pannello(false); });
  d.addEventListener('click', function (e) { if (!e.target.closest('.tendina')) chiudi(); });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var a = tend.filter(function (t) { return t.getAttribute('aria-expanded') === 'true'; })[0];
    if (a) { chiudi(); a.focus(); } else if (menu.classList.contains('aperto')) { pannello(false); burger.focus(); }
  });
  matchMedia('(min-width:1121px)').addEventListener('change', function () { pannello(false); chiudi(); });

  /* Filmati: partono da soli quando si vedono. Chi li ferma li ritrova fermi in tutto il sito.
     Con il risparmio dati attivo resta l'immagine e il filmato si carica solo su richiesta. */
  var fermi = leggi('video') === 'fermi' || !!(navigator.connection && navigator.connection.saveData), video = [];
  function stato(o, va) { o.btn.classList.toggle('fermo', !va); o.btn.setAttribute('aria-label', va ? (en ? 'Pause video' : 'Ferma il filmato') : (en ? 'Play video' : 'Avvia il filmato')); }
  function avvia(o) {
    if (!o.v.src) o.v.src = o.src + (innerWidth * Math.min(devicePixelRatio, 2) > 1400 ? '' : '-m') + '.mp4';
    var p = o.v.play(); if (p) p.catch(function () { stato(o, false); });
  }
  var oss = 'IntersectionObserver' in window && new IntersectionObserver(function (es) {
    es.forEach(function (e) { var o = video[e.target.dataset.n]; o.vista = e.isIntersecting; if (!o.vista) o.v.pause(); else if (!fermi) avvia(o); });
  }, { rootMargin: '80px' });
  $$('[data-video]').forEach(function (x, n) {
    var o = { v: $('video', x), btn: $('button', x), src: x.dataset.video }; video.push(o); x.dataset.n = n;
    o.v.muted = true; o.btn.hidden = false; stato(o, false);
    o.v.addEventListener('playing', function () { stato(o, true); });
    o.v.addEventListener('pause', function () { stato(o, false); });
    o.btn.addEventListener('click', function () {
      fermi = !o.v.paused; scrivi('video', fermi ? 'fermi' : 'attivi');
      if (fermi) video.forEach(function (k) { k.v.pause(); }); else avvia(o);
    });
    if (oss) oss.observe(x);
  });

  /* Foto a tutto schermo */
  var foto = $$('button.foto');
  if (foto.length) {
    var L = d.createElement('dialog'), ora = 0; L.id = 'lente'; L.setAttribute('aria-label', 'Foto ingrandita');
    var fr = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
    L.innerHTML = '<img alt=""><p aria-live="polite"></p><button type="button" class="prima" aria-label="Foto precedente">' + fr + '</button><button type="button" class="dopo" aria-label="Foto successiva">' + fr + '</button><button type="button" class="x" aria-label="Chiudi"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>';
    b.appendChild(L);
    var viste = function () { return foto.filter(function (f) { return f.offsetParent; }); };
    var mostra = function (n) { var v = viste(); ora = (n + v.length) % v.length; var i = $('img', v[ora]); $('img', L).src = i.src; $('img', L).alt = i.alt; $('p', L).textContent = i.alt; };
    foto.forEach(function (f) { f.addEventListener('click', function () { mostra(viste().indexOf(f)); L.showModal(); }); });
    $('.x', L).addEventListener('click', function () { L.close(); });
    $('.prima', L).addEventListener('click', function () { mostra(ora - 1); });
    $('.dopo', L).addEventListener('click', function () { mostra(ora + 1); });
    L.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') mostra(ora - 1); if (e.key === 'ArrowRight') mostra(ora + 1); });
    L.addEventListener('click', function (e) { if (e.target === L || e.target.tagName === 'IMG') L.close(); });
  }

  /* Moduli: controllo dei campi e messaggio pronto nel programma di posta */
  $$('form[data-mail]').forEach(function (f) {
    f.noValidate = true;
    function prova(c) {
      var v = c.value.trim(), m = '';
      if (c.required && !v) m = en ? 'Please fill in this field.' : 'Compila questo campo.';
      else if (c.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = en ? 'Check the email address, for example name@company.com.' : "Controlla l'indirizzo, per esempio nome@azienda.it.";
      var e = d.getElementById(c.id + '-e'); if (e) e.textContent = m;
      if (m) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid');
      return !m;
    }
    var campi = $$('.campo input,.campo textarea', f);
    campi.forEach(function (c) {
      c.addEventListener('input', function () { if (c.hasAttribute('aria-invalid')) prova(c); });
      /* poco dopo l'uscita dal campo: un avviso che compare subito sposterebbe il pulsante sotto il dito */
      c.addEventListener('blur', function () { if (c.value) setTimeout(function () { prova(c); }, 200); });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var no = campi.filter(function (c) { return !prova(c); }); if (no.length) { no[0].focus(); return; }
      var r = [];
      $$('fieldset', f).forEach(function (s) { var v = $$(':checked', s).map(function (i) { return i.value; }); if (v.length) r.push(s.dataset.nome + ': ' + v.join(', ')); });
      campi.forEach(function (c) { if (c.value.trim()) r.push((c.dataset.nome || $('label', c.closest('.campo')).firstChild.textContent.trim()) + ': ' + c.value.trim()); });
      var a = f.dataset.mail, dest = $('[data-reparto]:checked', f); if (dest) a = dest.dataset.reparto;
      location.href = 'mailto:' + a + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(r.join('\n'));
      $('.esito', f).textContent = en ? 'Your email program is opening with the message ready to send. If it does not open, write to ' + a + '.' : 'Si apre il tuo programma di posta con il messaggio già pronto da inviare. Se non si apre, scrivi a ' + a + '.';
    });
  });
  window.SITO = { $: $, $$: $$, radice: b.dataset.radice, en: en };
})();
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, A = [["Controlli preventivi e durante le fermentazioni", "Vino, uva e cantina", "vino-uva-cantina", "Analisi di processo fermentazione arresto Vino"], ["Solforosa", "Vino, uva e cantina", "vino-uva-cantina", "Analisi di processo so2 anidride solforosa libera totale Vino"], ["Acidità e acidi organici", "Vino, uva e cantina", "vino-uva-cantina", "Analisi di processo ph malico tartarico lattico citrico volatile Vino"], ["Estratto", "Vino, uva e cantina", "vino-uva-cantina", "Analisi di processo estratto secco Vino"], ["Colore, antociani e polifenoli", "Vino, uva e cantina", "vino-uva-cantina", "Analisi di processo  Vino"], ["Caratteristiche cromatiche, IF280, CIELab", "Vino, uva e cantina", "vino-uva-cantina", "Profilo fenolico e cromatico colore Vino"], ["Indici fenolici, profilo antociani e tannini, indici di Glories", "Vino, uva e cantina", "vino-uva-cantina", "Profilo fenolico e cromatico polifenoli Vino"], ["Flavani, antociani e flavonoli in HPLC", "Vino, uva e cantina", "vino-uva-cantina", "Profilo fenolico e cromatico polifenoli Vino"], ["Glutatione, resveratrolo, proantocianidine e acidi idrossicinnamici", "Vino, uva e cantina", "vino-uva-cantina", "Profilo fenolico e cromatico ossidazione antiossidanti Vino"], ["Anidride carbonica e ossigeno", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi co2 o2 Vino"], ["Tioli, terpeni, norisoprenoidi e precursori", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi aromi profumi Vino"], ["Pirazine, rotundone, sotolone", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi aromi pepe ossidazione Vino"], ["Composti solforati di fermentazione, alcoli superiori, esteri, lattoni, aldeidi", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi aromi riduzione odore uova Vino"], ["Fenoli volatili e altri difetti olfattivi", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi brettanomyces brett odore stalla cavallo Vino"], ["TCA e altri aloanisoli, ottenolo, MIB", "Vino, uva e cantina", "vino-uva-cantina", "Composti volatili e aromi sentore tappo muffa sughero tricloroanisolo Vino"], ["Solfati, cloruri, fosfati, nitrati", "Vino, uva e cantina", "vino-uva-cantina", "Anioni e cationi sali Vino"], ["Potassio, calcio, magnesio, sodio, litio", "Vino, uva e cantina", "vino-uva-cantina", "Anioni e cationi cationi metalli Vino"], ["Metalli pesanti nel vino", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti haccp piombo rame Vino"], ["Metanolo", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti haccp Vino"], ["Fitofarmaci nel vino", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti pesticidi residui haccp Vino"], ["Ocratossina", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti micotossine haccp Vino"], ["Ammine biogene", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti istamina haccp Vino"], ["PFAS, 17 molecole", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti pfoa pfos perfluoro Vino"], ["Contaminanti accidentali: glicoli, ftalati, stirene, antibiotici", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti haccp plastica Vino"], ["Fitofarmaci, solforosa, acido sorbico, derivati cianici, acido D-malico, CMC", "Vino, uva e cantina", "vino-uva-cantina", "Vino biologico bio biologica pesticidi Vino"], ["Stabilità proteica, tartarica, metallica e del colore", "Vino, uva e cantina", "vino-uva-cantina", "Prove enologiche e saggi torbido velatura intorbidamento cristalli bentonite Vino"], ["Dosaggi di ausiliari stabilizzanti", "Vino, uva e cantina", "vino-uva-cantina", "Prove enologiche e saggi bentonite chiarifica Vino"], ["Identificazione della natura dei sedimenti", "Vino, uva e cantina", "vino-uva-cantina", "Prove enologiche e saggi deposito fondo bottiglia cristalli torbido Vino"], ["Lieviti di interesse enologico", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica microbiologia Vino"], ["Batteri lattici e acetici", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica spunto aceto malolattica Vino"], ["Brettanomyces su terreno selettivo", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica brett odore stalla lieviti Vino"], ["Brettanomyces in biologia molecolare (PCR)", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica brett odore stalla dna Vino"], ["Stabilità microbiologica di mosti e vini", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica rifermentazione Vino"], ["Controlli microbiologici su vini imbottigliati", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica rifermentazione bottiglia Vino"], ["Esami microscopici e vitalità dei lieviti", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica fermentazione Vino"], ["Dominanza dei ceppi inoculati, lieviti e batteri", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica  Vino"], ["Saggi di ripristino della fermentazione alcolica e malolattica", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica fermentazione bloccata lenta arresto Vino"], ["Selezione aziendale di ceppi di lievito", "Vino, uva e cantina", "vino-uva-cantina", "Microbiologia enologica lieviti indigeni Vino"], ["Panel test per i difetti", "Vino, uva e cantina", "vino-uva-cantina", "Analisi sensoriale assaggio degustazione odore Vino"], ["Test discriminanti", "Vino, uva e cantina", "vino-uva-cantina", "Analisi sensoriale assaggio degustazione Vino"], ["Controlli organolettici", "Vino, uva e cantina", "vino-uva-cantina", "Analisi sensoriale assaggio degustazione Vino"], ["Certificati per l’esportazione del vino", "Vino, uva e cantina", "vino-uva-cantina", "Certificazioni e derivati export estero extra ue dogana Vino"], ["Certificati per commercializzazione e concorsi", "Vino, uva e cantina", "vino-uva-cantina", "Certificazioni e derivati  Vino"], ["Esami di idoneità per le Denominazioni di Origine", "Vino, uva e cantina", "vino-uva-cantina", "Certificazioni e derivati docg doc dop igt Vino"], ["Analisi e certificazione degli aceti", "Vino, uva e cantina", "vino-uva-cantina", "Certificazioni e derivati aceto Vino"], ["Analisi delle fecce", "Vino, uva e cantina", "vino-uva-cantina", "Certificazioni e derivati sottoprodotti Vino"], ["Macroelementi e microelementi della foglia", "Vino, uva e cantina", "vino-uva-cantina", "Diagnostica fogliare foglie concimazione carenza Vigna e uva"], ["Mal d’esca, legno nero, virosi", "Vino, uva e cantina", "vino-uva-cantina", "Controlli fitosanitari malattie vite Vigna e uva"], ["Controlli microbiologici sulle uve", "Vino, uva e cantina", "vino-uva-cantina", "Controlli fitosanitari muffe Vigna e uva"], ["Test laccasi", "Vino, uva e cantina", "vino-uva-cantina", "Controlli fitosanitari botrite muffa Vigna e uva"], ["Maturità tecnologica", "Vino, uva e cantina", "vino-uva-cantina", "Qualità enologica dell’uva zuccheri acidità vendemmia maturazione Vigna e uva"], ["Maturità fenolica", "Vino, uva e cantina", "vino-uva-cantina", "Qualità enologica dell’uva polifenoli vendemmia maturazione Vigna e uva"], ["Maturità aromatica", "Vino, uva e cantina", "vino-uva-cantina", "Qualità enologica dell’uva aromi vendemmia maturazione Vigna e uva"], ["Cationi dell’uva: potassio, magnesio, calcio", "Vino, uva e cantina", "vino-uva-cantina", "Qualità enologica dell’uva  Vigna e uva"], ["Metalli pesanti nell’uva", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti nell’uva rame Vigna e uva"], ["Fitofarmaci nell’uva", "Vino, uva e cantina", "vino-uva-cantina", "Contaminanti nell’uva pesticidi residui Vigna e uva"], ["Controllo igienico e microbiologico di superfici e contenitori", "Vino, uva e cantina", "vino-uva-cantina", "Piani di controllo tamponi botti vasche barrique Cantina"], ["Contaminazioni ambientali da aloanisoli", "Vino, uva e cantina", "vino-uva-cantina", "Piani di controllo tca sentore tappo muffa aria Cantina"], ["TCA e aloanisoli su materiali e superfici adsorbenti", "Vino, uva e cantina", "vino-uva-cantina", "Piani di controllo sentore tappo filtri Cantina"], ["Natura dei depositi su supporti filtranti", "Vino, uva e cantina", "vino-uva-cantina", "Piani di controllo filtro intasamento sedimenti Cantina"], ["Ossigeno disciolto", "Vino, uva e cantina", "vino-uva-cantina", "Piani di controllo imbottigliamento ossidazione Cantina"], ["Valutazione della difettosità, analisi sensoriale dei tappi", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure sughero odore "], ["TCA e precursori", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure sentore tappo sughero muffa tricloroanisolo "], ["Controllo microbiologico dei tappi", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure sughero "], ["Cessioni: sostanze ossidanti, cloruri, tiosolfati, tannini", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure sughero "], ["Migrazione globale", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure moca contatto alimenti "], ["Proprietà fisiche: dimensioni, massa volumica, capillarità, ritorno elastico, forza di estrazione", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure sughero "], ["Permeabilità all’ossigeno (OTR)", "Tappi e bottiglie", "tappi-bottiglie", "Tappi e chiusure ossidazione "], ["Conicità dei colli e volumi di riempimento", "Tappi e bottiglie", "tappi-bottiglie", "Bottiglie vetro "], ["Controllo igienico delle bottiglie", "Tappi e bottiglie", "tappi-bottiglie", "Bottiglie vetro "], ["Controlli strutturati per colature e deviazioni sensoriali", "Tappi e bottiglie", "tappi-bottiglie", "Quando c’è un problema perde colatura tappo reclamo perizia "], ["Controllo qualità di lieviti e batteri", "Prodotti enologici", "prodotti-enologici", "Controlli di qualità starter "], ["Identificazione e titolo di prodotti enologici e ausiliari", "Prodotti enologici", "prodotti-enologici", "Controlli di qualità codex oiv "], ["Controllo chimico e microbiologico di prodotti enologici e ausiliari", "Prodotti enologici", "prodotti-enologici", "Controlli di qualità codex oiv tannini "], ["Composizione azotata, aminoacidi, glutatione", "Prodotti enologici", "prodotti-enologici", "Proprietà tecniche nutrienti "], ["Distillati e bevande spiritose", "Altre bevande", "altre-bevande", "Bevande grappa liquori alcolici "], ["Bevande alcoliche", "Altre bevande", "altre-bevande", "Bevande cocktail "], ["Birre", "Altre bevande", "altre-bevande", "Bevande birra malto "], ["Bevande analcoliche e succhi", "Altre bevande", "altre-bevande", "Bevande succo frutta "], ["Certificati per l’esportazione dell’olio", "Olio di oliva", "olio", "Certificazioni ufficiali export estero "], ["Certificati per la commercializzazione dell’olio", "Olio di oliva", "olio", "Certificazioni ufficiali  "], ["Analisi chimico-fisica per DOP e IGP", "Olio di oliva", "olio", "Certificazioni ufficiali extravergine disciplinare "], ["Qualità e conformità dell’olio", "Olio di oliva", "olio", "Analisi chimiche acidità perossidi extravergine "], ["Controlli tecnici su olive e sanse", "Olio di oliva", "olio", "Analisi chimiche resa frantoio "], ["Fitofarmaci nell’olio", "Olio di oliva", "olio", "Contaminanti pesticidi residui biologico "], ["Metalli pesanti nell’olio", "Olio di oliva", "olio", "Contaminanti  "], ["Filth test", "Olio di oliva", "olio", "Contaminanti impurità insetti "], ["Controlli microbiologici dell’olio", "Olio di oliva", "olio", "Contaminanti  "], ["Carica microbica, lieviti e muffe, coliformi, enterobatteri", "Prodotti alimentari", "alimenti", "Microbiologia igiene haccp "], ["Listeria e Salmonella", "Prodotti alimentari", "alimenti", "Microbiologia patogeni haccp "], ["Escherichia coli, stafilococchi, Bacillus cereus", "Prodotti alimentari", "alimenti", "Microbiologia patogeni haccp "], ["Clostridium perfringens e anaerobi solfito riduttori", "Prodotti alimentari", "alimenti", "Microbiologia patogeni haccp "], ["Composizione chimica e chimico-fisica", "Prodotti alimentari", "alimenti", "Composizione  "], ["Indicazioni nutrizionali", "Prodotti alimentari", "alimenti", "Composizione etichetta calorie tabella nutrizionale "], ["Metalli pesanti negli alimenti", "Prodotti alimentari", "alimenti", "Contaminanti piombo cadmio "], ["Micotossine", "Prodotti alimentari", "alimenti", "Contaminanti aflatossine "], ["Fitofarmaci negli alimenti", "Prodotti alimentari", "alimenti", "Contaminanti pesticidi residui "], ["Carica microbica delle superfici", "Tamponi igienici", "tamponi", "Superfici e ambienti di lavoro igiene haccp pulizia "], ["Lieviti e muffe, coliformi, enterobatteri sulle superfici", "Tamponi igienici", "tamponi", "Superfici e ambienti di lavoro igiene haccp "], ["Staphylococcus aureus, Escherichia coli, Bacillus cereus sulle superfici", "Tamponi igienici", "tamponi", "Superfici e ambienti di lavoro igiene haccp "], ["Listeria e Salmonella sulle superfici", "Tamponi igienici", "tamponi", "Superfici e ambienti di lavoro igiene haccp patogeni "], ["Tamponi su attrezzature di cantina", "Tamponi igienici", "tamponi", "Superfici e ambienti di lavoro igiene vasche botti "], ["Acque potabili", "Acqua", "acqua", "Consumo e processo potabilità pozzo rubinetto "], ["Acque di processo", "Acqua", "acqua", "Consumo e processo cantina lavaggi "], ["Legionella (acque e sedimenti)", "Acqua", "acqua", "Consumo e processo docce impianti hotel agriturismo "], ["Acque di balneazione naturali e artificiali", "Acqua", "acqua", "Balneazione, irrigazione, scarichi piscina mare lago "], ["Acque irrigue", "Acqua", "acqua", "Balneazione, irrigazione, scarichi irrigazione pozzo "], ["Acque di infiltrazione", "Acqua", "acqua", "Balneazione, irrigazione, scarichi  "], ["Acque reflue", "Acqua", "acqua", "Balneazione, irrigazione, scarichi scarico depuratore "], ["Tessitura", "Suolo", "suolo", "Analisi chimico-fisiche sabbia limo argilla nuovo vigneto impianto "], ["Fertilità di base", "Suolo", "suolo", "Analisi chimico-fisiche concimazione azoto sostanza organica nuovo vigneto impianto "], ["Elementi scambiabili", "Suolo", "suolo", "Analisi chimico-fisiche potassio calcio magnesio concimazione nuovo vigneto "], ["Microelementi", "Suolo", "suolo", "Analisi chimico-fisiche ferro boro zinco concimazione nuovo vigneto "], ["Ricerca dei nematodi", "Suolo", "suolo", "Analisi nematologiche virosi reimpianto nuovo vigneto "], ["Messa a punto di un’analisi specifica", "Analisi su misura", "su-misura", "Quando la prova non è in elenco ricerca metodo dedicato "], ["Supporto peritale su tappi e prodotti enologici", "Analisi su misura", "su-misura", "Quando la prova non è in elenco perizia reclamo contestazione "], ["Studi e prove per singole aziende", "Analisi su misura", "su-misura", "Quando la prova non è in elenco ricerca sviluppo "]];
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
    var G = ['Lu', 'Ma', 'Me', 'Gi', 'Ve', 'Sa'], Z = [["Chianti Classico", {"g": "Lu Me Ve", "t": "Lunedì, mercoledì e venerdì"}, {"g": "*", "s": 1}], ["Chianti Empolese", {"g": "Me", "t": "Mercoledì", "p": "Entro le 13:00 del giorno stesso", "o": 36}, {"g": "Me", "t": "Mercoledì", "p": "Entro le 13:00 del giorno stesso", "o": 36}], ["Chianti Rufina", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Montalcino", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Montecucco", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Bolgheri e Suvereto", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Maremma, nord di Grosseto", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Maremma, sud di Grosseto", {"g": "Lu Me", "t": "Lunedì e mercoledì", "p": "Entro le 13:00 del giorno stesso", "o": 36}, {"g": "*", "s": 1}], ["Setteponti e Valdarno superiore", {"g": "Ma Gi", "t": "Martedì e giovedì"}, {"g": "*", "s": 1}], ["Resto d'Italia, escluse Calabria e isole", {"g": "*", "f": 1, "o": 36}, {"g": "*", "f": 1, "o": 36}], ["Calabria e isole", {"g": "*", "f": 1, "o": 48}, {"g": "*", "f": 1, "o": 48}]], tutti = 'Lu Ma Me Gi Ve';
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
