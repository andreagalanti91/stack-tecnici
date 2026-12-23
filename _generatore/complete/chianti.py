"""Chianti Salumi S.p.A.: sito completo in italiano e inglese. Uso: python3 _generatore/complete/chianti.py
Foto dell'azienda (dal sito attuale): slide1-4, prosciutto-uomo, vigne-loro, vaschetta-*, formato-*, loghi.
Video e foto Pexels (uso commerciale libero): video 34417561, 34417558, 4473016, 8922364, 3191886, 32710164, 29376327;
foto 29982177 (panorama), 1930760 (prosciutto-fichi), 11789788 (crostini), 29068725 (formaggi)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from base_alimentari import *
from chianti_stile import CSS, JS_SITO

S = 'chianti-salumi'
TEL, TELN, MAIL = '055 807 1541', '+390558071541', 'info@chiantisalumi.com'
MAPPA = 'https://www.google.com/maps/search/?api=1&query=Chianti+Salumi+Via+Leonardo+da+Vinci+42+Barberino+Tavarnelle'
PRIVACY = 'https://www.chiantisalumi.com/download/privacy_policy.pdf'
VINO = '#7c1a2b'
ICONA = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='8' fill='{VINO}'/><rect y='26' width='64' height='22' fill='#fff'/><rect x='42' y='26' width='22' height='22' fill='#2a1416'/></svg>"

L = 'it'
def t(it, en): return en if L == 'en' else it

# chiave: (cartella it, cartella en, voce it, voce en)
PAGINE = {'home': ('', '', 'Home', 'Home'), 'azienda': ('azienda', 'company', 'Azienda', 'Company'), 'prodotti': ('prodotti', 'products', 'Prodotti', 'Products'),
          'marca': ('marca-privata', 'private-label', 'Marca privata', 'Private label'), 'confezioni': ('confezioni', 'packaging', 'Confezioni', 'Packaging'),
          'qualita': ('qualita', 'quality', 'Qualità', 'Quality'), 'contatti': ('contatti', 'contact', 'Contatti', 'Contact'), 'scheda': ('scheda-azienda', 'company-profile', 'Scheda azienda', 'Company profile')}
MENU = ('prodotti', 'marca', 'confezioni', 'qualita', 'azienda', 'contatti')

def via(k, l=None):
    p = PAGINE[k][1 if (l or L) == 'en' else 0]
    return ('en/' if (l or L) == 'en' else '') + (p + '/' if p else '')
def voce(k): return PAGINE[k][3 if L == 'en' else 2]
def a(k, testo=None, c='', anc=''): return f'<a href="{{up}}{via(k)}{anc}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}>{testo or voce(k)}</a>'
def img(n, alt, w, hh, sizes='100vw', eager=False, c=''): return foto(S, n, alt, w, hh, c, eager, sizes, '{up}')
def vid(n, alt, subito=False): return video(n, alt, '{up}', subito=subito, etichette=(t('Ferma il video', 'Pause the video'), t('Avvia il video', 'Play the video')))
def slide(n, alt, eager=False, sizes='100vw'): return '<div class="cop">' + img(f'slide{n}', alt, 1800, 1013, sizes, eager) + '</div>'
def png(n, alt, w, hh, sizes='50vw', eager=False): return img(n, alt, w, hh, sizes, eager)

def fascia(tit, testo, media, h1=False, c=''):
    """Foto o video a tutta larghezza attraversati da una fascia, come l'etichetta sulla vaschetta."""
    g = 'h1' if h1 else 'h2'
    return f'<section class="fascia {c}">{media}<div class="banda"><div class="bt"><{g}>{tit}</{g}></div><div class="bs">{testo}</div></div></section>'

def testata(k):
    v = ''.join(f'<a href="{{up}}{via(x)}"{" aria-current=page" if x==k else ""}>{voce(x)}</a>' for x in MENU)
    al = 'it' if L == 'en' else 'en'
    ling = f'<a class="lingua" href="{{up}}{via(k,al)}" lang="{al}" hreflang="{al}" aria-label="{t("English version","Versione italiana")}">{t("English","Italiano")}</a>'
    return f'''<a class="skip" href="#main">{t("Vai al contenuto","Skip to content")}</a>
<header class="nav"><a class="logo" href="{{up}}{via("home")}" aria-label="Chianti Salumi, {t("pagina iniziale","home page")}"><img src="{{up}}img/logo.svg" width="269" height="100" alt="Chianti Salumi"></a>
<nav aria-label="{t("Principale","Main")}">{v}</nav>{ling}
<button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico("menu","a")}{ico("close","c")}</button></header>
<div id="menu">{v}{ling}<a class="tel" href="tel:{TELN}">+39 {TEL}</a></div>'''

def piede():
    return f'''<footer><div class="wrap"><div><img src="{{up}}img/logo-chiaro.svg" width="269" height="100" alt="Chianti Salumi" loading="lazy"></div>
<nav aria-label="{t("Pagine","Pages")}">{"".join(a(k) for k in MENU)}{a("scheda")}</nav>
<address>Chianti Salumi S.p.A.<br><a href="{MAPPA}" rel="noopener">Via Leonardo da Vinci, 42/60<br>50028 Barberino Tavarnelle (FI){t("",", Italy")}</a><br><a href="tel:{TELN}">+39 {TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address>
<p class="fine">{t("P. IVA","VAT IT")} 04311870481. <a href="{PRIVACY}" rel="noopener">Privacy policy</a>. {t("I video e alcune foto di paesaggio e di tavola sono illustrativi.","Videos and some landscape and table photos are illustrative.")}</p></div></footer>'''

