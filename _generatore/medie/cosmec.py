"""Cosmec Technology: centri di lavoro CNC per legno, plastica, alluminio e compositi.
Direzione: uno showroom. Parete grigio caldo, pavimento rosso come la livrea, le macchine bianche appoggiate sopra.
Momento forte: la fila di macchine vere che scorre con la pagina."""
from comune import *
CSS = OSSA + """
:root{--bg:#ebe8e4;--ink:#231d1b;--soft:#5d5450;--red:#c4161c;--deep:#8f0d13;--wall:#d3cdc7;--focus:#c4161c;--err:#a30d13;--gut:clamp(20px,4.5vw,76px);--max:1400px;--font:"Familjen Grotesk",system-ui,sans-serif}
body{font-size:18px}
h1,h2,h3,.logo{font-weight:600;letter-spacing:-.035em}
h2{font-size:clamp(36px,5vw,80px);line-height:1}
.btn{background:var(--red);color:#fff}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--deep)}}
.nav{top:0;left:0;right:0;padding:12px var(--gut);background:var(--bg)}
.logo{font-size:28px;color:var(--red)}
#menu{background:var(--red);color:#fff}
.hero{background:linear-gradient(var(--wall) 0 var(--riga),var(--red) var(--riga));--riga:74%;min-height:max(100svh,680px);display:flex;flex-direction:column;overflow:hidden}
.hero .top{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:18px 60px;align-items:end;padding-top:clamp(90px,13vh,130px)}
h1{font-size:clamp(42px,min(6vw,10.5vh),112px);line-height:.95;letter-spacing:-.05em;max-width:10em}
.hero .top p{font-size:clamp(18px,1.35vw,21px);max-width:32ch;margin-bottom:18px}
.track{flex:1;display:flex;align-items:stretch;overflow-x:auto;scroll-snap-type:x proximity;padding:0 var(--gut);gap:clamp(40px,6vw,110px);position:relative;scrollbar-width:none}
.track::-webkit-scrollbar{display:none}
.guidata .track{overflow:visible;width:max-content}
.track li{flex:none;width:clamp(290px,33vw,540px);scroll-snap-align:center;display:grid;grid-template-rows:minmax(0,1fr) auto;color:#fff}
.track .m{position:relative;min-height:clamp(210px,34vh,400px)}
.track img{position:absolute;inset:auto 0 0;width:100%;height:100%;object-fit:contain;object-position:0 100%}
.track .t{padding:12px 0 clamp(20px,3.4vh,34px);display:grid;grid-template-columns:auto 1fr;gap:2px 20px;align-items:baseline}
.track h2{font-size:clamp(26px,2.4vw,38px);line-height:1.1}.track .t p{grid-column:1/-1;max-width:40ch;line-height:1.4}
.track a{justify-self:end;text-underline-offset:5px;padding:6px 0}
.abb{padding-top:clamp(80px,10vw,150px)}
.mats{display:flex;flex-wrap:wrap;gap:0 clamp(18px,2.4vw,40px);margin:clamp(24px,3vw,44px) 0}
.mats button{font-size:clamp(24px,2.9vw,46px);font-weight:600;letter-spacing:-.04em;line-height:1.35;color:#746a65;padding:2px 0;border-bottom:4px solid transparent;transition:color .18s,border-color .18s}
.mats [aria-pressed=true]{color:var(--red);border-color:var(--red)}
.griglia{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:34px clamp(16px,2.4vw,40px)}
.griglia li{transition:opacity .28s cubic-bezier(.2,.8,.2,1),transform .28s cubic-bezier(.2,.8,.2,1);transform-origin:50% 100%}.griglia li.no{opacity:.16;transform:scale(.88)}
.griglia img{height:clamp(110px,12vw,190px);width:100%;object-fit:contain;object-position:50% 100%}
.griglia h3{font-size:21px;margin-top:14px;letter-spacing:-.02em}.griglia p{color:var(--soft);font-size:16px;line-height:1.4;margin-top:4px}
.esito{display:flex;flex-wrap:wrap;gap:16px 30px;align-items:center;margin-top:36px;font-size:21px}
.taglio{display:grid;grid-template-columns:minmax(0,2.35fr) minmax(0,1fr);gap:clamp(10px,1.2vw,18px);padding:clamp(80px,10vw,150px) 0 0}
.taglio>img{width:100%;height:clamp(420px,56vw,860px);object-fit:cover;object-position:30% 50%}.taglio .vid{aspect-ratio:auto;height:clamp(420px,56vw,860px)}
.dice{padding:clamp(60px,8vw,120px) 0}
.dice p{font-weight:600;font-size:clamp(28px,4vw,62px);line-height:1.12;letter-spacing:-.04em;max-width:21em}
.anni{background:var(--red);color:#fff}
.anni .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.6vw,26px);align-items:end;margin-top:clamp(30px,5vw,70px)}
.anni img{width:100%}.anni figure:nth-child(1){grid-column:1/8}.anni figure:nth-child(2){grid-column:8/13}.anni figure:nth-child(3){grid-column:1/6}.anni figure:nth-child(4){grid-column:6/13}
.anni figcaption{padding-top:12px;font-size:17px}
.anni .lead{max-width:44ch;font-size:20px;margin-top:20px}
.opz .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px clamp(14px,2vw,32px);margin-top:clamp(30px,4vw,60px)}
.opz img{width:100%;aspect-ratio:3/2;object-fit:cover}.opz h3{font-size:24px;margin:16px 0 6px}.opz p{color:var(--soft);max-width:36ch}
.serv{background:var(--ink);color:#fff}
.serv .n{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px clamp(30px,6vw,100px);margin:clamp(36px,5vw,70px) 0}
.serv .n b{display:block;font-size:clamp(76px,12vw,190px);font-weight:600;letter-spacing:-.07em;line-height:.9}.serv .n p{font-size:19px;max-width:32ch;margin-top:14px;color:#dcd4cf}
.serv ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px clamp(20px,4vw,60px)}.serv li p{color:#cfc6c1;max-width:40ch}.serv h3{font-size:25px;margin-bottom:8px}
.serv .nota{color:#b7aca6;font-size:16px;margin-top:34px}
.faq details{border-bottom:2px solid #cbc4bd}.faq summary{padding:22px 0}.faq h3{font-size:21px;letter-spacing:-.015em;line-height:1.3}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--wall)}.end .lead{font-size:20px;margin:22px 0 34px;max-width:40ch}
.end input,.end textarea{background:#fff;border:1.5px solid #857a73}
footer{background:var(--ink);color:#cfc6c1;padding:34px 0;font-size:15px}
@media (max-width:960px){.hero{--riga:72%}.hero .top{grid-template-columns:minmax(0,1fr)}.hero .top p{max-width:44ch}h1{font-size:clamp(42px,12.4vw,80px)}
.track li{width:78vw}.track .m{min-height:200px}.track .t{min-height:150px;align-content:start}
.griglia{grid-template-columns:repeat(2,minmax(0,1fr))}.griglia li.no{display:none}
.taglio{grid-template-columns:minmax(0,1fr)}.taglio>img{height:62vw}.taglio .vid{height:auto;aspect-ratio:1}
.anni figure:nth-child(n){grid-column:1/-1}.opz .g{grid-template-columns:repeat(2,minmax(0,1fr))}.serv ul{grid-template-columns:minmax(0,1fr)}}
"""
FILA = [('smart30','Smart 30',601,488,'Centro di lavoro con barre e ventose, 3 o 5 assi. Da 3 a 9 metri di lunghezza.','la Smart 30'),
 ('fox','Fox',564,398,'Il primo CNC: piano fisso e quattro zone di vuoto. Da 2,4 a 4,1 metri, anche a 5 assi.','la Fox'),
 ('conquest','Conquest',617,333,'Portale mobile ad anello chiuso, per spessori importanti e lavoro continuo.','la Conquest 255, 515 o 715'),
 ('nr','Serie NR',558,441,'La Cosmec classica, a portale fisso. Da 3 a 6 assi, costruita sulle vostre misure.','la serie NR'),
 ('idea','Idea',529,430,'Per modelli e compositi, con traversa in alto e corsa verticale di 1,2 metri.','la Idea'),
 ('smart30xl','Smart 30 XL',589,341,'Come la Smart 30, con 1,6 metri di profondità e ponte aperto.','la Smart 30 XL'),
 ('sm','Multilame SM',579,498,'Seghe circolari multilame per la prima lavorazione del legno, fino a 120 mm.','la multilame SM')]
