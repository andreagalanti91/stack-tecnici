"""T.C.S. S.p.A., officina meccanica di precisione, Barberino Tavarnelle.
Direzione: buio d'officina e acciaio tornito, arancio del marchio solo dove si agisce; sezioni chiare come il foglio di collaudo.
Momento forte: un tornio verticale in 3D che si guida con il puntatore; più sotto, un calcolatore dice quali macchine prendono il pezzo."""
from comune import *
import moto
CSS = OSSA + moto.CSS + """
:root{--bg:#edf1f2;--ink:#0d1518;--soft:#4a585e;--arancio:#e0561d;--focus:#1668d8;--err:#a3190f;--notte:#0b1215;--gut:clamp(20px,4vw,64px);--max:1440px;--font:"Mona Sans",system-ui,sans-serif}
h1,h2,h3{font-weight:600;font-stretch:115%;letter-spacing:-.04em}
h2{font-size:clamp(34px,4.7vw,78px);line-height:1}
.btn{background:var(--arancio);color:#0b0f11;border-radius:4px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#f07a45}}
.nav{top:0;left:0;right:0;padding:12px var(--gut);color:#fff;transition:background-color .25s}.nav.mossa{background:var(--notte)}
.logo img{width:92px;height:auto}
#menu{background:var(--notte);color:#fff}#menu a{font-stretch:115%;font-weight:600;letter-spacing:-.03em}
.hero{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(120% 90% at 72% 34%,#25343b 0,#131d21 46%,var(--notte) 78%);color:#fff}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .6s;touch-action:pan-y;cursor:crosshair}.hero canvas.pronta{opacity:1}
.ferma{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.75}.con3d .ferma{display:none}
.testi{position:absolute;left:var(--gut);top:clamp(110px,17vh,170px);pointer-events:none;max-width:min(60vw,900px)}.testi a{pointer-events:auto}
h1{font-size:clamp(50px,min(7.4vw,13.4vh),136px);line-height:.92;letter-spacing:-.055em;font-stretch:122%}
.testi p{font-size:clamp(17px,1.35vw,21px);line-height:1.42;max-width:32ch;margin:clamp(18px,3vh,30px) 0 26px;color:#dfe7ea}
.quote{position:absolute;left:var(--gut);bottom:clamp(20px,4vh,40px);display:flex;gap:28px;align-items:flex-end;pointer-events:none}.quote button{pointer-events:auto;min-height:44px;font-weight:500;background:rgba(11,18,21,.8);border:1px solid #ffffff59;border-radius:4px;padding:0 16px}
.quote svg{width:min(26vw,320px);display:block;overflow:visible}.quote path{fill:#ffffff1f;stroke:#fff;stroke-width:1.4;vector-effect:non-scaling-stroke}
.quote dl{display:grid;grid-template-columns:auto auto;gap:2px 16px;font-size:15px;line-height:1.35}.quote dt{color:#a9b7bd}.quote dd{margin:0;font-weight:600;font-variant-numeric:tabular-nums;min-width:5.5em}
.lead{font-size:clamp(20px,1.65vw,25px);line-height:1.42;max-width:33em}
.anni{background:var(--notte);color:#fff;position:relative}.anni .foto{height:min(96vh,60vw);overflow:hidden}.anni .foto>div{height:100%}.anni .foto img{width:100%;height:100%;object-fit:cover}
.anni .grandi{display:flex;justify-content:space-between;gap:20px;font-size:clamp(76px,21.5vw,372px);line-height:.78;font-weight:600;font-stretch:75%;letter-spacing:-.055em;margin-top:clamp(-150px,-8vw,-40px);position:relative;font-variant-numeric:tabular-nums}
.anni .grandi span+span{color:#f0743f}.anni .two{padding-block:clamp(50px,7vw,110px) clamp(80px,10vw,150px)}.anni p{color:#d2dce0}.anni .lead{color:#fff}.anni p+p{margin-top:18px}
.misura{margin-top:clamp(36px,5vw,70px);display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(30px,5vw,80px);align-items:end}
.tipi{display:inline-flex;border:1.5px solid var(--ink);border-radius:4px;overflow:hidden;margin-bottom:26px}.tipi button{padding:0 22px;min-height:48px;font-weight:600}.tipi [aria-pressed=true]{background:var(--ink);color:#fff}
.misura svg{width:100%;overflow:visible;display:block}.misura rect{fill:url(#ferro);transition:height .25s,y .25s}
.misura label{display:flex;justify-content:space-between;align-items:baseline;font-weight:500;margin-top:20px}.misura output{font-size:clamp(28px,3.4vw,54px);font-weight:600;letter-spacing:-.04em;font-stretch:112%;font-variant-numeric:tabular-nums}
.misura input[type=range]{appearance:none;-webkit-appearance:none;width:100%;height:46px;padding:0;border:0;cursor:pointer;background:linear-gradient(90deg,var(--arancio) var(--p,50%),#b9c4c8 0) 50%/100% 6px no-repeat}.misura input::-webkit-slider-thumb{-webkit-appearance:none;width:22px;height:40px;border-radius:4px;background:var(--ink)}.misura input::-moz-range-thumb{width:22px;height:40px;border:0;border-radius:4px;background:var(--ink)}
.misura h3{font-size:22px;letter-spacing:-.02em;margin-bottom:14px;line-height:1.2}
.misura li{padding:16px 0;border-top:1px solid #a8b5ba;transition:opacity .25s}.misura li b{display:block;font-size:21px;letter-spacing:-.02em}.misura li.no{opacity:.62}.misura li.no b{text-decoration:line-through;text-decoration-thickness:1px}
.film{background:var(--notte);display:grid;grid-template-columns:1.6fr 1fr;gap:clamp(8px,1vw,16px);padding:clamp(8px,1vw,16px)}.film .vid{height:min(46vw,84vh);aspect-ratio:auto}
.fresa .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(14px,2vw,30px);margin-top:clamp(40px,5vw,80px)}
.fresa figure{overflow:hidden}.fresa figure img{width:100%;aspect-ratio:var(--r,2/1);object-fit:cover}.fresa figure:nth-child(1){grid-column:1/9}.fresa figure:nth-child(2){grid-column:9/13;align-self:end}.fresa figure:nth-child(3){grid-column:1/5}.fresa figure:nth-child(4){grid-column:5/13}
figcaption{padding-top:12px;color:var(--soft);font-size:16px;max-width:46ch}
.larga{position:relative;height:min(100vh,64vw);overflow:hidden}.larga>img{width:100%;height:112%;object-fit:cover}
.prove{background:#fff}.prove .sc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);margin-top:clamp(40px,5vw,80px);align-items:start}
.prove button{display:block;width:100%;text-align:left;padding:20px 0;border-top:1px solid #a8b5ba}.prove button b{display:block;font-size:clamp(21px,2vw,31px);letter-spacing:-.03em;font-stretch:110%;line-height:1.15}.prove button span{display:block;color:var(--soft);max-width:46ch;margin-top:6px}.prove [aria-pressed=true] b{color:#b83f0c}
.prove .viste{position:sticky;top:110px;aspect-ratio:6/5;overflow:hidden}.prove .viste img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;clip-path:circle(0 at 50% 50%);transition:clip-path .7s cubic-bezier(.77,0,.175,1),z-index 0s .7s}.prove .viste .on{clip-path:circle(76% at 50% 50%);z-index:1;transition:clip-path .7s cubic-bezier(.23,1,.32,1)}
.pompe{position:relative;background:#170b08;color:#fff;overflow:hidden}.pompe>img{width:100%;height:min(100vh,60vw);object-fit:cover}.pompe .sopra{position:absolute;left:0;right:0;bottom:0;padding:120px 0 clamp(40px,6vh,80px);background:linear-gradient(0deg,rgba(18,8,5,.92),rgba(18,8,5,0))}
.settori{overflow:hidden;padding-block:clamp(70px,9vw,130px)}.settori p{white-space:nowrap;font-size:clamp(54px,9.5vw,170px);line-height:1.02;font-weight:600;font-stretch:80%;letter-spacing:-.045em;width:max-content}.settori p span{padding-right:.5em}.settori p+p{color:#7b8a90}
.sole{background:#dfe8e3}.sole .two{align-items:center}.sole figure{overflow:hidden}.sole img{width:100%;aspect-ratio:4/3;object-fit:cover}
.sole dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:30px;margin-top:38px}.sole dt{color:var(--soft)}.sole dd{margin:0;font-size:clamp(34px,3.8vw,62px);font-weight:600;font-stretch:88%;letter-spacing:-.045em;line-height:1}.sole dl div{display:flex;flex-direction:column-reverse;gap:6px;justify-content:flex-end}
.faq details{border-bottom:1px solid #a8b5ba}.faq summary{padding:22px 0}.faq h3{font-size:21px;line-height:1.3;letter-spacing:-.02em;font-stretch:105%}.faq details p{padding:0 40px 24px 0;color:var(--soft);max-width:60ch}
.end{position:relative;background:var(--notte);color:#fff}.end .lead{margin:22px 0 34px}.end form{--err:#ffb59a;--focus:#fff}.end input,.end textarea{background:#fff;color:var(--ink);border:0;border-radius:4px}.end address+address{margin-top:20px}
footer{background:var(--notte);color:#a9b7bd;padding:30px 0;font-size:15px;border-top:1px solid #2b383d}
@media (max-width:960px){.hero{height:auto;min-height:0;padding-top:54svh}.hero canvas{height:60svh}.ferma{height:56svh}.testi{position:relative;left:0;top:0;margin:0 var(--gut);max-width:none}h1{font-size:clamp(44px,13.2vw,100px)}
.quote{position:relative;left:0;bottom:0;margin:34px var(--gut) 0;padding-bottom:30px;flex-wrap:wrap;gap:14px 24px}.quote svg{width:46vw}.misura,.prove .sc{grid-template-columns:minmax(0,1fr)}.film{grid-template-columns:minmax(0,1fr)}.film .vid{height:56vw}
.anni .foto{height:70svh}.fresa figure:nth-child(n){grid-column:1/-1}.prove .viste{position:relative;top:0;order:-1;aspect-ratio:4/3}.larga{height:70svh}.pompe>img{height:80svh}.misura{align-items:start}.misura svg{height:34vw}}
"""
def vid(i): return video(f'video/{i}.mp4', f'img/v-{i}.jpg')
MACC = [('tornio',650,'Doosan Puma 480L','Tornio orizzontale, diametro fino a 650 mm'),('tornio',1600,'Viper VTL 12/16M','Tornio verticale, 1600 mm di diametro per 950 di altezza'),('tornio',2100,'Tecmu verticale','2100 mm di diametro per 1200 di altezza'),
 ('fresa',2100,'Castel Green','Corse 2100 × 1300 × 1500 mm'),('fresa',2500,'Correa Norma MG25','Corse 2500 × 1250 × 1500 mm, pezzi fino a 10 tonnellate'),('fresa',2500,'Soraluce','Corse 2500 × 1250 × 1500 mm, pezzi fino a 10 tonnellate'),('fresa',6000,'FPT Verus','Corse 6000 × 1250 × 2000 mm, pezzi fino a 15 tonnellate')]
