"""Unitech: impianti farmaceutici chiavi in mano a Monteriggioni.
Direzione: la camera bianca. Porcellana, pavimento verde acqua, petrolio e il rosso del loro marchio, che qui è solo la contaminazione.
Momento forte: un metro cubo d'aria con un punto ogni mille particelle; scorrendo passa da ISO 8 a ISO 5 (limiti ISO 14644-1, particelle da 0,5 micron in su).
Foto: sito attuale di Unitech. Video Mixkit, licenza gratuita commerciale: 4745, 4779, 4750, 4767."""
from comune import *
from fermo import JS
CSS = OSSA + """
:root{--bg:#f1f5f4;--ink:#12373a;--soft:#46605f;--acqua:#c4d3cf;--rosso:#e5301f;--focus:#e5301f;--err:#b3190c;--gut:clamp(20px,3.4vw,60px);--max:1560px;--font:"Wix Madefor Display",system-ui,sans-serif}
body{font-size:18px}
h1,h2{font-weight:500;letter-spacing:-.045em}
h2{font-size:clamp(38px,5vw,86px);line-height:1}
h3{font-weight:600;letter-spacing:-.02em}
.btn{background:var(--ink);color:#fff;border-radius:99px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#1d5256}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);transition:background-color .2s}.nav.su{background:var(--bg)}
.logo{font-size:27px;font-weight:700;letter-spacing:-.05em}
#menu{background:var(--ink);color:#fff}.nav:has([aria-expanded=true]){background:none!important;color:#fff}
.hero{position:relative;background:#e9efed}.palco{position:relative;overflow:hidden}
.palco canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden}.hero.viva canvas{opacity:1;visibility:visible}.gira{cursor:grab}.gira:active{cursor:grabbing}
.passo{padding:120px var(--gut) 20px;max-width:900px}.passo+.passo,.ferma+.passo{padding-top:30px}
.passo h1{font-size:clamp(42px,min(5.7vw,10.6svh),104px);line-height:.98}.passo h2{font-size:clamp(38px,min(4.6vw,9svh),84px)}
.passo p{font-size:clamp(18px,1.3vw,21px);max-width:29em;margin-top:22px;line-height:1.5}.passo .btn{margin-top:26px}
.ferma{width:min(100%,1100px);margin:0 auto}
.classe{padding:30px var(--gut) 50px;display:flex;flex-wrap:wrap;gap:20px 40px;align-items:end;justify-content:space-between}
.classe .n{font-size:clamp(48px,6.6vw,118px);font-weight:500;letter-spacing:-.06em;line-height:.85;font-variant-numeric:tabular-nums}.classe .n small{display:block;font-size:17px;letter-spacing:0;line-height:1.4;margin-top:12px;font-weight:500;max-width:34em}
.iso{display:flex;gap:4px;padding:5px;border-radius:99px;background:#fff}.iso button{min-height:50px;padding:0 clamp(16px,1.7vw,28px);border-radius:99px;font-weight:600;transition:background-color .18s,color .18s,transform .16s}.iso button:active{transform:scale(.97)}.iso [aria-pressed=true]{background:var(--ink);color:#fff}
@media (hover:hover) and (pointer:fine){.iso button:not([aria-pressed=true]):hover{background:var(--acqua)}}
.hero.viva{height:480svh}.hero.viva .palco{position:sticky;top:0;height:100svh}.hero.viva .ferma{display:none}
.hero.viva .passo{position:absolute;left:0;top:clamp(92px,15svh,150px);width:min(50%,800px);padding:0 0 0 var(--gut);z-index:2;pointer-events:none}.hero.viva .passo>*{pointer-events:auto}.hero.viva .passo~.passo{visibility:hidden}
.hero.viva .classe{position:absolute;left:0;right:0;bottom:clamp(22px,5svh,50px);padding:0 var(--gut);z-index:2;pointer-events:none}.hero.viva .iso{pointer-events:auto}
.film{position:relative;color:#fff;background:var(--ink)}.film .vid{height:min(96svh,56.25vw);aspect-ratio:auto}.film .tx{position:absolute;inset:0;padding:var(--gut);display:flex;flex-direction:column;justify-content:flex-end;pointer-events:none;background:linear-gradient(0deg,rgba(10,38,40,.8),rgba(10,38,40,0) 60%)}.film .tx p{max-width:34em;margin-top:18px;font-size:20px}
.fa .g{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(40px,9vw,170px);margin-top:clamp(40px,5vw,80px)}
.verbi{display:grid;justify-items:start}.verbi button{font-size:clamp(34px,4.3vw,74px);font-weight:500;letter-spacing:-.045em;line-height:1.16;color:#6a8582;transition:color .16s;text-align:left}.verbi [aria-pressed=true]{color:var(--ink);text-decoration:underline;text-decoration-color:var(--rosso);text-decoration-thickness:.06em;text-underline-offset:.13em}
.ambiti{display:grid;align-content:start;font-size:clamp(20px,1.75vw,29px);font-weight:500;letter-spacing:-.02em}.ambiti li{padding:12px 0;border-bottom:1px solid var(--acqua);transition:opacity .2s}.ambiti li.no{opacity:.28;text-decoration:line-through;text-decoration-thickness:2px}
.str{background:var(--ink);color:#fff}.scelta{display:inline-flex;gap:4px;padding:5px;border-radius:99px;background:#1f4c4f;margin-top:36px}.scelta button{min-height:50px;padding:0 24px;border-radius:99px;font-weight:600;transition:background-color .18s,color .18s}.scelta [aria-pressed=true]{background:#fff;color:var(--ink)}
.vie{display:grid;margin-top:clamp(36px,5vw,70px)}.vie>div{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .25s,visibility 0s .25s}.vie>.on{opacity:1;visibility:visible;transition:opacity .25s}
.vie .lead{font-size:clamp(20px,1.7vw,27px);max-width:32em;line-height:1.4}.vie ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin-top:40px}.vie li{background:var(--acqua);color:var(--ink);padding:24px;min-height:250px;display:flex;flex-direction:column;justify-content:space-between;gap:30px}.vie li:first-child{border-radius:28px 0 0 28px}.vie li:last-child{border-radius:0 28px 28px 0}.vie li h3{font-size:clamp(23px,2vw,33px);letter-spacing:-.03em}.vie li.voi{background:none;color:#fff;box-shadow:inset 0 0 0 2px var(--acqua)}.vie li b{font-weight:600}
.luoghi .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(10px,1.2vw,20px);margin-top:clamp(36px,5vw,80px)}.luoghi figure{overflow:hidden}.luoghi img{width:100%;height:100%;object-fit:cover;border-radius:24px}.luoghi figure:nth-child(1){grid-column:1/9;aspect-ratio:16/9}.luoghi figure:nth-child(2){grid-column:9/13}.luoghi figure:nth-child(3){grid-column:1/5}.luoghi figure:nth-child(4){grid-column:5/9}.luoghi figure:nth-child(5){grid-column:9/13}.luoghi figure:nth-child(n+3){aspect-ratio:4/3}
.vphp{background:var(--acqua)}.vphp .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);margin-top:clamp(36px,5vw,80px);align-items:center}
.vphp .el button{display:block;width:100%;text-align:left;padding:22px 0;border-top:1px solid #8fa9a4;transition:opacity .18s;opacity:.74}.vphp .el strong{display:block;font-size:clamp(26px,2.6vw,44px);font-weight:500;letter-spacing:-.04em;line-height:1.1}.vphp .el span{display:block;margin-top:6px;max-width:44ch}.vphp .el [aria-pressed=true]{opacity:1}
.vphp .fo{display:grid;grid-template-columns:minmax(0,1fr)}.vphp .fo figure{grid-area:1/1;background:#fff;border-radius:28px;padding:26px;opacity:0;visibility:hidden;transition:opacity .3s,visibility 0s .3s;display:flex;flex-direction:column;justify-content:space-between}.vphp .fo .on{opacity:1;visibility:visible;transition:opacity .3s}.vphp .fo img{width:100%;height:clamp(240px,30vw,440px);object-fit:contain}.vphp figcaption{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:6px 20px;margin-top:20px}.vphp figcaption b{font-size:clamp(30px,3vw,52px);font-weight:500;letter-spacing:-.045em}
.prog ul{margin-top:clamp(36px,5vw,80px);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,34px)}.prog img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:24px}.prog h3{font-size:clamp(24px,2.1vw,36px);margin-top:18px}.prog .via{grid-column:1/-1}
.duo{display:grid;grid-template-columns:1.25fr 1fr;gap:clamp(10px,1.2vw,20px)}.duo .vid{border-radius:28px;aspect-ratio:auto;height:clamp(260px,42vw,680px)}
.faq details{border-bottom:1px solid var(--acqua)}.faq summary{padding:24px 0}.faq h3{font-size:clamp(20px,1.5vw,25px);line-height:1.3}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:60ch}
.end{background:var(--ink);color:#fff}.end h2{font-size:clamp(42px,6.2vw,108px)}.end .lead{font-size:20px;margin:22px 0 34px;max-width:32em}.end address+address{margin-top:18px}.end form{--err:#ffc9c1;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:12px}.end .btn{background:var(--acqua);color:var(--ink)}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:#fff}}
footer{background:#0c2729;color:#b0c6c2;padding:32px 0;font-size:15px}
@media (max-width:960px){.hero.viva{height:420svh}.hero.viva .passo{width:100%;padding:0 var(--gut);top:84px}.passo h1{font-size:clamp(36px,10.4vw,72px)}.passo p{font-size:17px;margin-top:14px}.passo .btn{margin-top:18px}
.classe{gap:14px}.hero.viva .classe{flex-direction:column;align-items:flex-start;justify-content:flex-end;bottom:20px}.classe .n small{font-size:15px;margin-top:8px}.iso{width:100%}.iso button{flex:1;padding:0 6px}
.fa .g{grid-template-columns:minmax(0,1fr)}.vie ol{grid-template-columns:repeat(2,minmax(0,1fr))}.vie li{min-height:190px;padding:18px}.vie li:nth-child(n){border-radius:0}.vie li:nth-child(1){border-radius:24px 0 0 0}.vie li:nth-child(2){border-radius:0 24px 0 0}.vie li:nth-child(3){border-radius:0 0 0 24px}.vie li:nth-child(4){border-radius:0 0 24px 0}
.luoghi figure:nth-child(n){grid-column:span 6;aspect-ratio:4/3}.luoghi figure:nth-child(1){grid-column:1/-1}.vphp .g{grid-template-columns:minmax(0,1fr)}.prog ul{grid-template-columns:minmax(0,1fr)}.film .vid{height:80svh}.duo{grid-template-columns:minmax(0,1fr)}.duo .vid{height:56vw}.scelta button{padding:0 16px}}
"""
AMB = ['Camere bianche','Climatizzazione HVAC','Macchine di processo','Pianificazione generale','Appalto chiavi in mano','Generatori VPHP','Cabine e cappe a flusso laminare','Impianti a osmosi inversa']
VER = [('Progettiamo','11111111'),('Forniamo','11111111'),('Installiamo','11101111'),('Validiamo','11111111'),('Avviamo','11111111'),('Produciamo','00001111')]
ver = ''.join(f'<button type="button" data-verbo="{b}">{n}</button>' for n,b in VER)
def via(k, lead, chi):
    P = [('Masterplan','Studio di fattibilità e prima stima, con uno scarto del 15%.'),('Progetto esteso','Progetto di base e di dettaglio, gara d’appalto. La stima scende al 10%.'),('Esecuzione','Materiali, costruzione e cantiere.'),('Collaudo e validazione','DQ, IQ, OQ e SAT, fino all’avvio.')]
    return f'<div data-panel="{k}"><p class="lead">{lead}</p><ol>' + ''.join(f'<li{" class=voi" if c=="Voi" else ""}><div><h3>{n}</h3><p style="margin-top:10px">{t}</p></div><b>{c}</b></li>' for (n,t),c in zip(P,chi)) + '</ol></div>'