AZ = {'@type': 'Organization', 'name': 'Chianti Salumi S.p.A.', 'foundingDate': '1959', 'vatID': 'IT04311870481', 'telephone': TELN, 'email': MAIL,
      'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Leonardo da Vinci 42/60', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}}
N = [0]
def fai(k, titolo, desc, corpo):
    path = via(k); up = '../' * path.count('/')
    tutto = testata(k) + '\n<main id="main">' + corpo + '</main>\n' + piede()
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{{up}}{via(k,l) or "./"}">\n' for l in ('it', 'en'))
    html = pagina(lang=L, titolo=titolo, desc=desc, theme='#ffffff', icona=ICONA, up=up, corpo=tutto.replace('{up}', up), ld=[AZ] if k in ('home', 'contatti', 'azienda') else (),
                  preload=f'<link rel="preload" href="{up}font/hepta-slab.woff2" as="font" type="font/woff2" crossorigin>\n', alternate=alt.replace('{up}', up), bodyclass='p-' + k)
    # le ancore vuote della home diventano ./
    scrivi(f'{S}/{path}index.html', html.replace('href=""', 'href="./"')); N[0] += 1

FORMATI = [('formato-19x23', '19 × 23 cm', 19, 23, 426), ('formato-13x23', '13 × 23 cm', 13, 23, 420), ('formato-115x19', '11,5 × 19 cm', 11.5, 19, 421)]
def misura(f): return f[1] if L == 'it' else f[1].replace(',', '.')

def chiama():
    return f'''<section class="chiama"><div class="wrap"><h2>{t("Hai un prodotto in mente? Mandaci due righe.","Have a product in mind? Drop us a line.")}</h2><p>{t("Che salume, che vaschetta, che marchio, quante confezioni. Ti rispondiamo con una proposta.","Which cured meat, which tray, whose brand, how many packs. We will reply with a proposal.")}</p><p class="az">{a("contatti",t("Prepara la richiesta","Prepare your request"),"btn chiaro")}<a class="btn vetro" href="tel:{TELN}">+39 {TEL}</a></p></div></section>'''

def prodotti_dati():
    return [
        ('prosciutto', t('Prosciutto Toscano DOP', 'Prosciutto Toscano PDO'), t('Il più toscano di tutti: salato a secco, con pepe e aromi, e stagionato a lungo. Il gusto è deciso, da pane sciocco. È un prodotto a Denominazione di Origine Protetta, controllato secondo il disciplinare del Consorzio.', 'The most Tuscan of them all: dry salted with pepper and herbs, then slowly aged. It is full flavoured, made for unsalted Tuscan bread. It carries the Protected Designation of Origin and is checked against the Consortium’s specification.'),
         png('vaschetta-prosciutto', t('Vaschetta Chianti Salumi di Prosciutto Toscano DOP affettato', 'Chianti Salumi tray of sliced Prosciutto Toscano PDO'), 1000, 802), 'tr', t('Pane toscano, fichi, melone, pecorino', 'Tuscan bread, figs, melon, pecorino')),
        ('finocchiona', t('Finocchiona IGP', 'Finocchiona PGI'), t('Impasto di maiale profumato con semi di finocchio, morbido al taglio. È il salume che in Toscana si riconosce a occhi chiusi, dal profumo. L’Indicazione Geografica Protetta la lega alla Toscana.', 'Pork seasoned with fennel seeds and soft to the cut. In Tuscany people recognise it with their eyes closed, by its scent alone. The Protected Geographical Indication ties it to Tuscany.'),
         slide(4, t('Finocchiona affettata accanto a una vaschetta Chianti Salumi di Finocchiona IGP', 'Sliced finocchiona next to a Chianti Salumi tray of Finocchiona PGI'), sizes='(max-width:900px) 100vw, 60vw'), 'ph', t('Schiacciata, crostini, un bicchiere di Chianti', 'Schiacciata, crostini, a glass of Chianti')),
        ('salame', 'Salame', t('Grana grossa, il bianco del grasso ben visibile, il pepe in grani. Affettato e chiuso in vaschetta, è pronto per il banco e per la tavola.', 'Coarse grain, clear white fat, whole peppercorns. Sliced and sealed in its tray, it is ready for the shelf and the table.'),
         png('vaschetta-salame', t('Vaschetta di salame affettato', 'Tray of sliced salame'), 1000, 802), 'tr', t('Pane, baccelli, formaggio fresco', 'Bread, broad beans, fresh cheese')),
        ('pancetta', 'Pancetta', t('Stesa, a strati di magro e grasso. Cruda su un crostino caldo si scioglie, in padella diventa croccante.', 'Flat, in layers of lean and fat. It melts on warm crostini and turns crisp in the pan.'),
         slide(2, t('Crostini con pancetta e salame, con la pancetta intera sullo sfondo', 'Crostini with pancetta and salame, with whole pancetta behind'), sizes='(max-width:900px) 100vw, 60vw'), 'ph', t('Crostini caldi, legumi, pasta', 'Warm crostini, beans, pasta'))]

def servizio():
    return [(t('Materie prime', 'Raw materials'), t('Le selezioniamo e le acquistiamo noi, in base al prodotto che vuoi.', 'We select and source them, based on the product you want.')),
            (t('Lavorazione', 'Processing'), t('Dalla carne al salume, fino all’affettatura.', 'From the meat to the cured product, through to slicing.')),
            (t('Confezionamento', 'Packing'), t('Vaschette in tre misure, sulle nostre linee.', 'Trays in three sizes, on our own lines.')),
            (t('Etichetta e materiali', 'Label and materials'), t('Confezioni su misura, anche nella stampa e nei materiali, con il tuo marchio o con il nostro.', 'Custom packs, including print and materials, under your brand or ours.')),
            (t('Distribuzione', 'Distribution'), t('In Italia e all’estero.', 'In Italy and abroad.'))]

