"""Torneria Toscana: tornitura da barra e fresatura conto terzi.
Direzione: il giallo e il nero dell'insegna, usati a tutto campo, e caratteri stretti da cartellino d'officina.
Momento forte: un pezzo vero gira sul mandrino e cambia metallo quando lo scegliete."""
from comune import *
MET = [('inox','Acciaio inox'),('alluminio','Alluminio'),('ottone','Ottone'),('rame','Rame'),('bronzo','Bronzo'),('titanio','Titanio'),('piombo','Acciaio al piombo')]
CSS = OSSA + """
:root{--bg:#f7f6f1;--yel:#f7d548;--ink:#17181a;--soft:#55565a;--dark:#17181a;--focus:#17181a;--err:#a3240f;--gut:clamp(18px,4.5vw,76px);--max:1400px;--font:"Barlow",system-ui,sans-serif;--cond:"Barlow Semi Condensed","Arial Narrow",sans-serif}
body{font-size:18px}
h1,h2,h3,.logo{font-family:var(--cond);font-weight:700;letter-spacing:-.025em}
h2{font-size:clamp(40px,5.4vw,88px);line-height:.96}
.btn{background:var(--ink);color:#fff;border-radius:0}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#3a3b3f}}
.nav{top:0;left:0;right:0;padding:10px var(--gut);background:var(--yel)}
.logo{font-size:27px}
#menu{background:var(--yel)}#menu a{font-family:var(--cond);font-weight:700;font-size:42px}#menu .tel{font-family:var(--font);font-weight:500}
.hero{position:relative;background:var(--yel);min-height:max(100svh,660px);overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr);align-items:center}
.hero .wrap{position:relative;z-index:1;padding:96px 0 40px}
h1{font-size:clamp(54px,min(8vw,14.5vh),148px);line-height:.86;letter-spacing:-.045em;max-width:6.6em}
.hero p{font-size:clamp(18px,1.4vw,21px);max-width:32ch;margin:24px 0}
.disco{position:absolute;right:-7vw;top:50%;width:min(58vw,112vh);aspect-ratio:1;margin-top:calc(min(58vw,112vh)*-.47);}
.disco::after{content:'';position:absolute;inset:-2px;background:radial-gradient(circle closest-side,transparent 99.2%,var(--yel) 99.6%)}
.disco video{width:100%;height:100%;object-fit:cover;transition:filter .3s ease-out}
[data-metalli=inox] .disco video{filter:grayscale(1) brightness(1.02) contrast(1.08)}[data-metalli=alluminio] .disco video{filter:grayscale(1) brightness(1.24) contrast(.82)}
[data-metalli=ottone] .disco video{filter:saturate(2.1) hue-rotate(6deg) brightness(1.02)}[data-metalli=rame] .disco video{filter:saturate(2.5) hue-rotate(-17deg) brightness(.86)}
[data-metalli=bronzo] .disco video{filter:saturate(1.7) hue-rotate(-4deg) brightness(.68)}[data-metalli=titanio] .disco video{filter:grayscale(.82) brightness(.72) contrast(1.05)}[data-metalli=piombo] .disco video{filter:grayscale(1) brightness(.84) contrast(1.2)}
.met{display:flex;flex-wrap:wrap;gap:6px;margin-top:clamp(26px,5vh,54px);max-width:520px}
.met button{min-height:46px;padding:0 16px;border:2px solid var(--ink);font-weight:600;background:var(--yel);transition:background-color .16s,color .16s,transform .16s}
.met button:active{transform:scale(.97)}.met [aria-pressed=true]{background:var(--ink);color:var(--yel)}
.ferma{position:absolute;z-index:2;right:var(--gut);bottom:26px;min-height:46px;padding:0 18px;background:var(--ink);color:#fff;font-weight:600}
.say{padding:clamp(90px,12vw,180px) 0}.say p{font-family:var(--cond);font-weight:600;font-size:clamp(30px,4.3vw,68px);line-height:1.06;letter-spacing:-.03em;max-width:19em}
.film{position:relative;background:var(--dark);color:#fff}.film .vid{height:min(92vh,56.25vw);width:100%;aspect-ratio:auto}
.film h2{position:absolute;left:var(--gut);bottom:clamp(20px,4vw,56px);max-width:8em;text-shadow:0 2px 30px rgba(0,0,0,.7);z-index:1;pointer-events:none}
.pezzi{background:#000;color:#fff}
.pezzi .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(24px,3vw,50px) clamp(16px,2vw,34px);margin-top:clamp(30px,4vw,60px);align-items:center}
.pezzi img{width:100%}.pezzi figure:nth-child(1){grid-column:1/6}.pezzi figure:nth-child(2){grid-column:7/12}.pezzi figure:nth-child(3){grid-column:2/6}.pezzi figure:nth-child(4){grid-column:7/13}
.pezzi figcaption{padding-top:10px;color:#c9c9cb;max-width:40ch}
.sett{font-family:var(--cond);font-weight:600;font-size:clamp(26px,3vw,46px);line-height:1.15;letter-spacing:-.02em;margin-top:clamp(50px,6vw,90px);max-width:26em;color:var(--yel)}
.torni table{width:100%;border-collapse:collapse;margin-top:clamp(30px,4vw,60px)}
.torni td{padding:clamp(14px,1.6vw,24px) 20px clamp(14px,1.6vw,24px) 0;border-top:3px solid var(--ink);vertical-align:baseline}.torni tr:last-child td{border-bottom:3px solid var(--ink)}
.torni td:first-child{font-family:var(--cond);font-weight:700;font-size:clamp(44px,6.6vw,108px);letter-spacing:-.045em;line-height:.9;white-space:nowrap;width:30%}
.torni td b{font-family:var(--cond);font-size:clamp(24px,2.2vw,34px);line-height:1.1}.torni td:last-child{color:var(--soft);max-width:44ch}
.off{display:grid;grid-template-columns:1fr 1fr}.off img{width:100%;aspect-ratio:1;object-fit:cover}
.prev{background:var(--yel)}
.prev form{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:clamp(30px,4vw,56px)}
.prev label{font-weight:600}.prev input,.prev select{background:#fff;border:2px solid var(--ink);font-size:20px;min-height:58px}
.prev .es{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.6fr) auto;gap:20px 40px;align-items:center;margin-top:16px}
.prev .es p{font-family:var(--cond);font-weight:600;font-size:clamp(26px,2.9vw,44px);line-height:1.1;letter-spacing:-.02em;max-width:24em}
.lav .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px clamp(20px,4vw,60px);margin-top:clamp(30px,4vw,60px)}.lav h3{font-size:clamp(26px,2.3vw,36px);margin-bottom:8px;line-height:1.05}.lav p{color:var(--soft);max-width:38ch}
.faq{background:#eae8df}.faq details{border-bottom:2px solid #c6c3b6}.faq summary{padding:20px 0}.faq h3{font-family:var(--font);font-weight:600;font-size:20px;line-height:1.3;letter-spacing:0}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--dark);color:#fff;--focus:var(--yel)}.end .lead{margin:20px 0 34px;max-width:38ch;font-size:20px;color:#d6d6d8}.end form{--err:#ffb9a8}.end input,.end textarea{background:#2c2d31;border:1.5px solid #83848a}.end .btn{background:var(--yel);color:var(--ink)}
@media (hover:hover){.end .btn:hover{background:#ffe57a}}
footer{background:#000;color:#bdbdc0;padding:34px 0;font-size:15px}
@media (max-width:960px){.hero{min-height:0;display:block}.hero .wrap{padding:86px 0 0}.disco{position:relative;right:auto;top:auto;margin:26px -14vw -34vw auto;width:104vw}h1{font-size:clamp(54px,16.5vw,110px)}.met{margin-top:22px}.ferma{bottom:16px;right:auto;left:var(--gut)}
.film .vid{height:auto;aspect-ratio:4/3}.pezzi .g{grid-template-columns:minmax(0,1fr)}.pezzi figure:nth-child(n){grid-column:1}
.torni td{display:block;border:0;padding:0 0 6px;width:auto!important}.torni tr{display:block;border-top:3px solid var(--ink);padding:16px 0}.torni tr:last-child td{border:0}.torni td:first-child{font-size:64px}
.prev form{grid-template-columns:repeat(2,minmax(0,1fr))}.prev .es,.lav .g{grid-template-columns:minmax(0,1fr)}}
"""
FAQ = [
 ('Possiamo mandarvi un campione invece del disegno?','Sì. Lavoriamo su disegno o su campione fornito dal cliente.'),
 ('Che metalli avete in magazzino?','Teniamo a magazzino acciaio inox, alluminio, ottone e acciaio al piombo. Rame, bronzo e titanio si ordinano per la commessa.'),
 ('Fate anche lavorazioni urgenti?','Sì. Il magazzino dei materiali serve proprio a partire subito con le commesse urgenti.'),
 ('Il pezzo esce finito?','Sì. I torni hanno utensili motorizzati e contromandrino, e le rifiniture si fanno nella nostra officina senza passare da altre aziende.'),
]
def sel(id,l,o): return f'<div class="field"><label for="{id}">{l}</label><select id="{id}">{"".join(f"<option{chr(32)+chr(118)+chr(97)+chr(108)+chr(117)+chr(101)+chr(61)+chr(34)+v+chr(34) if v else str()}>{t}</option>" for v,t in o)}</select></div>'
mets = ''.join(f'<button type="button" data-metallo="{k}" aria-pressed="{"true" if k=="ottone" else "false"}">{t}</button>' for k,t in MET)
html = head(title='Torneria Toscana, tornitura da barra e fresatura a Poggibonsi', desc='Tornitura da barra fino a 70 mm e fresatura CNC in inox, alluminio, ottone, rame, bronzo e titanio. Su disegno o su campione, a Poggibonsi.', theme='#f7d548', letter='T',
 fonts='family=Barlow+Semi+Condensed:wght@600;700&family=Barlow:wght@400;500;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/v-2238.jpg">\n',
 ld={'@type':'LocalBusiness','name':'Torneria Toscana Srl','telephone':'+39 0577 936740','email':'torneriatoscana@torneriatoscana.it','vatID':'00794500520','address':{'@type':'PostalAddress','streetAddress':'Via Umbria 10/12','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) .replace("fill='%23fff'","fill='%2317181a'") + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#pezzi','I pezzi'),('#macchine','Le macchine'),('#preventivo','Preventivo'),('#domande','Domande')],'Mandateci un disegno','0577 936740','Torneria Toscana')}
