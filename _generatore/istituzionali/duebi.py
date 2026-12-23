"""2B Srl, ingrosso ortofrutta, Poggibonsi. Testi, prodotti e mesi vengono da 2bsrl.org. Per rigenerare: python3 _generatore/istituzionali/duebi.py"""
import json
from pezzi_2b_cav import BASE, JS, Sito, campo, h

MESI = ['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre']
# nome, foto, tipo (f frutta, v verdura), mesi di disponibilità
PRODOTTI = [
    ('Aglio', 'aglio', 'v', (1, 10, 11, 12)), ('Albicocche', 'albicocche', 'f', (5, 6, 7, 8)), ('Asparagi verdi', 'asparagi-verdi', 'v', (2, 3, 4, 5, 6, 9, 10)),
    ('Asparagi viola', 'asparagi-viola', 'v', (4, 5)), ('Baccelli', 'baccelli', 'v', (4, 5, 7)), ('Bacche di goji', 'goji', 'f', (7, 8, 9, 10, 11)),
    ('Broccoli', 'broccoli', 'v', (1, 11, 12)), ('Carciofo moretto', 'carciofo-moretto', 'v', (2, 3, 4, 11, 12)), ('Carciofo romanesco', 'carciofo-romanesco', 'v', (2, 3, 4)),
    ('Carducci', 'carducci', 'v', (6, 7, 10, 11, 12)), ('Cavolfiore', 'cavolfiore', 'v', (1, 2, 3, 5, 6, 10, 11, 12)), ('Cavolo cappuccio bianco', 'cappuccio-bianco', 'v', (1, 2, 3, 11, 12)),
    ('Cavolo cappuccio rosso', 'cappuccio-rosso', 'v', (1, 2, 3, 4, 9, 10, 11, 12)), ('Cavolo nero', 'cavolo-nero', 'v', (1, 2, 11, 12)), ('Cavolo romanesco', 'cavolo-romanesco', 'v', (2, 3, 4, 12)),
    ('Cavolo verza', 'verza', 'v', (1, 2, 5, 11, 12)), ('Cime di rapa', 'cime-di-rapa', 'v', (1, 11, 12)), ('Cocomero baby', 'cocomero-baby', 'f', (5, 6, 7, 8, 9)),
    ('Cocomero Crimson', 'cocomero-crimson', 'f', (5, 6, 7, 8, 9)), ('Cocomero Fashion', 'cocomero-fashion', 'f', (5, 6, 7, 8, 9)), ('Finocchi', 'finocchi', 'v', (1, 2, 3, 10, 11, 12)),
    ('Melagrana', 'melagrana', 'f', (1, 9, 10, 11, 12)), ('Melanzane globose', 'melanzane', 'v', (6, 7, 8, 9, 10, 11)), ('Melone bianco', 'melone-bianco', 'f', (8, 9, 10)),
    ('Melone Charentais', 'melone-charentais', 'f', (6, 7, 8)), ('Melone liscio', 'melone-liscio', 'f', (6, 7, 8, 9)), ('Melone retato', 'melone-retato', 'f', (5, 6, 7, 8, 9, 10)),
    ('Mirtilli', 'mirtilli', 'f', (5, 6, 7)), ('Peperoni corno', 'peperoni-corno', 'v', (1, 2, 6, 7, 9, 10, 11, 12)), ('Peperoni dolci gialli', 'peperoni-gialli', 'v', (9, 10, 11, 12)),
    ('Peperoni dolci rossi', 'peperoni-rossi', 'v', (9, 10, 11, 12)), ('Pesche gialle', 'pesche-gialle', 'f', (7, 8, 9)), ('Pesche nettarine', 'nettarine', 'f', (6, 7, 8, 9)),
    ('Pomodoro ciliegino', 'ciliegino', 'v', (5, 6, 7, 8, 9)), ('Pomodoro oblungo', 'pomodoro-oblungo', 'v', (7, 8, 9)), ('Porri', 'porri', 'v', (1, 2, 6, 7, 10, 11, 12)),
    ('Prezzemolo', 'prezzemolo', 'v', (6, 7, 8, 9, 10, 11)), ('Susine verdacchia', 'susine', 'f', (6, 7, 8, 9, 10, 11)), ('Zucca butternut', 'zucca-butternut', 'v', (1, 2, 3, 9, 10, 11, 12)),
    ('Zucca lardaia', 'zucca-lardaia', 'v', (1, 2, 3, 9, 10, 11, 12)), ('Zucca moscata di Provenza', 'zucca-moscata', 'v', (1, 2, 9, 10, 11, 12)),
    ('Zucchine chiare', 'zucchine-chiare', 'v', (5, 6, 7, 8, 9, 10)), ('Zucchine scure', 'zucchine-scure', 'v', (5, 6, 7, 8, 9, 10, 11)),
]
IN_HOME = 12   # mese mostrato senza JavaScript; con JavaScript la pagina parte dal mese in corso