PROVE = [('Tridimensionale','Una macchina Kronos da 2000 × 1300 × 900 mm, in una sala a temperatura controllata.','kronos','La macchina di misura tridimensionale nella sala collaudo T.C.S.'),
 ('Grandi diametri','Micrometri e comparatori Tesa Unimaster misurano fino a 2 metri.','valigia','Una valigetta con strumenti di misura di precisione'),
 ('Durezza','La leggiamo sul pezzo con l’Equotip, senza tagliare campioni.','durezza','Un durometro Equotip appoggiato su un pezzo'),
 ('Controlli non distruttivi','Visivo, liquidi penetranti e magnetoscopia con personale certificato. Gli ultrasuoni con laboratori esterni.','flange','Corpi pompa verniciati in fila'),
 ('Banco prova','Le pompe a ingranaggi girano sul nostro banco prima di partire. Lo stesso vale per i circuiti idraulici e pneumatici.','banco','Il banco prova per pompe a ingranaggi')]
FAQ = [('Fate anche un pezzo solo?','Sì, dal pezzo unico alla piccola e media serie, su vostro disegno.'),
 ('Che materiali lavorate?','Acciai al carbonio, legati e inossidabili, ghise, leghe speciali e materie plastiche.'),
 ('Consegnate gruppi montati?','Sì. Montiamo pompe a ingranaggi, dispositivi idraulici e pneumatici, valvole, decanter e riduttori, con collaudo quando serve.'),
 ('Quanto può pesare un pezzo?','In fresatura arriviamo a 15 tonnellate. In officina lo spostano quattro carriponte da 6,3 tonnellate l’uno.')]