<main id="main">
<section class="hero" data-metalli="ottone"><div class="wrap"><h1 data-intro>Torniamo il vostro metallo</h1><p>Tornitura da barra fino a 70 mm e fresatura CNC, su disegno o su campione. A Poggibonsi da oltre vent’anni.</p><a class="btn" href="#contatti">Mandateci un disegno</a><div class="met" role="group" aria-label="Metallo del pezzo">{mets}</div></div>
<div class="disco"><video muted loop playsinline preload="metadata" poster="img/v-2238.jpg" width="960" height="960" aria-label="Un pezzo in metallo che gira sul tornio"><source src="video/2238.mp4" type="video/mp4"></video></div><button type="button" class="ferma" data-ferma hidden></button></section>
<section class="say"><div class="wrap"><p data-bright>La barra entra da un lato e il pezzo esce finito dall’altro. Forature, fresature e riprese si fanno nella stessa macchina, senza spostarlo.</p></div></section>
<section class="film">{video('video/2252.mp4','img/v-2252.jpg')}<h2>Dalla barra al pezzo</h2></section>
<section class="pezzi pad" id="pezzi"><div class="wrap"><h2 data-split>Fatti qui</h2><div class="g">
<figure>{img('p2.jpg',400,300,'Boccole, ghiere e raccordi torniti in acciaio')}<figcaption>Boccole, ghiere e raccordi in acciaio</figcaption></figure><figure>{img('p6.jpg',400,300,'Blocchetti in ottone fresati e forati')}<figcaption>Blocchetti in ottone, fresati e forati</figcaption></figure>
<figure>{img('p7.jpg',400,300,'Particolari fresati in alluminio e acciaio')}<figcaption>Particolari fresati dal pieno</figcaption></figure><figure>{img('p1.jpg',400,300,'Pezzi in ottone, bronzo e acciaio di forme diverse')}<figcaption>Minuterie in ottone, bronzo e acciaio</figcaption></figure></div>
<p class="sett">Per idraulica, rubinetteria, illuminazione, oleodinamica, auto, elettromeccanica e arredamento.</p></div></section>
<section class="torni pad" id="macchine"><div class="wrap"><h2 data-split>Il diametro decide la macchina</h2><table>
<tr><td>20 mm</td><td><b>Gildemeister a fantina mobile</b></td><td>Per i pezzi piccoli, lunghi e sottili.</td></tr>
<tr><td>68 mm</td><td><b>Biglia CNC</b></td><td>Torretta motorizzata e contromandrino: il pezzo si riprende dall’altro lato senza toglierlo.</td></tr>
<tr><td>70 mm</td><td><b>Gildemeister</b></td><td>Il passaggio barra più grande che abbiamo.</td></tr>
<tr><td>Fresatura</td><td><b>Due centri verticali Daewoo</b></td><td>Mynx 540 con tavola girevole, VC 400 con cambio pallet per le serie più numerose.</td></tr></table></div></section>
<div class="off">{img('officina-1.jpg',615,615,'I torni a controllo numerico nell’officina di Poggibonsi')}{img('officina-2.jpg',615,615,'La fila dei torni automatici')}</div>
<section class="prev pad" id="preventivo"><div class="wrap"><h2 data-split>Che pezzo vi serve?</h2><form data-preventivo>{sel('p-tipo','Lavorazione',[('tornito','Tornitura'),('fresato','Fresatura')])}{sel('p-mat','Materiale',[('',t) for _,t in [MET[2]]+[m for m in MET if m[0]!='ottone']])}<div class="field"><label for="p-dia">Diametro in mm</label><input id="p-dia" type="number" min="1" max="200" step="0.5" value="32" inputmode="decimal"></div><div class="field"><label for="p-qta">Quantità</label><input id="p-qta" type="number" min="1" step="1" value="500" inputmode="numeric"></div>
<div class="es"><p data-esito role="status">Scegliete lavorazione, materiale, diametro e quantità.</p><a class="btn" href="#contatti">Chiedete il preventivo</a></div></form></div></section>
<section class="lav pad"><div class="wrap"><h2 data-split>Perché i tempi si rispettano</h2><div class="g"><div><h3>Il materiale c’è già</h3><p>Inox, alluminio, ottone e acciaio al piombo sono a magazzino. Le urgenze partono subito.</p></div><div><h3>Le rifiniture restano qui</h3><p>Trapani, frese e filettatrici manuali completano il pezzo in officina, senza passaggi esterni.</p></div><div><h3>Il controllo si decide prima</h3><p>Per i pezzi complessi studiamo in anticipo gli strumenti di misura giusti.</p></div></div></div></section>
<section class="faq pad" id="domande"><div class="wrap two"><h2>Prima di ordinare</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandateci un disegno</h2><p class="lead">Scrivete due righe, il disegno lo allegate all’email che si apre alla fine. Se avete compilato il preventivo, la richiesta è già scritta.</p><address>Torneria Toscana Srl<br>Via Umbria 10/12, 53036 Poggibonsi (Siena)<br><a href="tel:+390577936740">0577 936740</a><br><a href="mailto:torneriatoscana@torneriatoscana.it">torneriatoscana@torneriatoscana.it</a><br>Ufficio tecnico: <a href="mailto:ufficiotecnico@torneriatoscana.it">ufficiotecnico@torneriatoscana.it</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Umbria+10+Poggibonsi" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('ufficiotecnico@torneriatoscana.it','Richiesta di preventivo dal sito','Che pezzo vi serve?','Mandateci un disegno')}</div></section>
</main>
<footer><div class="wrap"><span>Torneria Toscana Srl, P.IVA 00794500520</span><span>Foto di pezzi e officina: archivio Torneria Toscana. I video sono illustrativi.</span></div></footer>
</body></html>"""
write('torneria-toscana/index.html', html)