MAT = [('legno','Legno','legno'),('allu','Alluminio','alluminio'),('plast','Plastica','plastica'),('comp','Compositi e modelli','compositi e modelli'),('carta','Cartone e gomma','cartone e gomma'),('serr','Serramenti','serramenti'),('nest','Nesting','pannelli in nesting'),('riv','Rivestimenti esterni','rivestimenti esterni')]
ABB = [('smart30','Smart 30','Barre mobili e ventose','legno allu plast comp riv',601,488),('smart30xl','Smart 30 XL','1,6 metri in Y','legno allu plast comp riv',589,341),('fox','Fox 13, 16, 22','Piano in bachelite','legno allu plast comp carta nest riv',564,398),
 ('conquest','Conquest 255, 515, 715','Fino a 16 zone di vuoto','legno allu plast comp nest riv',617,333),('conquest6200','Conquest 3200-6200','Tavole fino a 6,2 metri','legno serr',590,395),('nr','NR a portale','Su misura, 3-6 assi','legno allu plast comp riv',558,441),
 ('nr2','NR a più tavole','Teste e piani multipli','legno allu plast comp riv',604,322),('nr5','NR a 5 assi','Due teste, due tavole','legno allu plast comp riv',529,438),('idea','Idea','Mandrino fino a 30 kW','allu plast comp',529,430),('sm','Multilame SM','Prima lavorazione','legno',579,498)]
