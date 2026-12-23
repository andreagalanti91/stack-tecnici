"""T.M. Tecnologie Meccaniche: colonne di distillazione, alambicchi, scambiatori, serbatoi.
Direzione: le foto d'officina in bianco e nero sono già bellissime, il sito le lascia lavorare. Unico colore il rame dei prodotti finiti e l'ottanio del marchio.
Momento forte: si passa attraverso una virola d'acciaio e dall'altra parte ci sono gli alambicchi di rame."""
from comune import *
CSS = OSSA + """
:root{--bg:#f1f3f3;--ink:#12191b;--soft:#4c5a5e;--teal:#0d6b75;--deep:#101617;--rame:#d99567;--focus:#0d6b75;--err:#a3241c;--gut:clamp(20px,4.5vw,76px);--max:1400px;--font:"Jost",system-ui,sans-serif}
body{font-size:19px;line-height:1.5}
h1,h2,h3,.logo{font-weight:500;letter-spacing:-.02em}
h2{font-size:clamp(38px,5vw,82px);line-height:1.02;letter-spacing:-.035em}
.btn{background:var(--teal);color:#fff;border-radius:2px;font-weight:500}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#084e56}}
.nav{top:0;left:0;right:0;padding:12px var(--gut);background:rgba(16,22,23,.88);color:#fff}
.logo{font-size:28px;font-weight:600}
#menu{background:var(--deep);color:#fff}
.hero{position:relative;background:var(--deep);color:#fff;height:100svh;min-height:600px}
.hero.guidata{height:330svh}
.schermo{position:relative;height:100%;overflow:hidden}.guidata .schermo{position:sticky;top:0;height:100svh;min-height:600px}
.dentro{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 40%;transform-origin:106% 60%;transform:scale(1.9)}
.anello{--w:max(100vw,149.8svh,899px);position:absolute;top:50%;width:var(--w);aspect-ratio:1920/1282;margin-top:calc(var(--w)*-.334);left:clamp(100vw - var(--w),64vw - var(--w)*.567,0px);transform-origin:56.7% 51.5%;max-width:none;will-change:transform}
.uno,.due{position:absolute;z-index:1;left:var(--gut);right:var(--gut);bottom:clamp(30px,7vh,76px)}
.uno::before{content:"";position:absolute;z-index:-1;inset:-160px -100vw -100px;background:linear-gradient(transparent,rgba(8,12,13,.78) 42%,rgba(8,12,13,.92));pointer-events:none}
h1{font-size:clamp(46px,min(6.9vw,12.5vh),128px);line-height:.94;letter-spacing:-.045em;max-width:9em}
.uno p{max-width:44ch;margin:22px 0 24px;font-size:clamp(18px,1.45vw,22px)}
.due{display:none}.guidata .due{display:block;opacity:0;pointer-events:none}
.due::before{content:"";position:absolute;z-index:-1;inset:-220px -100vw -100px;background:linear-gradient(transparent,rgba(24,11,4,.84) 66%);pointer-events:none}
.due h2{max-width:13em;font-size:clamp(38px,5.6vw,96px)}
.say{padding:clamp(90px,13vw,200px) 0}
.say p{font-size:clamp(28px,3.9vw,62px);line-height:1.14;letter-spacing:-.03em;font-weight:500;max-width:22em}
.prod{padding-bottom:clamp(80px,10vw,150px)}
.prod article{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px clamp(18px,3vw,48px);align-items:end;margin-top:clamp(60px,8vw,130px)}
.prod article>img{width:100%;object-fit:cover}
.prod article:nth-of-type(odd)>img{grid-column:1/9}.prod article:nth-of-type(odd)>div{grid-column:9/13}
.prod article:nth-of-type(even)>img{grid-column:5/13;order:2}.prod article:nth-of-type(even)>div{grid-column:1/5}
.prod h3{font-size:clamp(30px,2.9vw,46px);margin-bottom:12px;line-height:1.05}.prod p{color:var(--soft)}
.prod a{display:inline-block;margin-top:14px;font-weight:500;color:var(--teal);text-underline-offset:5px;padding:6px 0}
.alc{background:#dfe6e6}
.alc .wrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(30px,6vw,110px)}
.alc .foto{position:sticky;top:96px;align-self:start}.alc .foto img{width:100%;max-height:calc(100svh - 130px);object-fit:cover}
.alc .lead{margin:22px 0 clamp(40px,5vw,70px);font-size:21px;max-width:44ch}
.alc ol{counter-reset:s;display:grid;gap:clamp(30px,4vw,56px)}
.alc li{counter-increment:s;display:grid;grid-template-columns:74px 1fr}.alc li::before{content:counter(s);font-size:52px;line-height:.9;font-weight:500;color:var(--teal);letter-spacing:-.04em}
.alc h3{font-size:clamp(24px,2vw,30px);margin-bottom:8px}.alc li p{color:var(--soft);max-width:48ch}
.off{background:var(--deep);color:#fff}
.off .misure{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px clamp(30px,6vw,100px);margin:clamp(36px,5vw,70px) 0 clamp(50px,7vw,100px)}
.off .misure b{display:block;font-weight:500;font-size:clamp(68px,11vw,176px);letter-spacing:-.06em;line-height:.9}.off .misure p{color:#b9c6c8;max-width:34ch;margin-top:14px}
.mos{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(8px,.9vw,14px)}
.mos img{width:100%;height:100%;object-fit:cover}.mos :nth-child(1){grid-column:1/8;aspect-ratio:3/2}.mos :nth-child(2){grid-column:8/13}.mos :nth-child(3){grid-column:1/5;aspect-ratio:3/2}.mos :nth-child(4){grid-column:5/9}.mos :nth-child(5){grid-column:9/13}
.off .txt{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px clamp(20px,4vw,60px);margin-top:clamp(36px,4vw,60px)}.off .txt h3{font-size:26px;margin-bottom:8px}.off .txt p{color:#b9c6c8;max-width:38ch}
.norme .el{display:grid;gap:0}.norme .el div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:6px 30px;padding:20px 0;border-top:1px solid #b8c4c6}.norme dt{font-size:26px;font-weight:500;line-height:1.15}.norme dd{margin:0;color:var(--soft)}
.norme .lead{margin-top:20px;max-width:34ch}
.faq{background:#dfe6e6}.faq details{border-bottom:1px solid #aebcbe}.faq summary{padding:22px 0}.faq h3{font-size:22px;line-height:1.3;letter-spacing:-.01em}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--teal);color:#fff}.end .lead{margin:22px 0 36px;max-width:40ch;font-size:21px;color:#dff0f1}
.end form{--err:#ffd2c2;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:2px}.end .btn{background:var(--deep)}
@media (hover:hover){.end .btn:hover{background:#000}}
footer{background:var(--deep);color:#b9c6c8;padding:34px 0;font-size:16px}
@media (max-width:960px){.prod article:nth-of-type(n)>img,.prod article:nth-of-type(n)>div{grid-column:1/-1;order:0}
.alc .wrap{grid-template-columns:minmax(0,1fr)}.alc .foto{position:static}.alc .foto img{max-height:70svh}.alc li{grid-template-columns:50px 1fr}
.off .txt{grid-template-columns:minmax(0,1fr)}.mos :nth-child(n){grid-column:span 6;aspect-ratio:1}.mos :nth-child(1){grid-column:1/-1;aspect-ratio:3/2}
.norme .el div{grid-template-columns:minmax(0,1fr)}.anello{left:calc(50vw - var(--w)*.567)}.dentro{object-position:90% 50%;transform-origin:50% 50%;transform:scale(1.08)}.off .misure{grid-template-columns:minmax(0,1fr)}}
"""
FAQ = [
 ('Quali materiali lavorate?','Acciaio inox AISI 304 e 316, rame e leghe di rame, acciaio al carbonio. Altri materiali si possono valutare su richiesta.'),
 ('Potete costruire su progetto nostro?','Sì. Costruiamo sulle condizioni di progetto che ci indicate: sotto vuoto, a pressione atmosferica o in pressione, per installazione al chiuso o all’aperto.'),
 ('Gli apparecchi sono marcati CE?','Quando rientrano nella direttiva PED sulle attrezzature a pressione, sì, con il relativo collaudo.'),
 ('Seguite anche impianti completi?','Sì. L’impianto di concentrazione dell’alcool nasce dal know-how di Delta-T Corporation e lo forniamo per uso farmaceutico.'),
 ('In quali settori lavorate?','Distillerie, alcool alimentare e carburante, recupero solventi, oli essenziali, industria chimica, farmaceutica e alimentare.'),
]
def pr(f,w,hh,alt,t,x,q): return f'<article>{img(f+".jpg",w,hh,alt)}<div><h3>{t}</h3><p>{x}</p><a href="#contatti" data-oggetto="Vorremmo un’offerta per {q}.">Chiedete un’offerta</a></div></article>'
html = head(title='T.M. Tecnologie Meccaniche, colonne di distillazione e alambicchi in rame e inox', desc='Costruiamo colonne di distillazione, alambicchi, evaporatori, scambiatori e serbatoi in inox, rame e acciaio al carbonio. Fino a 4,5 metri di diametro, a Monteriggioni.', theme='#0d6b75', letter='T',
 fonts='family=Jost:wght@400;500;600', css=CSS, faq=FAQ, js=['sito.js'], preload='<link rel="preload" as="image" href="img/anello-foro.webp">\n',
 ld={'@type':'Organization','name':'T.M. Tecnologie Meccaniche Srl','telephone':'+39 0577 304666','email':'info@tmsrl.net','vatID':'00836810523','address':{'@type':'PostalAddress','streetAddress':'Strada dei Laghi 17','postalCode':'53035','addressLocality':'Monteriggioni','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#prodotti','Cosa costruiamo'),('#alcool','Impianto alcool'),('#officina','Officina'),('#norme','Norme')],'Chiedete un’offerta','0577 304666','T.M.')}