def scala():
    r = ''.join(f'<li><span class="vs" style="--w:{f[2]};--h:{f[3]}"><i></i></span><b>{misura(f)}</b></li>' for f in FORMATI)
    return f'<ul class="scala" aria-label="{t("Le tre vaschette in proporzione","The three trays to scale")}">{r}</ul>'

def home():
    pr = prodotti_dati()
    corpo = fascia(t('Salumi toscani in vaschetta, con il tuo marchio o con il nostro', 'Tuscan cured meats, sliced and packed under your brand or ours'),
        f'<p>{t("Produciamo, affettiamo e confezioniamo nel Chianti, per la grande distribuzione in Italia e all’estero.","We make, slice and pack in Chianti for retailers in Italy and abroad.")}</p><p class="az">{a("prodotti",t("I salumi","Our products"),"btn chiaro")}{a("marca",t("Marca privata","Private label"),"btn vetro")}</p>',
        slide(4, t('Finocchiona affettata accanto a una vaschetta Chianti Salumi di Finocchiona IGP', 'Sliced finocchiona next to a Chianti Salumi tray of Finocchiona PGI'), True), True, 'prima')
    corpo += f'''<section class="quattro"><div class="wrap"><h2>{t("Quattro salumi, la Toscana dentro","Four cured meats, Tuscany inside")}</h2><ul>{"".join(f'<li><a href="{{up}}{via("prodotti")}#{x[0]}"><div class="q {x[4]}">{x[3]}</div><b>{x[1]}</b><span>{x[5]}</span></a></li>' for x in pr)}</ul></div></section>'''
    corpo += fascia(t('Un solo interlocutore, dalla carne allo scaffale', 'One contact, from the meat to the shelf'), f'<p>{t("Materia prima, lavorazione, confezione, stampa: chi compra parla con un’azienda sola.","Raw material, processing, packing, printing: buyers deal with a single company.")}</p><p class="az">{a("marca",t("Come funziona","How it works"),"btn chiaro")}</p>', vid('corsia', t('La corsia di un supermercato', 'A supermarket aisle')))
    corpo += f'''<section class="prova"><div class="wrap"><div class="pv">{png("vaschetta-salame",t("Vaschetta di salame affettato senza etichetta","Tray of sliced salame with no label"),1000,802,"(max-width:900px) 100vw, 55vw")}<span class="eti" aria-hidden="true"><b>{t("Il tuo marchio","Your brand")}</b><i>Salame</i></span></div><div class="tx"><h2>{t("Qui sopra ci va il tuo nome","Your name goes here")}</h2><p>{t("Scrivi il marchio, scegli i colori e guarda la tua etichetta su una vaschetta vera. Poi ce la mandi.","Type your brand, pick the colours and see your label on a real tray. Then send it to us.")}</p><p>{a("confezioni",t("Prova la tua etichetta","Try your label"),"btn",'#etichetta')}</p></div></div></section>
<section class="misure"><div class="wrap"><div class="tx"><h2>{t("Tre vaschette, in proporzione","Three trays, to scale")}</h2><p>{t("Dal formato famiglia a quello per due. Le misure sono in centimetri.","From family size to a pack for two. Sizes are in centimetres.")}</p><p>{a("confezioni",t("Le confezioni","See the packs"))}</p></div>{scala()}</div></section>
<section class="radici"><div class="cop">{img("prosciutto-uomo",t("Un addetto controlla la stagionatura di un prosciutto","A worker checks how a prosciutto is ageing"),1000,762,"(max-width:900px) 100vw, 50vw")}</div><div class="tx"><h2>{t("Dal 1959, una famiglia di Tavarnelle","A Tavarnelle family since 1959")}</h2><p>{t("Tutto comincia con Guido Corti, commerciante di bestiame, e con qualche maiale rimasto invenduto. Lo lavora da sé, e scopre un mestiere. Oggi l’azienda è ancora della famiglia e lavora nella zona industriale di Sambuca Val di Pesa.","It began with Guido Corti, a livestock trader, and a few pigs he could not sell. He processed them himself and found a trade. The company still belongs to the family and works in Sambuca Val di Pesa.")}</p><p>{a("azienda",t("La nostra storia","Our story"))}</p></div></section>'''
    corpo += fascia(t('Il Chianti non è solo vino', 'Chianti is more than wine'), f'<p>{t("Siamo fra le vigne, a metà strada fra Firenze e Siena. Da queste parti il salume è sempre stato la prima cosa in tavola.","We work among the vineyards, halfway between Florence and Siena, where cured meats have always been first on the table.")}</p>', vid('vigne', t('Vigne e cipressi nel Chianti', 'Vineyards and cypresses in Chianti')))
    fai('home', t('Chianti Salumi, salumi toscani in vaschetta e marca privata', 'Chianti Salumi, sliced Tuscan cured meats and private label'), t('Prosciutto Toscano DOP, Finocchiona IGP, salame e pancetta affettati e confezionati nel Chianti dal 1959. Servizio completo di marca privata per la grande distribuzione.', 'Prosciutto Toscano PDO, Finocchiona PGI, salame and pancetta, sliced and packed in Chianti since 1959. Full private label service for retailers.'), corpo + chiama())

