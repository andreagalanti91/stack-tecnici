"""CO.ME.S.: caldareria a Poggibonsi, scambiatori, reattori, colonne e serbatoi.
Direzione: la pagina è lo scambiatore. Arancio caldo in apertura, blu freddo dopo aver attraversato i tubi. Carattere Anybody, squadrato e curvo come i fondi bombati.
Momento forte: il mantello si apre e si vedono fascio tubiero, diaframmi e i due fluidi. Poi colonna, reattore, serbatoio e impianto in 3D, e il cerchio da 4 metri in scala.
Foto: sito attuale di CO.ME.S. Video Mixkit, licenza gratuita commerciale: 4380, 4359, 2252."""
from comune import *
from fermo import JS
CSS = OSSA + """
:root{--bg:#fff;--ink:#14181d;--soft:#4b545d;--caldo:#d9420e;--freddo:#1546d6;--chiaro:#e4e9ed;--focus:#14181d;--err:#b3190c;--gut:clamp(20px,3.4vw,60px);--max:1560px;--font:"Hanken Grotesk",system-ui,sans-serif;--tit:"Anybody",system-ui,sans-serif}
body{font-size:18px}
h1,h2,.logo,.tit{font-family:var(--tit);font-weight:700;letter-spacing:-.035em}
h2{font-size:clamp(34px,4.5vw,78px);line-height:1}
h3{font-weight:650;letter-spacing:-.015em}
.btn{background:var(--ink);color:#fff;border-radius:14px}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--freddo)}}
.nav{top:0;left:0;right:0;padding:16px var(--gut);color:#fff;transition:background-color .2s,color .2s}.nav .btn{background:#fff;color:var(--ink)}.nav.su{background:#fff;color:var(--ink)}.nav.su .btn{background:var(--freddo);color:#fff}
.logo{font-size:25px;font-weight:800}
#menu{background:var(--freddo);color:#fff}#menu a{font-family:var(--tit);font-weight:650;letter-spacing:-.03em}.nav:has([aria-expanded=true]){background:none!important;color:#fff!important}
.hero{position:relative;background:var(--caldo);color:#fff}.palco{position:relative;overflow:hidden}
.palco canvas{position:absolute;inset:0;width:100%;height:100%;opacity:0;visibility:hidden}.viva canvas{opacity:1!important;visibility:visible!important}.gira{cursor:grab}.gira:active{cursor:grabbing}
.passo{padding:110px var(--gut) 40px}.passo+.passo{padding-top:40px}
.passo h1{font-size:clamp(46px,min(7.1vw,13.6svh),136px);line-height:.92;max-width:11.5em}.passo h2{font-size:clamp(42px,min(5.6vw,11svh),104px);line-height:.94}
.passo p{font-size:clamp(18px,1.35vw,22px);max-width:31em;margin-top:22px;line-height:1.45}.passo h1+p{max-width:22em}.passo .btn{margin-top:26px;background:#fff;color:var(--ink)}
@media (hover:hover) and (pointer:fine){.passo .btn:hover,.nav:not(.su) .btn:hover{background:var(--ink);color:#fff}}
.ferma{width:min(100%,1100px);margin:0 auto}
.hero.viva{height:500svh}.hero.viva .palco{position:sticky;top:0;height:100svh}.hero.viva .ferma{display:none}
.hero.viva .passo{position:absolute;left:0;right:0;z-index:2;padding:0 var(--gut);pointer-events:none}.hero.viva .passo>*{pointer-events:auto}.hero.viva .passo:first-of-type{top:clamp(88px,13svh,130px)}
.hero.viva .giu{bottom:clamp(26px,5.5vh,60px);display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:20px 60px;align-items:end;visibility:hidden}.hero.viva .giu p{margin:0}
.cosa{background:var(--chiaro)}.cosa .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);min-height:100svh}
.cosa .tx{padding:clamp(90px,10vw,150px) 0 clamp(50px,6vw,90px) max(var(--gut),(100vw - var(--max))/2)}.cosa .el{margin-top:clamp(30px,4vw,60px)}
.cosa .el button{display:block;text-align:left;width:100%;padding:14px 0;color:#66707a;transition:color .18s}.cosa .el strong{display:block;font-family:var(--tit);font-weight:650;font-size:clamp(28px,3vw,52px);letter-spacing:-.035em;line-height:1.05}
.cosa .el span{display:grid;grid-template-rows:0fr;transition:grid-template-rows .3s cubic-bezier(.23,1,.32,1);max-width:42ch}.cosa .el em{overflow:hidden;font-style:normal}.cosa .el i{display:block;font-style:normal;padding-top:10px}
.cosa .el [aria-pressed=true]{color:var(--ink)}.cosa .el [aria-pressed=true] span{grid-template-rows:1fr}.cosa .palco{min-height:100svh}.cosa .palco img{position:absolute;inset:0;margin:auto;max-height:88%;width:auto}.cosa .palco.viva img{display:none}
@media (hover:hover) and (pointer:fine){.cosa .el button:hover{color:var(--ink)}}
.film{position:relative;color:#fff;background:#0b1a33}.film .vid{height:min(94svh,56.25vw);aspect-ratio:auto}.film .tx{position:absolute;inset:0;padding:var(--gut);display:flex;flex-direction:column;justify-content:flex-end;pointer-events:none;background:linear-gradient(0deg,rgba(8,20,44,.78),rgba(8,20,44,0) 62%)}.film .tx p{max-width:34em;font-size:20px;margin-top:18px}
.scala{background:var(--caldo);color:#fff;overflow:hidden}.scala .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:clamp(24px,4vw,70px);align-items:end}
.scala svg{width:100%;height:auto;overflow:visible;display:block}.scala .mm{font-size:clamp(76px,11.4vw,210px);line-height:.8;letter-spacing:-.06em;font-variant-numeric:tabular-nums;margin-top:clamp(40px,6vw,100px)}.scala .mm small{font-size:.24em;letter-spacing:-.02em;margin-left:.2em}
.scala .due{display:flex;flex-wrap:wrap;gap:16px 60px;margin-top:40px}.scala .due strong{display:block;font-family:var(--tit);font-size:clamp(30px,3vw,50px);letter-spacing:-.035em;line-height:1.1}.scala .due span{max-width:20em}
input[type=range]{appearance:none;-webkit-appearance:none;width:100%;height:48px;background:none;margin-top:22px;cursor:pointer;min-height:0;padding:0;border:0}
input[type=range]::-webkit-slider-runnable-track{height:8px;background:rgba(255,255,255,.42);border-radius:4px}input[type=range]::-moz-range-track{height:8px;background:rgba(255,255,255,.42);border-radius:4px}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:44px;height:44px;margin-top:-18px;border-radius:50%;background:#fff;border:0}input[type=range]::-moz-range-thumb{width:44px;height:44px;border-radius:50%;background:#fff;border:0}
.scala :focus-visible{outline-color:#fff}
.sald .g{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:center}.sald .vid{border-radius:28px;aspect-ratio:4/3}.sald p.lead{font-size:clamp(20px,1.6vw,25px);line-height:1.42;margin-top:24px}
.sald dl{margin-top:36px;display:grid;grid-template-columns:auto 1fr;gap:14px 28px;align-items:baseline}.sald dt{font-family:var(--tit);font-weight:700;font-size:clamp(38px,3.8vw,64px);letter-spacing:-.04em;line-height:1;color:var(--freddo)}
.codici{display:flex;flex-wrap:wrap;gap:8px 34px;font-family:var(--tit);font-weight:650;font-size:clamp(26px,3vw,50px);letter-spacing:-.035em;margin-top:clamp(40px,6vw,100px);line-height:1.15}.codici+p{margin-top:18px;color:var(--soft);max-width:60ch}
.foto{padding-bottom:clamp(80px,10vw,150px)}.foto ul{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(10px,1.2vw,20px)}.foto li{overflow:hidden;border-radius:28px}.foto li:nth-child(1){grid-column:1/8}.foto li:nth-child(2){grid-column:8/13}.foto img{width:100%;height:100%;object-fit:cover}
.anni{background:var(--freddo);color:#fff}.anni ol{margin-top:clamp(36px,5vw,80px);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(20px,3vw,50px)}.anni strong{display:block;font-family:var(--tit);font-weight:700;font-size:clamp(52px,6vw,108px);letter-spacing:-.05em;line-height:.9}.anni li p{margin-top:16px;max-width:28ch;color:#dbe4ff}
.faq details{border-bottom:1px solid #c9d0d6}.faq summary{padding:24px 0}.faq h3{font-size:clamp(20px,1.5vw,25px);line-height:1.3}.faq details p{padding:0 40px 26px 0;color:var(--soft);max-width:60ch}
.end{background:var(--chiaro)}.end h2{font-size:clamp(40px,5.8vw,100px)}.end .lead{font-size:20px;margin:22px 0 34px;max-width:32em}.end address+address{margin-top:18px}
.end input,.end textarea,.end select{background:#fff;border:0;border-radius:12px}.end select{appearance:none;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2314181d' stroke-width='2'%3E%3Cpath d='M19 9l-7 6-7-6'/%3E%3C/svg%3E") right 14px center/22px no-repeat;padding-right:48px}
.end .btn{background:var(--caldo);color:var(--ink)}.coppia{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (hover:hover) and (pointer:fine){.end .btn:hover{background:var(--ink);color:#fff}}
footer{background:var(--ink);color:#b6bfc7;padding:32px 0;font-size:15px}
@media (max-width:960px){.hero.viva{height:440svh}.passo h1{font-size:clamp(40px,11.6vw,84px)}.hero.viva .giu{display:block}.hero.viva .giu p{margin-top:14px;font-size:17px}.passo p{font-size:17px;margin-top:16px}
.cosa .g,.scala .g,.sald .g{grid-template-columns:minmax(0,1fr)}.cosa .g{display:flex;flex-direction:column-reverse}.cosa .palco{min-height:74svh}.cosa .tx{padding:20px var(--gut) 70px}.film .vid{height:82svh}
.anni ol{grid-template-columns:repeat(2,minmax(0,1fr))}.foto li:nth-child(n){grid-column:1/-1}}
@media (max-width:520px){.coppia{grid-template-columns:1fr}}
"""
MAC = [('colonna','Colonne di processo','Per distillare, separare, lavare i gas. Con scale, ballatoi e bocchelli già montati.'),('reattore','Reattori','Con serpentina interna o esterna, oppure con camicia. Per chimica e farmaceutica.'),
 ('serbatoio','Serbatoi','In acciaio al carbonio dal 1976, in acciaio inox dal 1986. Orizzontali o verticali.'),('impianto','Impianti preassemblati','Apparecchi, pompe e tubazioni montati in officina su un solo telaio. Arrivano pronti da collegare.')]
