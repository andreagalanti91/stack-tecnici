"""Grafica e comportamento del sito Olio Cerrini. I colori di fondo dei prodotti vengono dalle latte e dalle etichette vere."""
CSS = """
@font-face{font-family:Ysabeau;src:url(font/ysabeau.woff2) format('woff2');font-weight:1 1000;font-display:swap}
@font-face{font-family:'Ysabeau Office';src:url(font/ysabeau-office.woff2) format('woff2');font-weight:1 1000;font-display:swap}
:root{--testo:'Ysabeau Office',Candara,'Gill Sans',sans-serif;--titoli:Ysabeau,Candara,'Gill Sans',sans-serif;--ink:#17251c;--verde:#14432b;--fondo:#fff;--grigio:#51604f;--linea:#cfd8cc;--fuoco:#b26b00;--errore:#a3261b;--gut:clamp(18px,4vw,64px);--max:1560px;--v:clamp(72px,9vw,150px)}
body{font-size:clamp(18px,1.15vw,21px);font-weight:450}
h1,h2{font-weight:330;line-height:1.02;letter-spacing:-.02em}
h1{font-size:clamp(2.7rem,6.4vw,7rem)}
h2{font-size:clamp(2.1rem,4.2vw,4.4rem)}
h3{font-weight:600;font-size:1.25em;line-height:1.15}
.lead{font-size:clamp(1.2rem,1.7vw,1.7rem);line-height:1.4;max-width:36em}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:10px 26px;background:var(--verde);color:#fff;border:1.5px solid var(--verde);border-radius:28px;font-weight:650;text-decoration:none;text-align:center;transition:background .2s,color .2s}
.btn:hover{background:#0d2e1d}.btn.vuoto{background:none;color:var(--verde)}.btn.vuoto:hover{background:var(--verde);color:#fff}
.btn.chiaro{background:#fff;color:var(--verde);border-color:#fff}.btn.chiaro:hover{background:#e6eed9}
.btn.vetro{background:rgba(0,0,0,.25);color:#fff;border-color:#fff}.btn.vetro:hover{background:#fff;color:var(--verde)}
.az{display:flex;flex-wrap:wrap;gap:12px}
input:not([type=range]):not([type=radio]):not([type=checkbox]):not([type=color]),textarea,select{border:1.5px solid #7d8c7b;border-radius:6px;background:#fff}
[aria-invalid=true]{border-color:var(--errore)!important}
/* Barra */
.nav{position:sticky;top:0;z-index:50;background:#fff;display:flex;align-items:center;gap:clamp(14px,1.8vw,32px);padding:10px max(var(--gut),calc((100vw - var(--max))/2));min-height:92px}
.nav .logo img{height:72px;width:auto}
.nav nav{display:flex;align-items:center;gap:clamp(14px,1.7vw,30px);margin-left:auto}
.nav nav>a,.nav summary{text-decoration:none;font-weight:600;padding:12px 0;white-space:nowrap;cursor:pointer;list-style:none;display:flex;align-items:center;gap:4px;border-bottom:2px solid transparent}
.nav summary::-webkit-details-marker{display:none}.nav summary .i{width:18px;height:18px;transition:transform .2s}.nav details[open] summary .i{transform:rotate(180deg)}
.nav nav>a:hover,.nav summary:hover,.nav [aria-current]{border-color:var(--verde)}
.tendina{position:absolute;left:0;right:0;top:100%;background:#fff;padding:14px 0 40px;box-shadow:0 30px 40px -20px rgba(20,40,25,.25)}
.tendina .wrap{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.tendina a{background:var(--t);padding:22px 20px 20px;min-height:150px;display:flex;flex-direction:column;justify-content:space-between;text-decoration:none;border-radius:4px}
.tendina a b{font:500 1.5rem/1.05 var(--titoli)}.tendina a:hover b{text-decoration:underline;text-decoration-thickness:1px}
.tendina .tutti{grid-column:1/-1;background:none;min-height:0;padding:12px 0 0;text-decoration:underline;font-weight:600}
.lista{display:flex;align-items:center;gap:8px;text-decoration:none;font-weight:650;border:1.5px solid var(--verde);border-radius:26px;padding:8px 10px 8px 18px;min-height:48px;white-space:nowrap}
.n{min-width:30px;height:30px;border-radius:15px;background:var(--verde);color:#fff;display:inline-grid;place-items:center;font-size:.85em;padding:0 8px}
.lista.su .n{animation:su .5s}@keyframes su{40%{transform:scale(1.4)}}
.lingua{font-weight:600;text-decoration:none;padding:12px 0}.lingua:hover{text-decoration:underline}.lista.it{padding-inline:20px}.nav nav+.lista.it{margin-left:0}.en .cont{padding-top:var(--v)}
#menu{display:none}
@media(max-width:1100px){.lingua{display:none}.nav{min-height:76px}.nav nav+.lista.it{margin-left:auto}.nav .logo img{height:56px}.nav nav{display:none}.lista{margin-left:auto}.burger{display:grid;place-items:center;width:48px;height:48px}.burger .c,.aperta .burger .a{display:none}.aperta .burger .c{display:block}
#menu.open{display:flex;flex-direction:column;position:fixed;inset:76px 0 0;background:#fff;z-index:49;overflow:auto;padding:16px var(--gut) 48px}
#menu a{padding:10px 0;font:400 1.9rem/1.15 var(--titoli);text-decoration:none}#menu .sotto{display:grid;padding:0 0 12px 18px;border-left:2px solid var(--linea);margin-bottom:8px}#menu .sotto a{font:500 1.15rem/1.2 var(--testo)}#menu .tel{font-feature-settings:'lnum';color:var(--verde);font-weight:600}}
@media(max-width:420px){.lista{font-size:0;gap:0;padding:8px 10px 8px 10px}.lista.it{display:none}.en .burger{margin-left:auto}.lista:before{content:'Richiesta';font-size:16px;margin-right:8px}.lista .n{font-size:15px}}
/* Aperture */
.apre{position:relative;min-height:min(calc(100svh - 92px),1000px);display:flex;align-items:flex-end;color:#fff;isolation:isolate;background:#1a2414}
.apre>.vid,.apre>.fondo{position:absolute;inset:0;z-index:-2}.apre>.fondo img{width:100%;height:100%;object-fit:cover}
.apre:before,.film:before{content:'';position:absolute;inset:0;z-index:-1;background:linear-gradient(to top,rgba(8,18,8,.82),rgba(8,18,8,.35) 50%,rgba(8,18,8,.05) 80%);pointer-events:none}
.apre .wrap{display:grid;grid-template-columns:1.7fr 1fr;gap:24px 6vw;align-items:end;padding:140px 0 clamp(36px,5vw,72px)}
.apre h1{font-weight:360}.sotto-h{display:grid;gap:22px;font-size:1.12em;padding-right:40px}
.bassa{min-height:min(72svh,760px)}
.apre>.vid>button,.film>.vid>button{z-index:4}
.apre>.vid,.film>.vid{overflow:visible}.apre>.vid>button{bottom:auto;top:18px}.film>.vid>button{bottom:auto;top:18px}
.apre>.vid{z-index:auto}.apre>.vid video{position:absolute;inset:0}.apre:before{z-index:1}.apre>.wrap{position:relative;z-index:2}
.film{position:relative;min-height:min(92svh,980px);display:flex;align-items:flex-end;color:#fff;isolation:isolate}
.film>.vid{position:absolute;inset:0}.film>.vid video{position:absolute;inset:0}.film:before{z-index:1}.film>.wrap{position:relative;z-index:2;display:grid;grid-template-columns:1.4fr 1fr;gap:24px 6vw;align-items:end;padding:160px 0 clamp(40px,5vw,80px)}
.film .wrap>div{display:grid;gap:22px}.alta{min-height:min(80svh,820px)}
/* Prodotti */
.griglia{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(28px,3vw,52px) clamp(12px,1.4vw,24px)}
.pro a{display:grid;text-decoration:none;gap:2px}
.pf{display:block;background:var(--t);border-radius:4px;overflow:hidden}
.pf img{mix-blend-mode:multiply;width:100%;aspect-ratio:1;object-fit:contain;padding:9%}
.pro .pf{margin-bottom:12px}.pro .pf img{transition:transform .35s}.pro a:hover .pf img{transform:scale(1.04)}.pro a:hover h3{text-decoration:underline;text-decoration-thickness:1px}
.pt{color:var(--grigio);line-height:1.35}.pm{font-weight:600;margin-top:4px}
.trova{padding:var(--v) 0}.frase p{font:330 clamp(1.9rem,4.6vw,4.8rem)/1.5 var(--titoli);letter-spacing:-.02em}
.frase select{appearance:none;width:auto;max-width:100%;min-height:0;border:0!important;border-bottom:2px solid var(--verde)!important;border-radius:0!important;padding:0 1.1em .08em 0!important;field-sizing:content;color:var(--verde);font:inherit;letter-spacing:inherit;line-height:1.5;cursor:pointer;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2314432b' stroke-width='1.6'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E") right .05em center/.8em no-repeat!important}
.esito{margin:26px 0 30px;color:var(--grigio)}
.capo{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:14px 40px;margin-bottom:clamp(28px,3.4vw,54px)}.capo p{max-width:30em;color:var(--grigio)}.capo a{font-weight:600}
.gamma{padding-bottom:var(--v)}
.tegole{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:auto auto;gap:clamp(10px,1vw,18px)}
.teg{position:relative;background:var(--t,#0f2417);border-radius:4px;overflow:hidden;text-decoration:none;display:flex;flex-direction:column;justify-content:space-between}
.teg .tt{padding:22px;display:grid;gap:4px;line-height:1.3}.teg b{font:450 clamp(1.4rem,1.8vw,2rem)/1.05 var(--titoli)}.teg:hover b{text-decoration:underline;text-decoration-thickness:1px}
.teg .pf{background:none}.teg.grande{grid-column:span 2;grid-row:span 2;color:#fff}.teg.grande .cop{position:absolute;inset:0}.teg.grande .cop img{object-position:80% 50%}.teg.grande .cop:after{content:'';position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.75),transparent 45%)}.teg.grande .tt{margin-top:auto;position:relative}.teg.grande b{font-size:clamp(2rem,3.4vw,3.6rem)}
.due{padding:var(--v) 0}.due .wrap,.tua .wrap,.storia .wrap{display:grid;grid-template-columns:1fr 1.35fr;gap:clamp(32px,6vw,110px);align-items:center}
.tx{display:grid;gap:24px;justify-items:start}.tx p{max-width:34em}
.md .vid{aspect-ratio:4/3;border-radius:4px}
.lit{display:flex;gap:clamp(14px,2vw,34px);flex-wrap:wrap}.lit li{display:grid}.lit b{font:300 clamp(3rem,5.4vw,5.6rem)/.95 var(--titoli);font-feature-settings:'lnum'}
.tua{background:#e6e4de;padding:0}.tua .wrap{grid-template-columns:1.2fr 1fr}.scaffale{display:grid;grid-template-columns:repeat(3,1fr);align-self:stretch;margin-left:calc(var(--gut)*-1)}.scaffale span{background:var(--t);display:flex;align-items:end;min-height:clamp(320px,38vw,620px)}.scaffale img{mix-blend-mode:multiply;width:100%;object-fit:contain;transform:scale(1.06);transform-origin:50% 90%}.scaffale span{overflow:hidden}.tua .tx{padding:60px 0}
.storia{padding:var(--v) 0}.storia .wrap{grid-template-columns:minmax(0,.75fr) 1.25fr}.storia figure img{width:100%;border-radius:4px}.storia .tx{font-size:1.15em}.lunga h2:not(:first-child){margin-top:24px}
.chiama{background:var(--verde);color:#fff;padding:var(--v) 0}.chiama .wrap{display:grid;grid-template-columns:1.5fr 1fr;gap:28px 6vw;align-items:end}.chiama .wrap>div{display:grid;gap:22px}.chiama .btn{background:#fff;color:var(--verde);border-color:#fff}.chiama .btn.vuoto{background:none;color:#fff}.chiama .btn:hover{background:#dfe9cb;color:var(--verde)}
footer{padding:clamp(48px,6vw,96px) 0 36px}footer .wrap{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr;gap:40px}footer h2{font:650 1em/1.3 var(--testo);letter-spacing:0;margin-bottom:10px}footer .pa img{width:150px;margin-bottom:18px}footer nav a{display:block;padding:5px 0;text-decoration:none}footer nav a:hover{text-decoration:underline}address{font-style:normal;line-height:1.7}.fine{grid-column:1/-1;border-top:1px solid var(--linea);padding-top:22px;font-size:16px;color:var(--grigio)}
/* Catalogo */
.tp{padding:clamp(48px,6vw,110px) 0 clamp(32px,4vw,64px)}.tp .wrap{display:grid;gap:22px}
.filtri{position:sticky;top:92px;z-index:20;background:#fff;border-block:1px solid var(--linea);padding:12px 0}.filtri .wrap{display:grid;grid-template-columns:1.8fr repeat(3,1fr) 8em;gap:10px;align-items:center}.filtri p{text-align:right;font-weight:600}.cerca{position:relative}.cerca .i{position:absolute;left:12px;top:13px;pointer-events:none}.cerca input{padding-left:46px!important}
.linea{padding:clamp(44px,5vw,84px) 0;scroll-margin-top:150px}.vuoto-esito{padding:var(--v) 0}.vuoto-esito .wrap{display:grid;gap:20px}
/* Scheda */
.sch{display:grid;grid-template-columns:1fr 1fr;align-items:start}.quadro{background:var(--t);position:sticky;top:92px;height:calc(100svh - 92px);min-height:520px;display:grid;place-items:center;overflow:hidden}.quadro img{mix-blend-mode:multiply;max-height:88%;width:88%;object-fit:contain}
.dt{padding:clamp(28px,4vw,72px) var(--gut) clamp(48px,6vw,100px) clamp(24px,5vw,90px);display:grid;gap:18px;max-width:960px}.dt h1{font-size:clamp(2.5rem,4.6vw,5rem)}.dt h2{font-size:clamp(1.5rem,2vw,2.1rem);font-weight:420;margin-top:22px}.bric{color:var(--grigio)}.tipo{font-weight:600;font-size:1.1em}
.dati{border-top:1px solid var(--linea)}.dati div{display:grid;grid-template-columns:8em 1fr;gap:16px;padding:12px 0;border-bottom:1px solid var(--linea)}dt{font-weight:650}.dati dd{margin:0}
.usi{display:flex;flex-wrap:wrap;gap:8px}.usi li{background:var(--t);padding:8px 16px;border-radius:20px}
table{border-collapse:collapse;width:100%;text-align:left}th,td{padding:13px 14px 13px 0;border-bottom:1px solid var(--linea);vertical-align:middle}thead th{font-weight:500;color:var(--grigio);font-size:.9em}tbody th{font-weight:650}.cod{color:var(--grigio)}.formati td:last-child{padding-right:0;text-align:right}
.agg{min-height:44px;padding:6px 18px;border:1.5px solid var(--verde);border-radius:22px;color:var(--verde);font-weight:650;transition:background .2s,color .2s}.agg:hover,.agg.fatto{background:var(--verde);color:#fff}
.altri{padding:var(--v) 0;border-top:1px solid var(--linea)}.altri h2{margin-bottom:36px}
/* Ristorazione */
.calcola{background:#f8e788;padding:clamp(48px,5vw,90px) 0}.calcola .wrap{display:grid;grid-template-columns:1fr 1.3fr;gap:32px 6vw;align-items:end}.calcola form{display:grid;grid-template-columns:1.7fr 1fr;gap:16px}.calcola output{grid-column:1/-1;font:400 clamp(1.5rem,2.4vw,2.5rem)/1.15 var(--titoli);min-height:2.3em;display:block}.calcola .btn{justify-self:start}.calcola .stato{grid-column:1/-1}
.taglie{padding:var(--v) 0}.taglia{display:grid;grid-template-columns:minmax(200px,.6fr) 2fr;gap:20px 5vw;padding:44px 0;border-top:1px solid var(--ink)}.taglia h2{font-size:2rem}.taglia h2 b{font-weight:260;font-size:clamp(5rem,10vw,11rem);line-height:.8;display:block;font-feature-settings:'lnum'}.taglia p{margin-bottom:18px;font-size:1.15em}
.taglia ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));column-gap:36px}.taglia li{display:flex;align-items:center;gap:14px;border-top:1px solid var(--linea);padding:10px 0}.taglia li a{display:flex;align-items:center;gap:14px;flex:1;text-decoration:none;min-width:0;line-height:1.25}.taglia li a>span:last-child{display:grid}.taglia li a>span span{color:var(--grigio)}.taglia .pf{width:72px;flex:none}.taglia .pf img{padding:4px}
.fritto{padding:0 0 var(--v)}.fritto h2{margin-bottom:30px}.fritto td,.fritto th{padding-block:18px}
/* Etichetta */
.conf{padding-bottom:var(--v)}.conf .wrap{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(24px,4vw,72px);align-items:start}.vetrina{--c:#14432b;position:sticky;top:112px;background:color-mix(in srgb,var(--c) 16%,#f1f3ee);border-radius:4px;display:grid;place-items:center;height:min(calc(100svh - 140px),900px);transition:background .3s}.vetrina svg{height:94%;max-width:92%}.vetrina text{font-family:Ysabeau,sans-serif;font-weight:500;fill:var(--ink)}.vetrina .e-riga{font-weight:450}.vetrina .e-tipo,.vetrina .e-mis{font-weight:550}.stile{display:none}.vetrina[data-stile=cornice] .s-cornice,.vetrina[data-stile=fascia] .s-fascia,.vetrina[data-stile=piena] .s-piena{display:block}.vetrina[data-stile=piena] text{fill:#fff}
form{display:grid;gap:20px}fieldset{border:0;padding:0;min-width:0}legend{font-weight:600;margin-bottom:8px;padding:0}.scelte{display:flex;flex-wrap:wrap;gap:8px}.scelte input,.tinte input{position:absolute;opacity:0}.scelte span{display:block;padding:11px 20px;border:1.5px solid #7d8c7b;border-radius:25px;cursor:pointer}.scelte :checked+span{background:var(--verde);color:#fff;border-color:var(--verde)}.tinte{display:flex;gap:12px;flex-wrap:wrap}.tinte span:not(.sr){display:block;width:48px;height:48px;border-radius:50%;cursor:pointer;border:4px solid #fff;box-shadow:0 0 0 1.5px var(--linea)}.tinte :checked+span{box-shadow:0 0 0 3px var(--ink)}.scelte :focus-visible+span,.tinte :focus-visible+span{outline:3px solid var(--fuoco);outline-offset:4px}
.coppia{display:grid;grid-template-columns:1fr 1fr;gap:16px}form .btn{justify-self:start}
.note3{background:#eef2e6;padding:var(--v) 0}.note3 h2{margin-bottom:36px}.note3 ol,.passi ol{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;counter-reset:n;margin-bottom:36px}.note3 li,.passi li{counter-increment:n;border-top:2px solid var(--verde);padding-top:16px;display:grid;gap:8px;align-content:start}.note3 li:before,.passi li:before{content:counter(n);font:300 3rem/1 var(--titoli);color:var(--verde);font-feature-settings:'lnum'}.note3 b,.passi b{font-size:1.2em;font-weight:650}.note3 .wrap>p{max-width:46em;color:var(--grigio)}
.passi{padding:0 0 var(--v)}.passi h2{margin-bottom:40px}.passi ol{grid-template-columns:repeat(5,1fr);gap:22px;margin:0}
.doppio{display:grid;grid-template-columns:1fr 1fr;gap:8px}.doppio .vid{aspect-ratio:4/3}.marchi{padding:var(--v) 0}.marchi h2{margin-bottom:36px}
/* Guida */
.largo .vid,.largo img{width:100%;height:min(72svh,820px);object-fit:cover}
.guida{display:grid;grid-template-columns:260px minmax(0,1fr);gap:clamp(28px,6vw,110px);padding:var(--v) 0}.guida>nav{position:sticky;top:130px;align-self:start;display:grid}.guida>nav a{padding:9px 0;text-decoration:none;border-bottom:1px solid var(--linea)}.guida>nav a:hover{text-decoration:underline}.testo{display:grid;gap:var(--v)}.testo section{display:grid;gap:26px}.testo p{max-width:40em;font-size:1.12em}.testo dl div{display:grid;grid-template-columns:1fr 2fr;gap:8px 32px;padding:20px 0;border-top:1px solid var(--linea)}.testo dt{font-size:1.15em}.testo dd{margin:0;max-width:36em}
.conimg{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}.conimg img{border-radius:4px;aspect-ratio:4/5;object-fit:cover}.num{counter-reset:n;display:grid;gap:20px;font-size:1.12em}.num li{counter-increment:n;display:grid;grid-template-columns:2em 1fr}.num li:before{content:counter(n);font:300 1.8em/1 var(--titoli);color:var(--verde);font-feature-settings:'lnum'}
.quale a{display:inline-block;background:var(--t);padding:8px 16px;border-radius:20px;margin:4px 6px 4px 0;text-decoration:none}.quale a:hover{text-decoration:underline}.quale th{width:32%}
/* Contatti, richiesta, inglese */
.cont,.ric{padding:clamp(20px,3vw,50px) 0 var(--v)}.cont .wrap,.ric .wrap{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(36px,6vw,110px);align-items:start}.rec h2{font-size:1.3rem;font-weight:600;letter-spacing:0;margin:26px 0 6px}.rec h2:first-child{margin-top:0}.rec .gr a{font:330 clamp(2.2rem,4vw,4rem)/1 var(--titoli);text-decoration:none;font-feature-settings:'lnum'}.rec dl div{display:grid;grid-template-columns:10em 1fr;padding:6px 0}.rec dt{font-weight:450;color:var(--grigio)}.rec dd{margin:0;overflow-wrap:anywhere}.rec p .btn{margin-top:18px}form>h2{font-size:clamp(1.7rem,2.4vw,2.5rem)}
.ric .wrap{grid-template-columns:1.5fr 1fr}.riga{display:grid;grid-template-columns:76px 1fr auto auto;gap:18px;align-items:center;border-bottom:1px solid var(--linea);padding:12px 0}.riga .pf img{padding:4px}.riga div:nth-child(2){display:grid;line-height:1.3}.riga a{font-weight:650;text-decoration:none}.riga small{font-size:.9em;color:var(--grigio)}.qta{display:flex;align-items:center;border:1.5px solid #7d8c7b;border-radius:24px}.qta button{width:44px;height:46px;display:grid;place-items:center}.qta input{width:56px!important;border:0!important;padding:0!important;text-align:center;min-height:44px!important;background:none!important;-moz-appearance:textfield}.qta input::-webkit-inner-spin-button{appearance:none}.togli{text-decoration:underline;min-height:44px}
.tot{display:flex;flex-wrap:wrap;gap:8px 40px;padding:24px 0;font:400 1.6rem/1.2 var(--titoli)}[data-lista-vuota]{display:grid;gap:16px}
.en-t{padding:var(--v) 0 0}.en-t .wrap{display:grid;gap:26px}.en-g{padding:var(--v) 0}.en-l{display:grid;grid-template-columns:1fr 2fr;gap:20px 5vw;padding:40px 0;border-top:12px solid var(--t)}.en-l h2{font-size:clamp(1.8rem,2.8vw,3rem)}
@media(max-width:1100px){.filtri{top:76px}.filtri .wrap{grid-template-columns:1fr 1fr 1fr}.cerca,.filtri p{grid-column:1/-1}.griglia{grid-template-columns:repeat(3,1fr)}.tegole{grid-template-columns:1fr 1fr}.teg.grande{min-height:56vw}.passi ol{grid-template-columns:1fr 1fr}footer .wrap{grid-template-columns:1fr 1fr}.apre{min-height:min(calc(100svh - 76px),900px)}.quadro{top:76px;height:70svh}}
@media(max-width:940px){.sch{grid-template-columns:minmax(0,1fr)}.quadro{position:static;height:auto;aspect-ratio:1;max-height:80svh;width:100%;min-height:0}.dt{padding-inline:var(--gut)}}
@media(max-width:800px){.apre .wrap,.film>.wrap,.due .wrap,.tua .wrap,.storia .wrap,.chiama .wrap,.calcola .wrap,.taglia,.conf .wrap,.cont .wrap,.ric .wrap,.guida,.conimg,.sch,.en-l{grid-template-columns:minmax(0,1fr)}.sotto-h{padding:0}.griglia{grid-template-columns:1fr 1fr}.quadro{position:static;height:auto;aspect-ratio:1;min-height:0}.dt{padding-inline:var(--gut)}.filtri{position:static}.note3 ol{grid-template-columns:1fr}.scaffale{margin-inline:calc(var(--gut)*-1);min-height:0}.scaffale span{min-height:220px}.tua .tx{padding:8px 0 60px}.vetrina{position:sticky;top:76px;height:46svh;z-index:5;margin-inline:calc(var(--gut)*-1);border-radius:0}.guida>nav{position:static}.storia figure{max-width:420px}.rec dl div{grid-template-columns:1fr}.testo dl div{grid-template-columns:1fr}.bassa{min-height:70svh}}
@media(max-width:560px){.tegole{grid-template-columns:1fr 1fr}.teg.grande{min-height:110vw}.teg .tt{padding:14px}.coppia,.calcola form,.doppio,footer .wrap,.passi ol{grid-template-columns:1fr}.filtri .wrap{grid-template-columns:1fr 1fr}.filtri .field:nth-child(4){grid-column:1/-1}.filtri p{text-align:left}
.formati thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.formati tr{display:grid;grid-template-columns:1fr auto;border-bottom:1px solid var(--linea);padding:12px 0}.formati th,.formati td{border:0;padding:0}.formati .cod:before{content:'Cod. '}.formati .ag{grid-column:2;grid-row:1/4;align-self:center}.formati td:nth-child(2){grid-row:2}.formati td:nth-child(3){grid-row:3}.formati td.cod{grid-row:4}
.fritto thead,.en-l thead{display:none}.fritto tr,.en-l tr{display:grid;border-bottom:1px solid var(--linea);padding:14px 0}.fritto th,.fritto td,.en-l th,.en-l td{border:0;padding:2px 0}.riga{grid-template-columns:64px 1fr}.riga .qta,.riga .togli{grid-row:2}.riga .qta{grid-column:1/3;justify-self:start}.riga .togli{grid-column:2;justify-self:end}.quale tr{display:block;border-bottom:1px solid var(--linea);padding:12px 0}.quale th,.quale td{display:block;border:0;padding:4px 0;width:auto}.dati div{grid-template-columns:6.5em 1fr}}
@media(max-height:560px) and (min-width:561px){.apre,.film,.bassa{min-height:0}.apre .wrap{padding:84px 0 28px;grid-template-columns:1.2fr 1fr}.film>.wrap{padding:110px 0 32px;grid-template-columns:1.2fr 1fr}.apre h1{font-size:2.4rem}.sotto-h{gap:14px;font-size:1em;padding-right:0}.apre:before{background:rgba(8,18,8,.5)}.filtri{position:static}.vetrina{position:static;height:auto;aspect-ratio:3/2}.nav{position:static}#menu.open{inset:76px 0 0}}
@page{margin:13mm}
@media print{.nav,#menu,footer nav,.altri,.az,.ag,.vid button,.formati thead th:last-child,.skip,.muovi,[class*=moto]{display:none!important}.sch{grid-template-columns:1fr 1.6fr}.quadro{position:static;height:auto;print-color-adjust:exact;-webkit-print-color-adjust:exact}.quadro img{max-height:none}body{font-size:11pt}.dt{padding:0 0 0 24px;gap:8px}.dt h1{font-size:26pt}.dt h2{font-size:14pt;margin-top:8px}footer{padding:16px 0 0}footer .wrap{display:block}footer .pa,footer h2,.fine{display:none}address{border-top:1px solid #999;padding-top:8px;line-height:1.4}address br:not(:first-of-type){display:none}address a{text-decoration:none;margin-right:14px}th,td{padding:6px 10px 6px 0}.dati div{padding:6px 0}.formati th,.formati td{white-space:nowrap}main{min-height:0}}
"""