GEN = [('cappa','Una cappa o un isolatore','Per filtri HEPA e armadi a rischio biologico.','g1.webp',626,829,'LGH 0.8','fino a 0,8 kg/h'),('stanza','Una stanza alla volta','Portatile, su ruote: si sposta dove serve.','g2.jpg',1120,672,'CMP 3.6-7.2','da 3,6 a 7,2 kg/h'),('reparto','Un reparto intero','Collegato all’impianto dell’aria, lavora su più stanze.','g3.jpg',1600,1280,'CMP 16-22-44','da 16 a 44 kg/h')]
gel = ''.join(f'<button type="button" data-pick="{k}"><strong>{n}</strong><span>{t}</span></button>' for k,n,t,*_ in GEN)
gfo = ''.join(f'<figure data-panel="{k}">{img(f,w,q,"Generatore ESTech "+m)}<figcaption><b>{m}</b><span>{p}</span></figcaption></figure>' for k,_,_,f,w,q,m,p in GEN)
FAQ = [('Seguite anche solo una parte del lavoro?','Sì. Potete affidarci tutto, dallo studio di fattibilità alla validazione, oppure solo il progetto e le verifiche, con l’esecuzione a cura vostra.'),
 ('A che norma fate riferimento per le camere bianche?','Alla ISO 14644-1, che fissa quante particelle può contenere un metro cubo d’aria per ogni classe. I processi seguono le GMP.'),
 ('Che cos’è il VPHP?','È perossido di idrogeno vaporizzato. Decontamina stanze, isolatori, pass-box e filtri HEPA. I generatori li costruiamo noi, con il marchio ESTech.'),
 ('Lavorate anche all’estero?','Sì. Abbiamo lavorato in Algeria e in Svizzera, oltre che in Italia.')]