def prodotti():
    pr = prodotti_dati()
    corpo = f'<section class="tp"><div class="wrap"><h1>{t("I salumi","Our products")}</h1><p class="lead">{t("Li trovi affettati in vaschetta, pronti per il banco frigo. Con il nostro marchio o con il tuo.","Sliced and packed in trays, ready for the chilled shelf. Under our brand or yours.")}</p></div></section>'
    for i, x in enumerate(pr):
        corpo += f'<section class="salume{" gira" if i%2 else ""}" id="{x[0]}"><div class="sm {x[4]}">{x[3]}</div><div class="tx"><h2>{x[1]}</h2><p>{x[2]}</p><p class="con"><b>{t("Sta bene con","Goes well with")}</b> {x[5][0].lower() if L=="it" else x[5][0].lower()}{x[5][1:]}.</p><p>{a("contatti",t("Chiedi questo prodotto","Ask about this product"),"btn","?p="+x[0])}</p></div></section>'
    corpo += fascia(t('Cerchi altro?', 'Looking for something else?'), f'<p>{t("Raccontaci il salume, la fetta e la confezione che hai in mente. Valutiamo insieme se e come produrlo.","Tell us the cured meat, the slice and the pack you have in mind. We will look at whether and how to make it.")}</p><p class="az">{a("contatti",t("Scrivici","Write to us"),"btn chiaro")}</p>', vid('tagliere', t('Un piatto di prosciutto portato in tavola', 'A plate of prosciutto brought to the table')))
    corpo += f'''<section class="tavola"><div class="wrap"><h2>{t("Come servirli","How to serve them")}</h2><div class="gt"><figure>{img("crostini",t("Crostini con prosciutto e pomodoro","Crostini with prosciutto and tomato"),2200,1467,"(max-width:900px) 100vw, 60vw")}<figcaption>{t("Apri la vaschetta una decina di minuti prima: a temperatura ambiente il grasso si ammorbidisce e il profumo esce.","Open the tray about ten minutes ahead: at room temperature the fat softens and the aroma comes out.")}</figcaption></figure><figure>{img("prosciutto-fichi",t("Prosciutto con fichi e aglio su un tagliere","Prosciutto with figs and garlic on a board"),2200,1458,"(max-width:900px) 100vw, 40vw")}<figcaption>{t("Con la frutta dolce, fichi o melone, il prosciutto toscano dà il meglio.","Tuscan prosciutto is at its best with sweet fruit such as figs or melon.")}</figcaption></figure><figure>{img("formaggi",t("Prosciutto e scaglie di formaggio su un tagliere di legno","Prosciutto and cheese shards on a wooden board"),2200,1469,"(max-width:900px) 100vw, 40vw")}<figcaption>{t("Una volta aperta la confezione, chiudila bene, tienila in frigo e consumala in pochi giorni.","Once opened, close the pack well, keep it chilled and finish it within a few days.")}</figcaption></figure></div></div></section>'''
    fai('prodotti', t('Prosciutto Toscano DOP, Finocchiona IGP, salame, pancetta | Chianti Salumi', 'Prosciutto Toscano PDO, Finocchiona PGI, salame, pancetta | Chianti Salumi'), t('I salumi toscani di Chianti Salumi, affettati in vaschetta: Prosciutto Toscano DOP, Finocchiona IGP, salame e pancetta.', 'Tuscan cured meats by Chianti Salumi, sliced in trays: Prosciutto Toscano PDO, Finocchiona PGI, salame and pancetta.'), corpo + chiama())

def marca():
    fasi = [(t('Ci racconti il prodotto', 'You tell us about the product'), t('Salume, taglio, misura della vaschetta, mercato e quantità previste.', 'Cured meat, slice, tray size, market and expected volumes.')),
            (t('Studiamo la soluzione', 'We work out the solution'), t('Materia prima, lavorazione e confezione, con un’offerta.', 'Raw material, processing and pack, with a quote.')),
            (t('Definiamo l’etichetta', 'We settle the label'), t('Grafica, stampa e materiali, con le diciture che servono.', 'Artwork, print and materials, with the wording it needs.')),
            (t('Produzione e consegna', 'Production and delivery'), t('Si parte dopo la tua approvazione.', 'We start once you have approved it.'))]
    corpo = fascia(t('Il tuo marchio, il nostro lavoro', 'Your brand, our work'), f'<p>{t("Un servizio completo per la grande distribuzione e per chi importa salumi toscani.","A complete service for retailers and importers of Tuscan cured meats.")}</p><p class="az">{a("contatti",t("Parlaci del progetto","Tell us about your project"),"btn chiaro")}</p>', slide(3, t('Pancetta affettata su un crostino, con la pancetta intera sullo sfondo', 'Sliced cured meat on crostini, with whole pancetta behind'), True), True)
    corpo += f'''<section class="serv"><div class="wrap"><h2>{t("Che cosa facciamo noi","What we take care of")}</h2><dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in servizio())}</dl></div></section>
<section class="confronto"><div class="wrap"><h2>{t("Stessa vaschetta, due etichette","Same tray, two labels")}</h2><div><figure>{png("vaschetta-prosciutto",t("Vaschetta con etichetta Chianti Salumi","Tray with the Chianti Salumi label"),1000,802,"(max-width:700px) 100vw, 48vw")}<figcaption>{t("Con il nostro marchio","Under our brand")}</figcaption></figure><figure>{png("vaschetta-marca",t("Vaschetta con un’etichetta di esempio per marca privata","Tray with a sample private label"),1000,802,"(max-width:700px) 100vw, 48vw")}<figcaption>{t("Con il marchio del cliente, qui un esempio","Under the customer’s brand, here a sample")}</figcaption></figure></div><p>{a("confezioni",t("Prova con il tuo nome","Try it with your name"),"btn","#etichetta")}</p></div></section>
<section class="fasi"><div class="wrap"><h2>{t("Come si parte","How we get started")}</h2><ol>{"".join(f"<li><b>{x}</b><span>{y}</span></li>" for x,y in fasi)}</ol></div></section>'''
    corpo += fascia(t('Tecnologia, senza perdere la mano', 'Technology that keeps the craft'), f'<p>{t("Investiamo nelle linee per stare sui mercati internazionali. Le ricette restano quelle toscane.","We invest in our lines to serve international markets. The recipes stay Tuscan.")}</p>', vid('taglio', t('Un salame affettato con il coltello', 'A salame being sliced with a knife')))
    fai('marca', t('Marca privata per salumi affettati | Chianti Salumi', 'Private label sliced cured meats | Chianti Salumi'), t('Materie prime, lavorazione, confezionamento ed etichetta: un solo interlocutore per i salumi a marchio della grande distribuzione.', 'Raw materials, processing, packing and labels: one contact for retailers’ own-brand Tuscan cured meats.'), corpo + chiama())