<main id="main">
<section class="hero" data-virola><div class="schermo"><img class="dentro" data-dentro src="img/alambicchi.jpg" width="1700" height="1209" alt="Due alambicchi in rame costruiti da T.M."><img class="anello" data-anello src="img/anello-foro.webp" width="1920" height="1282" alt="Una virola in acciaio lucido nell’officina T.M.: attraverso il foro si vedono gli alambicchi" fetchpriority="high">
<div class="uno" data-uno><h1 data-intro>Costruiamo ciò che distilla</h1><p>Colonne, alambicchi, evaporatori, scambiatori e serbatoi in inox e rame. Li progettiamo e li saldiamo a Monteriggioni.</p><a class="btn" href="#contatti">Chiedete un’offerta</a></div>
<div class="due" data-due aria-hidden="true"><h2>Dalla virola d’acciaio all’alambicco finito</h2></div></div></section>
<section class="say"><div class="wrap"><p data-bright>Lavoriamo dagli anni Novanta per distillerie, industrie chimiche, farmaceutiche e alimentari. Ogni apparecchio nasce da un disegno, passa dalle mani di un saldatore qualificato e parte su un camion.</p></div></section>
<section class="prod" id="prodotti"><div class="wrap"><h2 data-split>Cosa costruiamo</h2>
{pr('colonna-camion',960,512,'Una colonna di distillazione lunga decine di metri caricata su un trasporto eccezionale','Colonne di distillazione','In inox o rame, a piatti o a riempimento. I piatti possono essere fissi o smontabili, con calotte o valvole.','una colonna di distillazione')}
{pr('alambicco-rame',960,1139,'Alambicco in rame con collo di cigno','Alambicchi','In rame o inox, sotto vuoto, a pressione atmosferica o in pressione. Per liquori ed erbe aromatiche da cui si estraggono oli essenziali.','un alambicco')}
{pr('evaporatore',960,720,'Evaporatore a fascio tubiero installato in un impianto','Evaporatori','A fascio tubiero fisso, ad alta efficienza termica. Temperature e pressioni si definiscono sul vostro processo.','un evaporatore')}
{pr('fascio',1920,1282,'La piastra tubiera di uno scambiatore, con centinaia di tubi','Scambiatori di calore','Centinaia di tubi fissati uno per uno alla piastra. In inox, leghe di rame o acciaio al carbonio.','uno scambiatore di calore')}
{pr('serbatoio',960,640,'Un grande serbatoio cilindrico in acciaio caricato su un camion','Serbatoi','Per stoccaggio e processo, anche in pressione con collaudo PED e marcatura CE.','un serbatoio')}
</div></section>
<section class="alc pad" id="alcool"><div class="wrap"><div class="foto">{img('impianto.jpg',960,1483,'L’impianto di concentrazione dell’alcool, con le due colonne affiancate')}</div><div><h2 data-split>Alcool oltre il 95%, con il calore usato due volte</h2><p class="lead">L’impianto di concentrazione per uso farmaceutico si basa sul know-how dell’americana Delta-T Corporation. Le due colonne si scambiano il calore.</p><ol>
<li><div><h3>Prima colonna, sotto vuoto</h3><p>Separa l’alcool dalla miscela lavorando ad appena 60 gradi al massimo.</p></div></li>
<li><div><h3>Seconda colonna, a pressione atmosferica</h3><p>Concentra l’alcool fino a superare il 95% in volume.</p></div></li>
<li><div><h3>Il vapore torna al lavoro</h3><p>Il calore dei vapori che escono dalla seconda colonna scalda la prima. Si chiama doppio effetto e riduce l’energia necessaria.</p></div></li>
<li><div><h3>Poca manutenzione</h3><p>I piatti a valvola si puliscono da soli. Di solito basta un lavaggio chimico della prima colonna ogni 4-6 mesi.</p></div></li></ol></div></div></section>
<section class="off pad" id="officina"><div class="wrap"><h2 data-split>Quanto grande si può costruire qui?</h2><div class="misure"><div><b>4,5 m</b><p>è il diametro massimo delle virole che saldiamo in arco sommerso</p></div><div><b>12 m</b><p>la lunghezza massima della stessa lavorazione</p></div></div>
<div class="mos">{img('virole.jpg',960,641,'Virole in acciaio pronte per la saldatura')}{img('piastra.jpg',1920,1282,'Le mani di un tecnico tracciano i fori su una piastra')}{img('tubiera.jpg',960,641,'Un tecnico controlla una piastra tubiera')}{img('saldatura.jpg',960,641,'Un saldatore al lavoro con la maschera abbassata')}{img('campata.jpg',960,641,'Una delle tre campate dello stabilimento')}</div>
<div class="txt"><div><h3>Tre campate</h3><p>4.500 metri quadrati coperti, di proprietà. Ogni campata ha due carroponte da 5 tonnellate con gancio a 8,5 metri.</p></div><div><h3>Saldatura</h3><p>65 procedimenti qualificati: 40 secondo le norme EN e 25 secondo ASME. Cinque saldatori qualificati.</p></div><div><h3>Aria pulita</h3><p>Un impianto centralizzato aspira i fumi di saldatura. La sicurezza sul lavoro è certificata ISO 45001.</p></div></div></div></section>
{video('video/2236.mp4','img/v-2236.jpg')}
<section class="norme pad" id="norme"><div class="wrap two"><div><h2 data-split>Le regole con cui costruiamo</h2><p class="lead">Scegliamo insieme lo standard, in base a dove andrà l’apparecchio.</p></div><dl class="el"><div><dt>ASME</dt><dd>Il codice americano per i recipienti in pressione.</dd></div><div><dt>EN 13445 e VSR</dt><dd>Le norme europea e italiana per i recipienti in pressione.</dd></div><div><dt>TEMA</dt><dd>Lo standard per gli scambiatori a fascio tubiero.</dd></div><div><dt>PED e marcatura CE</dt><dd>La direttiva europea sulle attrezzature a pressione, con collaudo.</dd></div><div><dt>ISO 45001</dt><dd>La nostra certificazione per salute e sicurezza sul lavoro.</dd></div></dl></div></section>
<section class="faq pad"><div class="wrap two"><h2>Prima di chiamarci</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Chiedete un’offerta</h2><p class="lead">Diteci cosa dovete distillare, scaldare o conservare. Se avete un disegno, allegatelo all’email che si apre alla fine.</p><address>T.M. Tecnologie Meccaniche Srl<br>Strada dei Laghi 17, 53035 Monteriggioni (Siena)<br><a href="tel:+390577304666">0577 304666</a><br><a href="mailto:info@tmsrl.net">info@tmsrl.net</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Strada+dei+Laghi+17+Monteriggioni" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('info@tmsrl.net','Richiesta di offerta dal sito','Che apparecchio vi serve? Materiale, misure, processo','Chiedete un’offerta')}</div></section>
</main>
<footer><div class="wrap"><span>T.M. Tecnologie Meccaniche Srl, P.IVA 00836810523</span><span>Foto di officina e prodotti: archivio T.M. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('tm/index.html', html)