html = head(title='Unitech, impianti farmaceutici e camere bianche chiavi in mano', desc='Unitech progetta, costruisce e valida impianti farmaceutici: camere bianche ISO 14644-1, HVAC, fluidi puri, BMS e SCADA, biodecontaminazione VPHP. Monteriggioni, Siena, dal 1996.', theme='#12373a', letter='U',
 fonts='family=Wix+Madefor+Display:wght@400..700', css=CSS + """/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
""", faq=FAQ, js=['../shared/js/three-scelto.min.js','../shared/js/palco.js','sito.js'],
 ld={'@type':'Organization','name':'Unitech Srl','telephone':'+39 0577 309312','email':'info@unitech-si.com','vatID':'00905370524','foundingDate':'1996','address':{'@type':'PostalAddress','streetAddress':'Via della Resistenza 67, Badesse','postalCode':'53035','addressLocality':'Monteriggioni','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>{JS}
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#facciamo','Cosa facciamo'),('#percorso','Percorso'),('#estech','ESTech'),('#progetti','Progetti')],'Parliamo del progetto','0577 309312','Unitech')}
<main id="main">
<section class="hero" data-camera><div class="palco"><canvas aria-hidden="true"></canvas>
<div class="passo" data-passo><h1 data-intro>Costruiamo l’aria in cui nascono i farmaci</h1><p>Camere bianche e impianti farmaceutici, dal primo studio alla validazione. Dal 1996, a Monteriggioni.</p><a class="btn" href="#contatti">Parliamo del progetto</a></div>
<img class="ferma" src="img/ferma-camera.webp" width="1200" height="720" alt="Una camera bianca con al centro un metro cubo d’aria e poche particelle rosse">
<div class="passo" data-passo><h2>L’aria scende e si porta via le particelle</h2><p>Esce filtrata dal soffitto, attraversa la stanza e viene ripresa in basso. Più la classe è severa, più l’aria deve essere pulita.</p></div>
<div class="passo" data-passo><h2>Ne restano mille volte meno</h2><p>Progettiamo la stanza, la costruiamo e poi contiamo le particelle, per dimostrare che la classe è quella giusta.</p></div>
<div class="classe"><p class="n"><span data-numero>3.520.000</span><small>particelle da 0,5 micron in su ammesse in un metro cubo d’aria. Ogni punto rosso ne vale mille.</small></p><div class="iso" role="group" aria-label="Classe ISO 14644-1"><button type="button" data-iso>ISO 8</button><button type="button" data-iso>ISO 7</button><button type="button" data-iso>ISO 6</button><button type="button" data-iso>ISO 5</button></div></div></div></section>
<section class="fa pad" id="facciamo"><div class="wrap"><h2 data-split>Un solo interlocutore, dal disegno all’avvio</h2><div class="g"><div class="verbi" role="group" aria-label="Attività">{ver}</div><ul class="ambiti" aria-hidden="true">{''.join(f'<li data-ambito>{x}</li>' for x in AMB)}</ul></div><p class="sr" data-frase aria-live="polite"></p></div></section>
<section class="film">{video('video/4745.mp4','img/v-4745.jpg')}<div class="tx"><h2>Pressione, temperatura, umidità, filtri</h2><p>Sono le variabili che teniamo sotto controllo in ogni stanza. Le regoliamo in cantiere e le lasciamo scritte nei documenti di qualifica.</p></div></section>
<section class="str pad" id="percorso"><div class="wrap" data-picker="click"><h2 data-split>Quanto volete affidarci?</h2><div class="scelta" role="group" aria-label="Tipo di incarico"><button type="button" data-pick="gc">Tutto</button><button type="button" data-pick="gp">Progetto e verifiche</button></div>
<div class="vie">{via('gc','General contractor: un solo contratto e un solo responsabile per tutto l’impianto.',['Unitech']*4)}{via('gp','General planner: pianifichiamo e validiamo noi, i lavori li affidate voi.',['Unitech','Unitech','Voi','Unitech'])}</div></div></section>
<section class="luoghi pad"><div class="wrap"><div class="two"><h2 data-split>Dentro gli impianti</h2><p style="align-self:end;font-size:20px;max-width:34em">Unità di trattamento dell’aria, quadri elettrici, serbatoi di processo, corridoi puliti. Foto dai nostri cantieri.</p></div>
<div class="g"><figure>{img('l1.jpg',1600,900,'Impianto di trattamento dell’aria')}</figure><figure>{img('l2.jpg',900,1012,'Quadro elettrico e di controllo')}</figure><figure>{img('l3.jpg',1000,750,'Serbatoi di processo in acciaio inox')}</figure><figure>{img('l4.jpg',1000,750,'Corridoio di un reparto a contaminazione controllata')}</figure><figure>{img('l5.jpg',1000,750,'Unità sul tetto di uno stabilimento')}</figure></div></div></section>
<section><div class="wrap duo">{video('video/4779.mp4','img/v-4779.jpg')}{video('video/4750.mp4','img/v-4750.jpg')}</div></section>
<section class="vphp pad" id="estech" style="margin-top:clamp(80px,10vw,150px)"><div class="wrap"><div class="two"><h2 data-split>Cosa dovete decontaminare?</h2><p style="align-self:end;font-size:20px;max-width:34em">ESTech è il nostro marchio di generatori VPHP. Usano perossido di idrogeno vaporizzato. Scegliete l’ambiente, vi diciamo quale serve.</p></div><div class="g" data-picker><div class="el">{gel}</div><div class="fo">{gfo}</div></div></div></section>
<section class="prog pad" id="progetti"><div class="wrap"><h2 data-split>Tre progetti</h2><ul><li>{img('n1.jpg',1200,900,'Biomest, Costantina')}<h3>Biomest</h3><p>Costantina, Algeria, 2018</p></li><li>{img('n2.jpg',1200,900,'Siegfried, Zofingen')}<h3>Siegfried</h3><p>Zofingen, Svizzera, 2016</p></li><li>{img('n3.jpg',1200,900,'New Fa Dem, Napoli')}<h3>New Fa.Dem.</h3><p>Napoli, 2016</p></li></ul></div></section>
<section class="film">{video('video/4767.mp4','img/v-4767.jpg')}<div class="tx"><h2>Poi il lavoro è vostro</h2><p>Consegniamo l’impianto avviato, con le prove fatte e i documenti in ordine.</p></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Che cosa dovete produrre?</h2><p class="lead">Diteci il prodotto, gli spazi che avete e a che punto siete. Partiamo da uno studio di fattibilità.</p><address>Via della Resistenza 67, Badesse<br>53035 Monteriggioni (Siena)<br><a href="tel:+390577309312">0577 309312</a><br><a href="mailto:info@unitech-si.com">info@unitech-si.com</a></address><address>Offerte: Marco Franci, <a href="mailto:franci@unitech-si.com">franci@unitech-si.com</a><br>Direzione tecnica: Michele Carusi, <a href="mailto:carusi@unitech-si.com">carusi@unitech-si.com</a></address></div>{form('info@unitech-si.com','Nuovo progetto dal sito','Raccontateci il progetto','Mandate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>Unitech Srl, P.IVA 00905370524</span><span>Soci ISPE, ASHRAE, AiCARR, ASCCA e OICE</span><span>Foto: archivio Unitech. La camera 3D e i video sono illustrativi.</span></div></footer>
</body></html>"""
write('unitech/index.html', html)