COLORI = [('#7c1a2b', 'Rosso vino', 'Wine red'), ('#1f3d2b', 'Verde bosco', 'Forest green'), ('#17355c', 'Blu', 'Blue'), ('#b5651d', 'Cuoio', 'Leather'), ('#2a1416', 'Quasi nero', 'Near black'), ('#c23b22', 'Rosso acceso', 'Bright red')]
def confezioni():
    sw = ''.join(f'<label title="{t(b,c)}"><input type="radio" name="colore" value="{v}" data-nome="{t(b,c)}"{" checked" if i==0 else ""}><span style="background:{v}"></span><span class="sr">{t(b,c)}</span></label>' for i, (v, b, c) in enumerate(COLORI))
    def radio(n, voci): return '<div class="scelte">' + ''.join(f'<label><input type="radio" name="{n}" value="{v}"{" checked" if i==0 else ""}><span>{x}</span></label>' for i, (v, x) in enumerate(voci)) + '</div>'
    svg = f'''<svg viewBox="0 0 1000 802" role="img" aria-label="{t("Anteprima della tua etichetta sulla vaschetta","Preview of your label on the tray")}" data-anteprima><image href="{{up}}img/vaschetta-salame.webp" data-salume="salame" width="1000" height="802"/>
<defs><clipPath id="b"><rect x="58" y="446" width="884" height="210"/></clipPath><linearGradient id="om" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".16"/><stop offset=".03" stop-color="#fff" stop-opacity=".18"/><stop offset=".07" stop-color="#fff" stop-opacity="0"/><stop offset=".95" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs>
<g clip-path="url(#b)"><g class="st s-chiara"><rect x="58" y="446" width="884" height="210" fill="#fdfcfa"/><rect x="660" y="446" width="282" height="210" fill="var(--c)"/></g><g class="st s-scura"><rect x="58" y="446" width="884" height="210" fill="var(--c)"/><rect x="640" y="478" width="2" height="132" fill="#fff" opacity=".6"/></g><g class="st s-paese"><image href="{{up}}img/vigne-loro-m.webp" x="58" y="250" width="620" height="441" preserveAspectRatio="xMidYMid slice"/><rect x="58" y="446" width="620" height="210" fill="#fff" opacity=".7"/><rect x="660" y="446" width="282" height="210" fill="var(--c)"/></g></g>
<text class="n" x="350" y="555" text-anchor="middle" dominant-baseline="middle" data-largo="540" data-corpo="66">{t("Il tuo marchio","Your brand")}</text><text class="p" x="801" y="553" text-anchor="middle" dominant-baseline="middle" data-largo="244" data-corpo="40">Salame</text><rect x="58" y="446" width="884" height="210" fill="url(#om)"/></svg>'''
    corpo = f'''<section class="tp"><div class="wrap"><h1>{t("Le confezioni","Packaging")}</h1><p class="lead">{t("Tre vaschette e un’etichetta da disegnare insieme, nella stampa e nei materiali.","Three trays and a label we design together, down to print and materials.")}</p></div></section>
<section class="vasch"><div class="wrap">{"".join(f'<figure>{png(f[0],t("Vaschetta trasparente vuota","Empty clear tray")+" "+misura(f),1000,f[4],"(max-width:900px) 100vw, 33vw")}<figcaption><b>{misura(f)}</b></figcaption></figure>' for f in FORMATI)}</div></section>
<section class="misure"><div class="wrap"><div class="tx"><h2>{t("Viste dall’alto, in proporzione","Seen from above, to scale")}</h2><p>{t("Per capire quanto spazio occupano sullo scaffale.","To see how much shelf space they take.")}</p></div>{scala()}</div></section>
<section class="conf" id="etichetta"><div class="wrap"><div class="capo"><h2>{t("Prova la tua etichetta","Try your label")}</h2><p>{t("L’anteprima si aggiorna mentre scrivi.","The preview updates as you type.")}</p></div><div class="tavolo" data-tavolo>{svg}</div>
<form data-mail="{MAIL}" data-oggetto="{t("Prova etichetta dal sito","Label preview from the website")}" data-allegato="testoEtichetta" data-etichetta>
{campo("e-nome",t("Marchio","Brand"),extra=f'maxlength="28" placeholder="{t("Il tuo marchio","Your brand")}"')}
{campo("e-prodotto",t("Salume","Cured meat"),["Salame","Prosciutto","Finocchiona","Pancetta"])}
<fieldset><legend>{t("Stile","Style")}</legend>{radio("stile",(("chiara",t("Chiara","Light")),("scura",t("Tinta piena","Solid colour")),("paese",t("Con il paesaggio","With landscape"))))}</fieldset>
<fieldset><legend>{t("Colore","Colour")}</legend><div class="tinte">{sw}</div></fieldset>
<fieldset><legend>{t("Vaschetta (nell’anteprima vedi la 19 × 23)","Tray (the preview shows 19 × 23)")}</legend>{radio("vaschetta",[(misura(f),misura(f)) for f in FORMATI])}</fieldset>
<div class="coppia">{campo("nome",t("Nome e azienda","Name and company"),req=True,extra='autocomplete="name"')}{campo("email","Email","email",True,'autocomplete="email"')}</div>
<button class="btn">{t("Invia la tua etichetta","Send your label")}</button><p class="stato" role="status"></p><p class="nota">{t("È una prova di stile e la foto è indicativa. L’etichetta definitiva riporta anche ingredienti, allergeni, lotto, scadenza e bollo sanitario. I marchi DOP e IGP si usano solo sui prodotti certificati.","This is a style preview and the photo is indicative. The final label also carries ingredients, allergens, batch, use-by date and health mark. PDO and PGI marks can only be used on certified products.")}</p></form></div></section>'''
    fai('confezioni', t('Vaschette ed etichette personalizzate | Chianti Salumi', 'Trays and custom labels | Chianti Salumi'), t('Vaschette da 19×23, 13×23 e 11,5×19 cm. Prova la tua etichetta su una vaschetta vera e mandacela.', 'Trays in 19×23, 13×23 and 11.5×19 cm. Try your label on a real tray and send it to us.'), corpo + chiama())