omino = '<g transform="translate(612 55)" fill="#0d1518"><circle cx="28" cy="13" r="12"/><path d="M14 29h28c7 0 11 5 11 12v49c0 7-9 7-9 0V52h-2v116c0 9-12 9-12 0v-64h-4v64c0 9-12 9-12 0V52h-2v38c0 7-9 7-9 0V41c0-7 4-12 11-12Z"/></g>'
SET = [['Energia','Alimentare','Chimica e vetro'],['Macchine per carta','Macchine per legno','Meccanica generale']]
html = head(title='T.C.S. S.p.A., officina meccanica di precisione', desc='Tornitura fino a 2100 mm di diametro, fresatura fino a 6 metri, montaggio e collaudo a Barberino Tavarnelle (Firenze). Dal 1976, ISO 9001 e ISO 45001.', theme='#e0561d', letter='T',
 fonts='family=Mona+Sans:wdth,wght@75..125,400..700', css=CSS, faq=FAQ, js=['../shared/js/three-siti.min.js','../shared/js/scene3d.js','sito.js'],
 ld={'@type':'Organization','name':'T.C.S. S.p.A.','telephone':'+39 055 8071250','email':'info@officinetcs.it','vatID':'02134570486','foundingDate':'1976','address':{'@type':'PostalAddress','streetAddress':'Via Leonardo da Vinci 100','postalCode':'50028','addressLocality':'Barberino Tavarnelle','addressRegion':'FI','addressCountry':'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{moto.HTML}
{nav([('#macchine','Macchine'),('#collaudo','Collaudo'),('#montaggio','Montaggio'),('#azienda','Azienda')],'Mandate un disegno','055 8071250','<img src="img/logo.png" width="198" height="113" alt="T.C.S. officina meccanica, 1976-2026">')}
<main id="main">
<section class="hero"><img class="ferma" src="img/dischi.jpg" width="2000" height="1000" alt="Dischi di acciaio torniti da T.C.S."><canvas data-tornio aria-hidden="true"></canvas>
<div class="testi"><h1 data-intro>Togliamo il superfluo</h1><p>Torniamo e fresiamo pezzi di precisione di media e grande dimensione. Dal 1976, a Sambuca, tra Firenze e Siena.</p><a class="btn" href="#contatti">Mandate un disegno</a></div>
<div class="quote" aria-hidden="true"><svg viewBox="0 0 300 48"><path data-sezione d="M0 7L300 7L300 46L0 46Z"/></svg><dl><dt>Diametro</dt><dd><span data-diametro>2.100</span> mm</dd><dt>Profondità</dt><dd data-profondita>0 mm</dd></dl><button type="button" data-nuovo tabindex="-1">Nuovo grezzo</button></div></section>
<section class="anni" id="azienda"><div class="foto"><div data-apri="centro">{img('trucioli.jpg',2000,1000,'Un pezzo in tornitura, con i trucioli che si accumulano sotto')}</div></div><div class="wrap"><div class="grandi"><span data-conta="1976" data-da="1900" data-anno>1976</span><span data-conta="2026" data-da="1976" data-anno>2026</span></div>
<div class="two"><h2 data-split>Cinquant’anni di trucioli</h2><div><p class="lead">Tremila metri quadri, quattro carriponte e un’idea semplice: il pezzo deve uscire giusto la prima volta.</p><p>Lavoriamo per chi costruisce impianti e macchine. Partiamo dal disegno, scegliamo il ciclo, lavoriamo, misuriamo, montiamo. Qualità e sicurezza sono certificate ISO 9001 e ISO 45001 da TÜV.</p></div></div></div></section>
<section class="pad" id="macchine"><div class="wrap"><div class="two"><h2 data-split>Quanto è grande il vostro pezzo?</h2><p class="lead">Spostate il cursore: vedrete il pezzo accanto a una persona e le macchine che possono prenderlo.</p></div>
<div class="misura" data-misura><div><div class="tipi" role="group" aria-label="Lavorazione"><button type="button" data-tipo="tornio" aria-pressed="true">Da tornire</button><button type="button" data-tipo="fresa" aria-pressed="false">Da fresare</button></div>
<svg viewBox="0 0 700 236" aria-hidden="true"><defs><linearGradient id="ferro" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#e3e9eb"/><stop offset=".35" stop-color="#8f9da3"/><stop offset=".55" stop-color="#dfe6e8"/><stop offset="1" stop-color="#6e7c82"/></linearGradient></defs><rect data-forma x="40" y="90" width="140" height="140" rx="70"/>{omino}<path d="M0 230.5H700" stroke="#0d1518" stroke-width="1.5"/></svg>
<label for="dim"><span data-cosa>Diametro del pezzo</span><output for="dim">1.400 mm</output></label><input id="dim" type="range" min="100" max="2100" step="50" value="1400"></div>
<div><h3 data-esito aria-live="polite">Le macchine</h3><ul>{''.join(f'<li data-di="{t}" data-max="{m}"><b>{n}</b>{x}<span class="sr"></span></li>' for t,m,n,x in MACC)}</ul></div></div></div></section>
<section class="film">{vid(2236)}{vid(2252)}</section>
<section class="fresa pad"><div class="wrap"><div class="two"><h2 data-split>Sei metri di corsa, un solo piazzamento</h2><p class="lead">Meno volte si sposta un pezzo, più resta preciso. Per questo la FPT Verus lavora fino a 6 metri di lunghezza e cambia da sola sessanta utensili.</p></div>
<div class="g"><figure><div data-apri="su">{img('testa5.jpg',1000,500,'La testa inclinata di una fresatrice lavora un anello di acciaio')}</div><figcaption>Una testa inclinata raggiunge i fori radiali senza girare il pezzo</figcaption></figure><figure><div data-apri="su">{img('corona.jpg',1000,500,'Una corona sul piano di una fresatrice','" style="--r:4/5')}</div><figcaption>Una corona appena staffata</figcaption></figure><figure><div data-apri="su">{img('anelli.jpg',1000,500,'Anelli di acciaio inossidabile torniti','" style="--r:4/5')}</div><figcaption>Anelli in inox</figcaption></figure><figure><div data-apri="su">{img('boccole.jpg',2000,1000,'Boccole tornite in serie')}</div><figcaption>Boccole in serie, pronte per il controllo</figcaption></figure></div></div></section>
<section class="larga">{img('piastre.jpg',2000,1000,'Due piastre fresate con sedi e fori di precisione','" data-drift="')}</section>
<section class="prove pad" id="collaudo"><div class="wrap"><div class="two"><h2 data-split>Prima di partire, si misura</h2><p class="lead">Il metallo si allunga con il caldo. Per questo i controlli si fanno in una sala dove la temperatura non cambia.</p></div>
<div class="sc" data-picker data-start="0"><div>{''.join(f'<button type="button" data-pick="{i}"><b>{n}</b><span>{t}</span></button>' for i,(n,t,k,a) in enumerate(PROVE))}</div><div class="viste">{''.join(f'<img data-panel="{i}" src="img/{k}.jpg" width="1000" height="500" alt="{a}" loading="lazy">' for i,(n,t,k,a) in enumerate(PROVE))}</div></div></div></section>
<section class="pompe" id="montaggio">{img('ingranaggi.jpg',2000,1000,'Pompe a ingranaggi montate da T.C.S.','" data-drift="')}<div class="sopra"><div class="wrap two"><h2>Se serve, ve lo diamo montato</h2><p class="lead">Pompe a ingranaggi, valvole, decanter, riduttori, dispositivi idraulici e pneumatici. Lavoriamo i pezzi, li assembliamo e li proviamo nello stesso posto.</p></div></div></section>
<section class="settori" aria-label="Settori">{''.join(f'<p data-lato="{k}">' + ''.join(f'<span>{x}</span>' for x in r) + '</p>' for r,k in zip(SET,(28,-28)))}</section>
<section class="film">{vid(2238)}{vid(2241)}</section>
<section class="sole pad"><div class="wrap two even"><figure><div data-apri="destra">{img('tetto.jpg',1000,500,'I pannelli solari sul tetto dell’officina T.C.S.')}</div></figure><div><h2 data-split>Le macchine vanno a sole</h2><p class="lead" style="margin-top:22px">Il primo impianto è del 2010, il secondo del 2025. Insieme coprono più del 90% di quello che consumiamo. Nel frattempo abbiamo tolto dal tetto tutto l’amianto.</p><dl><div><dt>chilowatt installati</dt><dd data-conta="168">168</dd></div><div><dt>chilowattora all’anno, circa</dt><dd data-conta="220000">220.000</dd></div><div><dt>tonnellate di CO₂ evitate, circa</dt><dd data-conta="61">61</dd></div></dl></div></div></section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Mandate un disegno</h2><p class="lead">Materiale, dimensioni, tolleranze e quantità. Vi diciamo se è un lavoro per noi e con quale macchina lo faremmo.</p><address>Via Leonardo da Vinci 100, località Sambuca<br>50028 Barberino Tavarnelle (Firenze)</address><address><a href="tel:+390558071250">055 8071250</a><br><a href="mailto:info@officinetcs.it">info@officinetcs.it</a></address></div>{form('info@officinetcs.it','Richiesta di lavorazione dal sito','Che pezzo dobbiamo lavorare?','Preparate la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>T.C.S. S.p.A., P.IVA 02134570486, C.F. 00218950525, REA FI-420346, cap. soc. 50.000 €</span><span>Foto: archivio T.C.S. I video sono illustrativi.</span></div></footer>
</body></html>"""
write('tcs-officina/index.html', html)