CSS = BASE + """
:root{--titoli:'Montagu Slab',Rockwell,Georgia,serif;--testo:'Mulish',system-ui,sans-serif;--ink:#15301c;--tenue:#51624f;--rosso:#bd2219;--foglia:#3d7a2a;--chiaro:#eaf3e2;--bordo:#a9b8a2;--fuoco:#e0811b;--lato:clamp(20px,4.5vw,72px);--largo:1480px;--raggio:6px}
h1,h2{font-weight:600;letter-spacing:-.018em;font-variation-settings:'opsz' 60}
h1{font-size:clamp(40px,5.6vw,88px);line-height:1.02}
h2{font-size:clamp(32px,4vw,60px)}
h3{font-size:clamp(21px,1.7vw,26px);font-weight:600}
.grande{font-size:clamp(20px,1.6vw,25px);line-height:1.5}
.nav{border-bottom:1px solid #dfe8d8}
.nav .logo img{width:58px;height:58px}.nav .logo b{font:600 17px/1.2 var(--titoli)}.nav .logo span{display:block;font:500 15px/1.3 var(--testo);color:var(--tenue)}
.nav nav a{font-weight:600;font-size:16.5px}.nav nav a[aria-current]{color:var(--rosso)}
.btn{background:var(--rosso);color:#fff;border-radius:6px}.btn:hover{background:#971710}
.btn.lieve{background:#fff;color:var(--ink)}.btn.lieve:hover{background:var(--chiaro)}
.btn.bordo{background:none;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}.btn.bordo:hover{background:var(--ink);color:#fff}
.tasti{display:flex;flex-wrap:wrap;gap:12px}
.sez{padding-block:clamp(64px,8vw,132px)}
.verde{background:var(--chiaro)}
.scuro{background:var(--ink);color:#fff}
.apre{position:relative;display:grid;min-height:min(84svh,900px);align-items:end;color:#fff;background:var(--ink)}
.apre>.vid,.apre>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.apre::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(10,26,14,.86),rgba(10,26,14,.42) 45%,rgba(10,26,14,.04) 78%);pointer-events:none}
.apre .w{position:relative;z-index:1;padding-block:120px clamp(36px,4.5vw,72px);display:grid;gap:22px;pointer-events:none}.apre .w>*{pointer-events:auto}
.apre h1{max-width:15ch}.apre p{max-width:54ch}
.apre.bassa{min-height:min(62svh,640px)}
.testa{padding-block:clamp(48px,6vw,96px) clamp(32px,4vw,64px);display:grid;gap:20px}.testa p{max-width:62ch}
.due{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(32px,6vw,112px);align-items:center}
.due.gira>:first-child{order:2}
.due>div{display:grid;gap:22px;justify-items:start}.due p,.colonna p{max-width:62ch}
.due .foto{border-radius:6px}
.colonna{display:grid;gap:20px;justify-items:start}
.mesi{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin-inline:calc(-1*var(--lato));padding:4px var(--lato)}
.mesi button{flex:1 0 auto;min-height:48px;padding:8px 14px;border-radius:6px;font-weight:650;font-size:16.5px}
.mesi button:hover{background:#fff}.mesi button[aria-pressed=true]{background:var(--rosso);color:#fff}
.capo{display:flex;flex-wrap:wrap;gap:14px 40px;justify-content:space-between;align-items:end;margin-bottom:28px}
.banco{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(14px,1.6vw,26px)}
.prod{display:grid;gap:10px;align-content:start;position:relative}
.prod img{aspect-ratio:3/2;border-radius:6px;background:#d9e5cf}
.prod h3{font-size:20px}
.anno{display:grid;grid-template-columns:repeat(12,1fr);gap:2px}
.anno i{height:9px;background:#dce5d6;border-radius:1px}.anno i.si{background:var(--foglia)}
.verde .anno i{background:#cddcc2}.verde .anno i.si{background:var(--foglia)}
.prod .agg{justify-self:start;min-height:44px;padding:8px 14px;border-radius:6px;font-weight:650;font-size:16px;box-shadow:inset 0 0 0 1.5px var(--ink)}
.prod .agg:hover{background:var(--chiaro)}.prod .agg[aria-pressed=true]{background:var(--ink);color:#fff}
.quote{display:flex;gap:4px;margin:8px 0 26px}
.quote li{display:grid;align-content:space-between;gap:40px;padding:clamp(16px,2vw,30px);min-height:clamp(200px,20vw,300px);background:var(--foglia);color:#fff}
.quote li:nth-child(1){flex:50;background:#24502f;border-radius:6px 0 0 6px}.quote li:nth-child(2){flex:30;background:#3d7a2a}.quote li:nth-child(3){flex:20;background:#d7e7c9;color:var(--ink);border-radius:0 6px 6px 0}
.quote b{font:600 clamp(38px,5.6vw,88px)/1 var(--titoli);letter-spacing:-.03em}
.quote span{font-weight:600;line-height:1.3}
.largo{height:min(78vh,820px)}.largo video{position:absolute;inset:0}
.tre{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,3vw,52px)}
.tre>*{display:grid;gap:14px;align-content:start}.tre .foto{aspect-ratio:4/3;border-radius:6px}
.tre .vid{aspect-ratio:4/3;border-radius:6px}
.date{display:grid}
.date li{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:12px clamp(24px,5vw,96px);padding-block:clamp(26px,3vw,46px);border-top:1px solid var(--bordo)}
.voce{font-size:clamp(21px,1.7vw,26px)}.date h3{font-size:clamp(28px,3.2vw,48px);color:var(--rosso)}.date p{max-width:62ch}
.fasi{counter-reset:f;display:grid}
.fasi li{counter-increment:f;display:grid;grid-template-columns:64px minmax(0,4fr) minmax(0,7fr);gap:8px 28px;padding-block:26px;border-top:1px solid var(--bordo);align-items:baseline}
.fasi li::before{content:counter(f);font:600 30px/1 var(--titoli);color:var(--rosso)}.fasi p{max-width:60ch}
.conf{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px}
.conf li{background:#fff;padding:26px 22px;display:grid;gap:14px;align-content:start}.conf li:first-child{border-radius:6px 0 0 6px}.conf li:last-child{border-radius:0 6px 6px 0}
.conf svg{width:76px;height:64px;color:var(--rosso)}.conf p{font-size:17px;color:var(--tenue)}
.filtri{position:sticky;top:79px;z-index:20;background:#fff;padding-block:10px;border-bottom:1px solid #dfe8d8;margin-bottom:30px}
.filtri .riga{display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center;justify-content:space-between;margin-top:8px}
.filtri .mesi button:hover{background:var(--chiaro)}.filtri .mesi button[aria-pressed=true]:hover{background:var(--rosso)}
.tipi{display:flex;gap:6px}.tipi button{min-height:44px;padding:6px 16px;border-radius:6px;font-weight:650}.tipi button:hover{background:var(--chiaro)}.tipi button[aria-pressed=true]{background:var(--ink);color:#fff}
.barra{position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--ink);color:#fff;padding:14px var(--lato) calc(14px + env(safe-area-inset-bottom));display:flex;gap:12px 28px;align-items:center;justify-content:space-between}
.tab{position:relative;overflow-x:auto}.tab table{border-collapse:collapse;width:100%;min-width:860px;font-size:16.5px}
.tab th,.tab td{padding:9px 6px;border-bottom:1px solid #d3dfca;text-align:center}.tab th:first-child{text-align:left;font-weight:600;min-width:220px;position:sticky;left:0;background:var(--chiaro)}
.tab td{height:42px}.tab .si::before{content:"";display:block;height:14px;border-radius:2px;background:var(--foglia)}
.scelti{display:flex;flex-wrap:wrap;gap:8px}.scelti li{display:flex;align-items:center;gap:4px;background:var(--chiaro);border-radius:6px;padding-left:14px;font-weight:600}.scelti button{width:44px;height:44px;font-size:22px;line-height:1}
fieldset{border:0;padding:0}legend{font-weight:600;margin-bottom:8px}.spunte{display:flex;flex-wrap:wrap;gap:8px}
.spunte label{display:flex;align-items:center;gap:10px;min-height:48px;padding:8px 16px;border:1px solid var(--bordo);border-radius:6px;cursor:pointer}.spunte input{width:18px;height:18px;accent-color:var(--rosso)}.spunte label:has(:checked){background:var(--chiaro);border-color:var(--foglia)}
.dati{display:grid;gap:22px}.dati dt{color:var(--tenue)}.dati dd{font:600 clamp(21px,1.8vw,27px)/1.35 var(--titoli)}
footer{background:var(--ink);color:#fff;padding-block:clamp(48px,6vw,88px) 32px}
footer .w{display:grid;grid-template-columns:2fr 1fr 1.3fr;gap:40px}footer img{width:84px;height:84px}footer a{text-decoration:none}footer a:hover{text-decoration:underline}
footer .colonna{align-content:start}footer nav a{display:block;padding:7px 0}footer .fine{grid-column:1/-1;border-top:1px solid #3c5742;padding-top:22px;font-size:16px;color:#c6d5c4;display:flex;flex-wrap:wrap;gap:8px 32px;justify-content:space-between}
@media (max-width:400px){.nav .logo span span{display:none}}
@media (max-width:900px){.apre .w{padding-bottom:84px}body{font-size:17px}.due,.tre,footer .w{grid-template-columns:minmax(0,1fr)}.due.gira>:first-child{order:0}.banco{grid-template-columns:repeat(2,minmax(0,1fr))}
footer .w{grid-template-columns:1fr 1fr}footer .colonna{grid-column:1/-1}
.quote{flex-direction:column}.quote li{min-height:0;gap:8px;border-radius:0!important}.quote li:nth-child(1){padding-block:46px}.quote li:nth-child(2){padding-block:30px}.quote li:nth-child(3){padding-block:18px}
.date li{grid-template-columns:minmax(0,1fr)}.fasi li{grid-template-columns:44px minmax(0,1fr)}.fasi p{grid-column:2}.conf{grid-template-columns:minmax(0,1fr)}.conf li{border-radius:0!important;grid-template-columns:76px 1fr;gap:4px 18px}.conf svg{grid-row:1/3;align-self:center}.conf h3{align-self:end}.conf p{grid-column:2}
.largo{height:62vh}.filtri{top:79px}.apre{min-height:82svh}.prod h3{font-size:18px}.barra{flex-wrap:wrap}}
@media print{.filtri,.banco,.testa,.barra{display:none!important}.tab table{min-width:0;font-size:11px}.tab th,.tab td{padding:3px;height:auto}.tab .si::before{height:8px;print-color-adjust:exact;-webkit-print-color-adjust:exact}.stampa{padding:0}}
"""