el = ''.join(f'<button type="button" data-macchina="{k}" aria-pressed="{str(k=="colonna").lower()}"><strong>{n}</strong><span><em><i>{t}</i></em></span></button>' for k,n,t in MAC)
FAQ = [('Fate anche il calcolo, o solo la costruzione?','Tutti e due. Curiamo il progetto termodinamico e il disegno meccanico. Per la verifica in pressione lavoriamo con lo studio SIGMA D.'),
 ('Quanto grande potete costruire?','Fino a 4 metri di diametro, 20 millimetri di spessore e 50 tonnellate di peso.'),
 ('Che tipi di scambiatori fate?','A fascio tubiero, secondo le sigle TEMA: per esempio BEM a tubi diritti e BEU a tubi a U.'),
 ('Che documenti ricevo con l’apparecchio?','La tracciabilità completa dei materiali e i documenti richiesti dalla direttiva PED per le attrezzature in pressione.')]
opt = ''.join(f'<option>{x}</option>' for x in ['Scambiatore di calore','Reattore','Colonna di processo','Serbatoio','Impianto preassemblato','Altro'])
extra = f'<div class="field"><label for="tipo">Cosa vi serve</label><select id="tipo" name="tipo">{opt}</select></div><div class="coppia">{field("fluidi","Fluidi e portate (facoltativo)")}{field("condizioni","Temperature e pressioni (facoltativo)")}</div>'
html = head(title='CO.ME.S., scambiatori, reattori e serbatoi in acciaio a Poggibonsi', desc='Caldareria a Poggibonsi dal 1976. Scambiatori a fascio tubiero, reattori, colonne, serbatoi e impianti preassemblati su progetto. PED, EN 13445, VSR. Fino a 4 metri di diametro.', theme='#d9420e', letter='C',
 fonts='family=Anybody:wght@600..800&family=Hanken+Grotesk:wght@400..700', css=CSS + """/* sul telefono il testo sopra i video lascia posto al pulsante pausa */
@media (max-width:960px){.film .tx p{padding-right:64px}}
""", faq=FAQ, js=['../shared/js/three-scelto.min.js','../shared/js/palco.js','sito.js'],
 ld={'@type':'LocalBusiness','name':'CO.ME.S. Srl','telephone':'+39 0577 979595','email':'comes@comescaldareria.it','vatID':'00176650521','foundingDate':'1976','address':{'@type':'PostalAddress','streetAddress':'Via dei Gelsi 17/27, Pian dei Peschi','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}}) + f"""<body>{JS}
<a class="skip" href="#main">Vai al contenuto</a>
{nav([('#costruiamo','Cosa costruiamo'),('#misure','Misure'),('#qualita','Qualità'),('#storia','Storia')],'Chiedete un’offerta','0577 979595','CO.ME.S.')}
<main id="main">
<section class="hero" data-scambio><div class="palco"><canvas aria-hidden="true"></canvas>
<div class="passo" data-passo><h1 data-intro>Scambiatori, reattori e serbatoi su misura</h1><p>Li progettiamo e li saldiamo a Poggibonsi dal 1976, per la chimica, la farmaceutica e l’energia.</p><a class="btn" href="#contatti">Chiedete un’offerta</a></div>
<img class="ferma" src="img/ferma-scambiatore.webp" width="1200" height="640" alt="Scambiatore di calore a fascio tubiero, con il mantello aperto sui tubi">
<div class="passo giu" data-passo><h2>Entra caldo</h2><p>Un fluido passa dentro i tubi, l’altro gli gira attorno guidato dai diaframmi. Il calore attraversa l’acciaio e i due non si mescolano mai.</p></div>
<div class="passo giu" data-passo><h2>Esce freddo</h2><p>Quanti tubi, quanto lunghi, di che acciaio: lo decide il calcolo termodinamico. Lo facciamo noi, partendo dalle vostre portate e temperature.</p></div></div></section>
<section class="cosa" id="costruiamo"><div class="g"><div class="tx"><h2 data-split>Non solo scambiatori</h2><div class="el">{el}</div></div><div class="palco" data-macchine><canvas aria-hidden="true"></canvas><img src="img/ferma-reattore.webp" width="800" height="900" alt="Colonna in acciaio con due passerelle e la scala di servizio" loading="lazy"></div></div></section>
<section class="film">{video('video/4380.mp4','img/v-4380.jpg')}<div class="tx"><h2>Lavorano dove non si possono fermare</h2><p>I nostri apparecchi finiscono in impianti chimici, farmaceutici e centrali elettriche. Dal 2010 siamo qualificati da ENEL per gli scambiatori di calore.</p></div></section>
<section class="scala pad" id="misure"><div class="wrap"><div class="g"><div><h2 data-split>Fino a quattro metri di diametro</h2><p class="mm tit" aria-hidden="true"><span data-mm>4.000</span><small>mm</small></p><label class="sr" for="diametro">Diametro in millimetri</label><input type="range" id="diametro" min="300" max="4000" step="50" value="4000"><div class="due"><p><strong>20 mm</strong><span>di spessore massimo</span></p><p><strong>50.000 kg</strong><span>di peso massimo</span></p></div></div>
<svg viewBox="-1100 -4100 5450 4400" role="img" aria-label="Un cerchio da quattro metri accanto a una porta alta due metri e dieci"><path d="M-1100 0H4350" stroke="#fff" stroke-width="22"/><rect x="-900" y="-2100" width="900" height="2100" fill="#fff"/><circle cx="-130" cy="-1000" r="42" fill="#d9420e"/><text x="-450" y="230" fill="#fff" font-size="170" text-anchor="middle" font-weight="600">Porta, 2,10 m</text><circle data-cerchio cx="2300" cy="-2000" r="2000" fill="#14181d"/><path data-quota d="M300 170H4300" stroke="#fff" stroke-width="26"/></svg></div></div></section>
<section class="sald pad" id="qualita"><div class="wrap"><div class="g">{video('video/2252.mp4','img/v-2252.jpg')}<div><h2 data-split>Ogni saldatura ha il suo documento</h2><p class="lead">Prima di chiudere un mantello sappiamo da quale colata viene la lamiera e chi la salda. Resta scritto, pezzo per pezzo.</p><dl><dt>25</dt><dd>procedimenti di saldatura qualificati</dd><dt>5</dt><dd>saldatori qualificati</dd><dt>2.000</dt><dd>metri quadrati di officina</dd></dl></div></div>
<p class="codici"><span>PED</span><span>EN 13445</span><span>VSR</span><span>TEMA</span><span>FEM</span></p><p>Sono le norme e i metodi con cui progettiamo e verifichiamo gli apparecchi a pressione.</p></div></section>
<section class="foto"><div class="wrap"><ul><li>{img('f1.jpg',1400,703,'Lavorazione dell’acciaio in officina')}</li><li>{img('f2.jpg',1000,1000,'Saldatura di un componente')}</li></ul></div></section>
<section class="anni pad" id="storia"><div class="wrap"><h2 data-split>Cinquant’anni di acciaio</h2><ol><li><strong>1976</strong><p>Iniziamo con i serbatoi in acciaio al carbonio.</p></li><li><strong>1986</strong><p>Passiamo all’acciaio inox, per chimica e farmaceutica.</p></li><li><strong>1992</strong><p>Costruiamo il primo apparecchio a pressione.</p></li><li><strong>2008</strong><p>Allarghiamo l’officina a 2.000 metri quadrati.</p></li></ol></div></section>
<section class="film">{video('video/4359.mp4','img/v-4359.jpg')}</section>
<section class="faq pad"><div class="wrap two"><h2>Domande frequenti</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end pad" id="contatti"><div class="wrap two even"><div><h2>Partiamo dai vostri dati</h2><p class="lead">Niente fogli Excel da scaricare e rispedire: scrivete qui quello che sapete, il resto lo chiediamo noi.</p><address>Via dei Gelsi 17/27, Pian dei Peschi<br>53036 Poggibonsi (Siena)<br><a href="tel:+390577979595">0577 979595</a><br><a href="mailto:comes@comescaldareria.it">comes@comescaldareria.it</a></address><address>Offerte: <a href="mailto:commerciale@comescaldareria.it">commerciale@comescaldareria.it</a><br>Ufficio tecnico: <a href="mailto:tecnico@comescaldareria.it">tecnico@comescaldareria.it</a></address></div>{form('commerciale@comescaldareria.it','Richiesta di offerta dal sito','Descrivete la richiesta','Mandate la richiesta',extra)}</div></section>
</main>
<footer><div class="wrap"><span>CO.ME.S. Srl, P.IVA 00176650521</span><span>Foto: archivio CO.ME.S. I modelli 3D e i video sono illustrativi.</span></div></footer>
</body></html>"""
write('comes/index.html', html)