JS_SITO = r"""
  /* Richiesta di offerta: resta nel browser di chi visita */
  var D = /*DATI*/{}, CHIAVE = 'cerrini-richiesta', R = {};
  try { R = JSON.parse(localStorage.getItem(CHIAVE)) || {}; } catch (e) { R = {}; }
  Object.keys(R).forEach(function (k) { if (!D[k] || !(R[k] > 0)) delete R[k]; });
  var base = (($('script[src$="sito.js"]') || {}).getAttribute ? $('script[src$="sito.js"]').getAttribute('src').replace('sito.js', '') : '');
  function salva() { try { localStorage.setItem(CHIAVE, JSON.stringify(R)); } catch (e) { /* navigazione privata: la lista vale solo per questa pagina */ } conta(); }
  function conta() { $$('[data-conta]').forEach(function (n) { n.textContent = Object.keys(R).length; }); }
  function unita(k, q) { return D[k][4] ? q + (q === 1 ? ' cartone' : ' cartoni') : q + (q === 1 ? ' pezzo' : ' pezzi'); }
  function litri(k) { return (D[k][3] || 0) * (D[k][4] || 1) * R[k]; }
  function num(n) { return n.toLocaleString('it-IT', { maximumFractionDigits: 1 }); }
  function aggiungi(k, q) {
    R[k] = Math.min(999, (R[k] || 0) + (q || 1)); salva();
    var l = $('.lista'); if (l) { l.classList.remove('su'); void l.offsetWidth; l.classList.add('su'); }
  }
  conta();
  addEventListener('storage', function (e) { if (e.key === CHIAVE) { try { R = JSON.parse(e.newValue) || {}; } catch (x) { R = {}; } conta(); disegna(); } });
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-codice]'); if (!b) return;
    var k = b.dataset.codice; aggiungi(k);
    b.textContent = 'Aggiunto'; b.classList.add('fatto'); clearTimeout(b._t);
    b._t = setTimeout(function () { b.textContent = 'Aggiungi'; b.classList.remove('fatto'); }, 1600);
    var a = $('[data-avviso]'); if (a && b.closest('.sch')) a.textContent = D[k][0] + ', ' + D[k][1].toLowerCase() + ' ' + D[k][2] + ': ' + unita(k, R[k]) + ' nella tua richiesta.';
  });
  window.testoRichiesta = function () {
    var k = Object.keys(R); if (!k.length) return 'Nessun prodotto in elenco.';
    return 'Prodotti:\n' + k.map(function (c) { return '- ' + unita(c, R[c]) + ', ' + D[c][0] + ', ' + D[c][1] + ' ' + D[c][2] + ' (cod. ' + c + ')'; }).join('\n');
  };
  var lista = $('[data-lista]'), piu = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 6v12M6 12h12"/></svg>', meno = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 12h12"/></svg>';
  function disegna() {
    if (!lista) return;
    var k = Object.keys(R); $('[data-lista-vuota]').hidden = !!k.length;
    lista.innerHTML = k.map(function (c) {
      var x = D[c], n = x[0] + ', ' + x[1] + ' ' + x[2];
      return '<div class="riga" data-riga="' + c + '"><span class="pf" style="--t:' + x[6] + '"><img src="' + base + 'img/prodotti/' + x[5] + '-m.webp" alt="" width="500" height="500"></span><div><a href="' + base + 'prodotti/' + x[5] + '/">' + x[0] + '</a><span>' + x[1] + ' ' + x[2] + '</span><small>' + (x[4] ? 'cartone da ' + x[4] : 'a pezzo') + ', cod. ' + c + '</small></div><div class="qta"><button type="button" data-meno aria-label="Uno in meno: ' + n + '">' + meno + '</button><input type="number" min="1" max="999" inputmode="numeric" value="' + R[c] + '" aria-label="Quantità: ' + n + '"><button type="button" data-piu aria-label="Uno in più: ' + n + '">' + piu + '</button></div><button type="button" class="togli" aria-label="Togli ' + n + '">Togli</button></div>';
    }).join('') + (k.length ? '<div class="tot" role="status"></div>' : '');
    totale();
  }
  function totale() {
    var t = lista && $('.tot', lista); if (!t) return;
    var k = Object.keys(R), l = k.reduce(function (s, c) { return s + litri(c); }, 0), c = k.reduce(function (s, x) { return s + (D[x][4] ? R[x] : 0); }, 0), p = k.reduce(function (s, x) { return s + (D[x][4] ? 0 : R[x]); }, 0);
    t.textContent = 'In tutto ' + [c && c + (c === 1 ? ' cartone' : ' cartoni'), p && p + (p === 1 ? ' pezzo sfuso' : ' pezzi sfusi'), l && 'circa ' + num(l) + ' litri'].filter(Boolean).join(', ') + '.';
  }
  if (lista) {
    lista.addEventListener('click', function (e) {
      var r = e.target.closest('[data-riga]'), b = e.target.closest('button'); if (!r || !b) return; var c = r.dataset.riga;
      if (b.classList.contains('togli')) { delete R[c]; salva(); disegna(); var f = $('.togli', lista) || $('[data-lista-vuota] a'); f.focus(); return; }
      R[c] = Math.max(1, Math.min(999, R[c] + (b.hasAttribute('data-piu') ? 1 : -1))); $('input', r).value = R[c]; salva(); totale();
    });
    lista.addEventListener('change', function (e) { var r = e.target.closest('[data-riga]'); if (!r) return; R[r.dataset.riga] = Math.max(1, Math.min(999, parseInt(e.target.value, 10) || 1)); e.target.value = R[r.dataset.riga]; salva(); totale(); });
    disegna();
  }

  /* Formati: piccolo fino a 1 litro, medio 3 e 5, grande da 10 in su */
  function ha(p, f) { return p.dataset.l.split(' ').some(function (x) { x = +x; return f === 'piccolo' ? x <= 1 : f === 'medio' ? x > 1 && x < 10 : x >= 10; }); }

  /* Ricerca a frase nella home */
  var trova = $('[data-trova]');
  if (trova) {
    var tutti = $$('[data-trovati] .pro'), cerca = function () {
      var u = $('#uso').value, f = $('#formato').value, n = 0, tot = 0;
      tutti.forEach(function (p) { var ok = p.dataset.uso.split(' ').indexOf(u) > -1 && ha(p, f); if (ok) tot++; p.hidden = !(ok && n < 4); if (ok) n++; });
      $('[data-esito]').textContent = !tot ? 'In questo formato non c’è un olio adatto: prova una misura diversa, oppure chiamaci allo 055 8077780.' : tot > 4 ? 'Eccone quattro, in tutto sono ' + tot + '.' : tot === 1 ? 'Ce n’è uno che fa per te.' : 'Ce ne sono ' + tot + ' che fanno per te.';
    };
    trova.addEventListener('change', cerca); trova.addEventListener('submit', function (e) { e.preventDefault(); }); cerca();
  }

  /* Filtri del catalogo */
  var filtri = $('[data-filtri]');
  if (filtri) {
    var filtra = function () {
      var q = $('#q').value.trim().toLowerCase(), u = $('#f-uso').value, o = $('#f-origine').value, f = $('#f-formato').value, n = 0;
      $$('.linea').forEach(function (s) {
        var m = 0;
        $$('.pro', s).forEach(function (p) {
          var ok = (!q || q.split(/\s+/).every(function (w) { return p.dataset.testo.indexOf(w) > -1; })) && (!u || p.dataset.uso.split(' ').indexOf(u) > -1) && (!o || p.dataset.origine === o) && (!f || ha(p, f));
          p.hidden = !ok; if (ok) m++;
        });
        s.hidden = !m; n += m;
      });
      /* I filtri restano nell'indirizzo: tornando indietro da un prodotto si ritrovano */
      var i = new URLSearchParams(); [['q', q], ['uso', u], ['origine', o], ['formato', f]].forEach(function (x) { if (x[1]) i.set(x[0], x[1]); });
      var s = i.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + (s ? '' : location.hash));
      $('[data-conto]').textContent = n + (n === 1 ? ' prodotto' : ' prodotti'); $('[data-vuoto]').hidden = !!n;
    };
    var ini = new URLSearchParams(location.search);
    [['q', '#q'], ['uso', '#f-uso'], ['origine', '#f-origine'], ['formato', '#f-formato']].forEach(function (x) { if (ini.get(x[0])) $(x[1]).value = ini.get(x[0]); });
    if (location.search) filtra();
    filtri.addEventListener('input', filtra); filtri.addEventListener('change', filtra);
    var azzera = function () { $$('input,select', filtri).forEach(function (c) { c.value = ''; }); filtra(); };
    $('[data-azzera]').addEventListener('click', function () { azzera(); $('#q').focus(); });
    /* Una linea scelta dal menu si deve vedere anche se un filtro la nascondeva */
    addEventListener('hashchange', function () { var s = location.hash && d.getElementById(location.hash.slice(1)); if (s && s.hidden) { azzera(); s.scrollIntoView(); } });
  }
  var st = $('[data-stampa]'); if (st) st.addEventListener('click', function () { print(); });

  /* Calcolo dei cartoni */
  var calc = $('[data-calcola]');
  if (calc) {
    var conto = function () {
      var k = $('#c-olio').value, x = D[k], l = Math.max(0, +$('#c-litri').value || 0), a = x[3] * (x[4] || 1), n = Math.max(1, Math.ceil(l / a - 1e-9));
      $('[data-risultato]').textContent = l ? unita(k, n) + ' al mese, cioè ' + num(n * a) + ' litri' + (x[4] ? ' in ' + n * x[4] + ' pezzi da ' + x[2] : '') + '.' : 'Scrivi quanti litri usi al mese.';
      return l ? n : 0;
    };
    calc.addEventListener('input', conto); conto();
    calc.addEventListener('submit', function (e) { e.preventDefault(); var n = conto(), k = $('#c-olio').value; if (!n) return; aggiungi(k, n); $('[data-avviso]', calc).textContent = 'Aggiunto: ' + D[k][0] + ', ' + unita(k, n) + '.'; });
  }

  /* Etichetta personalizzata */
  var et = $('[data-etichetta]');
  if (et) {
    var tav = $('[data-tavolo]'), val = function (n) { return $('input[name="' + n + '"]:checked', et).value; };
    var scriviTesto = function (cls, t) {
      $$('.' + cls, tav).forEach(function (e) {
        e.textContent = t; var c = +e.dataset.corpo; e.setAttribute('font-size', c);
        if (e.closest('[hidden]') || !t) return;
        var w = e.getComputedTextLength(); if (w > +e.dataset.largo) e.setAttribute('font-size', (c * e.dataset.largo / w).toFixed(1));
      });
    };
    var mostra = function () {
      var f = val('forma'); tav.style.setProperty('--c', val('colore')); tav.dataset.stile = val('stile');
      $$('[data-forma]', tav).forEach(function (g) { if (g.dataset.forma === f) g.removeAttribute('hidden'); else g.setAttribute('hidden', ''); });
      $('[data-solo]', et).hidden = f !== 'bottiglia';
      scriviTesto('e-nome', $('#e-nome').value.trim() || 'La tua bottega'); scriviTesto('e-riga', $('#e-riga').value.trim() || ($('#e-nome').value.trim() ? '' : 'Siena'));
      scriviTesto('e-tipo', $('#e-tipo').value); scriviTesto('e-mis', f === 'bottiglia' ? $('#e-misura').value : '5 l');
    };
    et.addEventListener('input', mostra); et.addEventListener('change', mostra); mostra();
    if (d.fonts) d.fonts.ready.then(mostra);
    window.testoEtichetta = function () {
      var c = $('input[name="colore"]:checked', et);
      return 'Contenitore: ' + (val('forma') === 'latta' ? 'latta da 5 litri' : 'bottiglia Marasca') + '\nStile: ' + val('stile') + '\nColore: ' + c.dataset.nome + ' (' + c.value + ')';
    };
  }
"""
