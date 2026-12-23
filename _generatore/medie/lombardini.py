"""Lombardini Ferruccio, stampi e stampaggio lamiera, Poggibonsi.
Direzione: l'azzurro della campana del marchio a tutto campo, titoli tondi e pesanti come pezzi imbutiti, foto dei pezzi veri scontornate dal bianco.
Momento forte: una pressa in 3D con stampo progressivo; ogni colpo forma il pezzo, anche il titolo sente l'urto."""
from comune import *
import moto
CSS = OSSA + moto.CSS + """
:root{--cielo:#3fb0ee;--bg:#fff;--ink:#05202f;--soft:#3f5a69;--notte:#07293f;--velo:#e3f1fa;--focus:#05202f;--err:#a3190f;--gut:clamp(20px,4vw,64px);--max:1440px;--font:"Figtree",system-ui,sans-serif}
h1,h2,h3{font-family:"Unbounded",var(--font);font-weight:700;letter-spacing:-.045em}
h2{font-size:clamp(30px,4.3vw,72px);line-height:1.04}
.btn{background:var(--ink);color:#fff;border-radius:99px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#0d4261}}
.nav{top:0;left:0;right:0;padding:14px var(--gut);transition:background-color .25s}.nav.mossa{background:#fff}
.logo{display:flex;align-items:center;gap:14px;font-weight:700;font-size:19px;letter-spacing:-.02em;line-height:1.05}.logo img{height:52px;width:auto}.logo .b{display:none}.nav.mossa .logo .b{display:block}.nav.mossa .logo .a{display:none}
.nav nav a{font-weight:600}
#menu{background:var(--cielo)}#menu a{font-weight:700}
.hero{position:relative;height:100svh;min-height:660px;overflow:hidden;background:var(--cielo)}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s;touch-action:pan-y;cursor:pointer;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}.hero canvas.pronta{opacity:1}
.ferma{position:absolute;right:0;top:0;width:55%;height:100%;object-fit:cover}.con3d .ferma{display:none}
.testi{position:absolute;left:var(--gut);top:clamp(104px,15vh,150px);pointer-events:none;max-width:52vw}.testi a{pointer-events:auto}
h1{font-size:clamp(42px,min(5.9vw,11.2vh),108px);line-height:.96;font-weight:800;letter-spacing:-.06em}
h1 span{display:block;transform-origin:0 100%}
.colpo span{animation:urto .42s cubic-bezier(.23,1,.32,1)}.colpo span+span{animation-delay:.02s}
@keyframes urto{0%{transform:none}18%{transform:translateY(7px) scale(1.025,.9)}100%{transform:none}}
.testi p{font-size:clamp(17px,1.4vw,21px);line-height:1.4;max-width:31ch;margin:clamp(16px,2.6vh,28px) 0 24px;font-weight:500}
.quadro{position:absolute;left:var(--gut);bottom:clamp(20px,4vh,40px);display:flex;align-items:center;gap:22px;pointer-events:none}.quadro>*{pointer-events:auto}
.batti{width:112px;height:112px;border-radius:50%;background:#e4372b;color:#fff;font-weight:700;font-size:16px;line-height:1.1;box-shadow:0 9px 0 #8f1b12,0 9px 0 6px #05202f22;transition:transform .09s,box-shadow .09s;touch-action:manipulation;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}.batti:active{transform:translateY(8px);box-shadow:0 1px 0 #8f1b12,0 1px 0 6px #05202f22}
.conto{font-weight:600;line-height:1.25}.conto b{display:block;font-family:"Unbounded";font-size:38px;letter-spacing:-.05em;line-height:1.1;font-variant-numeric:tabular-nums}
.pezzi{display:flex;gap:6px;margin-left:6px}.pezzi button{padding:0 18px;min-height:46px;border-radius:99px;font-weight:600}.pezzi [aria-pressed=true]{background:var(--ink);color:#fff}
@media (hover:hover) and (pointer:fine){.pezzi button:not([aria-pressed=true]):hover{background:#ffffff59}}
.lead{font-size:clamp(20px,1.7vw,26px);line-height:1.42;max-width:32em}
.stampo .sc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);margin-top:clamp(40px,5vw,80px)}
.stampo .fis{position:sticky;top:110px;height:min(74vh,760px);border-radius:28px;overflow:hidden}.stampo .fis .vid{height:100%;aspect-ratio:auto}
.stampo ol>li{padding:clamp(26px,3.6vw,54px) 0;border-top:3px solid var(--ink)}.stampo ol>li:first-child{padding-top:22px}.stampo h3{font-size:clamp(23px,2.3vw,37px);line-height:1.08;margin-bottom:14px}.stampo li p{font-size:19px;max-width:40ch;color:var(--soft)}
.prima{background:var(--velo)}.confronto{--x:50%;position:relative;aspect-ratio:1/1;border-radius:28px;overflow:hidden;width:min(100%,82vh);justify-self:end}.confronto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.confronto img+img{clip-path:inset(0 0 0 var(--x))}
.confronto::after{content:"";position:absolute;top:0;bottom:0;left:var(--x);width:4px;margin-left:-2px;background:#fff;pointer-events:none}.confronto i{position:absolute;top:50%;left:var(--x);width:56px;height:56px;margin:-28px;border-radius:50%;background:#fff;pointer-events:none;z-index:1;display:grid;place-items:center}.confronto i::before{content:"";width:20px;height:12px;background:linear-gradient(var(--ink),var(--ink)) 0/3px 100% no-repeat,linear-gradient(var(--ink),var(--ink)) 100%/3px 100% no-repeat}
.confronto input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;touch-action:pan-y;margin:0}.confronto:focus-within{outline:3px solid var(--focus);outline-offset:4px}.prima .two{align-items:center}
.cat .filtri{display:flex;flex-wrap:wrap;gap:8px;margin-top:34px}.cat .filtri button{min-height:46px;padding:0 20px;border-radius:99px;background:var(--velo);font-weight:600;transition:background-color .16s,color .16s}.cat .filtri [aria-pressed=true]{background:var(--ink);color:#fff}
.griglia{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(10px,1.2vw,18px);margin-top:26px}.griglia figure{background:var(--velo);border-radius:20px;overflow:hidden;transition:background-color .3s}.griglia img{width:100%;aspect-ratio:5/4;object-fit:cover;mix-blend-mode:multiply;transition:transform .6s cubic-bezier(.23,1,.32,1)}.griglia figcaption{padding:0 18px 18px;font-weight:600;line-height:1.3}
.griglia .due{grid-column:span 2;grid-row:span 2}.griglia .due img{aspect-ratio:auto;height:calc(100% - 46px)}
@media (hover:hover) and (pointer:fine){.griglia figure:hover{background:#a9dbf7}.griglia figure:hover img{transform:scale(1.07)}}
.robot{position:relative;height:210vh;background:#07131b;color:#fff}.robot .fr{position:sticky;top:0;height:100svh;overflow:hidden}.robot .fr>img{width:100%;height:100%;object-fit:cover;transform:scale(calc(1.25 - var(--q,1)*.25));object-position:46% 40%}.robot .vid{position:absolute;inset:0;aspect-ratio:auto;height:100%;mix-blend-mode:screen;opacity:.9}.robot .tx{position:absolute;left:0;right:0;bottom:0;padding:180px 0 clamp(40px,7vh,80px);background:linear-gradient(0deg,rgba(7,19,27,.95),rgba(7,19,27,.84) 60%,rgba(7,19,27,0));pointer-events:none}
.mille{background:var(--notte);color:#fff}.mille .g{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);align-items:end}.mille .n{font-family:"Unbounded";font-weight:800;font-size:clamp(84px,17vw,290px);line-height:.8;letter-spacing:-.08em;margin-bottom:36px;color:var(--cielo)}.mille figure{overflow:hidden;border-radius:28px}.mille img{width:100%;aspect-ratio:1/1;object-fit:cover}.mille .n small{display:block;font-size:.2em;letter-spacing:-.04em;line-height:1.2;margin-top:.3em;color:#fff}
.anni{background:var(--cielo);overflow:hidden}.anni .fila{display:flex;padding:0 var(--gut);gap:clamp(40px,6vw,110px);align-items:flex-end}.anni.tira{height:100vh;display:flex;align-items:center}.anni.tira .fila{width:max-content}
.anni .voce{flex:none;width:min(76vw,440px)}.anni .voce img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:22px;margin-bottom:26px}.anni .voce b{display:block;font-family:"Unbounded";font-weight:800;font-size:clamp(62px,7.6vw,128px);line-height:.95;letter-spacing:-.075em}.anni .voce p{font-size:20px;line-height:1.4;font-weight:500;margin-top:18px;min-height:4.2em}.anni .primo{width:min(80vw,620px)}
.cros .two{align-items:center}.cros figure{overflow:hidden;border-radius:28px}.cros img{width:100%;aspect-ratio:3/2;object-fit:cover}
.faq{background:var(--velo)}.faq details{border-bottom:2px solid var(--ink)}.faq summary{padding:22px 0}.faq h3{font-size:19px;line-height:1.3;letter-spacing:-.03em;font-weight:600}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{background:var(--notte);color:#fff}.end .lead{margin:22px 0 34px}.end form{--err:#ffc2b8;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:14px}.end .btn{background:var(--cielo);color:var(--ink)}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:#8ed3f8}}
footer{background:var(--notte);color:#b6cad6;padding:30px 0;font-size:15px}
@media (max-width:960px){.logo img{height:46px}.logo .b{display:block}.logo .a{display:none}.hero{height:auto;min-height:0;padding-top:52svh}.hero canvas{height:56svh}.ferma{width:100%;height:50svh}.testi{position:relative;left:0;top:0;margin:0 var(--gut);max-width:none}h1{font-size:clamp(38px,11.4vw,88px)}
.quadro{position:relative;left:0;bottom:0;margin:0 var(--gut);padding:26px 0 36px;flex-wrap:wrap;gap:14px 22px}.pezzi{width:100%;margin:6px 0 0}.pezzi button{flex:1;padding:0 8px;background:#ffffff40}.batti{width:100px;height:100px}
.stampo .sc,.mille .g{grid-template-columns:minmax(0,1fr)}.stampo .fis{position:relative;top:0;height:64vw}.confronto{justify-self:stretch;width:100%}.griglia{grid-template-columns:repeat(2,minmax(0,1fr))}.griglia figcaption{font-size:15px;padding:0 12px 14px}.robot{height:170vh}.anni{padding-block:80px}.anni .fila{overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:var(--gut);align-items:flex-start}.anni .voce{scroll-snap-align:start}.anni .voce p{min-height:0}}
"""
def vid(i, w=1280, hh=720): return video(f'video/{i}.mp4', f'img/v-{i}.jpg', w, hh)
PASSI = [('Il disegno','Partite da un disegno, da un campione o da un’idea. Noi guardiamo come il pezzo si può tranciare, piegare e imbutire, e dove conviene cambiarlo.'),
 ('Lo stampo','Lo costruiamo in casa su macchine a controllo numerico. Punzoni, matrici e guide passano tutti dalla nostra officina.'),
 ('La campionatura','I primi pezzi escono, si misurano e si correggono finché tornano. Solo allora si parte.'),
 ('La serie','Barre o coil, alimentazione automatica, robot dove serve. La pressa giusta per ogni forma, fino a mille tonnellate.'),
 ('La manutenzione','Lo stampo resta da noi pronto per l’ordine dopo: affilato, controllato, riparato da chi l’ha fatto.')]
