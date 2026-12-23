"""Galigani Filtri, Monteriggioni.
Direzione: il giallo delle loro macchine, nero pieno e l'azzurro dell'acqua pulita. Caratteri larghi, da targa di macchina.
Momento forte: il filtro si trascina attraverso il fango e lascia acqua limpida."""
from comune import *
CSS = OSSA + """
:root{--bg:#fff;--ink:#000;--soft:#4d4d4d;--giallo:#ffdf00;--acqua:#d6eef8;--focus:#0060d1;--err:#a31204;--gut:clamp(20px,4.4vw,72px);--max:1460px;--font:"Special Gothic",system-ui,sans-serif;--largo:"Special Gothic Expanded One","Special Gothic",sans-serif}
h1,h2,.logo,.largo{font-family:var(--largo);font-weight:400;letter-spacing:-.03em}
h3{font-weight:600;letter-spacing:-.015em}
h2{font-size:clamp(34px,4.8vw,80px);line-height:.98}
.btn{background:var(--giallo);color:#000;border-radius:0}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#fff06a}.su .btn:hover,main .btn:hover{background:#000;color:#fff}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);background:rgba(255,255,255,.985)}
.logo{font-size:22px}
#menu{background:var(--giallo)}
.hero{position:relative;--x:56%}
.scena{position:relative;overflow:hidden;background:linear-gradient(90deg,#6b4a0c var(--x),#000 var(--x),#000 calc(var(--x) + 6px),var(--acqua) 0);min-height:640px;height:100svh}
.scena canvas{display:none;position:absolute;inset:0;width:100%;height:100%}
.strato{position:absolute;inset:0;padding:clamp(120px,20vh,210px) var(--gut) 0;pointer-events:none}.strato a{pointer-events:auto}
.torbido{color:#fff;clip-path:inset(0 calc(100% - var(--x)) 0 0)}.limpido{color:#000;clip-path:inset(0 0 0 var(--x))}
h1,.finto{font-family:var(--largo);font-size:clamp(38px,min(8.1vw,14.5vh),150px);line-height:.94;letter-spacing:-.045em}
h1 span,.finto span{display:block}
.sotto{position:absolute;z-index:3;left:var(--gut);right:var(--gut);bottom:clamp(24px,6vh,64px);display:flex;gap:20px 40px;align-items:center;flex-wrap:wrap}
.sotto p{background:#fff;padding:14px 18px;font-size:clamp(17px,1.35vw,20px);max-width:36ch;line-height:1.4}
.pomo{display:none;position:absolute;z-index:4;left:var(--x);top:58%;width:74px;height:74px;margin:-37px;border-radius:50%;background:var(--giallo);border:4px solid #000;cursor:ew-resize;touch-action:none;place-items:center;grid-auto-flow:column}
.pronto .pomo{display:grid}.pomo .i:first-child{transform:rotate(90deg);margin-right:-6px}.pomo .i:last-child{transform:rotate(-90deg);margin-left:-6px}
.vivo{height:220vh}.vivo .scena{position:sticky;top:0;background:#6b4a0c}.vivo canvas{display:block}
.conto .two{align-items:center}.conto .lead{font-size:clamp(19px,1.5vw,23px);line-height:1.45;max-width:34em;margin-top:22px;color:var(--soft)}
.leve{display:grid;gap:26px;margin-top:40px;max-width:520px}.leve label{display:flex;justify-content:space-between;gap:20px;font-size:19px;margin-bottom:8px}.leve output{font-weight:600}
input[type=range]{width:100%;height:44px;accent-color:#000;background:none}
.quadri{position:relative;aspect-ratio:1;background:var(--acqua);width:100%}
.quadri i{position:absolute;inset:0;background:var(--giallo);transform-origin:0 100%;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.quadri p{position:absolute;right:22px;top:20px;text-align:right;font-size:18px}.quadri p+p{right:auto;top:auto;left:22px;bottom:20px;text-align:left}.quadri b{display:block;font-family:var(--largo);font-weight:400;font-size:clamp(26px,3.5vw,58px);letter-spacing:-.035em;line-height:1}
.gamma{background:var(--giallo)}.gamma .banco{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:20px clamp(30px,5vw,90px);margin-top:clamp(30px,4vw,60px)}
.gamma button{display:block;width:100%;text-align:left;font-family:var(--largo);font-size:clamp(25px,2.9vw,48px);letter-spacing:-.035em;line-height:1;padding:9px 0;min-height:48px;opacity:.42;transition:opacity .16s,transform .22s cubic-bezier(.2,.8,.2,1)}
.gamma button[aria-pressed=true]{opacity:1;transform:translateX(16px)}@media (hover:hover) and (pointer:fine){.gamma button:hover{opacity:1}}
.pann{display:grid;background:#fff;align-self:start;position:sticky;top:100px}.pann>div{grid-area:1/1;visibility:hidden;opacity:0;transition:opacity .2s ease-out;padding:clamp(20px,2.6vw,40px);display:grid;grid-template-rows:1fr auto}.pann>.on{visibility:visible;opacity:1}
.pann img{width:100%;height:clamp(220px,31vw,480px);object-fit:contain}.pann h3{font-size:24px;margin:16px 0 6px}.pann p{color:var(--soft);max-width:46ch}
.sett ul{columns:3;column-gap:clamp(24px,4vw,70px);margin-top:clamp(30px,4vw,60px)}.sett li{break-inside:avoid;padding:14px 0;border-top:3px solid #000;font-size:20px;margin-bottom:10px}
.imp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;background:#fff}.imp img{width:100%;height:clamp(280px,36vw,600px);object-fit:cover}
.lab{background:var(--acqua)}.lab .two{align-items:center}.lab img{width:100%;aspect-ratio:1;object-fit:cover}.lab ol{margin-top:34px;counter-reset:p}.lab li{padding:18px 0;border-top:3px solid #000;font-size:clamp(19px,1.5vw,23px);line-height:1.4}.lab li b{font-weight:600}
.storia .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.8vw,28px);margin-top:clamp(34px,5vw,80px);align-items:end}.storia img{width:100%}
.storia figure:nth-child(1){grid-column:1/8}.storia figure:nth-child(2){grid-column:8/13}.storia figcaption{padding-top:12px;color:var(--soft);max-width:44ch}
.storia .lead{font-size:clamp(20px,1.7vw,25px);line-height:1.42;max-width:32em}
.mondo{background:#000;color:#fff}.mondo .largo{font-size:clamp(70px,17vw,330px);line-height:.85;letter-spacing:-.06em;color:var(--giallo)}.mondo p:last-child{font-size:clamp(20px,1.8vw,27px);max-width:36em;margin-top:28px;line-height:1.4}
.film .vid{height:min(86vh,56.25vw);aspect-ratio:auto}
.faq details{border-bottom:3px solid #000}.faq summary{padding:22px 0}.faq h3{font-size:22px;line-height:1.25}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:58ch}
.end{background:var(--giallo)}.end .lead{margin:22px 0 34px;font-size:20px;max-width:36ch}.end .btn{background:#000;color:#fff}
@media (hover:hover) and (pointer:fine){main .end .btn:hover{background:#fff;color:#000}}
.end input,.end textarea{background:#fff;border:3px solid #000}
footer{background:#000;color:#cfcfcf;padding:34px 0;font-size:15px}
@media (max-width:960px){h1,.finto{font-size:clamp(38px,11.3vw,84px)}.strato{padding-top:110px}.sotto p{font-size:16px;padding:12px 14px}.pomo{top:52%;width:62px;height:62px;margin:-31px}.gamma .banco{grid-template-columns:minmax(0,1fr)}.pann{order:-1;top:76px;z-index:2}.pann>div{padding:14px}.pann img{height:46vw}.gamma button{font-size:27px;padding:6px 0;min-height:46px}
.sett ul{columns:1}.imp{grid-template-columns:minmax(0,1fr)}.storia figure:nth-child(n){grid-column:1/-1}.film .vid{height:auto;aspect-ratio:16/10}}
"""
M = [('quickdry','Quickdry','Filtropressa semiautomatico','La macchina di partenza per i fanghi: pressa da sola, un operatore scarica. Piastre da 320 a 1000 mm.'),
 ('simultaneous','Simultaneous','Automatico, apertura simultanea','Tutte le piastre si aprono insieme e lo scarico dura pochi istanti. Per chi fa molti cicli al giorno.'),
 ('matchless','Matchless','Automatico, piastra per piastra','Le piastre si aprono una alla volta. Il pannello cade ordinato, la macchina lavora da sola.'),
 ('clearness','Clearness','Brillantatura dell’olio','Filtrazione su cartone per olio di oliva vergine, extravergine e di semi. Parti a contatto in acciaio inox.'),
 ('wintersei','Wintersei','Winterizzazione dell’olio','Toglie cere e stearine dagli oli raffinati senza solventi, solo con le tele. Ciclo programmabile.'),
 ('hotfilter','Hotfilter','Alta temperatura','Per la decolorazione dell’olio e per tutto quello che va filtrato a caldo.'),
 ('paperpress','Paperpress','Recupero dell’olio','Pressa i cartoni usati nella filtrazione e recupera l’olio ancora fresco. I cartoni escono asciutti.')]
