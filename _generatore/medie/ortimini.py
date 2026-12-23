"""Ortimini Fonderia: getti in alluminio a San Gimignano.
Direzione: alluminio chiaro e luce da studio, un solo grottesco moderno, molta aria. Il caldo sta solo nel metallo.
Momento forte: l'alluminio liquido prende la forma dei getti veri di Ortimini, si raffredda e diventa la loro foto."""
from comune import *
CSS = OSSA + """
:root{--bg:#eef0f2;--ink:#0e1216;--soft:#565e67;--red:#d0121b;--focus:#d0121b;--err:#a30d13;--gut:clamp(20px,3.4vw,60px);--max:1560px;--font:"Funnel Sans",system-ui,sans-serif}
body{font-size:18px}
h1,h2,h3,.logo,.big{font-family:"Funnel Display",var(--font);font-weight:500;letter-spacing:-.045em}
h2{font-size:clamp(38px,5.4vw,96px);line-height:.98}
.btn{background:var(--red);color:#fff;border-radius:100px;padding:0 30px;min-height:56px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--ink)}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);transition:background-color .25s}
.nav.giu{background:var(--bg)}
.logo{font-size:27px}
#menu{background:var(--ink);color:#fff}
.hero{position:relative;height:max(100svh,620px);overflow:hidden;background:linear-gradient(160deg,#f7f8f9 10%,#dfe3e7 58%,#c9cfd5)}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;display:none}
.viva canvas{display:block}.viva [data-pezzo] img{visibility:hidden}
[data-pezzo]{position:absolute;right:clamp(-10px,3vw,70px);top:50%;translate:0 -52%;width:min(56vw,88svh);aspect-ratio:1}
[data-pezzo] img{width:100%;height:100%}
.hero .t{position:relative;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:clamp(28px,5vh,56px);pointer-events:none}
.hero .t>*{pointer-events:auto}
h1{font-size:clamp(50px,min(8.3vw,15.6svh),164px);line-height:.9;letter-spacing:-.06em;margin-bottom:clamp(22px,4vh,44px)}h1 span{display:block}
.hero .g{display:flex;flex-wrap:wrap;gap:22px 34px;align-items:center;justify-content:space-between}
.hero .c{display:flex;gap:16px 30px;align-items:center;flex-wrap:wrap}.hero .c p{max-width:36ch;font-size:19px;line-height:1.4}
.scelta{display:flex;gap:4px}.scelta button{min-height:44px;padding:0 18px;border-radius:100px;font-weight:500;color:var(--soft);transition:background-color .2s,color .2s,transform .16s}
.scelta button[aria-pressed=true]{background:rgba(255,255,255,.82);color:var(--ink)}.scelta button:active{transform:scale(.97)}
.per .big{font-size:clamp(31px,4.35vw,78px);line-height:1.04;max-width:19em}
.per .due{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px clamp(30px,6vw,110px);margin-top:clamp(40px,6vw,100px);padding-left:33%}.per .due p{color:var(--soft);font-size:20px;max-width:34ch}
.proc{position:relative;color:#fff;background:#160b06;min-height:100svh;display:flex;flex-direction:column;justify-content:space-between;padding:clamp(80px,9vw,130px) 0 clamp(30px,4vw,60px);overflow:hidden}
.proc .vid{position:absolute;inset:0;aspect-ratio:auto}.proc .vid::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(14,7,3,.8),rgba(14,7,3,.3) 34%,rgba(14,7,3,.1) 48%,rgba(14,7,3,.88) 86%);pointer-events:none}.proc .vid>button{bottom:auto;top:clamp(84px,9vw,130px);right:var(--gut)}
.proc .wrap{position:relative;pointer-events:none}.proc h2{max-width:min(9em,100% - 70px)}
.proc ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px clamp(24px,4vw,80px)}
.proc h3{font-size:clamp(27px,2.7vw,46px);line-height:1.02;margin-bottom:14px}.proc li p{max-width:34ch;color:#f3e9e3}
.lega .capo{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px 60px}.lega .capo p{max-width:38ch;color:var(--soft);font-size:20px}
.lega dl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(40px,6vw,100px)}
.lega dl div{padding:0 clamp(14px,1.8vw,32px) 0;border-left:1px solid #c3c9cf}.lega dl div:first-child{padding-left:0;border:0}
.lega dt b{display:block;font:500 clamp(96px,11.6vw,220px)/1 "Funnel Display",sans-serif;letter-spacing:-.07em;margin-bottom:clamp(6px,1vw,16px);background:linear-gradient(174deg,#cfd5da 18%,#8d97a1 40%,#3d4650 56%,#c2c9cf 62%,#7c8791 86%);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 .08em .14em 0;margin-right:-.1em}
.lega dt{font-weight:600;font-size:21px}.lega dd{margin:6px 0 0;color:var(--soft);max-width:26ch}
.cons{background:var(--ink);color:#fff}
.cons .capo{color:#aeb7c0;font-size:20px}
.cons h2{font-size:clamp(26px,2.4vw,40px);letter-spacing:-.03em}
.cons .big{min-height:2.05em;font-size:clamp(38px,6.3vw,116px);line-height:1;max-width:14em;margin:clamp(22px,3vw,46px) 0 clamp(34px,4vw,64px)}
.cons fieldset{border:0;padding:0;margin:0 0 34px;display:flex;flex-wrap:wrap;gap:10px}
.cons label{position:relative;cursor:pointer}.cons input{position:absolute;inset:0;width:100%;height:100%;min-height:0;margin:0;opacity:0;cursor:pointer}
.cons label span{display:block;padding:15px 24px;border-radius:100px;background:#252c33;font-weight:500;transition:background-color .18s,color .18s,transform .16s}
.cons label:active span{transform:scale(.97)}.cons input:checked+span{background:#fff;color:var(--ink)}.cons input:focus-visible+span{outline:3px solid #fff;outline-offset:3px}
@media (hover:hover) and (pointer:fine){.cons input:not(:checked):hover+span{background:#38414a}.cons .btn:hover{background:#fff;color:var(--ink)}}
.contr ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(34px,4vw,64px) clamp(24px,4vw,70px)}.contr h3{font-size:clamp(25px,2.1vw,34px);margin-bottom:8px}.contr li p{color:var(--soft);max-width:34ch}
.storia{padding-top:0}.storia .g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}
.storia .g>img{width:100%;height:100%;min-height:clamp(280px,38vw,640px);object-fit:cover;border-radius:clamp(14px,1.6vw,28px)}
.storia ol{margin-top:clamp(30px,4vw,64px)}.storia li{display:grid;grid-template-columns:4.4em minmax(0,1fr);gap:20px;padding:16px 0;border-top:1px solid #c3c9cf}.storia b{font-weight:600}.storia li p{color:var(--soft)}
.faq{background:#fff}.faq details{border-bottom:1px solid #d5dade}.faq summary{padding:24px 0}.faq h3{font-size:clamp(21px,1.6vw,26px);line-height:1.25;letter-spacing:-.025em}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:58ch}
.end{background:linear-gradient(200deg,#f7f8f9,#d3d8dd)}.end h2{font-size:clamp(44px,6.6vw,120px)}.end .lead{margin:24px 0 34px;max-width:36ch;font-size:20px}
.end input,.end textarea{background:#fff;border:1px solid #fff;border-radius:12px}
footer{padding:30px 0;font-size:15px;color:var(--soft);background:#d3d8dd}
@media (max-width:960px){h1{font-size:clamp(50px,min(15.2vw,10.5svh),120px);margin-bottom:18px}
[data-pezzo]{top:66px;translate:0;right:50%;transform:translateX(50%);width:min(104vw,48svh)}
.hero .c p{font-size:17px}.scelta{order:-1;margin-left:-14px}.scelta button{padding:0 14px}
.per .due{padding:0;grid-template-columns:minmax(0,1fr)}.proc ul{grid-template-columns:minmax(0,1fr);gap:22px;margin-top:46svh}
.lega dl{grid-template-columns:repeat(2,minmax(0,1fr));gap:50px 0}.lega dl div:nth-child(odd){padding-left:0;border:0}.lega dt b{font-size:clamp(88px,26vw,190px)}
.cons .big{min-height:5.2em}.storia .g{grid-template-columns:minmax(0,1fr)}.storia .g>img{min-height:0;height:auto}}
@media (max-width:480px){.contr ul{grid-template-columns:minmax(0,1fr)}.hero .c .btn{width:100%}}
"""
FAQ = [
 ('Partite dal nostro disegno?','Sì. Produciamo getti in lega di alluminio su specifica del cliente, per fusione in terra e per pressofusione.'),
 ('Fate anche pezzi grandi?','Sì, con la formatura in terra manuale, che usiamo proprio per i getti di grande dimensione.'),
 ('Ci consegnate il pezzo già lavorato?','Sì. Oltre al getto grezzo possiamo fornirlo lavorato, collaudato a tenuta, verniciato o assemblato.'),
 ('Come controllate la qualità?','Con prove distruttive e non distruttive, analisi spettrometriche e prove meccaniche. Abbiamo la certificazione ISO 9001 dal 2007.'),
]