CAT = [('disco1','ruote','Disco per ruota da carriola',1),('forcella','supporti','Forcella per ruota industriale',0),('rame','calotte','Calotta in rame',0),('rulli','tubi','Boccole svasate',0),('omega','supporti','Staffe a omega',0),
 ('tappo','calotte','Tappo per contenitore',0),('kariba','telai','Mensola con inserti filettati',0),('giunto2','tubi','Giunto con silent block',0),('disco3','ruote','Disco per ruota, lato interno',0),('contatto','contatti','Terminale di potenza',0),('staffa1','supporti','Staffa zincata',0),('griglia','telai','Griglia forata',0),
 ('ferro','calotte','Calotta in acciaio',0),('perno','tubi','Perno per ruota',0),('telaio','telai','Telaio per cassetta WC',0),('tappo3','calotte','Tappo in metallo e plastica',0),('piastra','supporti','Piastra con bussola',0)]
ANNI = [('1968','Ferruccio Lombardini apre l’officina.'),('1985','Arriva il controllo numerico.'),('1999','I capannoni non bastano più: ci allarghiamo.'),('2000','Oltre agli stampi, cominciamo a stampare i pezzi.'),('2009','Apre la nuova sede dello stampaggio.'),('2015','Entra la pressa da mille tonnellate.'),('2020','Saldatura robotizzata e bracci automatici.'),('2022','I primi mercati esteri.'),('2024','Nuovo magazzino.')]
FOTO = {'2000':img('bobina.jpg',2000,1125,'Un coil di lamiera pronto per la pressa'),'2015':img('gru.jpg',1080,1080,'Una pressa durante il montaggio'),'2020':img('pressa.jpg',2000,1500,'Il robot di carico davanti alla pressa')}
FAQ = [('Fate solo stampi o anche i pezzi?','Tutti e due. Progettiamo e costruiamo lo stampo, poi stampiamo la serie e teniamo lo stampo in manutenzione.'),
 ('Che materiali stampate?','Lamiera in barre o in coil, acciaio, alluminio, rame e ottone, oltre a pezzi misti in metallo e plastica.'),
 ('Lavorate anche a caldo?','Sì, stampiamo a caldo e a freddo. La scelta dipende dalla forma e dallo spessore.'),
 ('Potete saldare o montare?','Sì, con saldatura robotizzata e bracci automatici. Il pezzo può arrivarvi già assemblato.')]