btn = ''.join(f'<button type="button" data-pick="{k}" aria-pressed="{str(i==0).lower()}">{n}</button>' for i,(k,n,t,p) in enumerate(M))
SZ = {'quickdry':(1500,950),'simultaneous':(1500,750),'matchless':(1500,901),'clearness':(1500,704),'wintersei':(1500,901),'hotfilter':(1500,1031),'paperpress':(1500,964)}
pan = ''.join(f'<div data-panel="{k}"{" class=on" if i==0 else ""}>{img(k+".jpg",*SZ[k],"Filtropressa "+n)}<div><h3>{t}</h3><p>{p}</p></div></div>' for i,(k,n,t,p) in enumerate(M))
FAQ = [('Come faccio a sapere quale filtro mi serve?','Mandateci un campione. Nel nostro laboratorio facciamo una prova di filtrazione e da lì ricaviamo misura, numero di piastre e pressione.'),
 ('Quanto secco si ottiene?','Con i fanghi degli impianti chimico-fisici e biologici, all’uscita della pressa il secco è almeno del 30%.'),
 ('Lavorate con prodotti alimentari?','Sì. Le parti a contatto possono essere in acciaio inox AISI 304 o AISI 316. Filtriamo olio dal 1958.'),
 ('Le macchine si possono seguire a distanza?','Sì. I PLC si collegano agli altri sistemi dello stabilimento e permettono la teleassistenza.'),
 ('Costruite anche per ambienti ATEX?','Sì, su richiesta. E possiamo usare materiali speciali come polipropilene, PVC o titanio.')]
