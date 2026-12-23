"""Ecos (Gruppo Estra): rifiuti speciali a Barberino Tavarnelle. Il sito attuale dice solo "in costruzione".
Fatti presi dalla Dichiarazione ambientale EMAS 2024-2027 e dai comunicati del Gruppo Estra. Niente di inventato.
Momento forte: pezzi sparsi che, tenendo premuto, la pressa chiude in una balla."""
from comune import *
import fermo

FASI = [('Omologa','Prima del ritiro verifichiamo che cos’è il rifiuto, da dove viene e se possiamo accettarlo. Se non possiamo, ve lo diciamo subito.','f1','Taniche e fusti di plastica di vari colori'),
 ('Scarico e stoccaggio','Solidi da una parte, liquidi dall’altra. Gli infiammabili stanno in una zona separata, sotto copertura.','f2','Fusti colorati impilati'),
 ('Cernita','Separiamo a mano i materiali, così quello che si può recuperare non finisce insieme al resto.','f3','Un nastro con materiali da separare'),
 ('Riduzione di volume','Pressiamo, trituriamo, travasiamo i liquidi. Quello che occupa meno spazio viaggia meglio.','f4','Balle di cartone pressato'),
 ('Conferimento','Carichiamo e consegniamo agli impianti finali. Dove si può, scegliamo il recupero invece dello smaltimento.','f5','Camion su un viadotto tra le colline')]
SERV = [('Raccolta e trasporto','Ritiriamo presso la vostra azienda, con iscrizione all’Albo Gestori Ambientali per il trasporto conto terzi.'),
 ('Stoccaggio','Un impianto coperto a Barberino Tavarnelle, vicino alle strade principali.'),
 ('Trattamento','Cernita, pressatura, triturazione con aspirazione, travaso di liquidi e solventi.'),
 ('Intermediazione','Se il vostro rifiuto deve andare altrove, troviamo l’impianto e seguiamo il percorso.'),
 ('Bonifica','Interventi su siti contaminati.')]
CARTE = [('EMAS','Registrazione IT-001244','La dichiarazione ambientale 2024-2027 è pubblica e convalidata da RINA.'),
 ('ISO 14001','Dal 2008','Gestione ambientale.'),
 ('ISO 45001','Dal 2013, prima come OHSAS 18001','Salute e sicurezza sul lavoro.'),
 ('Albo Gestori Ambientali','Iscrizione FI01163','Trasporto conto terzi e intermediazione.')]
FAQ = [('Ritirate anche rifiuti pericolosi?','Sì, solidi e liquidi, compresi gli infiammabili. Prima del ritiro facciamo l’omologa, cioè la verifica del rifiuto.'),
 ('Non so che codice ha il mio rifiuto. Posso scrivervi lo stesso?','Sì. Descrivetelo come lo descrivereste a voce: da quale lavorazione esce, se è solido o liquido, quanto ne avete.'),
 ('Quando si può scaricare in impianto?','Dal lunedì al venerdì, dalle 8 alle 12 e dalle 13 alle 17.'),
 ('Che rapporto c’è con Estra?','Ecos è una società del Gruppo Estra, che ne ha acquisito il 100% nel 2021.')]
def scelta(nome, leg, voci): return f'<fieldset><legend>{leg}</legend><div>' + ''.join(f'<label><input type="radio" name="{nome}" value="{v}"><span>{v}</span></label>' for v in voci) + '</fieldset>'.replace('</fieldset>','</div></fieldset>')

