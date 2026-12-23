"""Officine Palazzoni: una pressa che lavora davvero. Il titolo è coniato nell'acciaio, chi legge può coniare il suo nome."""
from comune import *

S = 'officine-palazzoni'
PRESSE = [  # tonnellate, piano, nome, tipo
 (400, 1800, 1400, 'Gigant', 'idraulica'), (250, 2000, 1200, 'Omet', 'meccanica'), (250, 2000, 1000, 'DMC', 'meccanica, alimentata'),
 (200, 1200, 730, 'Gigant', 'idraulica'), (200, 1260, 810, 'Galli Ambrogio', 'meccanica, alimentata'), (200, 1300, 800, 'Galli Giovanni', 'meccanica'),
 (160, 1260, 810, 'Erfurt', 'meccanica'), (150, 1300, 800, 'Omet', 'meccanica'), (130, 1200, 640, 'DMC', 'meccanica, alimentata'),
 (120, 1000, 590, 'Galli Ambrogio', 'meccanica'), (100, 1000, 730, 'Gigant', 'idraulica'), (80, 900, 540, 'Galli Ambrogio', 'meccanica')]
FAQ = [
 ('Da cosa partite per costruire uno stampo?', 'Da un disegno o da un campione. La progettazione e i percorsi utensili li facciamo all’interno, con sistemi CAD/CAM collegati all’officina.'),
 ('Fate anche la produzione, o solo lo stampo?', 'Tutte e due. Dopo le prove lo stampo viene spedito a voi per il benestare finale, oppure resta da noi e produciamo i pezzi nel nostro reparto di stampaggio.'),
 ('Lavorate anche pezzi singoli?', 'Sì. Facciamo prototipi, pezzi unici e piccole serie di componenti meccanici, anche in superleghe come nimonic e hastelloy.'),
 ('Come controllate i pezzi?', 'Con due macchine di misura e gli strumenti tradizionali, seguendo cicli di collaudo definiti dal nostro staff tecnico insieme al cliente.'),
]
CSS = """
:root{--font:'Rethink Sans',Arial,sans-serif;--bg:#fff;--ink:#0c1230;--blu:#2b3f98;--acc:#ccd2d8;--ch:#eceff2;--focus:#2b3f98;--err:#a3122a;--gut:clamp(20px,4.4vw,72px);--max:1480px}
""" + OSSA + """
h1,h2,h3{font-weight:700;letter-spacing:-.035em}
h2{font-size:clamp(38px,5.6vw,92px);line-height:.98}h3{font-size:clamp(21px,1.7vw,27px);letter-spacing:-.02em;line-height:1.2}
.btn{background:var(--blu);color:#fff}.btn.b{background:#fff;color:var(--ink)}
.nav{inset:0 0 auto;padding:16px var(--gut);transition:background-color .25s,color .25s}
.nav.su{background:rgba(255,255,255,.985)}
.nav .logo{display:flex;align-items:center;gap:12px;font-weight:700;font-size:20px;letter-spacing:-.02em}.nav .logo img{height:40px;width:auto}
.nav nav a{font-weight:500}.nav.scu{color:#fff}.nav.scu .logo img,.nav.aperta .logo img{filter:brightness(0) invert(1)}.nav.scu .btn{background:#fff;color:var(--ink)}
.burger{border:0}
#menu{background:var(--blu);color:#fff}#menu a{font-weight:700;letter-spacing:-.03em}
.hero{position:relative;height:100svh;min-height:620px;background:var(--acc);overflow:hidden}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.hero h1{position:absolute;left:var(--gut);right:var(--gut);top:50%;transform:translateY(-58%);font-size:clamp(52px,12.4vw,220px);line-height:.9;font-weight:800;letter-spacing:-.05em;color:#8b949e;text-shadow:0 2px 0 #fff,0 -2px 1px #6a737d}
.hero h1 span{display:block}.vivo h1{color:transparent;text-shadow:none}
.mazza{position:absolute;inset:0;background:var(--blu);transform:translateY(-104%);will-change:transform;color:#fff;box-shadow:0 30px 60px rgba(10,16,40,.45);visibility:hidden}
.vivo .mazza{visibility:visible}
.mazza b{position:absolute;left:var(--gut);bottom:3vw;font-size:clamp(80px,17vw,300px);line-height:.8;font-weight:800;letter-spacing:-.06em}
.banco{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(20px,3vw,44px);display:flex;gap:14px 40px;align-items:flex-end;justify-content:space-between;flex-wrap:wrap}
.banco p{max-width:33ch;font-size:19px;line-height:1.4;font-weight:500}
.prova{display:flex;background:#fff;padding:6px;grid-template-columns:none;gap:6px}
.prova input{border:0;width:min(290px,48vw);min-height:52px;font-weight:600;font-size:18px;background:#fff}
.prova .btn{flex:none}
html:not(.js) .prova{display:none}
.passa{position:relative;height:100svh;min-height:560px;overflow:hidden;background:#fff}
.passa figure{position:absolute;inset:0;margin:0}.passa img{width:100%;height:100%;object-fit:cover}
.passa .dopo{background:#fff}.passa .dopo img{object-fit:contain;padding:12vh 4vw 4vh 30vw}
.passa figcaption{position:absolute;left:var(--gut);bottom:clamp(34px,6vw,90px);font-size:clamp(44px,8vw,140px);font-weight:700;letter-spacing:-.045em;line-height:.92;max-width:7em}
.passa .prima figcaption{color:#fff}.passa .prima::after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(8,12,24,.72),rgba(8,12,24,.1) 60%)}.passa .prima figcaption{z-index:1}
.passa .mazza{visibility:hidden;z-index:3}.passa.driven .mazza{visibility:visible}
.passa:not(.driven){height:auto}.passa:not(.driven) figure{position:relative;height:80svh}
.lav .foto{overflow:hidden}.lav .foto img{width:100%}
.lav h2{max-width:12em}
.quattro{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:34px;margin-top:20px}.quattro p{margin-top:10px}
.presse{background:var(--ch)}
.presse .two{align-items:start;margin-top:50px}
.piano{position:relative;width:100%;aspect-ratio:2000/1400;background:#fff}
.piano i{position:absolute;left:0;bottom:0;border:2px solid #b8c0c9;border-left:0;border-bottom:0;transition:border-color .2s,opacity .2s}
.piano i.ok{border-color:var(--blu)}
.piano b{position:absolute;left:0;bottom:0;background:var(--blu);color:#fff;font-size:15px;font-weight:600;display:flex;align-items:flex-end;padding:8px 10px;overflow:hidden;white-space:nowrap}
.cur{display:grid;gap:6px;margin-bottom:22px}.cur label{display:flex;justify-content:space-between;font-weight:600;font-size:19px}
input[type=range]{width:100%;accent-color:var(--blu);height:34px}
.esito{font-size:clamp(28px,2.8vw,44px);font-weight:700;letter-spacing:-.03em;line-height:1.1;margin:10px 0 18px}
.lista li{display:flex;gap:16px;padding:7px 0;transition:opacity .2s}.lista b{min-width:4.2em}.lista li:not(.ok){opacity:.38}
.nota{margin-top:18px;font-size:16px;max-width:52ch}
.stampi{background:var(--blu);color:#fff;--focus:#fff}
.stampi .foto{overflow:hidden;aspect-ratio:4/3}.stampi .foto img{width:100%;height:100%;object-fit:cover}
.stampi ol{counter-reset:p}.stampi ol li{display:grid;grid-template-columns:3.2rem 1fr;padding:22px 0;border-top:1px solid rgba(255,255,255,.35)}
.stampi ol li::before{counter-increment:p;content:counter(p);font-size:26px;font-weight:700}
.stampi ol p{margin-top:6px;max-width:52ch}
.mec .two{align-items:center}.mec img{width:100%}.mec p{font-size:20px;max-width:40ch;margin-top:26px}
.mec .grande{font-size:clamp(44px,7.6vw,128px);font-weight:700;letter-spacing:-.05em;line-height:.92;margin-top:clamp(50px,7vw,110px)}
.mis{background:var(--ch)}.mis dl{display:grid;gap:0}.mis dl div{padding:22px 0;border-top:2px solid var(--ink)}.mis dt{font-weight:700;font-size:22px;letter-spacing:-.02em}.mis dd{margin:6px 0 0}
.storia p{font-size:clamp(27px,3.7vw,58px);font-weight:600;letter-spacing:-.03em;line-height:1.14;max-width:24em}
.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--acc)}.cont input,.cont textarea{background:#fff;border:2px solid #fff}.cont input:focus,.cont textarea:focus{border-color:var(--blu)}
.cont .big{display:block;font-size:clamp(34px,4.2vw,64px);font-weight:700;letter-spacing:-.04em;text-decoration:none;margin:26px 0}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.quattro{grid-template-columns:repeat(2,minmax(0,1fr))}.passa .dopo img{padding:14vh 5vw 34vh}}
@media (max-width:600px){.quattro{grid-template-columns:minmax(0,1fr);gap:24px}.banco p{font-size:17px}.prova{width:100%}.prova input{flex:1;width:auto;min-width:0}.lav .foto img{width:170%;max-width:none}.nav .logo span{font-size:18px}}
"""
R = ''.join(f'<i style="width:{w/20:g}%;height:{hh/14:.2f}%" data-l="{w}" data-h="{hh}"></i>' for t, w, hh, n, k in PRESSE)
L = ''.join(f'<li><b>{t} t</b><span>{n}, {k}, piano {w} x {hh} mm</span></li>' for t, w, hh, n, k in PRESSE)
PASSI = [('Disegno o campione', 'Si parte da quello che avete: un disegno, un file, un pezzo da rifare.'),
 ('Progetto', 'Lo stampo nasce sui nostri CAD, e i percorsi utensili arrivano direttamente in officina.'),
 ('Costruzione', 'Fresatrici CNC con corse fino a 3 metri ed elettroerosione a filo. Montaggio e aggiustaggio nel reparto di messa a punto.'),
 ('Prova in pressa', 'Lo stampo lavora sulle nostre presse e la prima campionatura passa dal collaudo.'),
 ('Pre-serie', 'Una piccola produzione di prova, per vedere come si comporta lo stampo.'),
 ('Consegna o produzione', 'Lo stampo parte per il vostro benestare, oppure resta da noi e produciamo i pezzi.')]
