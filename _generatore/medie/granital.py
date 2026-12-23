"""Granital Siena: cave di marmo giallo a Colle di Val d'Elsa.
Direzione: grigio di polvere di marmo e testo quasi nero, l'unico colore della pagina è quello della pietra.
Momento forte: un blocco vero in 3D che si apre in lastre; l'ultima diventa lo sfondo della sezione dopo."""
from comune import *
CSS = OSSA + """
:root{--bg:#dfe4e8;--ink:#15181b;--soft:#4c545c;--focus:#0d5bd1;--err:#a3190f;--gut:clamp(20px,4.4vw,72px);--max:1440px;--font:"Geologica",system-ui,sans-serif}
body{font-weight:300}
h1,h2,h3,.logo{font-weight:500;letter-spacing:-.045em}
h2{font-size:clamp(38px,5.4vw,88px);line-height:.98}
.btn{background:var(--ink);color:#fff;border-radius:2px;font-weight:500}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#3a4249}}
.nav{top:0;left:0;right:0;padding:18px var(--gut)}
.logo{font-size:24px}
.nav nav a{font-weight:400}
.nav.su{background:rgba(223,228,232,.985)}
#menu{background:var(--ink);color:#fff}
.hero{position:relative}
.scena{position:relative;overflow:hidden}
.scena canvas{display:none;position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:grab}.scena canvas:active{cursor:grabbing}
.testo{position:relative;z-index:2;pointer-events:none;padding:clamp(110px,17vh,180px) var(--gut) 0}
.testo a{pointer-events:auto}
h1{font-size:clamp(46px,min(7.8vw,14vh),142px);line-height:.92;letter-spacing:-.065em;max-width:7.2em}
.testo p{font-size:clamp(18px,1.4vw,21px);max-width:31ch;margin:clamp(20px,3vh,34px) 0 28px}
.fermo{width:min(100%,1100px);margin:20px auto 0}
.comandi{padding:30px var(--gut)}
.vie{display:flex;flex-wrap:wrap;gap:10px 26px}
.vie button{display:flex;align-items:center;gap:12px;min-height:56px;padding:0;text-align:left;font-weight:400;opacity:.72;transition:opacity .16s}
.vie button[aria-pressed=true]{opacity:1;font-weight:500}
.vie img{width:56px;height:56px;object-fit:cover;border-radius:50%;transition:border-radius .28s cubic-bezier(.2,.8,.2,1),transform .28s cubic-bezier(.2,.8,.2,1)}
.vie [aria-pressed=true] img{border-radius:3px}
@media (hover:hover) and (pointer:fine){.vie button:hover{opacity:1}.vie button:hover img{transform:scale(1.07)}}
.passo{max-width:11.5em;font-size:clamp(28px,3.2vw,52px);line-height:1.04;letter-spacing:-.04em;font-weight:500;padding:20px var(--gut)}
.passo small{display:block;font-size:18px;line-height:1.5;letter-spacing:0;font-weight:300;margin-top:16px;max-width:24em}
.vivo{height:430vh}.vivo .scena{position:sticky;top:0;height:100svh}.vivo canvas{display:block}.vivo .fermo{display:none}
.vivo .comandi{position:absolute;left:0;right:0;bottom:0;z-index:3;padding-bottom:clamp(20px,4vh,40px)}
.vivo .passo{position:absolute;z-index:2;left:0;top:clamp(110px,17vh,180px);visibility:hidden}
.vivo .passo+.passo{color:#15181b;max-width:none;top:auto;bottom:22vh}
.vivo .passo+.passo b{display:inline-block;background:var(--bg);padding:16px 22px 20px;font-weight:500;border-radius:2px}
.marmi{position:relative;min-height:100vh;display:grid;align-items:center;padding:clamp(100px,12vh,150px) var(--gut)}
.fondi>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .5s ease-out}.fondi>img.on{opacity:1}
.carta{position:relative;background:var(--bg);padding:clamp(24px,3.4vw,54px);width:min(100%,640px);border-radius:2px}
.carta .vie{gap:8px 18px;margin-bottom:34px}.carta .vie img{width:44px;height:44px}.carta .vie button{min-height:44px;gap:10px}
.schede{display:grid}.schede>div{grid-area:1/1;visibility:hidden;opacity:0;transition:opacity .25s ease-out}.schede>.on{visibility:visible;opacity:1}
.schede h2{font-size:clamp(36px,3.8vw,60px)}.schede p{margin:16px 0 26px;max-width:46ch}
dl{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);border-top:1px solid #aab3bb}
dt,dd{margin:0;padding:11px 0;border-bottom:1px solid #aab3bb}dd{font-weight:500;text-align:right}
.cava{position:relative}
.cava .foto{overflow:hidden;height:min(92vh,70vw)}.cava .foto img{width:100%;height:112%;object-fit:cover;object-position:50% 40%}
.cava .two{padding-top:clamp(36px,5vw,80px);align-items:start}
.lead{font-size:clamp(20px,1.7vw,26px);line-height:1.42;max-width:32em;font-weight:300}
.cava .two p+p{margin-top:22px;color:var(--soft)}
.carico{background:#f3f5f6}
.carico .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.6vw,26px);margin-top:clamp(34px,4vw,70px);align-items:end}
.carico img{width:100%}.carico figure:nth-child(1){grid-column:1/8}.carico figure:nth-child(2){grid-column:8/13}.carico figure:nth-child(3){grid-column:3/13;margin-top:clamp(10px,3vw,50px)}
figcaption{padding-top:12px;color:var(--soft);max-width:44ch;font-size:16px}
.fin table{width:100%;border-collapse:collapse;margin-top:clamp(34px,4vw,64px);font-size:17px}
.fin th,.fin td{padding:12px 10px 12px 0;border-bottom:1px solid #aab3bb;text-align:left;font-weight:300;vertical-align:middle}.fin thead th{font-weight:500;padding-bottom:18px}
.fin tbody th{font-size:clamp(18px,1.5vw,22px)}.fin td i{display:block;width:34px;height:34px;border-radius:2px;background-size:cover}
.opere{background:#f3f5f6}.opere .g{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(12px,1.6vw,26px);margin-top:clamp(34px,4vw,70px)}
.opere figure:nth-child(1){grid-column:span 4}.opere figure:nth-child(2){grid-column:span 2}.opere figure:nth-child(3),.opere figure:nth-child(4),.opere figure:nth-child(5){grid-column:span 2}
.opere img{width:100%;height:100%;object-fit:cover}.opere figure{display:grid;grid-template-rows:1fr auto}.opere .r{aspect-ratio:var(--r)}
.grani{background:#000;color:#fff}.grani .two{align-items:end}.grani .lead{color:#c5ccd2}
.grani img{width:100%;margin-top:30px}.striscia{overflow-x:auto;margin-top:30px}.striscia>div{min-width:820px}
.striscia ul{display:grid;grid-template-columns:repeat(8,1fr);text-align:center}.striscia ul.c{grid-template-columns:repeat(5,1fr)}.striscia li b{font-weight:500}
.film .vid{height:min(86vh,56.25vw);aspect-ratio:auto}
.faq details{border-bottom:1px solid #aab3bb}.faq summary{padding:22px 0}.faq h3{font-size:21px;line-height:1.3;letter-spacing:-.02em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--ink);color:#fff}.end .lead{margin:22px 0 34px;color:#c5ccd2}.end form{--err:#ffb8a8;--focus:#fff}.end .btn{background:#fff;color:var(--ink)}.end address+address{margin-top:22px}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:#dfe4e8}}
.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:2px}
footer{background:var(--ink);color:#aab3bb;padding:34px 0;font-size:15px;border-top:1px solid #333a40}
@media (max-width:960px){h1{font-size:clamp(46px,13.6vw,96px)}.testo{padding-top:92px}.testo p{margin:16px 0 20px;font-size:17px}.vivo{height:360vh}
.comandi .vie{gap:8px;justify-content:space-between}.comandi .vie button{flex-direction:column;gap:6px;font-size:14px;text-align:center;width:22%}
.vivo .passo{top:92px}.carico figure:nth-child(n){grid-column:1/-1}.opere .g{grid-template-columns:repeat(2,minmax(0,1fr))}.opere figure:nth-child(1){grid-column:span 2}.opere figure:nth-child(n+2){grid-column:span 1}
.carta .vie span{display:none}.carta .vie img{width:56px;height:56px}.film .vid{height:auto;aspect-ratio:16/10}.fin th,.fin td{font-size:15px}.fin thead th{font-size:13px;hyphens:auto}.fin tbody th{font-size:16px}}
"""
V = [('giallo','Giallo Siena','Giallo ocra acceso, con venature gialle e macchie più chiare. È il colore che porta il nome della città.','Classico, Acceso','2,50-3,20 × 1,30-1,70 × 1,30-2,00 m','2.710 kg/m³','89,4 MPa','21,2 MPa','0,12%'),
 ('nuvolato','Nuvolato Etrusco','Grigio perla attraversato da vene color oro. Un marmo freddo e caldo insieme, a grana fine.','Blue Dorato, Breddolato','3,00 × 1,60 × 1,60 m','2.700 kg/m³','82,6 MPa','16,9 MPa','0,18%'),
 ('broccatello','Broccatello','Giallo dorato con venature scure che arrivano al viola. Probabilmente il più pregiato dei gialli di Siena.','Giallo Siena Antico','2,00 × 1,20 × 1,20 m','2.710 kg/m³','69,0 MPa','20,6 MPa','0,10%'),
 ('avorio','Avorio','Giallo chiarissimo, quasi avorio, con vene ocra sottili. Porta luce anche in stanze piccole.','Giallo Siena Chiaro, Calacata di Siena','a richiesta','2.700 kg/m³','89,6 MPa','11,6 MPa','0,14%')]