FAQ = [
 ('Quale macchina serve per cominciare con il CNC?','La Fox è pensata per questo. Ha un piano di lavoro fisso, l’uso è semplice e la struttura è la stessa, in acciaio elettrosaldato, delle macchine più grandi.'),
 ('Costruite anche macchine su misura?','Sì. La serie NR si può configurare in dimensioni, numero di teste, portautensili e assi, da 3 a 6.'),
 ('Abbiamo una Cosmec di qualche anno fa. Conviene cambiarla?','Non sempre. Con il retrofitting si sostituiscono controllo numerico, azionamenti, motori e organi di trasmissione. La valutazione dei nostri tecnici è gratuita.'),
 ('Vi occupate anche di software e formazione?','Sì. Facciamo corsi di programmazione su CNC e prepariamo gratuitamente i preventivi per i pacchetti software.'),
 ('Fate assistenza anche all’estero?','Sì, direttamente e con una rete di rivenditori in tutto il mondo. Molti problemi si risolvono con la diagnostica remota.'),
]
fila = ''.join(f'<li><div class="m">{img(f+".webp",w,hh,n+" di Cosmec",eager=i<3)}</div><div class="t"><h2>{n}</h2><a href="#contatti" data-oggetto="Vorrei informazioni e un preventivo per {q}.">Chiedete il prezzo</a><p>{t}</p></div></li>' for i,(f,n,w,hh,t,q) in enumerate(FILA)).replace(' fetchpriority=high','')
mats = ''.join(f'<button type="button" data-mat="{k}" data-nome="{x}" aria-pressed="false">{n}</button>' for k,n,x in MAT)
grid = ''.join(f'<li data-per="{p}">{img(f+".webp",w,hh,"")}<h3>{n}</h3><p>{t}</p></li>' for f,n,t,p,w,hh in ABB)
def op(f,hh,w,t,p): return f'<div>{img(f+".jpg",w,hh,t)}<h3>{t}</h3><p>{p}</p></div>'
html = head(title='Cosmec Technology, centri di lavoro CNC costruiti a Poggibonsi dal 1960', desc='Centri di lavoro a controllo numerico da 3 a 6 assi per legno, alluminio, plastica e compositi, e seghe multilame. Costruiti a Poggibonsi dal 1960.', theme='#c4161c', letter='C',
 fonts='family=Familjen+Grotesk:wght@400;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/smart30.webp">\n',
 ld={'@type':'Organization','name':'Cosmec Technology Srl','foundingDate':'1960','telephone':'+39 0577 988010','email':'sales@cosmecsrl.com','address':{'@type':'PostalAddress','streetAddress':'Località Fosci 28','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#macchine','Trovate la macchina'),('#storia','Dal 1960'),('#service','Service'),('#domande','Domande')],'Chiedete un’offerta','0577 988010','Cosmec')}