def qualita():
    punti = [(t('Materia prima', 'Raw material'), t('La qualità si decide all’inizio: la selezione dei fornitori e della carne viene prima di tutto.', 'Quality is decided at the start: choosing suppliers and meat comes first.')),
             (t('Lavorazione', 'Processing'), t('Ambienti e linee pensati per la sicurezza alimentare, con controlli durante la produzione.', 'Rooms and lines designed for food safety, with checks during production.')),
             (t('Tracciabilità', 'Traceability'), t('Ogni confezione ha un lotto, che permette di risalire alla sua produzione.', 'Every pack has a batch number that leads back to its production.')),
             (t('Confezione', 'Packing'), t('La vaschetta chiusa protegge la fetta fino alla tavola.', 'The sealed tray protects the slice all the way to the table.'))]
    leggi = [(t('Denominazione', 'Product name'), t('Dice che cos’è il prodotto. DOP e IGP compaiono solo se c’è la certificazione.', 'States what the product is. PDO and PGI appear only on certified products.')),
             (t('Ingredienti e allergeni', 'Ingredients and allergens'), t('In ordine di peso, con gli allergeni in evidenza.', 'Listed by weight, with allergens highlighted.')),
             (t('Lotto', 'Batch'), t('Identifica la partita di produzione.', 'Identifies the production run.')),
             (t('Scadenza e conservazione', 'Use-by date and storage'), t('Fino a quando consumarlo e a che temperatura tenerlo.', 'How long it keeps and at what temperature.')),
             (t('Bollo sanitario', 'Health mark'), t('L’ovale con il codice dello stabilimento riconosciuto.', 'The oval with the code of the approved plant.'))]
    corpo = f'''<section class="radici alto"><div class="cop">{img("prosciutto-uomo",t("Un addetto controlla la stagionatura di un prosciutto","A worker checks how a prosciutto is ageing"),1000,762,"(max-width:900px) 100vw, 50vw",True)}</div><div class="tx"><h1>{t("La qualità si controlla a ogni passaggio","Quality is checked at every step")}</h1><p class="lead">{t("Sicurezza alimentare e controllo qualità fanno parte del lavoro quotidiano, dalla carne che entra alla vaschetta che esce.","Food safety and quality control are part of daily work, from the meat that comes in to the tray that goes out.")}</p></div></section>
<section class="serv"><div class="wrap"><h2>{t("Dove guardiamo","Where we look")}</h2><dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in punti)}</dl></div></section>
<section class="leggi"><div class="wrap"><div class="lv">{png("vaschetta-prosciutto",t("Vaschetta di Prosciutto Toscano DOP Chianti Salumi","Chianti Salumi tray of Prosciutto Toscano PDO"),1000,802,"(max-width:900px) 100vw, 50vw")}</div><div><h2>{t("Come leggere la confezione","How to read the pack")}</h2><dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in leggi)}</dl></div></div></section>'''
    corpo += fascia(t('Prosciutto Toscano DOP', 'Prosciutto Toscano PDO'), f'<p>{t("Siamo fra i soci del Consorzio del Prosciutto Toscano. La Denominazione di Origine Protetta lega il prodotto alla Toscana e a un disciplinare.","We are a member of the Prosciutto Toscano Consortium. The Protected Designation of Origin ties the product to Tuscany and to a set specification.")}</p><p class="az"><a class="btn chiaro" href="https://www.prosciuttotoscano.com/" rel="noopener">{t("Il sito del Consorzio","The Consortium’s website")}</a></p>', vid('prosciutto', t('Prosciutto su una fetta di pane', 'Prosciutto on a slice of bread')))
    corpo += f'''<section class="doc"><div class="wrap"><h2>{t("Ti servono i documenti?","Need our documents?")}</h2><div><p>{t("Per le schede tecniche dei prodotti e la documentazione da fornitore scrivi alla nostra sede. La scheda dell’azienda è già pronta da stampare.","For product specifications and supplier documents, write to our office. Our company profile is ready to print.")}</p><p class="az"><a class="btn" href="mailto:{MAIL}?subject={quote(t("Richiesta documentazione","Document request"))}">{t("Chiedi i documenti","Request documents")}</a>{a("scheda",None,"btn vuoto")}</p></div></div></section>'''
    fai('qualita', t('Qualità e sicurezza alimentare | Chianti Salumi', 'Quality and food safety | Chianti Salumi'), t('Selezione delle materie prime, controlli di produzione, tracciabilità e Prosciutto Toscano DOP.', 'Raw material selection, production checks, traceability and Prosciutto Toscano PDO.'), corpo)