def vie(): return '<div class="vie" role="group" aria-label="Scegliete il marmo">' + ''.join(f'<button type="button" data-varieta="{i}" aria-pressed="{str(i==0).lower()}" aria-label="{v[1]}"><img src="img/s-{v[0]}.webp" width="160" height="160" alt=""><span>{v[1]}</span></button>' for i,v in enumerate(V)) + '</div>'
schede = ''.join(f'<div data-scheda="{i}"{" class=on" if i==0 else ""}><h2>{n}</h2><p>{t}</p><dl><dt>Chiamato anche</dt><dd>{al}</dd><dt>Misure medie del blocco</dt><dd>{bl}</dd><dt>Massa volumica</dt><dd>{m}</dd><dt>Resistenza a compressione</dt><dd>{c}</dd><dt>Resistenza a flessione</dt><dd>{f}</dd><dt>Assorbimento d’acqua</dt><dd>{a}</dd></dl></div>' for i,(k,n,t,al,bl,m,c,f,a) in enumerate(V))
fondi = ''.join(f'<img data-scheda="{i}"{" class=on" if i==0 else ""} src="img/g-{v[0]}.jpg" width="1800" height="1200" alt="" loading="lazy">' for i,v in enumerate(V))
TUTTE = ['Lucidato','Levigato','Levigato a pelle d’uovo','Sabbiato','Bocciardato','Anticato','Gradinato','Striato','Trattato con water-jet','A filo sega con lama diamantata','Resinato']
DUE = ['Spuntato','Martellinato','Graffiato','A spacco','Scalpellato','Levigato fine','Stuccato']
def riga(n, q): return f'<tr><th scope="row">{n}</th>' + ''.join(f'<td>{f"<i style={chr(34)}background-image:url(img/s-{v[0]}.webp){chr(34)}></i><span class=sr>Sì</span>" if i in q else "<span class=sr>No</span>"}</td>' for i,v in enumerate(V)) + '</tr>'
tab = '<table><thead><tr><th scope="col">Finitura</th>' + ''.join(f'<th scope="col">{v[1]}</th>' for v in V) + '</tr></thead><tbody>' + ''.join(riga(n,(0,1,2,3)) for n in TUTTE) + ''.join(riga(n,(1,2)) for n in DUE) + '</tbody></table>'
FAQ = [('Fino a che spessore si può tagliare?','Il minimo è 10 millimetri, dopo che il blocco è stato rinforzato con la resinatura sotto vuoto. È un passaggio che consigliamo sempre prima della segagione.'),
 ('Si può venire a vedere i blocchi?','Sì. Scriveteci quale marmo cercate e quanto ve ne serve: vi diciamo cosa c’è a piazzale e fissiamo un giorno.'),
 ('Vendete anche graniglie e polveri?','Sì. Graniglie in otto misure da 2,5 a 32 millimetri, stabilizzati, pietrischi, micronizzati e polveri, con oltre il 97% di carbonato di calcio.'),
 ('Ci sono le certificazioni?','Per graniglie, stabilizzati e pietrischi c’è la dichiarazione di prestazione secondo il regolamento europeo 305/2011. Scrivete a certificati@granitalsiena.com.'),
 ('Dove si trova la cava?','Nella Montagnola Senese, tra Sovicille e Casole d’Elsa, in località Strada di Varco a Pelli.')]
