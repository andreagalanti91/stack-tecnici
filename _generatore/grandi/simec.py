from base import *
from PIL import Image

CSS = OSSA + AGGIUNTE + """
:root{--font:'Wix Madefor Text',system-ui,sans-serif;--ink:#17120E;--bg:#fff;--focus:#17120E;--gut:clamp(20px,4vw,64px);--max:1400px;--err:#A81E08;--ara:#F4691E;--out:cubic-bezier(.23,1,.32,1);
--righe:repeating-linear-gradient(#17120E 0 9px,transparent 9px 13px)}
body{font-size:16.5px}
h1,h2,h3,.num{font-family:'Big Shoulders',sans-serif;letter-spacing:-.012em}
h1{font-size:clamp(64px,10vw,180px);font-weight:900;line-height:.82}
h2{font-size:clamp(48px,7.4vw,128px);font-weight:900;line-height:.86}
h3{font-size:clamp(28px,2.7vw,44px);font-weight:800;line-height:1}
.btn{background:var(--ink);color:#fff;border-radius:0}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#4A3B30}}
.nav{top:0;left:0;right:0;height:72px;padding:0 var(--gut);background:rgba(255,255,255,.97)}
.logo svg{height:32px;width:auto;display:block}
#menu{background:#fff}#menu a{font-family:'Big Shoulders';font-weight:900;font-size:46px;line-height:1.05}
.valvola{position:relative;height:290vh;background:var(--ara)}
.campo{position:sticky;top:0;height:100svh;min-height:600px;overflow:hidden}
.campo canvas{position:absolute;inset:0;width:100%;height:100%}
.testa{position:absolute;inset:0;padding:clamp(98px,14vh,140px) var(--gut) 34px;display:flex;flex-direction:column;justify-content:space-between;gap:20px}
.testa h1{pointer-events:none}.testa h1 span{display:block;white-space:nowrap}
.comando{width:min(430px,100%)}
.comando p{margin-bottom:22px;max-width:38ch;font-size:18px}
.comando label{display:flex;justify-content:space-between;align-items:baseline;font-weight:600}
.comando .num{font-size:52px;font-weight:900;line-height:.9;font-variant-numeric:tabular-nums}
input[type=range]{width:100%;height:46px;accent-color:#17120E}
.dentro{position:absolute;left:var(--gut);right:var(--gut);bottom:46px;color:#fff;opacity:0;pointer-events:none;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;text-shadow:0 2px 26px rgba(0,0,0,.5)}
.dentro h2{max-width:12ch}
.dentro small{font-size:15px;white-space:nowrap}
.ferma{position:absolute;right:var(--gut);top:92px;min-height:44px;padding:0 16px;background:rgba(255,255,255,.92);z-index:2;font-size:15px}
.fermo.valvola{height:auto}.fermo .dentro,.fermo .ferma,.fermo .campo canvas{display:none}
.opera{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:30px 24px;align-items:start}
.opera+.opera{margin-top:clamp(90px,11vw,180px)}
.opera .foto{grid-column:1/7}.opera .dice{grid-column:8/13;align-self:center}
.opera.dx .foto{grid-column:7/13;order:2}.opera.dx .dice{grid-column:1/6}
.opera img{width:100%;height:auto}.opera .foto .vid{margin-top:16px}
.opera p{margin-top:26px;max-width:50ch}
.opera dl{grid-column:1/-1;order:3;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:26px}
.opera dt{font-family:'Big Shoulders';font-weight:900;font-size:clamp(50px,6.6vw,112px);line-height:.86;letter-spacing:-.02em}
.opera dt span{font-size:.42em}
.opera dd{margin:10px 0 0;max-width:24ch}
.striscia{display:block;height:54px;background:repeating-linear-gradient(var(--ara) 0 8px,transparent 8px 13px)}
.reparti{background:#17120E;color:#fff;padding-bottom:0}
.reparti .wrap{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap;margin-bottom:60px}
.reparti .wrap p{max-width:36ch}
.reparto{border-top:9px solid #17120E;background:var(--ara);color:#17120E}
.reparto>button{display:flex;justify-content:space-between;align-items:center;width:100%;text-align:left;padding:0 var(--gut);min-height:clamp(74px,8.4vw,128px);font-family:'Big Shoulders';font-weight:900;font-size:clamp(38px,6vw,96px);line-height:.9;letter-spacing:-.012em;transition:background-color .2s,color .2s}
.reparto>button::after{content:'';flex:none;width:clamp(26px,3vw,44px);height:clamp(26px,3vw,44px);background:linear-gradient(currentColor,currentColor) center/100% 6px no-repeat,linear-gradient(currentColor,currentColor) center/6px 100% no-repeat;transition:transform .3s var(--out)}
.reparto>button[aria-expanded=true]::after{transform:rotate(45deg)}
@media (hover:hover) and (pointer:fine){.reparto>button:hover{background:#fff}}
.apre{display:grid;grid-template-rows:0fr;transition:grid-template-rows .42s var(--out)}
.reparto>button[aria-expanded=true]+.apre{grid-template-rows:1fr}
.apre>div{overflow:hidden;min-height:0}
.apre .int{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr);gap:24px;padding:10px var(--gut) 50px;align-items:start}
.apre .int p{font-size:19px;max-width:40ch}.apre .int p+p{margin-top:14px;font-size:16.5px}
.apre .int img{width:100%;aspect-ratio:4/3;object-fit:cover}
.mag{background:var(--ara)}
.mag .g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:end}
.mag .venti{grid-column:1/9;font-size:clamp(130px,21.5vw,380px);font-weight:900;line-height:.74;letter-spacing:-.045em}
.mag .p{grid-column:9/13;font-size:19px}
.mag figure:nth-of-type(1){grid-column:1/8;margin-top:50px}.mag figure:nth-of-type(2){grid-column:8/13}
.mag img{width:100%;height:auto}
.mag ul{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:14px clamp(24px,4vw,64px);margin-top:44px;font-family:'Big Shoulders';font-weight:800;font-size:clamp(28px,3vw,46px);line-height:1}
.lavori{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:60px 24px;margin-top:70px}
.lavori article{grid-column:span 2}.lavori article:nth-child(1){grid-column:span 4}
.lavori .vid,.lavori .im{aspect-ratio:auto;height:clamp(240px,24vw,360px);overflow:hidden}
.lavori .im img{width:100%;height:100%;object-fit:cover}
.lavori h3{margin:18px 0 8px}.lavori p{max-width:44ch}
.clienti{margin-top:90px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.4fr);gap:30px clamp(30px,6vw,100px)}
.clienti p{font-size:clamp(20px,1.9vw,27px);line-height:1.5}
.ieri{background:#EDEBE8}
.ieri .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;margin-top:64px}
.ieri img{width:100%;aspect-ratio:3/2;object-fit:cover}.ieri p{margin-top:16px;max-width:46ch}
.ieri .num{font-size:clamp(60px,7vw,110px);font-weight:900;line-height:.86;margin-top:22px}
.uffici{margin-top:34px;display:grid;gap:0}
.uffici div{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:6px 0;min-height:44px;align-items:center}
.uffici dd{margin:0}.uffici a{text-underline-offset:4px}
address{margin-top:26px}
input:not([type=range]),textarea,select{border:2px solid #17120E;background:#fff}
label{font-weight:600}
footer{padding:30px 0;background:#17120E;color:#E8E0DA;font-size:15px}
@media (max-width:960px){
.nav{height:64px}
.testa{padding-top:86px;padding-bottom:24px}.testa h1{font-size:17.4vw}.testa h1 span{display:inline;white-space:normal}
.comando{background:var(--ara);margin-inline:calc(-1*var(--gut));padding:16px var(--gut) 0;width:auto}.comando p{margin-bottom:12px;font-size:17px}
.dentro{flex-direction:column;align-items:flex-start;bottom:28px}.ferma{top:auto;bottom:232px;right:auto;left:50%;transform:translateX(-50%);white-space:nowrap}
.opera .foto,.opera .dice{grid-column:1/-1!important;order:0!important}.opera dl{grid-template-columns:repeat(2,minmax(0,1fr))}
.apre .int{grid-template-columns:minmax(0,1fr)}
.mag .venti{grid-column:1/-1;font-size:34vw}.mag .p,.mag figure:nth-of-type(n){grid-column:1/-1;margin-top:0}
.lavori article:nth-child(n){grid-column:1/-1}.lavori .vid,.lavori .im{height:62vw}
.clienti,.ieri .g{grid-template-columns:minmax(0,1fr)}
}
"""
# logo a strisce come quello attuale
LOGO = '<svg viewBox="0 0 150 32" role="img" aria-label="Simec"><defs><pattern id="st" width="8" height="5.4" patternUnits="userSpaceOnUse"><rect width="8" height="5.4" fill="#F4691E"/><rect width="8" height="1.5" fill="#17120E"/></pattern></defs><text x="0" y="29" font-family="Big Shoulders,Arial Narrow,sans-serif" font-weight="900" font-size="41" letter-spacing="1" fill="url(#st)">SIMEC</text></svg>'
def ph(k, alt):
    w, hh = Image.open(f'{ROOT}/simec/img/{k}.webp').size
    return f'<img src="img/{k}.webp" width="{w}" height="{hh}" alt="{alt}" loading="lazy">'