<main id="main">
<section class="hero" data-fila><div class="wrap top"><h1 data-intro>Centri di lavoro CNC, costruiti a Poggibonsi</h1><div><p>Fresano, forano e tagliano legno, alluminio, plastica e compositi. Ne lavorano più di 2.500 nel mondo.</p><a class="btn" href="#contatti">Chiedete un’offerta</a></div></div>
<ul class="track" data-track>{fila}</ul></section>
<section class="abb" id="macchine"><div class="wrap" data-abbina><h2 data-split>Che cosa lavorate?</h2><div class="mats" role="group" aria-label="Materiale">{mats}</div><ul class="griglia">{grid}</ul><div class="esito"><span data-quante role="status"></span><a class="btn" href="#contatti" data-chiedi>Chiedete un’offerta</a></div></div></section>
<div class="taglio">{img('fresata.jpg',1900,1267,'Un disco utensile lavora il bordo di un pannello di legno multistrato')}{video('video/39695.mp4','img/v-39695.jpg',720,1280)}</div>
<section class="dice"><div class="wrap"><p data-bright>Le nostre strutture sono volutamente più robuste del necessario. Una macchina che non vibra taglia dritto, anche dopo anni di turni.</p></div></section>
<section class="anni pad" id="storia"><div class="wrap"><h2 data-split>La terza generazione costruisce ancora macchine</h2><p class="lead">Abbiamo cominciato nel 1960. Da allora sono uscite più di 10.000 multilame e oltre 2.500 centri a controllo numerico.</p><div class="g">
<figure>{img('ieri.jpg',800,533,'Foto in bianco e nero dell’officina Cosmec con gli operai ai banchi')}<figcaption>L’officina di ieri</figcaption></figure><figure>{img('ieri-0.jpg',800,533,'Macchine allineate nell’officina storica')}<figcaption>Le macchine di allora</figcaption></figure>
<figure>{img('montaggio.jpg',800,533,'Un tecnico monta l’elettronica di una macchina')}<figcaption>Il montaggio dell’elettronica</figcaption></figure><figure>{img('oggi.jpg',800,533,'Il reparto di montaggio di oggi, con le macchine bianche e rosse')}<figcaption>Il reparto di oggi, in località Fosci</figcaption></figure></div></div></section>
<section class="opz pad"><div class="wrap"><h2 data-split>Si configura sul vostro lavoro</h2><div class="g">
{op('cinque-assi',533,800,'Testa a 5 assi','Rotazione continua per lavorare il pezzo su tutti i lati senza spostarlo.')}
{op('led',367,550,'Barre con LED','I LED indicano dove mettere barre e ventose per il pezzo successivo.')}
{op('carico',367,550,'Carico automatico','Le ventose prelevano il pannello e lo portano in macchina.')}
{op('lama',367,550,'Lama oscillante','Per tagliare materiali morbidi come gomma e cartone.')}
</div></div></section>
<section class="serv pad" id="service"><div class="wrap"><h2 data-split>Quando si ferma, conta chi risponde</h2><div class="n"><div><b>93%</b><p>degli interventi di assistenza eseguiti entro 24 ore</p></div><div><b>98%</b><p>degli ordini di ricambi evasi</p></div></div><ul>
<li><h3>Diagnostica remota</h3><p>Ci colleghiamo alla macchina, cerchiamo il guasto e riduciamo i giorni di fermo.</p></li>
<li><h3>Retrofitting</h3><p>CNC, motori e azionamenti nuovi su macchine che hanno ancora molti anni davanti.</p></li>
<li><h3>Corsi e software</h3><p>Formazione sulla programmazione CNC e pacchetti software collegati alla vostra macchina.</p></li></ul><p class="nota">Dati dichiarati dal Service Cosmec.</p></div></section>
<section class="faq pad" id="domande"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Chiedete un’offerta</h2><p class="lead">Diteci il materiale, le misure dei pezzi e quanti ne fate. Vi rispondiamo con la macchina che proporremmo noi.</p><address>Cosmec Technology Srl<br>Località Fosci 28, 53036 Poggibonsi (Siena)<br><a href="tel:+390577988010">0577 988010</a><br>Vendite: <a href="mailto:sales@cosmecsrl.com">sales@cosmecsrl.com</a><br>Assistenza: <a href="mailto:service@cosmecsrl.com">service@cosmecsrl.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Cosmec+Technology+Poggibonsi" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('sales@cosmecsrl.com','Richiesta di offerta dal sito','Che materiale lavorate, e in che misure?','Chiedete un’offerta')}</div></section>
</main>
<footer><div class="wrap"><span>Cosmec Technology Srl, Poggibonsi</span><span>Macchine conformi alla direttiva 2006/42/CE. Foto di macchine e officina: archivio Cosmec. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('cosmec/index.html', html)