GETTI = [('collettore','Collettore','Collettore in alluminio con tre bocche'),('baty','Scatola','Scatola in alluminio pressofuso con due aperture ovali'),('supporto','Supporto','Supporto in alluminio con sedi per viti')]
CONS = [('sbavati e sabbiati','Sbavato e sabbiato'),('lavorati a macchina','Lavorato a macchina'),('collaudati a tenuta','Collaudato a tenuta'),('verniciati','Verniciato'),('assemblati','Assemblato')]
sc = ''.join(f'<button type="button" data-getto="{i}" data-foto="img/pezzo-{n}.webp" aria-pressed="{str(i==0).lower()}">{t}</button>' for i,(n,t,_) in enumerate(GETTI))
html = head(title='Ortimini Fonderia, getti in alluminio a San Gimignano', desc='Fonderia di alluminio a San Gimignano. Fusione in terra e pressofusione, getti grezzi, lavorati, verniciati o assemblati, su vostro disegno. ISO 9001 dal 2007.', theme='#0e1216', letter='O',
 fonts='family=Funnel+Display:wght@500&family=Funnel+Sans:wght@400;500;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/pezzi.webp">\n',
 ld={'@type':'Organization','name':'Ortimini Fonderia Srl','foundingDate':'1991','telephone':'+39 0577 945013','email':'vendite@fonderiaortimini.com','vatID':'01391220520','address':{'@type':'PostalAddress','streetAddress':'Via Fonte di Campaino 20/22','postalCode':'53037','addressLocality':'San Gimignano','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#processi','Come fondiamo'),('#leghe','Le leghe'),('#consegna','Consegna'),('#storia','La fonderia')],'Mandateci un disegno','0577 945013','Ortimini')}