REP = [
 ('Forniture', 'Materiale elettrico, motori, pompe, utensili e ricambi, al banco o consegnati.', 'Trattiamo tra gli altri Caprari, Calpeda, Lowara, DAB, ABB, Dewalt e Hitachi.', ('negozio', 'Il punto vendita'), ('cavi', 'Bobine di cavo in magazzino')),
 ('Impianti elettrici', 'Bassa e media tensione, cabine di trasformazione, quadri, fotovoltaico e videosorveglianza.', 'Progettiamo e cabliamo i quadri nel nostro reparto.', ('quadro', 'Quadro elettrico cablato'), ('solare', 'Impianto fotovoltaico su un capannone')),
 ('Automazione', 'Software per PLC, supervisione e macchine a controllo numerico.', 'Lavoriamo con Siemens, ABB, Allen Bradley, GE Fanuc e Crouzet, su macchine nuove o da rimodernare.', ('vetro', 'Macchina per il vetro'), ('stampi', 'Linea di colata per stampi')),
 ('Pneumatica e oleodinamica', 'Centraline, cilindri, valvole e tubi flessibili raccordati su misura.', 'La centralina delle valvole in Etiopia è nata in questo reparto.', ('tubi', 'Reparto tubi oleodinamici'), ('centrale', 'Centralina oleodinamica costruita da Simec')),
 ('Riparazioni', 'Riavvolgiamo motori elettrici e ripariamo pompe, utensili e macchine.', 'Se la produzione è ferma chiamate l’officina: <a href="tel:+390577905042">0577 905042</a>.', ('motore', 'Riparazione di un motore in officina'), ('aeg', 'Grande motore elettrico rimesso a nuovo')),
]
rep = ''.join(f'<div class="reparto"><button type="button" aria-expanded="{"true" if i == 0 else "false"}">{n}</button><div class="apre"><div><div class="int"><div><p>{a}</p><p>{b}</p></div>{ph(*f1)}{ph(*f2)}</div></div></div></div>' for i, (n, a, b, f1, f2) in enumerate(REP))
UFF = [('Ufficio tecnico', 'alessandro.masti'), ('Quadri elettrici', 'quadri'), ('Oleodinamica', 'oleodinamica'), ('Officina', 'officina'), ('Magazzino', 'magazzino'), ('Acquisti', 'acquisti')]
uff = ''.join(f'<div><dt>{n}</dt><dd><a href="mailto:{m}@simec-srl.it">{m}@simec-srl.it</a></dd></div>' for n, m in UFF)
items = [('#opere', 'Grandi opere'), ('#reparti', 'Reparti'), ('#magazzino', 'Magazzino'), ('#lavori', 'Lavori')]

