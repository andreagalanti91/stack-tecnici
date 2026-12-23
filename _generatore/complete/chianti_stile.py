"""Grafica e comportamento del sito Chianti Salumi. Il motivo è la fascia dell'etichetta che attraversa la vaschetta."""
CSS = """
@font-face{font-family:'Hepta Slab';src:url(font/hepta-slab.woff2) format('woff2');font-weight:200 700;font-display:swap}
@font-face{font-family:'Sofia Sans';src:url(font/sofia-sans.woff2) format('woff2');font-weight:350 750;font-display:swap}
:root{--testo:'Sofia Sans','Segoe UI',sans-serif;--titoli:'Hepta Slab',Rockwell,serif;--ink:#2a1416;--vino:#7c1a2b;--fondo:#fff;--vasca:#e9ebeb;--grigio:#665556;--linea:#dcd3d3;--fuoco:#0b6fb8;--errore:#a3261b;--gut:clamp(18px,3.6vw,60px);--max:1640px;--v:clamp(72px,9vw,150px)}
body{font-size:clamp(18px,1.2vw,21px)}
h1,h2{font-weight:400;line-height:1.12;letter-spacing:-.025em}
h1{font-size:clamp(2.2rem,4.7vw,5.2rem)}h2{font-size:clamp(1.9rem,3.5vw,3.8rem)}
h3{font-weight:500;font-size:1.35em;line-height:1.2}
.lead{font-size:clamp(1.2rem,1.7vw,1.65rem);line-height:1.4;max-width:34em}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:10px 26px;background:var(--vino);color:#fff;border:1.5px solid var(--vino);font-weight:650;text-decoration:none;transition:background .2s,color .2s}
.btn:hover{background:var(--ink);border-color:var(--ink)}.btn.vuoto{background:none;color:var(--vino)}.btn.vuoto:hover{background:var(--vino);color:#fff;border-color:var(--vino)}
.btn.chiaro{background:#fff;color:var(--vino);border-color:#fff}.btn.chiaro:hover{background:#f3dcdf}.btn.vetro{background:none;color:#fff;border-color:#fff}.btn.vetro:hover{background:#fff;color:var(--vino)}
.az{display:flex;flex-wrap:wrap;gap:12px}
input:not([type=range]):not([type=radio]):not([type=checkbox]):not([type=color]),textarea,select{border:1.5px solid #94807f;border-radius:0;background:#fff}[aria-invalid=true]{border-color:var(--errore)!important}
/* Barra */
.nav{position:sticky;top:0;z-index:50;background:#fff;display:flex;align-items:center;gap:clamp(14px,2vw,36px);padding:12px max(var(--gut),calc((100vw - var(--max))/2));min-height:96px}
.nav .logo img{height:66px;width:auto}.nav nav{display:flex;gap:clamp(14px,1.9vw,34px);margin-left:auto}
.nav nav a,.nav>.lingua{text-decoration:none;font-weight:600;padding:12px 0;border-bottom:3px solid transparent;white-space:nowrap}.nav nav a:hover,.nav [aria-current]{border-color:var(--vino)}
.nav>.lingua{border:1.5px solid var(--vino);color:var(--vino);padding:9px 16px}.nav>.lingua:hover{background:var(--vino);color:#fff}
#menu{display:none}
@media(max-width:1100px){.nav{min-height:78px}.nav .logo img{height:52px}.nav nav{display:none}.nav>.lingua{margin-left:auto}.burger{display:grid;place-items:center;width:48px;height:48px}.burger .c,.aperta .burger .a{display:none}.aperta .burger .c{display:block}
#menu.open{display:flex;flex-direction:column;position:fixed;inset:78px 0 0;background:var(--vino);color:#fff;z-index:49;overflow:auto;padding:20px var(--gut) 48px}#menu a{padding:12px 0;font:400 1.75rem/1.15 var(--titoli);text-decoration:none;border-bottom:1px solid rgba(255,255,255,.25)}#menu [aria-current]{text-decoration:underline;text-decoration-thickness:2px}}
/* La fascia: l'etichetta sulla vaschetta */
.fascia{position:relative;display:flex;align-items:flex-end;min-height:min(96svh,1020px);padding-bottom:clamp(40px,8vh,110px);isolation:isolate;overflow:hidden}
.fascia>.vid,.fascia>.cop{position:absolute;inset:0;z-index:-1}.fascia>.vid{z-index:auto}.fascia .vid>button{bottom:auto;top:18px}
.prima{min-height:min(calc(100svh - 96px),980px)}.prima{padding:0 0 28px;overflow:visible}.prima .cop{bottom:104px}.prima .cop img{object-position:50% 72%}.prima .banda{grid-template-columns:1.75fr 1fr}.prima h1{font-size:clamp(2.1rem,3.55vw,4.1rem)}.prima .bt{background:#fff}.prima .bt,.prima .bs{padding-block:clamp(22px,2.2vw,38px)}
.banda{position:relative;z-index:2;display:grid;grid-template-columns:1.9fr 1fr;width:100%;margin-inline:max(clamp(0px,2.4vw,44px),calc((100vw - var(--max))/2 - 32px));box-shadow:0 14px 34px rgba(30,5,8,.35)}
.bt{background:rgba(255,255,255,.95);color:var(--vino);padding:clamp(26px,3vw,54px) clamp(22px,3vw,54px);display:flex;align-items:center}
.bs{background:var(--vino);color:#fff;padding:clamp(24px,2.6vw,46px) clamp(22px,2.4vw,42px);display:grid;gap:20px;align-content:center}
section:not(.fascia)+.fascia,.fascia+.fascia{margin-top:0}
/* Home */
.quattro,.tavola,.serv,.confronto,.fasi,.tempo,.misure,.leggi{padding:var(--v) 0}.quattro h2,.tavola h2,.serv h2,.confronto h2,.fasi h2,.tempo h2{margin-bottom:clamp(30px,4vw,64px)}
.quattro ul{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(12px,1.4vw,24px)}.quattro a{display:grid;gap:4px;text-decoration:none}.quattro b{font:500 1.45em/1.2 var(--titoli);margin-top:14px;color:var(--vino)}.quattro a:hover b{text-decoration:underline;text-decoration-thickness:2px}.quattro span:last-child{color:var(--grigio)}
.quattro .q{display:block;aspect-ratio:4/5;overflow:hidden;background:var(--vasca)}.quattro .q.tr{display:grid;place-items:center}.quattro .q.tr img{width:88%}.quattro .cop,.quattro .q img{height:100%}.quattro .q.tr img{height:auto}.quattro .ph img{transition:transform .5s}.quattro a:hover .ph img{transform:scale(1.03)}
.quattro li:nth-child(2) img{object-position:78% 50%}.quattro li:nth-child(4) img{object-position:26% 50%}
.prova{background:var(--vasca)}.prova .wrap{display:grid;grid-template-columns:1.35fr 1fr;gap:clamp(28px,6vw,110px);align-items:center;padding:clamp(48px,6vw,100px) 0}.tx{display:grid;gap:24px;justify-items:start;align-content:center}.tx p{max-width:34em}
.pv{position:relative;container-type:inline-size}.pv .eti{position:absolute;left:5.8%;width:88.4%;top:55.6%;height:24.4%;display:grid;grid-template-columns:1fr 31.9%;background:#fdfcfa;color:var(--vino);font-family:var(--titoli);align-items:center;text-align:center;box-shadow:0 .4cqw 1.4cqw rgba(0,0,0,.2)}.eti b{font-weight:500;font-size:6.4cqw}.eti i{font-style:normal;background:var(--vino);color:#fff;height:100%;display:grid;place-items:center;font-size:4cqw}
.misure .wrap{display:grid;grid-template-columns:1fr 1.6fr;gap:clamp(32px,6vw,110px);align-items:center}
.scala{display:grid;grid-template-columns:minmax(0,19fr) minmax(0,13fr) minmax(0,11.5fr);gap:clamp(12px,2.4vw,44px);align-items:end}.scala li{display:grid;gap:12px}.vs{display:block;aspect-ratio:var(--w)/var(--h);background:var(--vasca);border:clamp(5px,.8vw,12px) solid #d6d9d9;border-radius:clamp(10px,1.4vw,22px);position:relative}.vs i{position:absolute;left:-2%;right:-2%;top:56%;height:24%;background:linear-gradient(90deg,#fff 66%,var(--vino) 66%);box-shadow:0 3px 8px rgba(0,0,0,.14)}.scala b{font:500 clamp(1rem,1.7vw,1.7rem)/1.2 var(--titoli);white-space:nowrap}
.radici{display:grid;grid-template-columns:1fr 1fr;background:var(--vino);color:#fff;min-height:min(86svh,900px)}.radici .cop{position:relative}.radici .cop img{position:absolute;inset:0;object-position:45% 50%}.radici .tx{padding:var(--v) clamp(24px,5vw,90px)}.alto h1{font-size:clamp(2.2rem,4vw,4.4rem)}
.chiama{background:var(--ink);color:#fff;padding:var(--v) 0}.chiama .wrap{display:grid;grid-template-columns:1.6fr 1fr;gap:22px 6vw}.chiama h2{grid-row:1/3}
footer{background:var(--vino);color:#fff;padding:clamp(48px,5vw,84px) 0 32px}.chiama+footer{border-top:1px solid rgba(255,255,255,.2)}footer .wrap{display:grid;grid-template-columns:1fr 1.5fr 1fr;gap:40px}footer nav{columns:2}footer nav a{display:block;padding:6px 0;text-decoration:none}footer nav a:hover{text-decoration:underline}address{font-style:normal;line-height:1.7}.fine{grid-column:1/-1;font-size:16px;border-top:1px solid rgba(255,255,255,.35);padding-top:20px}
/* Pagine interne */
.tp{padding:clamp(48px,6vw,110px) 0 clamp(36px,4vw,64px)}.tp .wrap{display:grid;gap:20px}.tp h1{color:var(--vino)}
.salume{display:grid;grid-template-columns:1.4fr 1fr;min-height:min(80svh,820px);scroll-margin-top:96px}.salume.gira{grid-template-columns:1fr 1.4fr}.sm.tr img{max-width:min(100%,900px)}.salume.gira .sm{order:2}.sm{position:relative;background:var(--vasca)}.sm.tr{display:grid;place-items:center;padding:5%}.sm .cop{position:absolute;inset:0}.salume .tx{padding:clamp(40px,5vw,90px) clamp(24px,5vw,90px)}.salume h2{color:var(--vino)}.salume.gira .tx{background:#f7f3f3}.con{color:var(--grigio)}.con b{color:var(--ink)}
.gt{display:grid;gap:clamp(28px,3vw,48px) clamp(14px,1.6vw,28px)}.gt img{aspect-ratio:4/3;object-fit:cover;width:100%}figure{margin:0}figcaption{margin-top:14px;max-width:30em}.gt figure:first-child img{aspect-ratio:21/9}.gt{grid-template-columns:1fr 1fr}.gt figure:first-child{grid-column:1/-1}
.serv dl,.leggi dl,.sk dl{display:grid}.serv dl div,.leggi dl div,.sk dl div{display:grid;grid-template-columns:1fr 1.4fr;gap:8px 5vw;padding:clamp(18px,2vw,32px) 0;border-top:1px solid var(--linea)}dt{font:500 clamp(1.3rem,2vw,2.1rem)/1.2 var(--titoli);color:var(--vino)}dd{margin:0;font-size:1.1em;max-width:34em}
.confronto{background:var(--vasca)}.confronto .wrap>div{display:grid;grid-template-columns:1fr 1fr;gap:clamp(16px,3vw,56px);margin-bottom:36px}.confronto figcaption{font-weight:600}
.fasi ol{display:grid;grid-template-columns:repeat(4,1fr);gap:0;counter-reset:n}.fasi li{counter-increment:n;display:grid;gap:10px;align-content:start;padding:0 28px 0 0;border-top:14px solid var(--vino)}.fasi li:nth-child(even){border-color:var(--ink)}.fasi li:before{content:counter(n);font:300 3.4rem/1 var(--titoli);color:var(--vino);margin-top:20px}.fasi b{font:500 1.35em/1.2 var(--titoli)}
.vasch .wrap{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,2vw,36px)}.vasch figure{background:#c9ced0;padding:30px 20px 22px;display:flex;flex-direction:column;justify-content:space-between}.vasch b{font:500 1.6rem/1.2 var(--titoli)}
.conf{background:#f7f3f3;padding:var(--v) 0;scroll-margin-top:96px}.conf .wrap{display:grid;grid-template-columns:1.35fr 1fr;gap:36px clamp(28px,4vw,72px);align-items:start}.capo{grid-column:1/-1;display:grid;gap:12px}.tavolo{--c:#7c1a2b;position:sticky;top:120px}.tavolo svg{width:100%;height:auto;display:block}.tavolo text{font-family:'Hepta Slab',serif;font-weight:500}.st{display:none}[data-stile=chiara] .s-chiara,[data-stile=scura] .s-scura,[data-stile=paese] .s-paese{display:block}.tavolo .n{fill:var(--c)}.tavolo .p,[data-stile=scura] .n{fill:#fff}
form{display:grid;gap:22px}fieldset{border:0;padding:0;min-width:0}legend{font-weight:600;margin-bottom:8px;padding:0}.scelte{display:flex;flex-wrap:wrap;gap:8px}.scelte input,.tinte input{position:absolute;opacity:0}.scelte span{display:block;padding:11px 18px;border:1.5px solid #94807f;background:#fff;cursor:pointer}.scelte :checked+span{background:var(--vino);border-color:var(--vino);color:#fff}.tinte{display:flex;flex-wrap:wrap;gap:12px}.tinte span:not(.sr){display:block;width:48px;height:48px;cursor:pointer;border:4px solid #fff;box-shadow:0 0 0 1.5px var(--linea)}.tinte :checked+span{box-shadow:0 0 0 3px var(--ink)}.scelte :focus-visible+span,.tinte :focus-visible+span{outline:3px solid var(--fuoco);outline-offset:4px}.coppia{display:grid;grid-template-columns:1fr 1fr;gap:18px}form .btn{justify-self:start}.nota{color:var(--grigio);font-size:.92em}form>h2{font-size:clamp(1.6rem,2.4vw,2.5rem);color:var(--vino)}
.leggi{background:var(--vasca)}.leggi .wrap{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(28px,6vw,110px);align-items:center}.leggi h2{margin-bottom:28px}.leggi dl div{border-color:#c6caca;padding:16px 0}.leggi dt{font-size:1.2rem}.leggi dd{font-size:1em}
.doc{padding:var(--v) 0}.doc .wrap{display:grid;grid-template-columns:1fr 1fr;gap:28px 6vw;align-items:center}.doc .wrap>div{display:grid;gap:22px}
.tempo li{display:grid;grid-template-columns:minmax(0,1fr) 1.6fr;gap:10px 5vw;padding:clamp(28px,3.4vw,56px) 0;border-top:1px solid var(--linea)}.tempo .q{font:300 clamp(2rem,4.6vw,5rem)/1.05 var(--titoli);letter-spacing:-.03em;color:var(--vino)}.tempo p{margin-top:12px;font-size:1.1em;max-width:36em}
.cont{padding:10px 0 var(--v)}.cont .wrap{display:grid;grid-template-columns:1.4fr 1fr;gap:clamp(36px,7vw,130px);align-items:start}.rec{display:grid;gap:12px}.rec h2{font-size:1.3rem;font-weight:500;color:var(--vino);margin-top:18px}.gr a{font:400 clamp(1.5rem,2.4vw,2.5rem)/1.1 var(--titoli);text-decoration:none;letter-spacing:-.02em}.gr.pic a{font-size:clamp(1.1rem,1.5vw,1.5rem);text-decoration:underline;overflow-wrap:anywhere}
.largo img{width:100%;height:min(72svh,800px);object-fit:cover}
.sk{padding-bottom:var(--v)}.sk .wrap{display:grid;grid-template-columns:1.5fr 1fr;gap:clamp(28px,5vw,90px);align-items:start}.sk dl div{grid-template-columns:11em 1fr;padding:14px 0}.sk dt{font-size:1.1rem}.sk dd{font-size:1em}
@media(max-width:1100px){.fasi ol{grid-template-columns:1fr 1fr;gap:36px 0}.quattro ul{grid-template-columns:1fr 1fr}.banda{grid-template-columns:1.3fr 1fr}.prima{min-height:min(calc(100svh - 78px),900px)}}
@media(max-width:900px){.prova .wrap,.misure .wrap,.radici,.chiama .wrap,.salume,.conf .wrap,.leggi .wrap,.doc .wrap,.cont .wrap,.sk .wrap{grid-template-columns:minmax(0,1fr)}.chiama h2{grid-row:auto}.radici .cop{aspect-ratio:4/3}.salume,.salume.gira{min-height:0;grid-template-columns:minmax(0,1fr)}.salume.gira .sm{order:0}.sm.ph{aspect-ratio:16/10}.sk .lv{order:-1}.tavolo{top:78px;z-index:5;background:#f7f3f3;margin-inline:calc(var(--gut)*-1);padding:10px var(--gut)}.tavolo svg{max-height:42svh}footer .wrap{grid-template-columns:1fr 1fr}footer .wrap>div{grid-column:1/-1}}
@media(max-width:700px){.scala b{white-space:normal}.banda{grid-template-columns:1fr;margin-inline:0}.fascia{padding-bottom:0;min-height:88svh}.prima{min-height:0;padding:0;display:block}.prima .cop{position:relative;inset:auto;height:max(230px,calc(100svh - 500px))}.prima .banda{grid-template-columns:1fr}.confronto .wrap>div,.gt,.fasi ol,.coppia,footer .wrap{grid-template-columns:1fr}.gt figure:first-child img{aspect-ratio:4/3}.serv dl div,.tempo li{grid-template-columns:1fr}.vasch .wrap{grid-template-columns:1fr}.vasch figure{padding:20px 24px 16px}.sk dl div{grid-template-columns:1fr;gap:2px}.quattro ul{gap:26px 12px}.quattro b{font-size:1.15em}.nav>.lingua{padding:7px 12px}}
@media(max-height:560px) and (min-width:701px){.nav{position:static}.fascia{min-height:360px}.prima{display:block;min-height:0}.prima .cop{position:relative;inset:auto;height:210px}.prima .banda{margin-top:-24px;width:auto}.tavolo{position:static}.tavolo svg{max-height:none}}
@page{margin:13mm}
@media print{.nav,#menu,footer nav,.no,.skip,[class*=moto]{display:none!important}body{font-size:11pt}.tp{padding:0 0 12px}.sk .wrap{grid-template-columns:1.7fr 1fr}.sk .lv{order:0}footer{display:none}.sk dl div{padding:8px 0}}
"""