<main id="main">
<section class="hero" data-colata><div data-pezzo>{img('pezzo-collettore.webp',768,768,GETTI[0][2],eager=True)}</div><canvas aria-hidden="true"></canvas>
<div class="wrap t"><h1><span>Dal metallo</span> <span>liquido al</span> <span>vostro pezzo</span></h1><div class="g"><div class="c"><a class="btn" href="#contatti">Mandateci un disegno</a><p>Fonderia di alluminio a San Gimignano. Dal getto unico di grandi dimensioni alla serie.</p></div><div class="scelta" role="group" aria-label="Alcuni getti usciti da qui">{sc}</div></div></div></section>
<section class="per pad"><div class="wrap"><p class="big">Fondiamo supporti motore, scatole di trasmissione, pompe, distributori oleodinamici e compressori.</p><div class="due"><p>Lavorano su auto, barche e trattori. Ma anche in edilizia, nell’arredamento, negli stampi e nelle macchine tessili.</p><p>Partiamo dal vostro disegno. La fusione dà forme cave, curve e nervature che dal pieno non si possono ricavare.</p></div></div></section>
<section class="proc" id="processi">{video('video/2861.mp4','img/v-2861.jpg')}<div class="wrap"><h2>Tre modi di riempire uno stampo</h2></div><div class="wrap"><ul>
<li><h3>Terra verde automatica</h3><p>Lo stampo in sabbia si forma a macchina. È il processo per le serie, con getti uguali uno all’altro.</p></li>
<li><h3>Terra a mano</h3><p>La formatura la fanno le persone. Serve per i getti di grandi dimensioni.</p></li>
<li><h3>Pressofusione</h3><p>Il metallo entra in pressione in uno stampo d’acciaio. Superfici più lisce e dettagli più fini.</p></li></ul></div></section>
<section class="lega pad" id="leghe"><div class="wrap"><div class="capo"><h2>Quattro leghe,<br>quattro lavori</h2><p>Diteci dove lavorerà il pezzo e scegliamo insieme cosa mettere nell’alluminio.</p></div><dl><div><dt><b aria-hidden="true">Si</b>Silicio</dt><dd>Riempie bene lo stampo, anche dove le pareti sono sottili.</dd></div><div><dt><b aria-hidden="true">Mg</b>Magnesio</dt><dd>Resiste alla corrosione, anche in ambiente marino.</dd></div><div><dt><b aria-hidden="true">Cu</b>Rame</dt><dd>Per i pezzi che devono sopportare carichi importanti.</dd></div><div><dt><b aria-hidden="true">Ni</b>Nichel</dt><dd>Per chi lavora ad alte temperature.</dd></div></dl></div></section>
<section class="cons pad" id="consegna"><div class="wrap" data-consegna><h2>Come lo volete ricevere?</h2><p class="big" data-frase role="status">Grezzo, lavorato, collaudato, verniciato o assemblato.</p><fieldset><legend class="sr">Stato di consegna dei getti</legend>{''.join(f'<label><input type="checkbox" value="{v}"><span>{t}</span></label>' for v,t in CONS)}</fieldset><a class="btn" href="#contatti">Mandateci un disegno</a></div></section>
<section class="contr pad"><div class="wrap two"><h2>Prima di partire, si controlla</h2><ul><li><h3>Composizione</h3><p>L’analisi spettrometrica dice esattamente cosa c’è nella lega.</p></li><li><h3>Resistenza</h3><p>Prove meccaniche e prove distruttive sui campioni.</p></li><li><h3>Integrità</h3><p>Controlli non distruttivi: il pezzo si verifica senza rovinarlo.</p></li><li><h3>ISO 9001</h3><p>Certificati dal 2007 per fusione e pressofusione su specifica del cliente.</p></li></ul></div></section>
<section class="storia pad" id="storia"><div class="wrap g">{img('sede.jpg',600,399,'La sede della fonderia a San Gimignano')}<div><h2>In famiglia dal 1972</h2><ol><li><b>1958</b><p>L’inizio dell’attività.</p></li><li><b>1972</b><p>Diventa un’impresa familiare, con gli attuali soci.</p></li><li><b>1991</b><p>Nasce la Ortimini Fonderia Srl e la formatura passa da manuale ad automatica.</p></li><li><b>2007</b><p>Arriva la certificazione ISO 9001.</p></li></ol></div></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandateci un disegno</h2><p class="lead">Descrivete il pezzo in due righe. Il disegno si allega all’email che si apre alla fine.</p><address>Ortimini Fonderia Srl<br>Via Fonte di Campaino 20/22, 53037 San Gimignano (Siena)<br><a href="tel:+390577945013">0577 945013</a><br><a href="mailto:vendite@fonderiaortimini.com">vendite@fonderiaortimini.com</a><br>Lunedì-venerdì, 9-13 e 15-18<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Ortimini+Fonderia+San+Gimignano" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('vendite@fonderiaortimini.com','Richiesta di offerta dal sito','Che pezzo vi serve? Misure, quantità, impiego','Mandateci un disegno')}</div></section>
</main>
<footer><div class="wrap"><span>Ortimini Fonderia Srl, P.IVA 01391220520</span><span>Foto dei getti e della sede: archivio Ortimini. Il video della colata è illustrativo.</span></div></footer>
</body></html>"""
write('ortimini/index.html', html)