VOCI = [('', 'Home'), ('azienda', 'Azienda'), ('prodotti', 'Prodotti'), ('filiera', 'Filiera'), ('confezionamento', 'Confezionamento'), ('clienti', 'Clienti'), ('impegno', 'Impegno'), ('contatti', 'Contatti')]
PIEDE = f"""<footer><div class="w"><div class="colonna"><img src="@/img/logo.png" width="300" height="300" alt="" loading="lazy"><p>Ingrosso di frutta e verdura per grande distribuzione, catering e operatori professionali.</p></div>
<nav aria-label="Pagine">{''.join(f'<a href="@/{c + "/" if c else ""}">{n}</a>' for c, n in VOCI if c)}</nav>
<address><p>2B Srl<br>Via Sangallo 140<br>53036 Poggibonsi (SI)</p><p style="margin-top:14px"><a href="tel:+390577936214">0577 936214</a><br><a href="mailto:info@2bsrl.com">info@2bsrl.com</a></p></address>
<div class="fine"><span>2B Srl, P. IVA 01377060528, REA SI-142947</span><a href="@/privacy/">Privacy</a></div></div></footer>"""

S = Sito('2b-ortofrutta', '2B Srl', VOCI, CSS, 'family=Montagu+Slab:opsz,wght@16..144,400..700&family=Mulish:wght@400..800', '#bd2219', '2B',
         '<img src="@/img/logo.png" width="300" height="300" alt=""><span><b>2B Srl</b><span>Ortofrutta all’ingrosso</span></span>', PIEDE, ('contatti/#richiesta', 'Richiesta di fornitura'), '0577 936214',
         {'@type': 'Organization', 'name': '2B Srl', 'description': 'Commercio all’ingrosso di frutta e verdura', 'foundingDate': '2014', 'vatID': 'IT01377060528', 'telephone': '+39 0577 936214', 'email': 'info@2bsrl.com',
          'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Sangallo 140', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'}})


def anno(mesi):
    elenco = ', '.join(MESI[m - 1].lower() for m in mesi)
    return f'<div class="anno" role="img" aria-label="Disponibile in: {elenco}">' + ''.join(f'<i{" class=si" if m in mesi else ""}></i>' for m in range(1, 13)) + '</div>'


def scheda(p, agg=False, nascosta=False):
    nome, foto, tipo, mesi = p
    tasto = f'<button class="agg" type="button" data-agg="{h(nome)}" aria-pressed="false" hidden>Aggiungi</button>' if agg else ''
    return f'<li class="prod" data-mesi="{" ".join(map(str, mesi))}" data-tipo="{tipo}"{" hidden" if nascosta else ""}>{S.foto(f"p/{foto}.jpg", "", sizes="(max-width:900px) 50vw, 25vw")}<h3>{nome}</h3>{anno(mesi)}{tasto}</li>'


def mesi(scelto, tutti=False):
    t = f'<button type="button" data-mese="0" aria-pressed="{"true" if not scelto else "false"}">Tutto l’anno</button>' if tutti else ''
    return f'<div class="mesi" role="group" aria-label="Mese">{t}' + ''.join(f'<button type="button" data-mese="{i}" aria-pressed="{"true" if i == scelto else "false"}">{m}</button>' for i, m in enumerate(MESI, 1)) + '</div>'


def chiusura(titolo, testo):
    return f'<section class="sez verde"><div class="w due"><h2>{titolo}</h2><div><p class="grande">{testo}</p><div class="tasti"><a class="btn" href="@/contatti/#richiesta">Richiesta di fornitura</a><a class="btn bordo" href="tel:+390577936214">0577 936214</a></div></div></div></section>'


di_stagione = [p for p in PRODOTTI if IN_HOME in p[3]]
S.pagina('', '2B Srl, ingrosso di frutta e verdura a Poggibonsi', 'Ortofrutta all’ingrosso per grande distribuzione, catering e operatori professionali: selezione, controlli, confezionamento e consegna in tutta Italia.', f"""
<section class="apre">{S.video('b-serra', subito=True)}<div class="w"><h1>Frutta e verdura all’ingrosso, dal campo al banco</h1><p class="grande">Selezioniamo i produttori, controlliamo ogni fornitura e confezioniamo a Poggibonsi per grande distribuzione, catering e operatori professionali.</p><div class="tasti"><a class="btn" href="@/contatti/#richiesta">Richiesta di fornitura</a><a class="btn lieve" href="@/prodotti/">Tutti i prodotti</a></div></div></section>
<section class="sez verde" data-stagione><div class="w"><div class="capo"><h2>Di stagione a <span data-nome-mese>{MESI[IN_HOME - 1].lower()}</span></h2><p><span data-conta>{len(di_stagione)}</span> prodotti disponibili su {len(PRODOTTI)}. <a data-vai href="@/prodotti/">Vedeteli tutti</a></p></div>
{mesi(IN_HOME)}<ul class="banco" style="margin-top:24px">{''.join(scheda(p, nascosta=p not in di_stagione[:8]) for p in PRODOTTI)}</ul></div></section>
<section class="sez"><div class="w"><div class="capo"><h2>Da dove arriva la nostra ortofrutta</h2></div><ul class="quote"><li><b>50%</b><span>associazioni di produttori</span></li><li><b>30%</b><span>aziende agricole dirette</span></li><li><b>20%</b><span>società commerciali</span></li></ul>
<div class="due"><p class="grande">Tecnici e agronomi interni scelgono i produttori, visitano le aziende agricole e ne valutano la capacità. Ogni prodotto resta tracciabile, dal campo alla consegna.</p><div><a class="btn bordo" href="@/filiera/">Filiera e controlli</a></div></div></div></section>
<section class="apre">{S.video('b-linea')}<div class="w"><h2>Confezionato come serve a voi</h2><p class="grande">Vaschette, cestini, girsac, vertbag o prodotto sfuso. Il centro di stoccaggio e lavorazione è a Poggibonsi, con personale specializzato.</p><div class="tasti"><a class="btn lieve" href="@/confezionamento/">Formati e lavorazione</a></div></div></section>
<section class="sez"><div class="w due">{S.foto('fratelli.jpg', 'I tre fratelli Bandini, fondatori dell’azienda di famiglia', sizes='(max-width:900px) 100vw, 45vw')}<div><h2>Una storia di famiglia, cominciata in tre</h2><p class="grande">Negli anni Cinquanta i fratelli Sergio, Elio e Romano Bandini iniziano a vendere frutta e verdura all’ingrosso a Poggibonsi.</p><p>Dal 2014 il lavoro continua con 2B, guidata dai soci Roberto e Simone Bandini.</p><a class="btn bordo" href="@/azienda/">La nostra storia</a></div></div></section>
<section class="apre">{S.video('b-toscana')}<div class="w"><h2>La Maremma, prima di tutto</h2><p class="grande">La nostra logistica copre tutta Italia, con un’attenzione particolare alla produzione della Maremma tosco-laziale.</p></div></section>
{chiusura('Diteci che cosa vi serve e quando', 'Scegliete i prodotti dal catalogo, indicate il formato e la quantità: vi rispondiamo con la disponibilità.')}
""")

S.pagina('azienda', 'Azienda e storia, 2B Srl Poggibonsi', 'Dalla F.lli Bandini Snc degli anni Cinquanta a 2B Srl: la storia di una famiglia di Poggibonsi nell’ingrosso di frutta e verdura.', f"""
<div class="w testa"><h1>Dalla famiglia Bandini a 2B</h1><p class="grande">Lavoriamo nell’ingrosso di frutta e verdura a Poggibonsi dagli anni Cinquanta: prima come F.lli Bandini, oggi come 2B.</p></div>
{S.foto('stabilimento.jpg', 'La sede di Poggibonsi con i camion dell’azienda', subito=True)}
<section class="sez"><div class="w"><h2 class="sr">La storia</h2><ol class="date">
<li><h3>Anni Cinquanta</h3><div class="colonna"><p>Sergio, Elio e Romano Bandini fondano a Poggibonsi la F.lli Bandini Snc e iniziano a rifornire i negozi di ortofrutta della zona.</p><p>Vogliono governare la filiera in prima persona, così affiancano alla vendita la produzione, con un’azienda agricola a Castagneto Carducci.</p></div></li>
<li><h3>Anni Settanta e Ottanta</h3><div class="colonna"><p>Cresce la grande distribuzione. I fratelli investono nei sistemi di confezionamento e passano dal commercio a un servizio completo per l’ortofrutta.</p></div></li>
<li><h3>1983</h3><div class="colonna"><p>La società diventa una S.p.A. Negli anni partecipa ai mercati generali di Firenze e Siena e collabora con altre aziende del settore.</p></div></li>
<li><h3>2014</h3><div class="colonna"><p>Nasce 2B Srl, che acquisisce il ramo d’azienda della Bandini S.p.A. I soci Roberto e Simone Bandini portano avanti l’ingrosso ortofrutticolo con la stessa cura per qualità e tracciabilità.</p></div></li></ol></div></section>
<section class="verde sez"><div class="w due gira">{S.foto('fratelli.jpg', 'I fratelli Bandini in un campo di grano', sizes='(max-width:900px) 100vw, 45vw')}<div><h2>Che cosa non è cambiato</h2><p class="grande">Conoscere chi coltiva, vedere il prodotto prima di comprarlo, consegnare quello che si è promesso.</p><p>Oggi 2B ha a Poggibonsi un centro di stoccaggio e lavorazione con macchinari aggiornati, e segue tutta la filiera: selezione dei fornitori, buone pratiche agricole, controlli interni, consegna.</p><div class="tasti"><a class="btn" href="@/filiera/">Filiera e controlli</a></div></div></div></section>
<section class="largo vid-sez">{S.video('b-colline', 'largo')}</section>
{chiusura('Venite a trovarci in via Sangallo', 'La sede è a Poggibonsi. Chiamate prima, così troviamo il momento giusto per farvi vedere il magazzino.')}
""")

righe = ''.join(f'<tr><th scope="row">{n}</th>' + ''.join(f'<td{" class=si" if m in ms else ""}><span class="sr">{"sì" if m in ms else "no"}</span></td>' for m in range(1, 13)) + '</tr>' for n, _, _, ms in PRODOTTI)
S.pagina('prodotti', 'Prodotti e calendario di stagione, 2B Srl', f'{len(PRODOTTI)} prodotti ortofrutticoli con i mesi di disponibilità. Scegliete quelli che vi servono e preparate la richiesta di fornitura.', f"""
<div class="w testa"><h1>Frutta e verdura, mese per mese</h1><p class="grande">Scegliete un mese per vedere che cosa c’è, poi aggiungete i prodotti alla richiesta.</p></div>
<h2 class="sr">Il catalogo</h2><div data-catalogo><div class="filtri nostampa"><div class="w">{mesi(0, True)}<div class="riga"><div class="tipi" role="group" aria-label="Tipo"><button type="button" data-tipo="" aria-pressed="true">Tutto</button><button type="button" data-tipo="f" aria-pressed="false">Frutta</button><button type="button" data-tipo="v" aria-pressed="false">Verdura</button></div><p role="status"><span data-conta>{len(PRODOTTI)}</span> prodotti</p></div></div></div>
<div class="w"><ul class="banco">{''.join(scheda(p, True) for p in PRODOTTI)}</ul></div></div>
<section class="sez verde stampa" id="anno" style="margin-top:clamp(64px,8vw,120px)"><div class="w"><div class="capo"><h2>Il calendario dell’anno</h2><button class="btn bordo nostampa" type="button" data-stampa hidden>Stampa il calendario</button></div>
<div class="tab" tabindex="0" role="region" aria-label="Calendario dei prodotti"><table><thead><tr><th scope="col">Prodotto</th>{''.join(f'<th scope="col"><abbr title="{m}" style="text-decoration:none">{m[:3]}</abbr></th>' for m in MESI)}</tr></thead><tbody>{righe}</tbody></table></div>
<p style="margin-top:22px;max-width:62ch">I mesi sono indicativi: clima e raccolti possono spostarli. Per la disponibilità della settimana chiamate lo <a href="tel:+390577936214">0577 936214</a>.</p></div></section>
""", '<div class="barra nostampa" data-barra hidden><p role="status"></p><a class="btn" href="../contatti/#richiesta">Prepara la richiesta</a></div>\n')

S.pagina('filiera', 'Filiera, controlli e tracciabilità, 2B Srl', 'Come 2B sceglie i produttori, controlla la merce all’origine e in magazzino e garantisce la tracciabilità di frutta e verdura.', f"""
<section class="apre bassa">{S.video('b-raccolta', subito=True)}<div class="w"><h1>Sappiamo chi lo ha coltivato</h1><p class="grande">Ogni fornitura passa due controlli, uno all’origine e uno in magazzino.</p></div></section>
<section class="sez"><div class="w"><div class="capo"><h2>Come lavoriamo una fornitura</h2></div><ol class="fasi">
<li><h3>Scelta del produttore</h3><p>Tecnici e agronomi interni selezionano i produttori, visitano le aziende agricole e ne valutano la capacità produttiva.</p></li>
<li><h3>Controllo all’origine</h3><p>La qualità si verifica dove il prodotto nasce, prima che parta per Poggibonsi.</p></li>
<li><h3>Arrivo e controllo in magazzino</h3><p>Ogni fornitura viene ricontrollata al suo arrivo nel centro di stoccaggio.</p></li>
<li><h3>Lavorazione e confezionamento</h3><p>Il prodotto viene preparato nel formato chiesto dal cliente, oppure resta sfuso.</p></li>
<li><h3>Consegna con tracciabilità</h3><p>Di ogni prodotto si può risalire all’origine e seguire il percorso fino al cliente.</p></li></ol></div></section>
<section class="sez verde"><div class="w"><div class="capo"><h2>Tre canali di approvvigionamento</h2></div><ul class="quote"><li><b>50%</b><span>associazioni di produttori</span></li><li><b>30%</b><span>aziende agricole dirette</span></li><li><b>20%</b><span>società commerciali</span></li></ul><p class="grande" style="max-width:62ch">Metà arriva da produttori associati, che danno volumi e continuità. Quasi un terzo viene comprato direttamente in azienda agricola.</p></div></section>
<section class="sez"><div class="w due">{S.foto('analisi.jpg', 'Misurazione in campo su una pianta di pomodoro', sizes='(max-width:900px) 100vw, 50vw')}<div><h2>L’agronomo sta in campo</h2><p class="grande">La selezione dei fornitori, le buone pratiche agricole e i controlli interni sono un lavoro unico.</p><p>Per questo chi valuta la merce conosce anche il terreno da cui viene, con un’attenzione particolare alla Maremma tosco-laziale.</p></div></div></section>
{S.foto('trattore-pomodori.jpg', 'Raccolta dei pomodori con il trattore')}
{chiusura('Vi serve la documentazione di un prodotto?', 'Scriveteci di quale prodotto e di quale fornitura avete bisogno: partiamo dalla tracciabilità.')}
""")

I = lambda d: f'<svg viewBox="0 0 76 64" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{d}</svg>'
S.pagina('confezionamento', 'Confezionamento e logistica, 2B Srl', 'Vaschette, cestini, girsac, vertbag o sfuso: 2B lavora e confeziona frutta e verdura a Poggibonsi e consegna in tutta Italia.', f"""
<section class="apre bassa">{S.video('b-selezione', subito=True)}<div class="w"><h1>Dalla cassetta alla confezione pronta per il banco</h1></div></section>
<section class="sez verde"><div class="w"><div class="capo"><h2>I formati</h2><p style="max-width:46ch">Scegliete il formato per ogni prodotto. Lo indicate direttamente nella richiesta.</p></div><ul class="conf">
<li>{I('<path d="M8 28h60l-7 26H15z"/><circle cx="24" cy="20" r="8"/><circle cx="40" cy="18" r="9"/><circle cx="55" cy="21" r="7"/>')}<h3>Vaschetta</h3><p>Per il prodotto delicato, protetto ai lati.</p></li>
<li>{I('<path d="M8 28h60l-6 28H14zM11 40h54M26 28l3 28M50 28l-3 28"/><path d="M18 28C20 4 56 4 58 28"/>')}<h3>Cestino</h3><p>Con manico, facile da prendere.</p></li>
<li>{I('<path d="M18 16h40c8 14 8 32 0 42H18c-8-10-8-28 0-42zM26 16l4-10h16l4 10M22 30l32 18M54 30L22 48"/>')}<h3>Girsac</h3><p>Sacchetto a rete per i pezzi piccoli.</p></li>
<li>{I('<path d="M16 10h44v46H16zM16 18h44M16 48h44"/><circle cx="31" cy="38" r="6"/><circle cx="45" cy="38" r="6"/><circle cx="38" cy="28" r="6"/>')}<h3>Vertbag</h3><p>Busta che sta dritta sullo scaffale.</p></li>
<li>{I('<path d="M6 30h64v26H6zM6 43h64M20 30v26M56 30v26"/><circle cx="20" cy="20" r="8"/><circle cx="38" cy="18" r="9"/><circle cx="56" cy="20" r="8"/>')}<h3>Sfuso</h3><p>In cassetta, per mercati e cucine.</p></li></ul></div></section>
<section class="sez"><div class="w due">{S.foto('confezione.jpg', 'Pomodori ciliegini messi in vaschetta a mano lungo la linea', sizes='(max-width:900px) 100vw, 50vw')}<div><h2>Macchine e mani</h2><p class="grande">Nel centro di Poggibonsi stoccaggio e lavorazione stanno sotto lo stesso tetto.</p><p>I macchinari danno ritmo e costanza, il personale specializzato guarda il prodotto prima che venga chiuso. È un lavoro che la famiglia Bandini fa dagli anni Settanta, quando ha iniziato a investire nel confezionamento.</p></div></div></section>
<section class="sez scuro"><div class="w due gira">{S.foto('stabilimento-camion.jpg', 'Un camion dell’azienda davanti alla sede', sizes='(max-width:900px) 100vw, 50vw')}<div><h2>Consegna in tutta Italia</h2><p class="grande">La logistica fa parte del servizio: dal magazzino di Poggibonsi raggiungiamo i clienti sul territorio nazionale.</p><p>Indicate nella richiesta il punto di consegna e i giorni che preferite, così possiamo confermarvi i tempi.</p><a class="btn lieve" href="@/contatti/#richiesta">Richiesta di fornitura</a></div></div></section>
""")

S.pagina('clienti', 'Per GDO, catering e operatori professionali, 2B Srl', 'Forniture di ortofrutta per grande distribuzione, catering e operatori professionali: che cosa offre 2B a ciascuno.', f"""
<div class="w testa"><h1>Per chi lavoriamo</h1><p class="grande">Chi compra ortofrutta per mestiere chiede cose diverse. Noi partiamo da quelle.</p></div>
<section style="padding-bottom:clamp(64px,8vw,120px)"><div class="w" style="display:grid;gap:clamp(56px,7vw,112px)">
<div class="due" id="gdo">{S.foto('nettarine.jpg', 'Nettarine ordinate in cassetta', sizes='(max-width:900px) 100vw, 45vw', subito=True)}<div><h2>Grande distribuzione</h2><p class="grande">Volumi, continuità e confezioni pronte per lo scaffale.</p><p>L’azienda di famiglia ha investito nel confezionamento quando la grande distribuzione cresceva, tra gli anni Settanta e Ottanta. Vaschette, cestini, girsac e vertbag partono già confezionati, con la tracciabilità di ogni prodotto.</p><a class="btn bordo" href="@/confezionamento/">I formati</a></div></div>
<div class="due gira" id="catering">{S.video('b-cucina', 'quadro')}<div><h2>Catering</h2><p class="grande">Il prodotto giusto per il menu della stagione.</p><p>Il calendario mostra che cosa è disponibile mese per mese: si può programmare il menu sapendo già che cosa arriverà in cucina.</p><a class="btn bordo" href="@/prodotti/">Il calendario dei prodotti</a></div></div>
<div class="due" id="operatori">{S.foto('cassetta.jpg', 'Una cassetta 2B piena di frutta e verdura', sizes='(max-width:900px) 100vw, 45vw')}<div><h2>Operatori professionali</h2><p class="grande">Sfuso o confezionato, scelto da chi conosce i produttori.</p><p>Tutto è cominciato rifornendo i negozi di ortofrutta della zona. Per un ordine o per sapere che cosa è arrivato, il telefono resta la via più rapida.</p><a class="btn bordo" href="tel:+390577936214">0577 936214</a></div></div></div></section>
{chiusura('Una fornitura su misura', 'Indicate prodotti, formato, quantità e punto di consegna: bastano due minuti.')}
""")

S.pagina('impegno', 'Impegno sociale, 2B Srl', '2B sostiene associazioni e realtà locali che aiutano persone e famiglie in difficoltà, tra cui la Caritas Diocesana.', f"""
<div class="w testa"><h1>Una parte di quello che riceviamo torna qui</h1><p class="grande">Sosteniamo iniziative che aiutano persone e famiglie in difficoltà, accanto ad associazioni e realtà locali.</p></div>
{S.foto('solidarieta.jpg', 'Due mani a forma di cuore attorno a una mela', 'foto alta', subito=True)}
<section class="sez"><div class="w due"><h2>Gesti piccoli, fatti con continuità</h2><div><p class="grande">Per chi vende cibo, il modo più diretto di dare una mano è semplice.</p><p>Partecipiamo a progetti benefici e raccolte sul territorio. Tra le realtà che sosteniamo c’è la Caritas Diocesana.</p><p>Vogliamo che questo impegno cresca, con nuove iniziative e collaborazioni.</p></div></div></section>
<section class="sez verde"><div class="w due gira">{S.foto('mani.jpg', 'Mani che si passano frutta e verdura', sizes='(max-width:900px) 100vw, 50vw')}<div><h2>Lavorate in un’associazione?</h2><p class="grande">Raccontateci il progetto e di che cosa avete bisogno.</p><a class="btn" href="mailto:info@2bsrl.com?subject=Progetto%20sociale">Scrivete a info@2bsrl.com</a></div></div></section>
""")

formati = ['Vaschetta', 'Cestino', 'Girsac', 'Vertbag', 'Sfuso']
S.pagina('contatti', 'Contatti e richiesta di fornitura, 2B Srl', '2B Srl, via Sangallo 140, Poggibonsi. Telefono 0577 936214, email info@2bsrl.com. Modulo per la richiesta di fornitura.', f"""
<div class="w testa"><h1>Contatti</h1></div>
<section class="w due" style="align-items:start;padding-bottom:clamp(56px,6vw,96px)"><dl class="dati"><div><dt>Telefono</dt><dd><a href="tel:+390577936214">0577 936214</a></dd></div><div><dt>Email</dt><dd><a href="mailto:info@2bsrl.com">info@2bsrl.com</a></dd></div><div><dt>Fax</dt><dd>0577 996760</dd></div><div><dt>Sede e magazzino</dt><dd>Via Sangallo 140, 53036 Poggibonsi (SI)<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Via+Sangallo+140+53036+Poggibonsi" target="_blank" rel="noopener">Apri in Google Maps</a></dd></div></dl>{S.foto('stabilimento.jpg', 'La sede di 2B a Poggibonsi', 'foto alta', sizes='(max-width:900px) 100vw, 50vw', subito=True)}</section>
<section class="sez verde" id="richiesta"><div class="w due" style="align-items:start"><div><h2>Richiesta di fornitura</h2><p class="grande">Aggiungete i prodotti dal catalogo oppure scriveteli qui.</p><p>Il modulo prepara un’email con tutti i dati: la controllate e la inviate dal vostro programma di posta.</p></div>
<form data-mail="info@2bsrl.com" data-oggetto="Richiesta di fornitura"><div data-scelti hidden><p style="font-weight:600;margin-bottom:8px">Prodotti scelti</p><ul class="scelti"></ul></div>
{campo('prodotti', 'Prodotti e quantità', 'area', True, 'Per esempio: ciliegino 200 kg a settimana', righe=4)}
<fieldset data-nome="Formato"><legend>Formato</legend><div class="spunte">{''.join(f'<label><input type="checkbox" value="{f}">{f}</label>' for f in formati)}</div></fieldset>
<div class="campi">{campo('attivita', 'Tipo di attività', scelte=['Grande distribuzione', 'Catering', 'Negozio o mercato', 'Altro operatore'])}{campo('consegna', 'Luogo di consegna')}</div>
<div class="campi">{campo('azienda', 'Azienda', serve=True, extra='autocomplete="organization"')}{campo('nome', 'Nome e cognome', serve=True, extra='autocomplete="name"')}</div>
<div class="campi">{campo('email', 'Email', 'email', True, extra='autocomplete="email"')}{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}</div>
<button class="btn">Prepara l’email</button><p class="esito" role="status"></p><p class="bric">Questo modulo non salva i dati nel sito. <a href="@/privacy/">Privacy</a></p></form></div></section>
""")

S.pagina('privacy', 'Privacy, 2B Srl', 'Come 2B Srl tratta i dati di chi scrive dal sito.', """
<div class="w testa"><h1>Privacy</h1></div><section class="w colonna" style="padding-bottom:clamp(64px,8vw,120px)">
<p>Il titolare dei dati è 2B Srl, via Sangallo 140, 53036 Poggibonsi (SI), <a href="mailto:info@2bsrl.com">info@2bsrl.com</a>.</p>
<h2 class="voce">Il modulo</h2><p>Il modulo di richiesta non invia e non conserva dati nel sito: prepara un’email nel vostro programma di posta. I dati arrivano a 2B solo quando la inviate.</p>
<h2 class="voce">Che cosa resta nel vostro browser</h2><p>I prodotti aggiunti alla richiesta, le quantità che scrivete e la scelta di fermare le animazioni restano salvati sul vostro dispositivo. Potete cancellarli dalle impostazioni del browser.</p>
<h2 class="voce">Servizi esterni</h2><p>I caratteri delle pagine arrivano da Google Fonts. Il collegamento alla mappa apre Google Maps in una nuova scheda.</p>
<h2 class="voce">Informativa completa</h2><p>L’informativa in vigore è pubblicata sul <a href="https://www.2bsrl.org/privacy-policy-2/" target="_blank" rel="noopener">sito attuale di 2B</a>.</p></section>
""")

S.scrivi('stile.css', CSS + "\n.quadro{aspect-ratio:4/3;border-radius:6px}.due>.vid{display:block}.alta{height:min(70vh,720px)}.due .alta{height:auto;aspect-ratio:4/3}\n@media (max-width:900px){.alta{height:56vh}}\n")
S.scrivi('sito.js', JS + r"""
/* Stagione, catalogo e richiesta */
(function () {
  'use strict';
  var d = document, MESI = %s, CHIAVE = '2b:richiesta';
  function tutti(q, r) { return [].slice.call((r || d).querySelectorAll(q)); }
  function premi(gruppo, scelto) { gruppo.forEach(function (b) { b.setAttribute('aria-pressed', b === scelto); }); }
  function leggi() { try { return JSON.parse(localStorage.getItem(CHIAVE)) || []; } catch (e) { return []; } }
  function salva(l) { try { localStorage.setItem(CHIAVE, JSON.stringify(l)); } catch (e) {} }
  function centra(b) { var c = b.parentNode; c.scrollLeft = b.offsetLeft - c.offsetLeft - (c.clientWidth - b.offsetWidth) / 2; }

  /* Home: i prodotti del mese, a partire da quello in corso */
  var st = d.querySelector('[data-stagione]');
  if (st) {
    var bm = tutti('.mesi button', st), mostra = function (b) {
      var m = b.dataset.mese, n = 0; premi(bm, b); centra(b);
      tutti('.prod', st).forEach(function (p) { var si = p.dataset.mesi.split(' ').indexOf(m) > -1; if (si) n++; p.hidden = !si || n > 8; });
      st.querySelector('[data-nome-mese]').textContent = MESI[m - 1].toLowerCase(); st.querySelector('[data-conta]').textContent = n;
      st.querySelector('[data-vai]').href = 'prodotti/?mese=' + m;
    };
    bm.forEach(function (b) { b.addEventListener('click', function () { mostra(b); }); }); mostra(bm[new Date().getMonth()]);
  }

  /* Catalogo: filtro per mese e tipo, scelta dei prodotti */
  var cat = d.querySelector('[data-catalogo]');
  if (cat) {
    var mb = tutti('.mesi button', cat), tb = tutti('.tipi button', cat), mese = '0', tipo = '', barra = d.querySelector('[data-barra]');
    var filtra = function () {
      var n = 0; tutti('.prod', cat).forEach(function (p) { var si = (mese === '0' || p.dataset.mesi.split(' ').indexOf(mese) > -1) && (!tipo || p.dataset.tipo === tipo); p.hidden = !si; if (si) n++; });
      cat.querySelector('[data-conta]').textContent = n;
    };
    var sali = function () { var y = cat.getBoundingClientRect().top + scrollY - 78; if (scrollY > y) scrollTo(0, y); };
    mb.forEach(function (b) { b.addEventListener('click', function () { mese = b.dataset.mese; premi(mb, b); centra(b); filtra(); sali(); }); });
    tb.forEach(function (b) { b.addEventListener('click', function () { tipo = b.dataset.tipo; premi(tb, b); filtra(); sali(); }); });
    var chiesto = new URLSearchParams(location.search).get('mese'), giusto = mb.filter(function (b) { return b.dataset.mese === chiesto; })[0];
    if (giusto) giusto.click();
    var segna = function () {
      var l = leggi(); barra.hidden = !l.length; barra.querySelector('p').textContent = l.length === 1 ? '1 prodotto nella richiesta' : l.length + ' prodotti nella richiesta';
      tutti('.agg', cat).forEach(function (b) { var si = l.indexOf(b.dataset.agg) > -1; b.hidden = false; b.setAttribute('aria-pressed', si); b.textContent = si ? 'Aggiunto' : 'Aggiungi'; b.setAttribute('aria-label', b.textContent + ': ' + b.dataset.agg); });
    };
    cat.addEventListener('click', function (e) { var b = e.target.closest('.agg'); if (!b) return; var l = leggi(), i = l.indexOf(b.dataset.agg); if (i > -1) l.splice(i, 1); else l.push(b.dataset.agg); salva(l); segna(); });
    segna(); addEventListener('pageshow', segna);
    var s = d.querySelector('[data-stampa]'); s.hidden = false; s.addEventListener('click', function () { print(); });
  }

  /* Contatti: i prodotti scelti entrano nel modulo */
  var sc = d.querySelector('[data-scelti]');
  if (sc) {
    /* Il testo resta anche se si torna al catalogo ad aggiungere un prodotto: si aggiungono e si tolgono solo le righe dei prodotti scelti */
    var area = d.getElementById('prodotti'), BOZZA = '2b:bozza', messi = [];
    try { var bozza = JSON.parse(sessionStorage.getItem(BOZZA)); if (bozza) { area.value = bozza.testo; messi = bozza.messi; } } catch (e) {}
    var ricorda = function () { try { sessionStorage.setItem(BOZZA, JSON.stringify({ testo: area.value, messi: messi })); } catch (e) {} };
    var disegna = function () {
      var l = leggi(), ul = sc.querySelector('ul'), righe = area.value ? area.value.split('\n') : [];
      var ha = function (n) { return function (r) { return r.indexOf(n + ':') === 0; }; };
      sc.hidden = !l.length; ul.textContent = '';
      messi.forEach(function (n) { if (l.indexOf(n) < 0) righe = righe.filter(function (r) { return !ha(n)(r); }); });
      l.forEach(function (n) {
        if (!righe.some(ha(n))) righe.push(n + ': ');
        var li = d.createElement('li'), b = d.createElement('button'); li.textContent = n; b.type = 'button'; b.textContent = '×'; b.setAttribute('aria-label', 'Togli ' + n);
        b.onclick = function () { salva(leggi().filter(function (x) { return x !== n; })); disegna(); (ul.querySelector('button') || area).focus(); };
        li.appendChild(b); ul.appendChild(li);
      });
      messi = l; area.value = righe.join('\n'); area.rows = Math.min(12, Math.max(4, righe.length + 1)); ricorda();
    };
    area.addEventListener('input', ricorda); addEventListener('pageshow', function (e) { if (e.persisted) disegna(); });
    disegna();
  }
})();
""" % json.dumps(MESI))