html = head(title='Officine Palazzoni, stampi e stampaggio lamiera a Colle di Val d’Elsa', desc='Costruzione stampi, stampaggio lamiera con presse da 80 a 400 tonnellate e meccanica di precisione. A Colle di Val d’Elsa, da circa 50 anni.',
 theme='#2b3f98', letter='P', fonts='family=Rethink+Sans:wght@400..800', css=CSS, faq=FAQ, js=['../shared/js/tre.js', 'sito.js'],
 ld={'@type': 'LocalBusiness', 'name': 'Officine Palazzoni Srl', 'telephone': '+39 0577 928257', 'email': 'info@officinepalazzoni.com', 'vatID': 'IT01505030526', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Località S. Marziale 15 int. 3', 'postalCode': '53034', 'addressLocality': 'Colle di Val d’Elsa', 'addressRegion': 'SI', 'addressCountry': 'IT'}})
html += f"""<body><script>document.documentElement.classList.add('js')</script><a class="skip" href="#main">Vai al contenuto</a>
{nav([('#stampaggio','Stampaggio'),('#presse','Presse'),('#stampi','Stampi'),('#meccanica','Meccanica'),('#collaudo','Collaudo')],'Mandateci il disegno','0577 928257','<img src="img/logo.png" width="250" height="250" alt=""><span>Officine Palazzoni</span>')}
<main id="main" tabindex="-1">
<section class="hero" data-pressa>
<canvas aria-hidden="true"></canvas>
<h1><span>Diamo forma </span><span>alla lamiera</span></h1>
<div class="mazza" aria-hidden="true"><b>400 t</b></div>
<div class="banco"><div><p>Stampi, stampaggio e meccanica di precisione a Colle di Val d’Elsa.</p><a class="btn" href="#contatti" style="margin-top:18px">Mandateci il disegno</a></div>
<form class="prova" data-conia><label class="sr" for="conio">Un nome o un codice da coniare nella lamiera</label><input id="conio" maxlength="18" placeholder="Il vostro nome" autocomplete="off"><button class="btn">Coniatelo</button></form></div>
</section>
<section class="passa" data-passa aria-label="Dallo stampo al pezzo">
<figure class="dopo">{img('pezzo.webp',1500,1377,'Il pezzo in lamiera stampata uscito dallo stampo')}<figcaption>Il pezzo che&nbsp;ne&nbsp;esce.</figcaption></figure>
<figure class="prima">{img('stampo.webp',2000,1696,'Uno stampo in acciaio con quattro colonne di guida, nell’officina di Colle')}<figcaption>Lo stampo che facciamo.</figcaption></figure>
<div class="mazza" aria-hidden="true"></div>
</section>
<section class="lav pad" id="stampaggio"><div class="wrap"><h2 data-split>Quattro modi di lavorare la lamiera, un solo reparto</h2></div>
<div class="foto">{img('pezzi.webp',2000,1008,'Cinque pezzi in lamiera stampata: un parafango, due carter, un anello e un guscio')}</div>
<div class="wrap quattro"><div><h3>Imbutitura</h3><p>La lamiera piana scende nello stampo e prende volume, come in un parafango.</p></div><div><h3>Piegatura</h3><p>Angoli e bordi, uguali dal primo pezzo all’ultimo.</p></div><div><h3>Tranciatura</h3><p>Contorni, fori e asole tagliati in un colpo.</p></div><div><h3>Coniatura</h3><p>Il punzone lascia il suo disegno nel metallo: è quella che avete provato in cima alla pagina.</p></div></div></section>
<section class="presse pad" id="presse"><div class="wrap"><h2 data-split>Quanto è grande il vostro pezzo?</h2>
<div class="two even" data-scelta><div><div class="piano" aria-hidden="true">{R}<b></b></div><p class="nota">I contorni sono i piani di lavoro delle nostre dodici presse, in scala tra loro.</p></div>
<div><div class="cur"><label for="lun">Lunghezza <output data-ol>900 mm</output></label><input type="range" id="lun" min="100" max="2000" step="20" value="900"></div>
<div class="cur"><label for="lar">Larghezza <output data-oa>600 mm</output></label><input type="range" id="lar" min="50" max="1400" step="10" value="600"></div>
<p class="esito" role="status" data-esito>Dodici presse da 80 a 400 tonnellate</p><ul class="lista">{L}</ul>
<p class="nota">È un primo orientamento: sul piano deve stare anche lo stampo. La pressa giusta la scegliamo noi, sul disegno.</p></div></div></div></section>
<section class="stampi pad" id="stampi"><div class="wrap"><h2 data-split>Dal vostro disegno allo stampo finito</h2><div class="two" style="margin-top:60px"><div><div class="foto">{img('stampo-grande.webp',1200,900,'Uno stampo di grandi dimensioni aperto sul banco',c='" data-drift="',)}</div><div style="margin-top:20px">{video('video/2234.mp4','img/v-2234.jpg')}</div></div>
<ol>{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a, b in PASSI)}</ol></div></div></section>
<section class="mec pad" id="meccanica"><div class="wrap"><div class="two even"><div><h2 data-split>Meccanica di precisione, anche per un pezzo solo</h2><p>Torni CNC, centri di lavoro, frese a 4 assi ed elettroerosione. Prototipi, pezzi unici e piccole serie per aeronautica, oil &amp; gas e automotive.</p></div><div>{img('girante.webp',1100,825,'Un cilindro in acciaio con scanalature elicoidali lavorate dal pieno')}</div></div>
<p class="grande" style="max-width:none" data-bright>Acciaio, alluminio, nimonic, hastelloy.</p></div></section>
<section class="mis pad" id="collaudo"><div class="wrap two"><h2 data-split>Due reparti di collaudo</h2><dl><div><dt>Macchina di misura Poli</dt><dd>Manuale, campo 2000 x 1000 x 1000 mm.</dd></div><div><dt>Macchina di misura Coord 3</dt><dd>A controllo numerico, con testina motorizzata.</dd></div><div><dt>Superfici complesse</dt><dd>Un programma dedicato confronta la forma del pezzo con quella richiesta.</dd></div><div><dt>Carte di controllo e capacità di processo</dt><dd>Teniamo sotto controllo la produzione con carte XR e indici Cp, Cpk, Cm e Cmk.</dd></div></dl></div></section>
<section class="storia pad"><div class="wrap"><p data-bright>Circa 50 anni fa Roberto Palazzoni apriva la Elsastampi, piccolo costruttore di stampi per lamiera. Oggi le Officine Palazzoni progettano, costruiscono, stampano e collaudano, tutto in casa.</p></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Prima di chiamarci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two"><div><h2 data-split>Mandateci il disegno</h2><a class="big" href="tel:+390577928257">0577 928257</a><address>Località S. Marziale 15 int. 3<br>53034 Colle di Val d’Elsa (SI)<br><a href="mailto:info@officinepalazzoni.com">info@officinepalazzoni.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Officine+Palazzoni+Colle+di+Val+d%27Elsa" target="_blank" rel="noopener">Apri in Google Maps</a></address></div>
{form('info@officinepalazzoni.com','Richiesta dal sito','Che pezzo vi serve? Materiale, misure, quantità','Prepara l’email')}</div></section>
</main><footer><div class="wrap"><span>Officine Palazzoni Srl, P.IVA 01505030526</span><span>Sul disegno rispondiamo noi, dall’officina.</span></div></footer></body></html>"""
write(S + '/index.html', html)