def fg(f,w,hh,a,c,r=''): return f'<figure>{img(f+".jpg",w,hh,a)}<figcaption>{c}</figcaption></figure>'
html = head(title='Granital Siena, cave di marmo giallo di Siena', desc='Blocchi di Giallo Siena, Broccatello, Nuvolato Etrusco e Avorio dalle cave della Montagnola Senese. Graniglie, stabilizzati e polveri di marmo. Dal 1982.', theme='#b9731a', letter='G',
 fonts='family=Geologica:wght@300;400;500', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/l-giallo.webp">\n',
 ld={'@type':'Organization','name':'Granital Siena Srl','telephone':'+39 0577 920890','email':'info@granitalsiena.com','vatID':'00516930526','address':{'@type':'PostalAddress','streetAddress':'Via Don Minzoni 16','postalCode':'53034','addressLocality':'Colle di Val d’Elsa','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#marmi','I marmi'),('#cava','La cava'),('#finiture','Finiture'),('#graniglie','Graniglie')],'Chiedete un blocco','0577 920890','Granital Siena')}
<main id="main">
<section class="hero" data-blocco><div class="scena"><canvas aria-hidden="true"></canvas>
<div class="testo" data-testo><h1 data-intro>Il giallo di Siena nasce qui</h1><p>Dal 1982 caviamo marmo giallo nella Montagnola Senese e lo vendiamo in blocchi.</p><a class="btn" href="#contatti">Chiedete un blocco</a></div>
<img class="fermo" src="img/blocco.webp" width="1014" height="581" alt="Un blocco di marmo Giallo Siena">
<div class="comandi" data-comandi>{vie()}</div>
<p class="passo" data-passo>Un blocco di Giallo Siena pesa tra le undici e le ventinove tonnellate.<small>Rinforzato con la resina sotto vuoto, si taglia in lastre sottili fino a 10 millimetri.</small></p>
<p class="passo" data-passo><b>Ogni lastra è una sola</b></p></div></section>
<section class="marmi" id="marmi"><div class="fondi" aria-hidden="true">{fondi}</div><div class="carta">{vie()}<div class="schede" aria-live="polite">{schede}</div></div></section>
<section class="cava" id="cava"><div class="foto">{img('cava.jpg',1920,1346,'La cava di Granital Siena, con i fronti di marmo giallo a gradoni','" data-drift="')}</div><div class="wrap two pad"><h2 data-split>Cava di Pelli, Montagnola Senese</h2><div><p class="lead">Da queste colline è uscito il marmo giallo dei mosaici e dei pavimenti del Duomo di Siena. Noi ci lavoriamo dal 1982, in cave di nostra proprietà.</p><p>Il giallo di Siena è una roccia metamorfica: calcare trasformato dalla pressione, colorato dagli ossidi di ferro. Cambia da un fronte all’altro, e per questo ogni varietà ha un nome suo.</p><p>Cavare lascia un segno. Lo facciamo rispettando regole e paesaggio, con una Dichiarazione ambientale per il periodo 2025-2028.</p><p><a href="https://www.google.com/maps?q=43.278275,11.171217" rel="noopener" target="_blank">Vedete la cava sulla mappa</a></p></div></div></section>
<section class="carico pad"><div class="wrap"><h2 data-split>Dal fronte al vostro piazzale</h2><div class="g">{fg('fronte',1200,840,'Blocchi di Giallo Siena squadrati in cava','I blocchi si squadrano ai piedi del fronte')}{fg('carico',1200,830,'Un camion Granital carica un blocco in cava','Si caricano in cava, uno alla volta')}{fg('trasporto',1600,664,'Un trasporto eccezionale con quattro blocchi di marmo','E partono: segherie, laboratori, cantieri')}</div></div></section>
<section class="fin pad" id="finiture"><div class="wrap"><div class="two"><h2 data-split>Come si può lavorare</h2><p class="lead">Non tutti i gialli reggono ogni lavorazione. Qui trovate quelle provate su ciascun marmo.</p></div>{tab}</div></section>
<section class="opere pad"><div class="wrap"><h2 data-split>Dove finisce</h2><div class="g">{fg('hall',1100,783,'Un ingresso con scala e pavimento intarsiato in marmo giallo','Un ingresso con pavimento intarsiato')}{fg('camino',600,943,'Un camino in Giallo Siena','Un camino')}{fg('vaso',700,645,'Un vaso scolpito in marmo giallo','Un vaso da giardino')}{fg('rosone',800,684,'Un rosone a intarsio in marmo giallo','Un rosone a intarsio')}{fg('scultura',1000,507,'Una scultura in marmo giallo lucidato','Una scultura di Nelson, artista di Colle')}</div></div></section>
<section class="grani pad" id="graniglie"><div class="wrap"><div class="two"><h2 data-split>Quello che resta non si butta</h2><p class="lead">Nello stabilimento di Pievescola il marmo diventa graniglia, stabilizzato e polvere, con oltre il 97% di carbonato di calcio. Per pavimenti, strade, malte e uso zootecnico.</p></div>
<div class="striscia" tabindex="0" role="group" aria-label="Misure di graniglie e polveri"><div>{img('granulati.jpg',1700,320,'Otto mucchi di graniglia di marmo giallo, dalla più grossa alla più fine')}<ul>{''.join(f'<li><b>{x}</b> mm</li>' for x in ('28/32','22/28','16/22','12/16','9/12','6/9','4/6','2,5/4'))}</ul>{img('polveri.jpg',1700,360,'Cinque mucchi di polvere di marmo bianca, dalla più grossa alla più fine')}<ul class="c">{''.join(f'<li><b>{x}</b> micron</li>' for x in ('1800-2400','1200-1800','600-1200','100-600','0-100'))}</ul></div></div></div></section>
<section class="film">{video('video/1709.mp4','img/v-1709.jpg')}</section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Chiedete un blocco</h2><p class="lead">Diteci quale marmo, quanto e per quando. Vi rispondiamo con le foto dei blocchi disponibili.</p><address>Uffici: Via Don Minzoni 16<br>53034 Colle di Val d’Elsa (Siena)<br><a href="tel:+390577920890">0577 920890</a><br><a href="mailto:info@granitalsiena.com">info@granitalsiena.com</a></address><address>Stabilimento: Località Pievescola<br>53031 Casole d’Elsa (Siena)<br><a href="tel:+390577960112">0577 960112</a></address></div>{form('info@granitalsiena.com','Richiesta blocchi dal sito','Che marmo cercate, e quanto ve ne serve?','Chiedete un blocco')}</div></section>
</main>
<footer><div class="wrap"><span>Granital Siena Srl, P.IVA 00516930526</span><span>Foto di cave, blocchi e lastre: archivio Granital Siena. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('granital-siena/index.html', html)