JS_SITO = r"""
  var en = d.documentElement.lang === 'en';
  var st = $('[data-stampa]'); if (st) st.addEventListener('click', function () { print(); });

  /* Etichetta sulla vaschetta */
  var et = $('[data-etichetta]');
  if (et) {
    var tav = $('[data-tavolo]'), scelto = function (n) { return $('input[name="' + n + '"]:checked', et); };
    var metti = function (cls, t) {
      var e = $('.' + cls, tav), c = +e.dataset.corpo; e.textContent = t; e.setAttribute('font-size', c);
      var w = e.getComputedTextLength(); if (w > +e.dataset.largo) e.setAttribute('font-size', (c * e.dataset.largo / w).toFixed(1));
    };
    var immagine = $('image[data-salume]', tav), base = immagine.getAttribute('href').replace(/[^/]+$/, '');
    var mostra = function () {
      tav.style.setProperty('--c', scelto('colore').value); tav.dataset.stile = scelto('stile').value;
      metti('n', $('#e-nome').value.trim() || (en ? 'Your brand' : 'Il tuo marchio')); metti('p', $('#e-prodotto').value);
      immagine.setAttribute('href', base + ($('#e-prodotto').value === 'Prosciutto' ? 'vaschetta-prosciutto' : 'vaschetta-salame') + '.webp');
    };
    et.addEventListener('input', mostra); et.addEventListener('change', mostra); mostra();
    if (d.fonts) d.fonts.ready.then(mostra);
    window.testoEtichetta = function () {
      var c = scelto('colore');
      return (en ? 'Style: ' : 'Stile: ') + scelto('stile').nextElementSibling.textContent + '\n' + (en ? 'Colour: ' : 'Colore: ') + c.dataset.nome + ' (' + c.value + ')\n' + (en ? 'Tray: ' : 'Vaschetta: ') + scelto('vaschetta').value;
    };
  }

  /* Richiesta: il salume scelto nella pagina prodotti arriva già segnato */
  var ri = $('[data-richiesta]');
  if (ri) {
    var p = new URLSearchParams(location.search).get('p');
    $$('input[name="salumi"]', ri).forEach(function (c) { if (c.dataset.p === p) c.checked = true; });
    window.testoSalumi = function () {
      var s = $$('input[name="salumi"]:checked', ri).map(function (c) { return c.value; });
      return (en ? 'Products: ' : 'Salumi: ') + (s.length ? s.join(', ') : en ? 'to be decided' : 'da decidere');
    };
  }
"""