CSS = """
:root{--font:'Wix Madefor Display',Arial,sans-serif;--blu:#1b57a6;--notte:#0c2a57;--ver:#2b7f3b;--bg:#fff;--ink:#0c2a57;--ch:#e8f1ea;--focus:#f9b808;--err:#a3122a;--gut:clamp(20px,4vw,64px);--max:1480px}
""" + OSSA + fermo.CSS + """
h1,h2,h3{font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(40px,6vw,100px);line-height:.96}h3{font-size:clamp(26px,2.6vw,42px);letter-spacing:-.03em}
.btn{background:var(--ver);color:#fff;border-radius:40px}
.nav{inset:0 0 auto;padding:16px var(--gut);color:#fff;transition:background-color .25s,color .25s}.nav.su{background:rgba(255,255,255,.985);color:var(--ink)}
.nav .btn{background:#fff;color:var(--ink)}.nav.su .btn{background:var(--blu);color:#fff}
.logo{font-weight:700;font-size:32px;letter-spacing:-.05em;line-height:1}.logo small{font-size:14px;font-weight:500;letter-spacing:0;margin-left:10px}
.nav nav a{font-weight:500}
#menu{background:var(--notte);color:#fff}#menu a{font-weight:700;letter-spacing:-.04em}
.hero{position:relative;height:100svh;min-height:680px;background:var(--blu);color:#fff;overflow:hidden}
.hero canvas{position:absolute;inset:0;width:100%;height:100%}
.hero h1{position:absolute;left:var(--gut);top:clamp(104px,17vh,190px);font-size:min(7vw,13.4vh);line-height:.9;letter-spacing:-.06em;pointer-events:none}.hero h1 span{display:block}
.piede{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(24px,4.4vh,54px);display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.piede>div{max-width:400px}.piede p{font-size:20px;line-height:1.4;margin-bottom:20px}
[data-tieni]{display:none;touch-action:none;user-select:none;-webkit-user-select:none;align-items:center;gap:16px;min-height:76px;padding:0 30px 0 14px;border-radius:44px;background:#fff;color:var(--ink);font-weight:600;font-size:18px;transition:transform .2s cubic-bezier(.23,1,.32,1)}
.vivo [data-tieni]{display:flex}[data-tieni]::before{content:'';width:50px;height:50px;border-radius:50%;background:var(--focus);transition:transform .2s cubic-bezier(.23,1,.32,1)}[data-tieni].giu{transform:scale(.96)}[data-tieni].giu::before{transform:scale(.66)}
.dire .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:0 24px}.dire p{grid-column:1/12;font-size:clamp(30px,4.1vw,68px);line-height:1.1;letter-spacing:-.04em;font-weight:600}
.fasi{background:var(--ch)}.fasi .corpo{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);margin-top:clamp(20px,3vw,50px)}
.fasi .fermi{position:sticky;top:12vh;height:76vh;border-radius:28px;overflow:hidden;background:var(--notte)}.fermi>*{position:absolute;inset:0;opacity:0;transform:scale(1.05);transition:opacity .45s ease-out,transform .9s cubic-bezier(.23,1,.32,1)}.fermi>.on{opacity:1;transform:none}.fermi img,.fermi .vid{width:100%;height:100%;object-fit:cover;aspect-ratio:auto}
.fasi li{min-height:62vh;display:flex;flex-direction:column;justify-content:center;transition:opacity .3s}.js .fasi li{opacity:.3}.js .fasi li.on{opacity:1}
.fasi li:first-child{min-height:76vh}.fasi li h3{font-size:clamp(34px,4vw,66px);line-height:1}.fasi li b{font-size:20px;font-weight:600;color:var(--ver);margin-bottom:12px}.fasi li p{font-size:21px;margin-top:16px;max-width:27em}.fasi li img,.fasi li .vid{display:none}
.serv ul{margin-top:clamp(34px,5vw,80px)}.serv li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px 40px;padding:26px 0;border-top:2px solid var(--ink);align-items:baseline}.serv li p{font-size:20px;max-width:32em}.serv h3{font-size:clamp(30px,3.6vw,58px);line-height:1}
.film{position:relative}.film .vid{aspect-ratio:auto;height:min(100vh,62vw);min-height:460px}.film .sopra{position:absolute;left:0;right:0;bottom:clamp(30px,5vw,80px);color:#fff;pointer-events:none}.film::after{content:'';position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,42,87,.86),rgba(12,42,87,0) 66%);pointer-events:none}.film .sopra{z-index:1}.film .vid>button{z-index:3;bottom:auto;top:20px}
.film .sopra p{font-size:clamp(19px,1.6vw,24px);max-width:36em;margin-top:18px}
.num{background:var(--ver);color:#fff;--focus:#fff}.num dl{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;gap:34px 30px;align-items:start}.num dl>div{display:flex;flex-direction:column-reverse;justify-content:flex-end}.num dd{margin:0;font-weight:700;letter-spacing:-.06em;line-height:.88;font-size:clamp(54px,6.6vw,118px)}.num dt{font-size:18px;margin-top:14px;max-width:15em}
.carte .due{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(30px,6vw,110px);align-items:start}.carte .due p{font-size:20px;margin-top:22px;max-width:30em}.carte ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.carte li{background:var(--ch);border-radius:22px;padding:28px;min-height:230px;display:flex;flex-direction:column}.carte li b{font-weight:600;margin-top:8px}.carte li p{margin-top:auto;font-size:17px}
.faq details{border-top:2px solid var(--ink);padding:20px 0}.faq h3{font-size:clamp(21px,1.7vw,27px);line-height:1.2}.faq details p{padding-top:12px;max-width:62ch}
.cont{background:var(--blu);color:#fff}.cont input:not([type=radio]),.cont textarea{background:#fff;color:var(--ink);border:0;border-radius:12px}.cont .btn{background:var(--focus);color:var(--ink)}.cont .err{color:#ffe08a;font-weight:600}
.cont .big{display:block;font-size:clamp(38px,5vw,84px);font-weight:700;letter-spacing:-.055em;text-decoration:none;margin:28px 0;line-height:1}
fieldset{border:0;padding:0;margin:0 0 14px;min-width:0}legend{font-weight:600;padding:0;margin-bottom:8px}fieldset>div{display:flex;flex-wrap:wrap;gap:8px}fieldset label{cursor:pointer}fieldset input{position:absolute;opacity:0;width:1px!important;min-height:0!important;padding:0!important}fieldset span{display:flex;align-items:center;min-height:46px;padding:0 18px;border-radius:30px;background:rgba(255,255,255,.15);transition:background-color .16s,color .16s}fieldset input:checked+span{background:#fff;color:var(--ink);font-weight:600}fieldset input:focus-visible+span{outline:3px solid var(--focus);outline-offset:2px}
@media (hover:hover) and (pointer:fine){fieldset span:hover{background:rgba(255,255,255,.28)}fieldset input:checked+span:hover{background:#fff}}
footer{padding:34px 0;font-size:16px}
@media (max-width:960px){.hero::before{content:'';position:absolute;inset:0 0 auto;height:calc(92px + min(12.6vw,8.6vh)*2.7 + 34px);background:linear-gradient(var(--blu) 80%,transparent);z-index:1}.hero h1{z-index:2;font-size:min(12.6vw,8.6vh);top:92px}.piede p{font-size:17px;margin-bottom:14px;max-width:21em}.piede>div,.piede>div .btn{width:100%}.piede{gap:10px}[data-tieni]{width:100%;min-height:56px;font-size:16px;gap:12px;padding:0 20px 0 8px}[data-tieni]::before{width:40px;height:40px}
.dire p{grid-column:1/-1}.fasi .corpo{grid-template-columns:minmax(0,1fr)}.fasi .fermi{display:none}.fasi li,.fasi li:first-child{min-height:0;padding:34px 0}.js .fasi li{opacity:1}.fasi li img,.fasi li .vid{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:20px;margin-bottom:20px}
.serv li,.carte .due,.carte ul{grid-template-columns:minmax(0,1fr)}.carte li{min-height:190px}.num dl{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""
def fig(k, a, extra=''): return (video(f'video/{k}.mp4', f'img/{k}.jpg') if k in ('f3','f5') else img(f'{k}.jpg',1200,1400,a))
html = head(title='Ecos, gestione di rifiuti speciali a Barberino Tavarnelle', desc='Raccolta, trasporto, stoccaggio e trattamento di rifiuti speciali, pericolosi e non pericolosi. Dal 1989 a Barberino Tavarnelle, nel Gruppo Estra.',
 theme='#1b57a6', letter='e', fonts='family=Wix+Madefor+Display:wght@400..800', css=CSS, faq=FAQ, js=['../shared/js/tre.js','sito.js'],
 ld={'@type':'LocalBusiness','name':'Ecos S.r.l.','telephone':'+39 055 8078094','email':'info@ecos-italia.it','vatID':'00756180527','parentOrganization':{'@type':'Organization','name':'Estra S.p.A.'},'openingHours':['Mo-Fr 08:00-12:00','Mo-Fr 13:00-17:00'],'address':{'@type':'PostalAddress','streetAddress':'Via Pisana 47','postalCode':'50028','addressLocality':'Barberino Tavarnelle','addressRegion':'FI','addressCountry':'IT'}})
html += f"""<body>{fermo.JS}<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#fasi','Come lavoriamo'),('#servizi','Servizi'),('#documenti','Autorizzazioni')],'Descriveteci il rifiuto','055 8078094','ecos<small>Gruppo Estra</small>')}
<main id="main" tabindex="-1">
<section class="hero" data-pressa>{fermo.HTML}<canvas aria-hidden="true"></canvas>
<h1><span>Rifiuti speciali.</span><span>Da qui ci</span><span>pensiamo noi.</span></h1>
<div class="piede"><div><p>Li raccogliamo, li trasportiamo e li trattiamo. A Barberino Tavarnelle dal 1989.</p><a class="btn" href="#contatti">Descriveteci il rifiuto</a></div><button type="button" data-tieni><span>Tenete premuto per pressare</span></button></div></section>
<section class="dire pad"><div class="wrap g"><p data-bright>Fanghi, solventi, imballaggi sporchi, polveri, scarti di lavorazione. Ogni azienda ne ha qualcuno che non sa bene dove mandare. Noi sì.</p></div></section>
<section class="fasi pad" id="fasi"><div class="wrap"><h2 data-split>Cosa succede dopo la vostra telefonata</h2><div class="corpo"><div class="fermi" aria-hidden="true">{''.join(f'<div data-figura="{i}"{" class=on" if i==0 else ""}>{fig(k,"")}</div>' for i,(n,t,k,a) in enumerate(FASI))}</div>
<ol>{''.join(f'<li data-fase="{i}"{" class=on" if i==0 else ""}>{fig(k,a)}<b>{i+1}</b><h3>{n}</h3><p>{t}</p></li>' for i,(n,t,k,a) in enumerate(FASI))}</ol></div></div></section>
<section class="serv pad" id="servizi"><div class="wrap"><h2 data-split>Un solo interlocutore, dal ritiro al conferimento</h2><ul>{''.join(f'<li><h3>{n}</h3><p>{t}</p></li>' for n,t in SERV)}</ul></div></section>
<section class="film">{video('video/film.mp4','img/v-film.jpg')}<div class="sopra"><div class="wrap"><h2>Prima il recupero, poi lo smaltimento</h2><p>È uno degli impegni scritti nella nostra politica ambientale, insieme al controllo di emissioni e consumi e alla formazione di chi lavora in impianto.</p></div></div></section>
<section class="num pad"><div class="wrap"><dl><div><dt>anno di fondazione</dt><dd>1989</dd></div><div><dt>metri quadri di impianto</dt><dd>9.500</dd></div><div><dt>tonnellate di capacità massima</dt><dd>85.000</dd></div><div><dt>tonnellate gestite in un anno, nel 2023</dt><dd>10.454</dd></div></dl></div></section>
<section class="carte pad" id="documenti"><div class="wrap due"><div><h2 data-split>Le carte in regola, tutte</h2><p>Chi produce un rifiuto resta responsabile di dove va a finire. Per questo è giusto controllare le autorizzazioni di chi lo ritira: ecco le nostre.</p><p>L’impianto lavora con autorizzazione integrata ambientale, rilasciata nel 2023.</p></div><ul>{''.join(f'<li><h3>{n}</h3><b>{s}</b><p>{t}</p></li>' for n,s,t in CARTE)}</ul></div></section>
<section class="faq pad" style="padding-top:0"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="cont pad" id="contatti"><div class="wrap two even"><div><h2>Che cosa dovete smaltire?</h2><a class="big" href="tel:+390558078094">055 8078094</a><address><a href="mailto:info@ecos-italia.it">info@ecos-italia.it</a><br>Via Pisana 47<br>50028 Barberino Tavarnelle (Firenze)<br>Scarico in impianto: lunedì-venerdì, 8-12 e 13-17</address></div>
{form('info@ecos-italia.it','Rifiuto da smaltire, richiesta dal sito','Descrivete il rifiuto','Chiedete il ritiro',extra='<div data-guida>'+scelta('stato','Com’è',['Solido','Liquido','Fangoso'])+scelta('pericolo','È pericoloso',['Sì','No','Non lo so'])+scelta('quanto','Quanto ne avete',['Qualche fusto','Qualche bancale','Un camion','Ogni mese'])+'</div>')}</div></section>
</main>
<footer><div class="wrap"><span>Ecos S.r.l., società del Gruppo Estra S.p.A., P.IVA 00756180527</span><span>Foto e video sono illustrativi.</span></div></footer>
</body></html>"""
write('ecos/index.html', html)