def cella(k,c,n,g): return f'<figure data-cat="{c}"{" class=due" if g else ""}>{img(k+".jpg",900,600,n)}<figcaption>{n}</figcaption></figure>'
FIL = [('*','Tutti'),('ruote','Ruote'),('supporti','Supporti'),('calotte','Tappi e calotte'),('tubi','Perni e boccole'),('telai','Telai e lamiere'),('contatti','Contatti elettrici')]
html = head(title='Lombardini Ferruccio, stampi e stampaggio a Poggibonsi', desc='Progettazione, costruzione e manutenzione di stampi, stampaggio a caldo e a freddo fino a 1000 tonnellate. A Poggibonsi (Siena) dal 1968.', theme='#3fb0ee', letter='L',
 fonts='family=Figtree:wght@400;500;600;700&family=Unbounded:wght@600;700;800', css=CSS, faq=FAQ, js=['../shared/js/three-siti.min.js','../shared/js/scene3d.js','sito.js'],
 ld={'@type':'Organization','name':'Lombardini Ferruccio Srl','telephone':'+39 0577 980239','email':'produzione@meccanicalombardini.it','vatID':'00655840528','foundingDate':'1968','address':{'@type':'PostalAddress','streetAddress':'Via Marche','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{moto.HTML}
{nav([('#stampi','Stampi'),('#pezzi','Pezzi'),('#presse','Presse'),('#storia','Storia')],'Chiedete un preventivo','0577 980239','<img class="a" src="img/campana.png" width="292" height="360" alt=""><img class="b" src="img/campana-blu.png" width="292" height="360" alt=""><span>Lombardini<br>Ferruccio</span>')}
<main id="main">
<section class="hero"><img class="ferma" src="img/pressa.jpg" width="2000" height="1500" alt="Una pressa di Lombardini Ferruccio con il robot di carico"><canvas data-pressa aria-hidden="true"></canvas>
<div class="testi"><h1 data-batte><span>Ogni colpo,</span> <span>un pezzo</span></h1><p>Costruiamo stampi e stampiamo lamiera a caldo e a freddo, a Poggibonsi dal 1968.</p><a class="btn" href="#contatti">Chiedete un preventivo</a></div>
<div class="quadro"><button class="batti" type="button" data-colpo>Date il colpo</button><div class="conto"><b data-colpi>0</b>colpi</div><div class="pezzi" role="group" aria-label="Pezzo da stampare"><button type="button" data-pezzo aria-pressed="true">Disco ruota</button><button type="button" data-pezzo aria-pressed="false">Fondello</button><button type="button" data-pezzo aria-pressed="false">Calotta</button></div></div></section>
<section class="stampo pad" id="stampi"><div class="wrap"><div class="two"><h2 data-split>Prima del pezzo viene lo stampo</h2><p class="lead">Lo stampo è il nostro mestiere da sempre. Chi lo progetta sa come lavora la pressa, chi sta alla pressa sa com’è fatto lo stampo.</p></div>
<div class="sc"><div><div class="fis">{vid(2233)}</div></div><ol>{''.join(f'<li><h3>{n}</h3><p>{t}</p></li>' for n,t in PASSI)}</ol></div></div></section>
<section class="prima pad"><div class="wrap two even"><div><h2 data-split>Lo stesso acciaio, prima e dopo</h2><p class="lead" style="margin-top:24px">Un disco piatto entra nella pressa e ne esce come una calotta. Trascinate la riga per vedere la differenza.</p></div><div class="confronto" data-confronto>{img('prima.jpg',960,960,'Un disco di acciaio piatto')}{img('dopo.jpg',960,960,'Lo stesso tipo di disco imbutito a cupola')}<i aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="Confronto tra il disco piatto e la calotta"></div></div></section>
<section class="cat pad" id="pezzi" data-filter-group><div class="wrap"><div class="two"><h2 data-split>Usciti da qui</h2><p class="lead">Ruote per carriole, telai per cassette WC, terminali di potenza, parti di distillatori. Forse ne avete uno in casa senza saperlo.</p></div><div class="filtri">{''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="*").lower()}">{n}</button>' for k,n in FIL)}</div><p class="sr" aria-live="polite" data-count data-one="pezzo" data-many="pezzi"></p><div class="griglia">{''.join(cella(*x) for x in CAT)}</div></div></section>
<section class="mille pad" id="presse"><div class="wrap g"><div><p class="n"><span data-conta="1000" data-da="0">1.000</span><small>tonnellate su un pezzo solo</small></p><h2>La più grande di tutte</h2><p class="lead" style="margin-top:22px">È arrivata nel 2015. Serve per le imbutiture profonde e per gli spessori che le altre non muovono.</p></div><figure><div data-apri="su">{img('gru.jpg',1080,1080,'Una pressa durante il montaggio in officina, accanto a un’autogru')}</div></figure></div></section>
<section class="robot" data-passi="1"><div class="fr">{img('pressa.jpg',2000,1500,'Una pressa verde con un braccio robot che carica i pezzi')}{vid(3463,720,1280)}<div class="tx"><div class="wrap two"><h2>Il robot carica, noi controlliamo</h2><p class="lead">Dal 2020 i bracci automatici alimentano le presse e saldano i gruppi. La lamiera arriva in barre o in coil e va avanti da sola.</p></div></div></div></section>
<section class="anni" id="storia" data-striscia><div class="fila" data-fila><div class="voce primo"><h2>Dal 1968, una macchina alla volta</h2></div>{''.join(f'<div class="voce">{FOTO.get(a,"")}<b>{a}</b><p>{t}</p></div>' for a,t in ANNI)}</div></section>
<section class="cros pad"><div class="wrap two even"><figure><div data-apri="sinistra">{img('moto.jpg',1200,800,'Il pilota di motocross Ferruccio Zanchi di spalle, con il numero 73')}</div></figure><div><h2 data-split>Un altro Ferruccio che va forte</h2><p class="lead" style="margin-top:24px">Sosteniamo Ferruccio Zanchi, pilota di motocross. Stesso nome del fondatore, stessa voglia di arrivare primi.</p></div></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Che pezzo vi serve?</h2><p class="lead">Mandateci il disegno o descriveteci il pezzo: materiale, spessore e quanti ne servono all’anno.</p><address>Via Marche<br>53036 Poggibonsi (Siena)<br><a href="tel:+390577980239">0577 980239</a><br><a href="mailto:produzione@meccanicalombardini.it">produzione@meccanicalombardini.it</a></address></div>{form('produzione@meccanicalombardini.it','Richiesta di preventivo dal sito','Il pezzo, il materiale, le quantità','Preparate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>Lombardini Ferruccio Srl, P.IVA 00655840528</span><span>Foto: archivio Lombardini. I video sono illustrativi.</span></div></footer>
</body></html>"""
write('lombardini-ferruccio/index.html', html)