def azienda():
    tappe = [('1959', t('Qualche maiale invenduto', 'A few unsold pigs'), t('Guido Corti commercia bestiame. Quando gli restano quattro o cinque maiali, decide di lavorarli da sé a Tavarnelle.', 'Guido Corti trades livestock. Left with four or five pigs, he decides to process them himself in Tavarnelle.')),
             (t('I primi decenni', 'The first decades'), t('I primi supermercati', 'The first supermarkets'), t('L’azienda diventa fornitrice dei primi negozi della grande distribuzione in Toscana e comincia a proporre salumi affettati sotto vuoto.', 'The company supplies Tuscany’s first supermarkets and starts offering vacuum-packed sliced meats.')),
             (t('Anni Novanta', 'Nineties'), t('Più salumi, più confezioni', 'More cured meats, more packs'), t('La macellazione lascia spazio alla produzione di salumi e al confezionamento.', 'Slaughtering gives way to cured meats and packing.')),
             ('1996', t('Il nuovo stabilimento', 'The new plant'), t('Si apre a Sambuca Val di Pesa, con le prime linee automatiche di confezionamento. Più avanti ne arriva un secondo.', 'It opens in Sambuca Val di Pesa with the first automatic packing lines. A second plant follows later.')),
             (t('Oggi', 'Today'), t('Seconda e terza generazione', 'Second and third generation'), t('La famiglia guida ancora l’azienda. I salumi arrivano sulle tavole italiane e all’estero, fra cui Inghilterra, Canada e Svezia.', 'The family still runs the company. Its products reach tables in Italy and abroad, including England, Canada and Sweden.'))]
    corpo = fascia(t('La stessa famiglia, dal 1959', 'The same family since 1959'), f'<p>{t("La Toscana è una terra straordinaria. Noi ci lavoriamo la carne da più di sessant’anni.","Tuscany is an extraordinary land. We have been working with meat here for more than sixty years.")}</p>', vid('borgo', t('Un borgo del Chianti fra vigne e olivi', 'A hamlet in Chianti among vines and olive trees'), True), True)
    corpo += f'''<section class="tempo"><div class="wrap"><h2>{t("Come siamo arrivati qui","How we got here")}</h2><ol>{"".join(f"<li><b class='q'>{x}</b><div><h3>{y}</h3><p>{z}</p></div></li>" for x,y,z in tappe)}</ol></div></section>
<section class="radici">{slide(1,t("Salumi affettati su un tagliere, con pane e pomodori","Sliced cured meats on a board with bread and tomatoes"),sizes="(max-width:900px) 100vw, 50vw")}<div class="tx"><h2>{t("Tradizione e linee nuove","Tradition and new lines")}</h2><p>{t("Le ricette sono quelle di casa. Le macchine invece cambiano: investiamo in tecnologia perché un prodotto toscano possa stare su uno scaffale lontano da qui senza perdere niente.","The recipes are the ones we grew up with. The machines change: we invest in technology so that a Tuscan product can sit on a shelf far from here and lose nothing.")}</p><p>{a("qualita",t("Come controlliamo la qualità","How we check quality"))}</p></div></section>'''
    corpo += fascia(t('Prima si assaggia, poi si parla', 'Taste first, talk later'), f'<p>{t("Siamo a Sambuca Val di Pesa, fra Firenze e Siena. Se compri salumi per lavoro, chiamaci e fissiamo un incontro.","We are in Sambuca Val di Pesa, between Florence and Siena. If you buy cured meats for a living, call us and we will arrange a meeting.")}</p><p class="az">{a("contatti",None,"btn chiaro")}</p>', vid('tavola', t('Vino e salumi su una tavola apparecchiata', 'Wine and cured meats on a set table')))
    fai('azienda', t('La storia di Chianti Salumi, dal 1959', 'The story of Chianti Salumi since 1959'), t('Dalla bottega di Guido Corti a Tavarnelle agli stabilimenti di Sambuca Val di Pesa: la storia di Chianti Salumi.', 'From Guido Corti in Tavarnelle to the plants in Sambuca Val di Pesa: the story of Chianti Salumi.'), corpo)