SETT = ['Trattamento dei fanghi','Vibrofinitura','Galvanica e ossidazione anodica','Olio di oliva','Olio di semi','Raffinerie di olio','Industria chimica','Prodotti alimentari','Colori e vernici','Ossidi di titanio e di ferro','Cloruro ferrico e prodotti acidi','Allumina e silicati']
tit = '<span>Entra torbido.</span><span>Esce limpido.</span>'
html = head(title='Galigani Filtri, filtripressa dal 1958 a Monteriggioni', desc='Progettiamo e costruiamo filtripressa per fanghi, olio, chimica e alimentare. Oltre 3000 installazioni nei cinque continenti. Prove di filtrazione sul vostro campione.', theme='#000', letter='G',
 fonts='family=Special+Gothic:wght@400;600&family=Special+Gothic+Expanded+One', css=CSS, faq=FAQ, js=['../shared/js/tre.js','sito.js'],
 ld={'@type':'Organization','name':'Galigani Filtri Srl','foundingDate':'1958','telephone':'+39 0577 305004','email':'info@galiganifiltri.com','vatID':'01081270520','address':{'@type':'PostalAddress','streetAddress':'Strada Provinciale Colligiana 50','postalCode':'53035','addressLocality':'Monteriggioni','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#fanghi','Fanghi'),('#macchine','Macchine'),('#settori','Settori'),('#laboratorio','Laboratorio'),('#storia','Storia')],'Mandateci un campione','0577 305004','Galigani Filtri')}