html = head(title='Simec, impianti elettrici, automazione e oleodinamica | Colle di Val d’Elsa', desc='Forniture elettriche, impianti, quadri, automazione, oleodinamica e riavvolgimento motori. Da Colle di Val d’Elsa alle dighe di Algeria ed Etiopia, dal 1981.', theme='#F4691E', letter='S',
 fonts='family=Big+Shoulders:wght@800;900&family=Wix+Madefor+Text:wght@400;600', css=CSS, js=('../shared/js/tre.js', 'sito.js'),
 ld={'@type': 'Organization', 'name': 'Simec Srl', 'foundingDate': '1981', 'telephone': '+39 0577 905042', 'email': 'info@simec-srl.it', 'vatID': 'IT00523800522', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Loc. Sant’Antonio-Belvedere, ingresso 2', 'postalCode': '53034', 'addressLocality': 'Colle di Val d’Elsa', 'addressRegion': 'SI', 'addressCountry': 'IT'}}) + f"""<body>
<a class="skip" href="#main">Vai al contenuto</a>
{nav(items, 'Chiama o scrivi', '0577 905042', LOGO)}
<main id="main">
<section class="valvola"><div class="campo"><canvas aria-hidden="true"></canvas>
<div class="testa"><h1><span>Da Colle </span><span>alle grandi </span><span>dighe</span></h1><div class="comando"><p>Impianti elettrici, automazione e oleodinamica. Dal 1981 facciamo funzionare officine, vetrerie, acquedotti e centrali.</p><label for="apertura">Aprite la valvola <span class="num" data-num>70%</span></label><input type="range" id="apertura" min="0" max="100" value="70"></div></div>
<div class="dentro"><h2>Dove passa l’acqua, spesso ci siamo noi</h2><small>Filmato illustrativo</small></div>
<button type="button" class="ferma" data-ferma>Ferma il video</button></div></section>
<section class="pad" id="opere"><div class="wrap">
<div class="opera"><div class="foto">{ph('diga', 'La diga di Beni Haroun in Algeria')}</div><div class="dice"><h2 data-split>Beni Haroun, Algeria</h2><p>Per la stazione di pompaggio della diga abbiamo realizzato il comando delle valvole e la supervisione su fibra ottica. Il bacino serve quattro milioni di persone.</p></div>
<dl><div><dt>2<span> da 90 MW</span></dt><dd>Pompe centrifughe verticali della stazione</dd></div><div><dt>11,5<span> m³/s</span></dt><dd>Portata sollevata</dd></div><div><dt>2.200<span> mm</span></dt><dd>Diametro massimo delle condotte</dd></div><div><dt>4<span> milioni</span></dt><dd>Persone servite dal bacino</dd></div></dl></div>
<div class="opera dx"><div class="foto">{ph('beles', 'Valvola di scarico di emergenza dell’impianto di Beles')}{ph('valvola', 'Montaggio delle valvole in cantiere').replace('<img', '<img style="margin-top:16px"')}</div><div class="dice"><h2 data-split>Beles, Etiopia</h2><p>Valvole di scarico di emergenza per la centrale idroelettrica, con la loro centralina oleodinamica costruita da noi. La centralina comprende anche una mini turbina Pelton a venti pale.</p></div>
<dl><div><dt>460<span> MW</span></dt><dd>Potenza della centrale</dd></div><div><dt>1.500<span> mm</span></dt><dd>Diametro delle valvole</dd></div><div><dt>2<span> × 11 kW</span></dt><dd>Motori della centralina</dd></div><div><dt>550<span> litri</span></dt><dd>Olio nella centralina</dd></div></dl></div>
</div></section>
<section class="reparti pad" id="reparti" style="padding-bottom:0"><div class="wrap"><h2 data-split>Cinque reparti, una telefonata</h2><p>Dal cavo al software, seguiamo il lavoro in casa. Aprite il reparto che vi serve.</p></div>{rep}</section>
<section class="mag pad" id="magazzino" style="border-top:9px solid #17120E"><div class="wrap g"><p class="venti num">20.000</p><p class="p">Articoli codificati in magazzino. Motori elettrici fino a 75 kW pronti da ritirare e 250 m² di esposizione, a cento metri dall’uscita Colle Sud della Firenze-Siena.</p>
<figure>{ph('magazzino', 'Gli scaffali del magazzino Simec')}</figure><figure>{ph('aerea', 'La sede Simec vista dall’alto')}</figure>
<ul><li>Caprari</li><li>Calpeda</li><li>Lowara</li><li>DAB</li><li>ABB</li><li>Dewalt</li><li>Hitachi</li></ul></div></section>
<section class="pad" id="lavori"><div class="wrap"><h2 data-split>Lavori che si incontrano in Toscana</h2>
<div class="lavori"><article>{video('video/macchina.mp4', 'video/macchina.jpg')}<h3>6.000 capsule l’ora</h3><p>Automazione di una capsulatrice per bottiglie.</p></article>
<article><div class="im">{ph('fontebranda', 'Le scale mobili di Fontebranda a Siena')}</div><h3>Scale mobili di Fontebranda</h3><p>Siena, 2005. Impianto elettrico, telecamere e luci a LED lungo sei rampe.</p></article>
<article><div class="im">{ph('colata', 'Colata di ghisa in fonderia')}</div><h3>Fonderie Valdelsane</h3><p>Linea di colata per la ghisa degli stampi da vetro.</p></article>
<article><div class="im">{ph('vetro', 'Macchina per la satinatura del vetro')}</div><h3>5.600 bottiglie l’ora</h3><p>Automazione della satinatura del vetro.</p></article>
<article>{video('video/impianto.mp4', 'video/impianto.jpg')}<h3>Industria e servizi</h3><p>Impianti e manutenzione per aziende chimiche, alimentari e dell’acqua.</p></article></div>
<div class="clienti"><h3>Hanno lavorato con noi</h3><p>ASA, Acquedotto del Fiora, Altair Chemical, Amadori, Ferroli, Fonderie Valdelsane, GSK, JSW Steel, Knauf, Locatelli Saline di Volterra, RCR, Revet, Sammontana, SEA, Siena Ambiente, Siram, Trigano.</p></div></div></section>
<div class="striscia" aria-hidden="true"></div>
<section class="ieri pad"><div class="wrap"><h2 data-split>Prima di Simec c’erano Masti e Raspollini</h2><div class="g"><figure>{ph('1970', 'Foto di gruppo davanti a un quadro elettrico, anni Settanta')}<p class="num">1981</p><p>Dall’officina Masti & Raspollini nasce Simec, Società Impianti Elettromeccanica Colle Val d’Elsa.</p></figure><figure>{ph('sede', 'La sede Simec al tramonto')}<p class="num">2000</p><p>Ci trasferiamo a Belvedere, in 1.800 m² tra uffici, officine, magazzino e negozio.</p></figure></div></div></section>
<section class="pad" id="contatti"><div class="wrap two"><div><h2 data-split>Parlate con il reparto giusto</h2><address>Simec Srl<br>Località Sant’Antonio-Belvedere, ingresso 2<br>53034 Colle di Val d’Elsa (SI)<br><a href="tel:+390577905042">0577 905042</a> e <a href="tel:+390577905047">0577 905047</a><br><a href="mailto:info@simec-srl.it">info@simec-srl.it</a><br><a href="https://www.google.com/maps/search/?api=1&query=Simec+Belvedere+Colle+di+Val+d%27Elsa" target="_blank" rel="noopener">Come arrivare</a></address><dl class="uffici">{uff}</dl></div>
{form('info@simec-srl.it', 'Richiesta dal sito', 'Di che cosa avete bisogno', 'Invia la richiesta')}</div></section>
</main>
<footer><div class="wrap"><span>Simec Srl, P. IVA 00523800522</span><span>amministrazione@simec-srl.it</span></div></footer>
</body></html>"""
write('simec/index.html', html)