def contatti():
    ch = ''.join(f'<label><input type="checkbox" name="salumi" value="{x[1]}" data-p="{x[0]}"><span>{x[1]}</span></label>' for x in prodotti_dati())
    corpo = f'''<section class="tp"><div class="wrap"><h1>{t("Contatti","Contact")}</h1><p class="lead">{t("Compila quello che sai già. Il resto lo vediamo insieme.","Fill in what you already know. We will work out the rest together.")}</p></div></section>
<section class="cont"><div class="wrap"><form data-mail="{MAIL}" data-oggetto="{t("Richiesta dal sito","Enquiry from the website")}" data-allegato="testoSalumi" data-richiesta><h2>{t("La tua richiesta","Your request")}</h2>
{campo("nome",t("Nome e azienda","Name and company"),req=True,extra='autocomplete="name"')}<div class="coppia">{campo("email","Email","email",True,'autocomplete="email"')}{campo("telefono",t("Telefono (facoltativo)","Phone (optional)"),"tel",extra='autocomplete="tel"')}</div>
<div class="coppia">{campo("canale",t("Chi sei","You are a"),[t("Grande distribuzione","Retail chain"),t("Distributore o grossista","Distributor or wholesaler"),t("Importatore","Importer"),t("Ristorazione","Food service"),t("Negozio","Shop"),t("Altro","Other")])}{campo("paese",t("Paese di vendita","Country of sale"),extra='autocomplete="country-name"')}</div>
<fieldset><legend>{t("Salumi che ti interessano","Products you are interested in")}</legend><div class="scelte">{ch}</div></fieldset>
<div class="coppia">{campo("marchio",t("Marchio","Brand"),[t("Da decidere","To be decided"),"Chianti Salumi",t("Il mio marchio","My own brand")])}{campo("vaschetta",t("Vaschetta","Tray"),[t("Da decidere","To be decided")]+[misura(f) for f in FORMATI])}</div>
{campo("volumi",t("Quantità previste (facoltativo)","Expected volumes (optional)"),extra=f'placeholder="{t("Per esempio 2.000 vaschette al mese","For example 2,000 trays a month")}"')}{campo("messaggio",t("Messaggio","Message"),"area")}<button class="btn">{t("Invia la richiesta","Send the request")}</button><p class="stato" role="status"></p></form>
<div class="rec"><h2>{t("Dove siamo","Where we are")}</h2><address>Chianti Salumi S.p.A.<br>Via Leonardo da Vinci, 42/60<br>50028 Barberino Tavarnelle (FI){t("",", Italy")}</address><p>{t("Zona industriale di Sambuca Val di Pesa.","Sambuca Val di Pesa industrial area.")}</p><p><a class="btn vuoto" href="{MAPPA}" rel="noopener">{t("Apri in Google Maps","Open in Google Maps")}</a></p><h2>{t("Telefono","Phone")}</h2><p class="gr"><a href="tel:{TELN}">+39 {TEL}</a></p><h2>Email</h2><p class="gr pic"><a href="mailto:{MAIL}">{MAIL}</a></p><p>{a("scheda",t("Scheda azienda da stampare","Printable company profile"))}</p></div></div></section>
<section class="largo">{img("panorama",t("Colline del Chianti viste dall’alto","Chianti hills from above"),2200,1370)}</section>'''
    fai('contatti', t('Contatti | Chianti Salumi, Barberino Tavarnelle', 'Contact | Chianti Salumi, Barberino Tavarnelle'), t('Telefono 055 807 1541, info@chiantisalumi.com. Via Leonardo da Vinci 42/60, Barberino Tavarnelle (Firenze).', 'Phone +39 055 807 1541, info@chiantisalumi.com. Via Leonardo da Vinci 42/60, Barberino Tavarnelle, Florence, Italy.'), corpo)

def scheda():
    righe = [(t('Ragione sociale', 'Company name'), 'Chianti Salumi S.p.A.'), (t('Sede', 'Address'), 'Via Leonardo da Vinci, 42/60, 50028 Barberino Tavarnelle (FI)' + t('', ', Italy')), (t('Partita IVA', 'VAT number'), t('', 'IT') + '04311870481'), (t('Attività', 'Business'), t('Produzione, affettatura e confezionamento di salumi toscani', 'Production, slicing and packing of Tuscan cured meats')), (t('Dal', 'Since'), '1959'),
             (t('Salumi', 'Products'), t('Prosciutto Toscano DOP, Finocchiona IGP, salame, pancetta', 'Prosciutto Toscano PDO, Finocchiona PGI, salame, pancetta')), (t('Vaschette', 'Trays'), ', '.join(misura(f) for f in FORMATI)), (t('Marca privata', 'Private label'), t('Sì, con confezioni su misura nella stampa e nei materiali', 'Yes, with custom packs in print and materials')), (t('Servizi', 'Services'), t('Selezione e acquisto delle materie prime, lavorazione, confezionamento, distribuzione in Italia e all’estero', 'Raw material selection and sourcing, processing, packing, distribution in Italy and abroad')), (t('Consorzi', 'Consortia'), t('Consorzio del Prosciutto Toscano', 'Prosciutto Toscano Consortium')), (t('Telefono', 'Phone'), f'<a href="tel:{TELN}">+39 {TEL}</a>'), ('Email', f'<a href="mailto:{MAIL}">{MAIL}</a>')]
    corpo = f'''<section class="tp"><div class="wrap"><h1>{t("Scheda azienda","Company profile")}</h1><p class="lead">{t("I dati utili a un ufficio acquisti, in una pagina sola.","The facts a buying office needs, on one page.")}</p><p class="az no"><button class="btn" type="button" data-stampa>{t("Stampa o salva in PDF","Print or save as PDF")}</button></p></div></section>
<section class="sk"><div class="wrap"><dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in righe)}</dl><div class="lv">{png("vaschetta-prosciutto",t("Vaschetta di Prosciutto Toscano DOP Chianti Salumi","Chianti Salumi tray of Prosciutto Toscano PDO"),1000,802,"(max-width:900px) 100vw, 45vw")}</div></div></section>'''
    fai('scheda', t('Scheda azienda | Chianti Salumi', 'Company profile | Chianti Salumi'), t('I dati di Chianti Salumi S.p.A. in una pagina da stampare.', 'Chianti Salumi S.p.A. on one printable page.'), corpo)

if __name__ == '__main__':
    for L in ('it', 'en'):
        for f in (home, prodotti, marca, confezioni, qualita, azienda, contatti, scheda): f()
    scrivi(f'{S}/sito.css', BASE + CSS); scrivi(f'{S}/sito.js', JS.replace('/*SITO*/', JS_SITO))
    print(N[0], 'pagine')