<main id="main">
<section class="hero" data-filtro><div class="scena"><canvas aria-hidden="true"></canvas>
<div class="strato torbido"><h1>{tit}</h1></div><div class="strato limpido" aria-hidden="true"><p class="finto">{tit}</p></div>
<div class="pomo" data-pomo role="slider" tabindex="0" aria-label="Spostate il filtro" aria-valuemin="0" aria-valuemax="100" aria-valuenow="44">{ico('down')}{ico('down')}</div>
<div class="sotto"><a class="btn" href="#contatti">Mandateci un campione</a><p>Costruiamo filtripressa dal 1958. Provate: trascinate il filtro.</p></div></div></section>
<section class="conto pad" id="fanghi"><div class="wrap two even"><div><h2 data-split>Smettete di trasportare acqua</h2><p class="lead">Il fango liquido è quasi tutto acqua: di solito il secco è il 5 o 6%. Dopo la pressa è almeno il 30%, e in discarica va solo quello.</p><div class="leve"><div><label for="kg">Fango prodotto al giorno <output for="kg" data-o-kg>1.000 kg</output></label><input id="kg" type="range" data-kg min="100" max="10000" step="100" value="1000"></div><div><label for="secco">Secco di partenza <output for="secco" data-o-secco>6%</output></label><input id="secco" type="range" data-secco min="2" max="12" step="0.5" value="6"></div></div></div>
<div class="quadri" aria-live="polite"><i data-quadro style="transform:scale(.447)"></i><p><b data-acqua>800 litri</b>di acqua restano qui</p><p><b data-r>200 kg</b>da smaltire</p></div></div></section>
<section class="gamma pad" id="macchine"><div class="wrap"><h2 data-split>Le macchine</h2><div class="banco" data-picker="click"><div role="group" aria-label="Scegliete una macchina">{btn}</div><div class="pann">{pan}</div></div></div></section>
<div class="imp">{img('impianto1.jpg',1440,1080,'Filtropressa installato su una struttura sopraelevata con cassoni')}{img('impianto2.jpg',1195,1080,'Struttura gialla con filtropressa e cassone scarrabile')}{img('impianto3.jpg',1440,1080,'Impianto di filtrazione per olio con serbatoi in acciaio')}</div>
<section class="sett pad" id="settori"><div class="wrap"><h2 data-split>Che cosa filtriamo</h2><ul>{''.join(f'<li>{x}</li>' for x in SETT)}</ul></div></section>
<section class="lab pad" id="laboratorio"><div class="wrap two even"><div><h2 data-split>Prima si prova, poi si costruisce</h2><ol><li><b>Ci mandate un campione</b> del vostro fango, olio o prodotto.</li><li><b>Lo filtriamo in laboratorio</b> e misuriamo tempi, pressione e secco.</li><li><b>Dimensioniamo la macchina</b>: piastre da 200×200 a 1500×1500 mm, fino a 20 bar.</li></ol></div>{img('acqua.jpg',969,1080,'Acqua limpida che esce da un filtropressa')}</div></section>
<section class="film">{video('video/3891.mp4','img/v-3891.jpg')}</section>
<section class="storia pad" id="storia"><div class="wrap"><div class="two"><h2 data-split>Dal 1958, partendo dall’olio</h2><p class="lead">Abbiamo cominciato con le raffinerie e gli oleifici. Negli anni Sessanta sono arrivate la galvanica, la vibrofinitura e l’ossidazione anodica: solo in questi settori le installazioni sono più di mille.</p></div><div class="g"><figure>{img('1958.jpg',1500,995,'Il primo filtro Diatom, del 1958')}<figcaption>Un filtro Diatom del 1958</figcaption></figure><figure>{img('epoca.jpg',1200,895,'Un filtropressa d’epoca con volanti a mano')}<figcaption>Quando le piastre si stringevano a mano</figcaption></figure></div></div></section>
<section class="mondo pad"><div class="wrap"><p class="largo">3000</p><p>Sono le installazioni nel mondo, e sono di più: siamo in cinque continenti. Tutte progettate e costruite a Monteriggioni, con sistema di qualità certificato ISO 9001 da TÜV SÜD.</p></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandateci un campione</h2><p class="lead">Scriveteci che cosa dovete filtrare e in che quantità. Vi diciamo come spedirlo e quanto ci serve.</p><address>Galigani Filtri Srl<br>Strada Provinciale Colligiana 50<br>53035 Monteriggioni (Siena)<br><a href="tel:+390577305004">0577 305004</a><br><a href="mailto:info@galiganifiltri.com">info@galiganifiltri.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Galigani+Filtri+Monteriggioni" target="_blank" rel="noopener">Apri la mappa</a></address></div>{form('info@galiganifiltri.com','Prova di filtrazione, richiesta dal sito','Che cosa dovete filtrare, e quanto?','Mandateci un campione')}</div></section>
</main>
<footer><div class="wrap"><span>Galigani Filtri Srl, P.IVA 01081270520</span><span>Foto delle macchine: archivio Galigani Filtri. Il video è illustrativo.</span></div></footer>
</body></html>"""
write('galigani-filtri/index.html', html)
