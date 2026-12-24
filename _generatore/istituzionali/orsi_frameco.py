"""Orsi Cornici e Frameco: genera orsi-frameco/ (italiano) e orsi-frameco/en/ (inglese), più i rimandi dai vecchi siti separati.

Sono due società: il sito le presenta affiancate, senza dichiarare legami tra loro. Fonti e dati da confermare in orsi-frameco-flm.md.
"""
import json
from html import escape
from pathlib import Path
from urllib.parse import quote

from base import FRECCIA, QUI, RADICE, Sito
from profili import EFFETTI, FILI, FINITURE, PROFILI, altezza, punti, sezione

DIR = RADICE / 'orsi-frameco'
PAGINE = {   # chiave: (indirizzo italiano, indirizzo inglese)
    'home': ('', ''), 'prodotti': ('prodotti', 'products'), 'profili': ('profili', 'profiles'), 'finiture': ('finiture', 'finishes'),
    'lavorazione': ('lavorazione', 'process'), 'componi': ('componi-la-cornice', 'frame-composer'), 'professionisti': ('professionisti', 'trade'),
    'aziende': ('aziende', 'companies'), 'qualita': ('qualita', 'quality'), 'guida': ('guida-tecnica', 'technical-guide'), 'export': ('export', 'export'),
    'domande': ('domande', 'questions'), 'contatti': ('contatti', 'contacts'), 'note': ('note', 'notes'), 'privacy': ('privacy', 'privacy'),
}
ETICHETTE = {
    'home': ('Home', 'Home'), 'prodotti': ('Aste e cornici', 'Mouldings and frames'), 'profili': ('Profili', 'Profiles'), 'finiture': ('Finiture', 'Finishes'),
    'lavorazione': ('Lavorazione', 'Process'), 'componi': ('Componi la cornice', 'Frame composer'), 'professionisti': ('Professionisti', 'Trade'),
    'aziende': ('Le aziende', 'The companies'), 'qualita': ('Qualità', 'Quality'), 'guida': ('Guida tecnica', 'Technical guide'), 'export': ('Export', 'Export'),
    'domande': ('Domande', 'Questions'), 'contatti': ('Contatti', 'Contacts'), 'note': ('Note su foto e video', 'Photo and video notes'), 'privacy': ('Privacy', 'Privacy'),
}
MENU = ['prodotti', 'profili', 'finiture', 'lavorazione', 'componi', 'professionisti', 'aziende']
ALTRE = ['qualita', 'guida', 'export', 'domande']   # nel menu del telefono e nel piede
TEL, TEL_L = '0571 668635', '+390571668635'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Orsi+Cornici+Via+Torino+2+Certaldo'
F_TEL, F_TEL_L, F_MAIL = '335 610820', '+39335610820', 'filippo@frameco.it'
F_MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Frameco+Via+Milano+24+Certaldo'
SEGNO = f'<svg viewBox="-1 -39 70 40" aria-hidden="true"><path fill="currentColor" d="{sezione("classica")}"/></svg>'
ICONA = quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#17352c" d="M0 0h64v64H0z"/><g transform="translate(6 46) scale(.77)"><path fill="#f6f7f6" d="{sezione("classica")}"/></g></svg>')

s = Sito('orsi-frameco', 'Orsi Cornici e Frameco', ETICHETTE, PAGINE, MENU,
         'https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&amp;family=Ysabeau:wght@300..700&amp;display=swap', ICONA, '#f6f7f6', 'orsi')
t = s.t


def nome_profilo(k): return PROFILI[k][2][0 if s.lang == 'it' else 1]
def nome_finitura(k): return FINITURE[k]['nome'][0 if s.lang == 'it' else 1]


def logo_frameco(bianco=False):
    return f'<img class="lf" src="{s.file("img/logo_" + ("w" if bianco else "b") + ".svg")}" width="310" height="81" alt="Frameco">'


def pagina(titolo, descrizione, corpo, og='angolo.webp', script='', dati=None):
    s.nome = t('Orsi Cornici e Frameco', 'Orsi Cornici and Frameco')
    sede = lambda via: {'@type': 'PostalAddress', 'streetAddress': via, 'postalCode': '50052', 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'addressCountry': 'IT'}
    aziende = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', 'name': 'Orsi Cornici S.r.l.', 'foundingDate': '1998', 'telephone': '+39 0571 668635', 'vatID': 'IT04898760485', 'address': sede('Via Torino 2')},
        {'@type': 'Organization', 'name': 'Frameco S.r.l.', 'telephone': '+39 335 610820', 'email': F_MAIL, 'vatID': 'IT06470200483', 'address': sede('Via Milano 24')}]}
    logo = f'<a class="logo" href="{s.link("home")}">{SEGNO}<b>Orsi Cornici</b><i></i>{logo_frameco()}<span class="sr">, {t("pagina iniziale", "home page")}</span></a>'
    return s.testa(titolo, descrizione, og, dati or (aziende if s.pagina in ('home', 'aziende', 'contatti') else None)) + f'''
<body>
<a class="salta" href="#contenuto">{t('Vai al contenuto', 'Skip to content')}</a>
<header class="nav">{logo}
<nav aria-label="{t('Principale', 'Main')}">{s.voci(MENU)}</nav>
{s.cambio_lingua()}{s.bottone('contatti', t('Contatti', 'Contacts'))}
<button class="apri" type="button" aria-expanded="false" aria-controls="pannello" aria-label="Menu"><i></i></button></header>
<div class="pannello" id="pannello" hidden>{s.voci(MENU)}<div class="minori">{s.voci(ALTRE)}</div>{s.bottone('contatti', t('Contatti', 'Contacts'))}</div>
<main id="contenuto"><div class="w stampa">Orsi Cornici S.r.l., Via Torino 2, 50052 Certaldo (FI). +39 {TEL}<br>Frameco S.r.l., Via Milano 24, 50052 Certaldo (FI). +39 {F_TEL}, {F_MAIL}</div>{corpo}</main>
<footer class="piede"><div class="w"><div>
<div><p class="marchio">Orsi Cornici</p><p>{t('Aste e cornici in legno', 'Wooden mouldings and frames')}<br><a href="{MAPPA}" rel="noopener">Via Torino 2, Certaldo (FI)</a><br><a href="tel:{TEL_L}">{t(TEL, '+39 ' + TEL)}</a></p></div>
<div><p class="marchio">{logo_frameco(True)}</p><p>{t('Verniciatura e finitura di aste', 'Painting and finishing of mouldings')}<br><a href="{F_MAPPA}" rel="noopener">Via Milano 24, Certaldo (FI)</a><br><a href="tel:{F_TEL_L}">{t(F_TEL, '+39 ' + F_TEL)}</a><br><a href="mailto:{F_MAIL}">{F_MAIL}</a></p></div>
<div><ul>{lista(['prodotti', 'profili', 'finiture', 'lavorazione', 'componi', 'professionisti'])}</ul></div>
<div><ul>{lista(['aziende', 'qualita', 'guida', 'export', 'domande', 'contatti'])}</ul></div></div>
<div class="fondo"><p>Orsi Cornici S.r.l., {t('P.IVA', 'VAT no.')} 04898760485, {t('capitale sociale 46.800 €', 'share capital €46,800')}. Frameco S.r.l., {t('P.IVA', 'VAT no.')} 06470200483.</p><p class="legali"><a href="{s.link('note')}">{s.etichetta('note')}</a><a href="{s.link('privacy')}">Privacy</a></p></div>
</div></footer>
{script}
</body>
</html>
'''


def lista(chiavi):
    return ''.join(f'<li><a href="{s.link(k)}">{s.etichetta(k)}</a></li>' for k in chiavi)


def apre(h1, intro):
    return f'<section class="apre"><div class="w"><h1>{h1}</h1><p class="guida">{intro}</p></div></section>'


def asteggio():
    """Le otto sezioni in scala, appoggiate sullo stesso piano."""
    sez = ''.join(f'<a href="{s.link("profili", "#" + k)}" data-nome="{nome_profilo(k)}" aria-label="{t("Profilo", "Profile")} {nome_profilo(k)}"><svg viewBox="0 {-altezza(k) - .5:.1f} {v[1]} {altezza(k) + .5:.1f}" aria-hidden="true"><path d="{sezione(k)}"/></svg></a>' for k, v in PROFILI.items())
    return f'<div class="asteggio">{sez}</div><div class="nomi" aria-hidden="true">{"".join(f"<span>{nome_profilo(k)}</span>" for k in PROFILI)}</div>'


def chiusura(titolo, testo, prima='orsi'):
    """Fascia finale con i contatti delle due aziende: per prima quella di cui parla la pagina."""
    voci = [f'''<div><h3>Orsi Cornici</h3><p>{t('Aste e cornici', 'Mouldings and frames')}</p><a class="tel" href="tel:{TEL_L}">{t(TEL, "+39 " + TEL)}</a></div>''',
            f'''<div><h3>Frameco</h3><p>{t('Verniciatura e finitura di aste', 'Painting and finishing of mouldings')}</p><a class="tel" href="tel:{F_TEL_L}">{t(F_TEL, "+39 " + F_TEL)}</a><a class="lk" href="mailto:{F_MAIL}">{F_MAIL}</a></div>''']
    if prima == 'frameco':
        voci.reverse()
    return f'''<section class="verde"><div class="w"><div class="testata"><h2>{titolo}</h2><div class="sp"><p class="guida">{testo}</p>{s.bottone('contatti', t('Prepara la richiesta', 'Prepare your enquiry'))}</div></div><div class="coppia">{''.join(voci)}</div></div></section>'''


FASI = [('Legno grezzo', 'Raw wood'), ('Levigatura', 'Sanding'), ('Fondo', 'Primer'), ('Colore', 'Colour'), ('Spazzolatura', 'Brushing'), ('Filo oro', 'Gold edge')]


def linea():
    """L'asta che scorre lungo la linea: sei tratti della stessa immagine (img/linea.webp, da disegni.cjs), mossi con sola trasformazione CSS."""
    alt = t('Un’asta scorre lungo sei stazioni: da legno grezzo diventa bianca, spazzolata e con il filo oro', 'A moulding runs through six stations: from raw wood it turns white, brushed and gold edged')
    voci = ''.join(f'<li style="--i:{i}"><i></i><span>{t(*n)}</span></li>' for i, n in enumerate(FASI))
    return f'''<div class="linea" tabindex="0" role="region" aria-label="{t('Le fasi della linea', 'Stages of the line')}"><p class="sr">{alt}</p><ol>{voci}</ol></div>'''


# ------------------------------------------------------------------ pagine
def home():
    pro = [
        (t('Corniciai e laboratori', 'Framers and workshops'), t('Aste da tagliare in bottega, con il calcolo dei metri già fatto.', 'Lengths to cut in your workshop, with the metres already worked out.')),
        (t('Distributori di aste', 'Moulding distributors'), t('Lo stesso colore su sagome diverse, con destinazione e imballo.', 'The same colour across different profiles, with destination and packing.')),
        (t('Specchi e arredo', 'Mirrors and furniture'), t('Profili larghi e finiture abbinate ai tuoi mobili.', 'Wide profiles and finishes matched to your furniture.')),
        (t('Alberghi, gallerie, catene', 'Hotels, galleries, retail'), t('Serie di cornici uguali tra loro, per molte pareti insieme.', 'Runs of matching frames, for many walls at once.')),
    ]
    return pagina(t('Orsi Cornici e Frameco | Aste, finiture e cornici in legno, Certaldo', 'Orsi Cornici and Frameco | Mouldings, finishes and frames from Tuscany'),
        t('Due aziende di Certaldo per chi lavora con le cornici: Orsi Cornici per aste e cornici in legno, Frameco per verniciatura e finitura delle aste.',
          'Two companies in Certaldo, Tuscany, for the framing trade: Orsi Cornici for wooden mouldings and frames, Frameco for painting and finishing.'), f'''
<section class="dittico"><h1><span>{t('Dal legno grezzo', 'From raw wood')}</span> <span>{t('alla cornice finita', 'to the finished frame')}</span></h1>
<div class="corn noce">{s.img('bianche', t('Aste Frameco bianche spazzolate con il filo oro, viste di testa', 'Brushed white Frameco mouldings with a gold edge, seen end on'), '(max-width:1000px) 100vw, 50vw', subito=True)}<div class="sotto"><p>{t('<b>Frameco</b> vernicia e finisce aste in legno su sette linee.', '<b>Frameco</b> paints and finishes wooden mouldings on seven lines.')}</p>{s.bottone('lavorazione', t('Guarda la lavorazione', 'See the process'))}</div></div>
<div class="corn">{s.video('galleria', t('Visitatori in una galleria di quadri', 'Visitors in a picture gallery'), subito=True)}<div class="sotto"><p>{t('<b>Orsi Cornici</b> produce e distribuisce aste e cornici dal 1998.', '<b>Orsi Cornici</b> has made and distributed mouldings and frames since 1998.')}</p>{s.bottone('prodotti', t('Guarda aste e cornici', 'See mouldings and frames'))}</div></div></section>

<section><div class="w"><div class="testata"><h2>{t('Due aziende di Certaldo, un solo posto dove chiedere', 'Two companies in Certaldo, one place to ask')}</h2><p>{t('La forma dell’asta, il suo colore, la cornice montata: sono tre domande diverse. Qui trovi a chi farle.', 'The shape of the moulding, its colour, the assembled frame: three different questions. Here you find who to ask.')}</p></div>
<div class="coppia aziende"><div><h3>Orsi Cornici</h3><p class="guida">{t('Aste in legno da tagliare e cornici già montate, in Italia e in Nord America.', 'Wooden mouldings to cut and frames already joined, in Italy and North America.')}</p><dl class="dati"><div><dt>{t('Fondata nel', 'Founded in')}</dt><dd>1998</dd></div><div><dt>{t('Mercati', 'Markets')}</dt><dd>{t('Italia, Usa, Canada', 'Italy, US, Canada')}</dd></div></dl>{s.freccia('aziende', t('Scheda di Orsi Cornici', 'About Orsi Cornici'), '#orsi')}</div>
<div><h3>Frameco</h3><p class="guida">{t('Verniciatura e finitura di profili in legno, dal piccolo lotto alla commessa lunga.', 'Painting and finishing of wooden profiles, from small batches to long runs.')}</p><dl class="dati"><div><dt>{t('Linee di finitura', 'Finishing lines')}</dt><dd>7</dd></div><div><dt>{t('Metri lavorabili in continuo', 'Metres in continuous processing')}</dt><dd>{t('100.000', '100,000')}</dd></div></dl>{s.freccia('aziende', t('Scheda di Frameco', 'About Frameco'), '#frameco')}</div></div></div></section>

<section class="salvia"><div class="w"><div class="testata"><h2>{t('Tutto comincia dalla sezione', 'It all starts with the section')}</h2><p>{t('È il taglio dell’asta a decidere luci e ombre attorno al quadro. Qui otto forme di base, disegnate nella stessa scala.', 'The cut of the moulding decides the light and shade around the picture. Here are eight basic shapes, drawn to the same scale.')}</p></div>
{asteggio()}<div class="gruppo" style="margin-top:36px">{s.freccia('profili', t('Guarda i profili uno per uno', 'See each profile'))}</div></div></section>

<section class="con-linea"><div class="w testata"><h2>{t('Poi la superficie cambia, passo dopo passo', 'Then the surface changes, step by step')}</h2><p>{t('L’asta corre in linea e a ogni stazione prende un aspetto nuovo. Quanti passaggi servono dipende dalla finitura.', 'The moulding runs along the line and takes on a new look at every station. How many steps it needs depends on the finish.')}</p></div>{linea()}<div class="w">{s.freccia('lavorazione', t('Segui un’asta lungo la linea', 'Follow a moulding down the line'))}</div></section>

<section class="verde"><div class="w due"><div class="a5 sp"><h2>{t('Vedi la cornice prima di ordinarla', 'See the frame before you order it')}</h2><p class="guida">{t('Scegli profilo, colore, effetto e misura, carica la foto del tuo quadro e guarda il risultato. Il compositore conta anche i metri di asta e mostra come tagliare le barre.', 'Choose profile, colour, effect and size, upload a photo of your picture and see the result. The composer also counts the metres and shows how to cut the lengths.')}</p>{s.bottone('componi', t('Apri il compositore', 'Open the composer'))}</div>
<figure class="da7">{s.img('esempi', t('Tre cornici disegnate con il compositore: rovere, foglia oro, verde e oro', 'Three frames drawn with the composer: oak, gold leaf, green and gold'), '(max-width:1000px) 100vw, 48vw')}</figure></div></section>

<section class="piena">{s.video('visitatori', t('Visitatori davanti a un dipinto in cornice scura', 'Visitors in front of a painting in a dark frame'))}</section>

<section><div class="w"><div class="testata"><h2>{t('Per chi incornicia di mestiere', 'For people who frame for a living')}</h2><p>{t('Ogni richiesta parte da dati diversi. C’è una traccia per ciascuno.', 'Every enquiry starts from different data. There is an outline for each one.')}</p></div>
<ul class="righe">{''.join(f'<li><a class="riga" href="{s.link("professionisti")}"><h3>{a}</h3><p>{b}</p>{FRECCIA}</a></li>' for a, b in pro)}</ul></div></section>

<section class="stretta"><div class="w due"><figure class="a6">{s.img('telai', t('Cornici vuote di misure diverse appoggiate a una parete', 'Empty frames of different sizes leaning on a wall'), '(max-width:1000px) 100vw, 48vw', 'r11')}</figure>
<div class="da8 sp"><h2>{t('La guida per misurare, scegliere, ordinare', 'How to measure, choose and order')}</h2><p>{t('Battuta, luce, ingombro esterno, passe-partout. Le parole del mestiere spiegate con un disegno, e la formula per non sbagliare i metri.', 'Rabbet, sight size, outer size, mat. The words of the trade explained with a drawing, and the formula to get your metres right.')}</p>{s.freccia('guida', t('Leggi la guida', 'Read the guide'))}</div></div></section>
''' + chiusura(t('Hai già in mente la cornice?', 'Do you already have a frame in mind?'), t('Chiama l’azienda che ti serve, oppure prepara la richiesta con tutti i dati in ordine.', 'Call the company you need, or prepare your enquiry with all the details in order.')), 'esempi.webp')


def tabella(righe):
    return '<table class="tab"><tbody>' + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in righe) + '</tbody></table>'


def aziende():
    orsi = [(t('Ragione sociale', 'Company name'), 'Orsi Cornici S.r.l.'), (t('Anno di fondazione', 'Year founded'), '1998'), (t('Attività', 'Business'), t('Produzione e distribuzione di aste e cornici in legno', 'Manufacture and distribution of wooden mouldings and frames')),
            (t('Sede', 'Address'), f'<a href="{MAPPA}" rel="noopener">Via Torino 2, 50052 Certaldo (FI){t("", ", Italy")}</a>'), (t('Mercati', 'Markets'), t('Italia, Stati Uniti, Canada', 'Italy, United States, Canada')), (t('Partita IVA', 'VAT number'), 'IT 04898760485'),
            (t('Capitale sociale', 'Share capital'), t('46.800 €', '€46,800')), (t('Telefono', 'Phone'), f'<a href="tel:{TEL_L}">+39 {TEL}</a>')]
    fra = [(t('Ragione sociale', 'Company name'), 'Frameco S.r.l.'), (t('Attività', 'Business'), t('Verniciatura e finitura di profili in legno per cornici', 'Painting and finishing of wooden framing profiles')),
           (t('Stabilimento', 'Plant'), f'<a href="{F_MAPPA}" rel="noopener">Via Milano 24, 50052 Certaldo (FI){t("", ", Italy")}</a>'), (t('Linee', 'Lines'), t('Sette, di verniciatura e finitura', 'Seven, for painting and finishing')), (t('Partita IVA', 'VAT number'), 'IT 06470200483'),
           (t('Telefono', 'Phone'), f'<a href="tel:{F_TEL_L}">+39 {F_TEL}</a>'), ('Email', f'<a href="mailto:{F_MAIL}">{F_MAIL}</a>'), (t('Orari', 'Hours'), t('Dal lunedì al venerdì, 9-17', 'Monday to Friday, 9 am to 5 pm'))]
    return pagina(t('Le aziende: Orsi Cornici e Frameco, Certaldo', 'The companies: Orsi Cornici and Frameco, Certaldo'), t('Orsi Cornici produce e distribuisce aste e cornici in legno. Frameco vernicia e finisce le aste su sette linee. Sedi, contatti e dati societari.', 'Orsi Cornici makes and distributes wooden mouldings and frames. Frameco paints and finishes mouldings on seven lines. Addresses, contacts and company details.'),
        apre(t('Due aziende, un mestiere di zona', 'Two companies, one local trade'), t('Orsi Cornici e Frameco lavorano a poche centinaia di metri l’una dall’altra, su due parti diverse della cornice: la forma e la superficie.', 'Orsi Cornici and Frameco work a few hundred metres apart, on two different parts of the frame: its shape and its surface.')) + f'''
<section class="piena">{s.video('tavole', t('Tavole di legno in primo piano', 'Close-up of wooden boards'))}</section>
<section id="orsi"><div class="w due"><div class="a5 sp"><h2>Orsi Cornici</h2><p class="guida">{t('Aste e cornici in legno, dal 1998.', 'Wooden mouldings and frames, since 1998.')}</p><p>{t('Una cornice ha una struttura, un disegno e una pelle. Deve reggere il peso di un vetro o di uno specchio, stare dritta negli anni e non rubare la scena a quello che contiene.', 'A frame has a structure, a drawing and a skin. It has to carry the weight of glass or a mirror, stay straight for years and never upstage what it holds.')}</p>{s.freccia('prodotti', t('Aste e cornici', 'Mouldings and frames'))}</div>
<figure class="da7">{s.img('mani', t('Due mani reggono una cornice di legno davanti a una parete', 'Two hands hold a wooden frame against a wall'), '(max-width:1000px) 100vw, 48vw', 'r43')}</figure></div><div class="w" style="margin-top:clamp(40px,5vw,80px)">{tabella(orsi)}</div></section>
<section class="salvia" id="frameco"><div class="w due"><figure class="a7">{s.img('sede', t('Lo stabilimento Frameco visto dall’alto, tra le colline di Certaldo', 'The Frameco plant from above, among the hills of Certaldo'), '(max-width:1000px) 100vw, 56vw', 'r43')}</figure>
<div class="da8 sp"><h2>Frameco</h2><p class="guida">{t('Verniciatura e finitura di aste, a Certaldo dagli anni Settanta.', 'Painting and finishing of mouldings, in Certaldo since the 1970s.')}</p><p>{t('Lo stabilimento ha sette linee e può lavorare in continuo 100.000 metri di profili. Le macchine tengono il ritmo, gli artigiani seguono i passaggi che chiedono occhio.', 'The plant has seven lines and can continually process 100,000 metres of profiles. Machines keep the pace; craftspeople handle the steps that need an eye.')}</p>{s.freccia('lavorazione', t('La lavorazione', 'The process'))}</div></div><div class="w" style="margin-top:clamp(40px,5vw,80px)">{tabella(fra)}</div></section>
<section><div class="w due"><div class="a5 sp"><h2>{t('In Valdelsa, tra Firenze e Siena', 'In the Valdelsa, between Florence and Siena')}</h2><p>{t('Certaldo è il paese di Boccaccio e una terra di falegnami e di mobilifici. Le competenze che servono a una cornice si trovano a pochi chilometri.', 'Certaldo is Boccaccio’s town, in a land of joiners and furniture makers. The skills a frame needs are a few kilometres away.')}</p>{s.freccia('contatti', t('Vieni a trovarci', 'Come and visit'), '#dove')}</div>
<figure class="da7">{s.img('antiche', t('Cornici antiche appoggiate una sull’altra', 'Old frames leaning on one another'), '(max-width:1000px) 100vw, 48vw', 'r43')}</figure></div></section>
''' + chiusura(t('Parliamo del tuo progetto', 'Let’s talk about your project'), t('Un campione, una fornitura, un profilo che non trovi più: raccontaci cosa ti serve.', 'A sample, a supply, a profile you can no longer find: tell us what you need.')), 'sede.webp')


def lavorazione():
    passi = [('v', 'taglio', t('Listelli di legno chiaro pronti per la lavorazione', 'Light wood strips ready to be worked'), t('Arriva il legno', 'The wood arrives'), t('I profili grezzi entrano in reparto e vengono controllati: dritti, puliti, della sagoma giusta.', 'Raw profiles enter the plant and are checked: straight, clean, the right shape.')),
             ('v', 'mole', t('Una mola leviga l’asta mentre scorre in linea', 'A wheel sands the moulding as it runs along the line'), t('Levigatura', 'Sanding'), t('Mole sagomate seguono il profilo mentre l’asta scorre. Il legno diventa liscio e il fondo aderisce meglio.', 'Shaped wheels follow the profile as the moulding runs. The wood gets smooth and the primer holds better.')),
             ('v', 'cabina', t('Ugelli che spruzzano la vernice su un’asta in movimento', 'Nozzles spraying paint on a moving moulding'), t('Fondo e colore', 'Primer and colour'), t('Gli ugelli coprono l’asta da più angoli in un solo passaggio, così il colore resta uguale dal primo metro all’ultimo.', 'Nozzles coat the moulding from several angles in one pass, so the colour stays the same from first metre to last.')),
             ('v', 'spazzola', t('Una testa rotante spazzola la superficie dell’asta', 'A rotating head brushes the surface of the moulding'), t('Effetti', 'Effects'), t('Spazzole e ruote aprono la superficie e fanno riaffiorare il legno o lo strato sotto. Qui nascono gli effetti spazzolati e consumati.', 'Brushes and wheels open the surface and bring back the wood or the layer below. This is where brushed and worn effects are made.')),
             ('v', 'asciugatura', t('Aste bianche in asciugatura sugli scaffali mobili', 'White mouldings drying on mobile racks'), t('Asciugatura', 'Drying'), t('Le aste riposano distanziate sugli scaffali mobili. Nessuna tocca l’altra, e la vernice asciuga in modo uniforme.', 'Mouldings rest apart on mobile racks. None touches another, and the paint dries evenly.')),
             ('i', 'pila', t('Aste finite color noce nel magazzino Frameco', 'Finished walnut mouldings in the Frameco warehouse'), t('Controllo e partenza', 'Check and dispatch'), t('Un’ultima verifica a mano, poi le aste vanno in magazzino, pronte per la spedizione.', 'One last check by hand, then the mouldings go to the warehouse, ready to ship.'))]
    voci = ''.join(f'<li><div class="media">{s.video(n, a) if k == "v" else s.img(n, a, "(max-width:1000px) 100vw, 50vw")}</div><div class="sp"><h2>{h}</h2><p class="guida">{p}</p></div></li>' for k, n, a, h, p in passi)
    serve = [(t('Il profilo', 'The profile'), t('Un pezzo grezzo o il disegno in sezione.', 'A raw piece or a section drawing.')), (t('La finitura', 'The finish'), t('Un campione, una foto o la scheda che crei nel compositore.', 'A sample, a photo or the sheet you build in the composer.')),
             (t('I metri', 'The metres'), t('Quanti per lotto e quanti in un anno.', 'How many per batch and how many in a year.')), (t('La data', 'The date'), t('Il giorno in cui ti servono.', 'The day you need them by.'))]
    return pagina(t('Lavorazione: come si vernicia un’asta', 'Process: how a moulding is finished'), t('Levigatura, fondo, colore, effetti, asciugatura e controllo: le fasi di finitura delle aste nello stabilimento Frameco di Certaldo.', 'Sanding, primer, colour, effects, drying and checking: how mouldings are finished in the Frameco plant in Certaldo.'),
        apre(t('Sei passaggi, una superficie', 'Six steps, one surface'), t('Dalla barra grezza all’asta pronta da tagliare. I filmati di levigatura, verniciatura, spazzolatura e asciugatura sono girati nel reparto Frameco.', 'From the raw length to a moulding ready to cut. The clips of sanding, painting, brushing and drying were filmed on the Frameco floor.')) + f'''
<section class="con-linea stretta">{linea()}</section>
<section class="stretta"><ol class="w tappe">{voci}</ol></section>
<section class="salvia"><div class="w"><div class="testata"><h2>{t('Cosa serve per partire', 'What we need to start')}</h2><p>{t('Quattro dati bastano per un campione e un prezzo al metro.', 'Four details are enough for a sample and a price per metre.')}</p></div><ul class="righe">{''.join(f'<li><div class="riga"><h3>{a}</h3><p>{b}</p></div></li>' for a, b in serve)}</ul></div></section>
<section id="campione"><div class="w due"><figure class="a6">{s.img('bianche-t', t('Aste bianche spazzolate viste di testa', 'Brushed white mouldings seen end on'), '(max-width:1000px) 100vw, 48vw', 'r43')}</figure><div class="da8 sp"><h2>{t('Vuoi copiare una finitura?', 'Need to match a finish?')}</h2><p>{t('Spedisci un pezzo di almeno 20 centimetri a Frameco, con il nome della tua azienda e un telefono scritti sul retro.', 'Send Frameco a piece at least 20 centimetres long, with your company name and a phone number on the back.')}</p><p>Frameco S.r.l.<br>Via Milano 24<br>50052 Certaldo (FI){t('', ', Italy')}</p>{s.freccia('contatti', t('Avvisa che arriva un campione', 'Tell us a sample is coming'), '?a=frameco#richiesta')}</div></div></section>
''' + chiusura(t('Hai un’asta da finire?', 'Have a moulding to finish?'), t('Racconta a Frameco profilo, colore e metri.', 'Tell Frameco about profile, colour and metres.'), 'frameco'), 'bianche.webp')


def qualita():
    art = [('teste', t('Teste di aste color noce ancora da rifilare', 'Ends of walnut mouldings still to be trimmed'), t('Materiali di prima scelta', 'First choice materials'), t('Un difetto sull’asta diventa un difetto su ogni cornice. Per questo si parte da legno e vernici di prima scelta, affidati ad artigiani specializzati.', 'A flaw in the moulding becomes a flaw in every frame. That is why it starts with first choice wood and paints, in the hands of specialised craftspeople.')),
           ('reparto', t('Il reparto Frameco con le aste sugli scaffali', 'The Frameco floor with mouldings on racks'), t('Rispetto per chi lavora', 'Respect for people at work'), t('I diritti e la sicurezza di chi lavora vengono prima. Con lo stesso criterio si scelgono i collaboratori, e con i clienti vale la lealtà.', 'The rights and safety of people at work come first. Partners are chosen by the same rule, and loyalty guides the relationship with customers.')),
           ('ruote', t('Ruote di gomma che guidano un’asta lungo la linea', 'Rubber wheels guiding a moulding along the line'), t('Macchine aggiornate', 'Up-to-date machines'), t('Il processo produttivo si rinnova di continuo: nuove tecnologie, formazione del personale, investimenti in nuovi macchinari.', 'The production process keeps being renewed: new technologies, staff training, investment in new machinery.'))]
    voci = ''.join(f'<li><div class="media">{s.img(n, a, "(max-width:1000px) 100vw, 50vw")}</div><div class="sp"><h2>{h}</h2><p class="guida">{p}</p></div></li>' for n, a, h, p in art)
    return pagina(t('Qualità, persone, macchine', 'Quality, people, machines'), t('Materiali di prima scelta, sicurezza sul lavoro e investimenti in nuove macchine: gli impegni di Frameco nella finitura delle aste.', 'First choice materials, safety at work and investment in new machines: Frameco’s commitments in finishing mouldings.'),
        apre(t('La qualità si vede in controluce', 'Quality shows against the light'), t('Tre impegni di Frameco nello stabilimento di Certaldo.', 'Three commitments Frameco keeps in its Certaldo plant.')) + f'''
<section class="stretta"><ol class="w tappe">{voci}</ol></section>
<section class="salvia"><div class="w due"><div class="a5 sp"><h2>{t('Come controllare un’asta quando arriva', 'How to check a moulding on arrival')}</h2></div><ol class="passi da7"><li><div><h3>{t('Guardala di taglio', 'Look along it')}</h3><p>{t('Porta un’estremità all’altezza dell’occhio: se la linea è dritta, gli angoli chiuderanno bene.', 'Bring one end to eye level: if the line is straight, the corners will close well.')}</p></div></li><li><div><h3>{t('Accosta due barre', 'Put two lengths side by side')}</h3><p>{t('Sotto la stessa luce il colore deve essere uguale. Confrontale con il campione che hai approvato.', 'Under the same light the colour must match. Compare them with the sample you approved.')}</p></div></li><li><div><h3>{t('Prova un angolo', 'Try one corner')}</h3><p>{t('Taglia e unisci due pezzi prima di avviare tutta la serie. Costa pochi centimetri di asta.', 'Cut and join two pieces before starting the whole run. It costs a few centimetres of moulding.')}</p></div></li></ol></div></section>
''' + chiusura(t('Vuoi vedere un campione?', 'Want to see a sample?'), t('Colore e superficie si giudicano con l’asta in mano.', 'Colour and surface are judged with the moulding in your hand.'), 'frameco'), 'teste.webp')


def prodotti():
    chiedi = [(t('Per le aste', 'For mouldings'), t('Profilo, larghezza, finitura, metri o numero di barre, lunghezza che preferisci.', 'Profile, width, finish, metres or number of lengths, preferred length.')),
              (t('Per le cornici', 'For frames'), t('Misura dell’opera, eventuale passe-partout, spessore da contenere, quantità, vetro o specchio.', 'Artwork size, mat if any, depth to hold, quantity, glass or mirror.')),
              (t('Per tutti', 'For both'), t('Data in cui ti serve la merce, luogo di consegna, se vuoi prima un campione.', 'Date you need the goods, delivery address, whether you want a sample first.'))]
    return pagina(t('Prodotti: aste e cornici in legno', 'Products: wooden mouldings and frames'), t('Aste in legno da tagliare in laboratorio e cornici finite per quadri, stampe e specchi. Cosa scegliere e quali dati servono per un’offerta.', 'Wooden mouldings to cut in your workshop and finished frames for paintings, prints and mirrors. What to choose and which details we need for a quote.'),
        apre(t('Aste e cornici', 'Mouldings and frames'), t('Due modi di comprare la stessa cosa: l’asta intera, che tagli tu, o la cornice già montata.', 'Two ways to buy the same thing: the full length, which you cut, or the frame already assembled.')) + f'''
<section class="stretta" id="aste"><div class="w due"><figure class="a7">{s.img('aste', t('Aste di cornice di forme diverse, in bianco e nero', 'Mouldings of different shapes, in black and white'), '(max-width:1000px) 100vw, 56vw', 'r11')}</figure>
<div class="da8 sp"><h2>{t('Aste in legno', 'Wooden mouldings')}</h2><p class="guida">{t('Per corniciai, laboratori e distributori.', 'For framers, workshops and distributors.')}</p><p>{t('L’asta arriva intera, con la battuta già fresata per alloggiare vetro, opera e fondo. In laboratorio si taglia a 45 gradi, si incolla e si unisce agli angoli.', 'The moulding arrives in full lengths, with the rabbet already cut to hold glass, artwork and backing. In the workshop it is mitred at 45 degrees, glued and joined at the corners.')}</p>
<p>{t('Si sceglie in due passi: la sezione, che dà il carattere, e la finitura, che dà il colore.', 'You choose in two steps: the section, which gives character, and the finish, which gives colour.')}</p><div class="gruppo">{s.freccia('profili', t('Le sezioni', 'Sections'))}{s.freccia('finiture', t('Le finiture', 'Finishes'))}</div></div></div></section>
<section class="verde"><div class="w">{asteggio().replace('class="asteggio"', 'class="asteggio chiaro"')}</div></section>
<section id="cornici"><div class="w due"><div class="a5 sp"><h2>{t('Cornici finite', 'Finished frames')}</h2><p class="guida">{t('Per negozi, gallerie, alberghi e produttori.', 'For shops, galleries, hotels and manufacturers.')}</p><p>{t('La cornice è già tagliata, incollata e montata agli angoli. Basta inserire l’opera, il vetro o lo specchio e il fondo.', 'The frame is already cut, glued and joined at the corners. Just add the artwork, the glass or the mirror and the backing.')}</p>{s.freccia('componi', t('Prova misure e finiture', 'Try sizes and finishes'))}</div>
<figure class="da7">{s.img('divano', t('Due cornici con passe-partout, una nera e una in legno chiaro', 'Two frames with mats, one black and one in light wood'), '(max-width:1000px) 100vw, 48vw', 'r43')}</figure>
<figure class="a6">{s.img('parete', t('Parete con stampe in cornici nere sottili', 'Wall of prints in slim black frames'), '(max-width:1000px) 100vw, 48vw', 'r11')}</figure><div class="da7 sp"><h3>{t('Per stampe e fotografie', 'For prints and photographs')}</h3><p>{t('Bordo stretto e sezione piatta o a toro: la cornice segna il confine e lascia parlare l’immagine.', 'Slim edge, flat or half-round section: the frame marks the border and lets the image speak.')}</p><h3>{t('Per dipinti su tela', 'For paintings on canvas')}</h3><p>{t('Serve una battuta abbastanza profonda per il telaio. Gola e classica accompagnano lo sguardo verso il centro.', 'You need a rabbet deep enough for the stretcher. Scoop and ogee lead the eye towards the centre.')}</p><h3>{t('Per gli specchi', 'For mirrors')}</h3><p>{t('Conta la larghezza: l’asta porta un peso importante. Rovescio e cassetta danno presenza anche da lontano.', 'Width matters: the moulding carries real weight. Reverse and cassetta sections have presence even from a distance.')}</p></div></div></section>
<section class="piena">{s.img('specchio2', t('Specchio in cornice dorata sopra un camino, con fiori', 'Gilded mirror above a fireplace, with flowers'))}</section>
<section><div class="w"><div class="testata"><h2>{t('Cosa ci serve per un’offerta', 'What we need for a quote')}</h2><p>{t('Con questi dati la risposta arriva completa al primo colpo.', 'With these details you get a complete answer first time.')}</p></div><ul class="righe">{''.join(f'<li><div class="riga"><h3>{a}</h3><p>{b}</p></div></li>' for a, b in chiedi)}</ul></div></section>
''' + chiusura(t('Ti serve un campione?', 'Need a sample?'), t('Guardare un angolo dal vivo toglie ogni dubbio su colore e proporzioni. Chiedici quali sono disponibili.', 'Seeing a corner in person removes any doubt about colour and proportion. Ask us which are available.')), 'divano.webp')


USI = {
    'piatto': (('Una fascia dritta, senza inclinazione. La luce non trova appigli e la cornice sparisce dietro l’immagine.', 'A straight band with no slope. Light finds nothing to hold and the frame steps back behind the image.'), ('Stampe, fotografie, manifesti', 'Prints, photographs, posters'), 'nero'),
    'bisello': (('Scende verso l’opera con un taglio netto. Un lato resta in luce e l’altro in ombra: la profondità si legge subito.', 'It slopes down to the artwork in one clean cut. One side stays lit, the other in shade, so depth is clear at once.'), ('Acquerelli, tele piccole, passe-partout', 'Watercolours, small canvases, mats'), 'rovere'),
    'gola': (('Una curva cava che porta l’occhio dal bordo al centro. È la forma dei paesaggi e delle vedute.', 'A hollow curve that leads the eye from the edge to the centre. It is the shape of landscapes and views.'), ('Dipinti, paesaggi', 'Paintings, landscapes'), 'oro'),
    'toro': (('Mezzo cerchio pieno. La luce scivola in modo morbido e la cornice sembra più sottile di quello che è.', 'A full half circle. Light slides softly over it and the frame looks slimmer than it is.'), ('Stampe, disegni, ritratti', 'Prints, drawings, portraits'), 'noce'),
    'rovescio': (('Il punto più alto è vicino all’opera e il legno scende verso la parete. Spinge il quadro in avanti.', 'The highest point is next to the artwork and the wood falls away to the wall. It pushes the picture forward.'), ('Specchi, nature morte, pezzi unici', 'Mirrors, still lifes, single pieces'), 'argento'),
    'gradini': (('Tre salti regolari, ognuno con la sua ombra. Un disegno geometrico, vicino all’arredo contemporaneo.', 'Three regular steps, each with its own shadow. A geometric design, close to contemporary interiors.'), ('Grafica, architettura, specchi', 'Graphics, architecture, mirrors'), 'gesso'),
    'cassetta': (('Due bordi in rilievo e un fregio piano nel mezzo. È una forma storica italiana, nata per accogliere colore e decoro.', 'Two raised edges with a flat frieze between them. A historic Italian form, made to carry colour and decoration.'), ('Dipinti, ritratti, specchi importanti', 'Paintings, portraits, large mirrors'), 'verdeoro'),
    'classica': (('Cordone esterno, onda e filetto interno. La sezione più ricca, con molte luci anche in poco spazio.', 'Outer bead, wave and inner fillet. The richest section, with many highlights in little space.'), ('Quadri antichi, specchiere', 'Old master pictures, large mirrors'), 'oro'),
}


def profili():
    righe = ''
    for k, (_, w, _n) in PROFILI.items():
        (descr, usi, fin), h, i = USI[k], altezza(k), 0 if s.lang == 'it' else 1
        righe += f'''<article class="profilo" id="{k}"><div class="sp"><h2>{nome_profilo(k)}</h2><p>{descr[i]}</p><dl><dt>{t('Indicata per', 'Good for')}</dt><dd>{usi[i]}</dd></dl>{s.freccia('componi', t('Provala nel compositore', 'Try it in the composer'), f'?profilo={k}&amp;finitura={fin}')}</div>
<svg class="taglio" viewBox="-3 -46 80 58" role="img" aria-label="{t('Sezione', 'Section')} {nome_profilo(k)}: {t('larghezza', 'width')} {w} mm, {t('altezza', 'height')} {round(h)} mm"><path d="{sezione(k)}"/><line x1="0" x2="{w}" y1="4" y2="4"/><line x1="0" x2="0" y1="2" y2="6"/><line x1="{w}" x2="{w}" y1="2" y2="6"/><text x="{w / 2}" y="10" text-anchor="middle">{w} mm</text></svg>
<figure>{s.img('p-' + k, f'{t("Angolo di cornice", "Frame corner")}: {nome_profilo(k)}, {nome_finitura(fin)}', '(max-width:1000px) 50vw, 30vw')}</figure></article>'''
    return pagina(t('Profili: otto sezioni di base', 'Profiles: eight basic sections'), t('Piatto, bisello, gola, toro, rovescio, gradini, cassetta e classica: le sezioni delle cornici in legno disegnate in scala, con gli usi più adatti.', 'Flat, bevel, scoop, half round, reverse, stepped, cassetta and ogee: wooden frame sections drawn to scale, with their best uses.'),
        apre(t('Otto sezioni, otto modi di prendere la luce', 'Eight sections, eight ways to catch the light'), t('Sono le forme da cui nasce quasi ogni cornice. Le misure sono indicative: per larghezze e codici disponibili chiedi all’ufficio vendite.', 'These are the shapes behind almost every frame. Sizes are indicative: ask Orsi Cornici for available widths and codes.')) + f'''
<section class="stretta"><div class="w">{asteggio()}</div></section>
<section class="stretta"><div class="w">{righe}</div></section>
<section class="salvia"><div class="w due"><div class="a6 sp"><h2>{t('Hai un pezzo da rifare uguale?', 'Need to match an existing piece?')}</h2></div><div class="da8 sp"><p class="guida">{t('Taglia una fetta sottile dell’asta, appoggiala su un foglio e segui il contorno con la matita. Quel disegno, con larghezza e altezza in millimetri, dice più di qualsiasi foto.', 'Cut a thin slice of the moulding, lay it on paper and trace the outline in pencil. That drawing, with width and height in millimetres, says more than any photo.')}</p>{s.freccia('contatti', t('Mandaci i dati', 'Send us the details'))}</div></div></section>
''' + chiusura(t('Cerchi una sezione che qui non c’è?', 'Looking for a section you don’t see here?'), t('Chiedi il catalogo aggiornato o descrivici il profilo che hai in mente.', 'Ask for the current catalogue or describe the profile you have in mind.')), 'p-classica.webp')


PIALLACCI = ('ulivo', 'mogano', 'pioppo')
TESTI_FIN = {
    'verdeoro': ('Bordi in foglia e fregio dipinto. Il contrasto più ricco, nato per la sezione a cassetta.', 'Leaf on the edges, paint on the frieze. The richest contrast, made for the cassetta section.'),
    'oro': ('Calda, piena di riflessi. Con la luce radente si vedono le giunte tra una foglia e l’altra.', 'Warm and full of reflections. In raking light you can see the joints between leaves.'),
    'rovere': ('Vena in vista e tono chiaro. Sta bene con passe-partout bianchi e arredi nordici.', 'Visible grain in a light tone. It suits white mats and Nordic interiors.'),
    'noce': ('Bruno caldo, con la vena ancora leggibile. Per interni classici e studi.', 'Warm brown with the grain still showing. For classic interiors and studies.'),
    'ulivo': ('Vene scure e irregolari su fondo dorato. Ogni tratto è diverso, quindi la sezione può restare semplice.', 'Dark, irregular grain on a golden ground. Every stretch is different, so the section can stay simple.'),
    'mogano': ('Rosso bruno e vena sottile. Con libri, ottone e quadri dai toni scuri.', 'Red brown with a fine grain. With books, brass and dark-toned pictures.'),
    'pioppo': ('Chiarissimo e quasi senza disegno. Lascia tutto lo spazio a stampe e fotografie.', 'Very pale with almost no figure. It leaves all the room to prints and photographs.'),
    'argento': ('Più fredda dell’oro, più discreta. Con fotografie in bianco e nero e specchi.', 'Cooler and quieter than gold. For black and white photography and mirrors.'),
    'nero': ('Il bordo netto delle gallerie. Fa sembrare i bianchi più bianchi.', 'The crisp edge of galleries. It makes whites look whiter.'),
    'gesso': ('Quasi il colore della parete. La sezione si legge solo dalle ombre.', 'Almost the colour of the wall. You read the section through its shadows alone.'),
    'verde': ('Profondo e opaco. Per pareti chiare e quadri dai toni caldi.', 'Deep and matt. For light walls and warm-toned pictures.'),
    'salvia': ('Un verde grigio che non alza la voce. Con acquerelli, erbari e pareti calde.', 'A grey green that keeps its voice down. With watercolours, botanical prints and warm walls.'),
    'blu': ('Scuro ma meno severo del nero. Con incisioni, mappe e fotografie.', 'Dark, yet less severe than black. With engravings, maps and photographs.'),
    'cenere': ('Il grigio del legno lasciato all’aria. Con arredi in cemento, lino e ferro.', 'The grey of wood left outdoors. With concrete, linen and iron interiors.'),
    'bolo': ('La terra rossa che da secoli si stende sotto l’oro. Da sola è un colore pieno e antico.', 'The red clay that has sat beneath gold for centuries. On its own it is a full, ancient colour.'),
}


def finiture():
    i = 0 if s.lang == 'it' else 1
    voci = ''
    for k in TESTI_FIN:
        prof = 'cassetta' if k == 'verdeoro' else 'gola' if k in PIALLACCI else 'classica'
        voci += f'<li id="{k}">{s.img("f-" + k, t("Angolo di cornice", "Frame corner") + ": " + nome_finitura(k), '(max-width:760px) 50vw, 32vw')}<h3>{nome_finitura(k)}</h3><p>{TESTI_FIN[k][i]}</p>{s.freccia("componi", t("Provala", "Try it"), f"?profilo={prof}&amp;finitura={k}")}</li>'
    prove = [('liscia', 'bolo', 'no', ('Il colore copre tutto e segue la sagoma.', 'Colour covers everything and follows the profile.')), ('spazzolata', 'gesso', 'oro', ('Lo strato sotto riaffiora lungo la vena.', 'The layer below comes back along the grain.')),
             ('lucida', 'nero', 'argento', ('Una vernice che riflette la stanza.', 'A coat that reflects the room.')), ('vena', 'rovere', 'no', ('Il poro resta aperto e si sente con le dita.', 'The pores stay open and you can feel them.'))]
    effetti = ''.join(f'<li><a href="{s.link("componi", f"?profilo=classica&amp;finitura={c}&amp;effetto={k}&amp;filo={fi}")}">{s.img("e-" + k, "", "(max-width:760px) 50vw, 24vw")}<h3>{EFFETTI[k][i]}</h3><p>{x[i]} <span>{nome_finitura(c)}{", " + FILI[fi][i].lower() if fi != "no" else ""}</span></p></a></li>' for k, c, fi, x in prove)
    return pagina(t('Finiture: legno, piallacci, laccati, foglia', 'Finishes: wood, veneer, lacquer, leaf'), t('Legno naturale, piallacci, tinte, laccati e foglia: quindici famiglie di finitura per le cornici, con gli abbinamenti che funzionano.', 'Natural wood, veneers, stains, lacquers and leaf: fifteen finish families for frames, with the pairings that work.'),
        apre(t('La finitura decide la stanza', 'The finish decides the room'), t('Quindici famiglie per orientarsi. Le immagini sono disegnate al computer: per il colore esatto chiedi un campione.', 'Fifteen families to find your way. The images are computer drawn: ask for a sample to see the exact colour.')) + f'''
<section class="stretta"><div class="w"><h2 class="sr">{t('Le quindici finiture', 'The fifteen finishes')}</h2><ul class="finiture">{voci}</ul></div></section>
<section class="verde" id="effetti"><div class="w"><div class="testata"><h2>{t('Quattro effetti, sopra qualsiasi colore', 'Four effects, over any colour')}</h2><p>{t('L’effetto si decide dopo il colore, con spazzole, lucidature e strati. Tocca un’asta per provarla nel compositore.', 'The effect comes after the colour, with brushes, polishing and layers. Tap a moulding to try it in the composer.')}</p></div><ul class="effetti">{effetti}</ul></div></section>
<section class="salvia"><div class="w due"><div class="a5 sp"><h2>{t('Che cos’è il piallaccio', 'What veneer is')}</h2></div><div class="da7 sp"><p class="guida">{t('Un foglio sottile di legno vero, incollato sull’asta. Si vede e si tocca il legno pregiato, mentre sotto lavora un legno più stabile.', 'A thin sheet of real wood glued to the moulding. You see and touch the fine wood, while a more stable wood does the work underneath.')}</p><p>{t('Rende meglio sulle sezioni con superfici ampie e curve dolci: piatto, bisello, gola. Sugli spigoli stretti il foglio fatica a piegarsi, e conviene una tinta.', 'It works best on sections with broad surfaces and gentle curves: flat, bevel, scoop. On tight edges the sheet struggles to bend, and a stain is the better choice.')}</p>{s.freccia('componi', t('Prova l’ulivo su una gola', 'Try olive on a scoop'), '?profilo=gola&amp;finitura=ulivo')}</div></div></section>
<section class="piena">{s.video('venatura', t('Venatura del legno in primo piano', 'Wood grain in close-up'))}</section>
<section><div class="w due"><div class="a5 sp"><h2>{t('Tre regole che non tradiscono', 'Three rules that hold')}</h2></div>
<ol class="passi da7"><li><div><h3>{t('Guarda i toni del quadro, non quelli del divano', 'Match the picture, not the sofa')}</h3><p>{t('La cornice resta con l’opera. Riprendi un colore secondario dell’immagine, mai il più acceso.', 'The frame stays with the artwork. Pick up a secondary colour in the image, never the brightest.')}</p></div></li>
<li><div><h3>{t('Lucido poco, opaco tanto', 'A little gloss, plenty of matt')}</h3><p>{t('Le superfici lucide riflettono finestre e lampade. Su cornici larghe conviene un fondo opaco con un solo filetto brillante.', 'Glossy surfaces reflect windows and lamps. On wide frames choose a matt ground with a single bright line.')}</p></div></li>
<li><div><h3>{t('Sulla stessa parete, una cosa in comune', 'On one wall, one thing in common')}</h3><p>{t('Profili diversi con la stessa finitura, o finiture diverse sullo stesso profilo. Cambiare tutto insieme confonde.', 'Different profiles in one finish, or different finishes on one profile. Changing everything at once is confusing.')}</p></div></li></ol></div></section>
<section class="stretta"><div class="w due"><figure class="a6">{s.img('sagoma', t('Bordo sagomato e dorato di uno specchio su parete verde', 'Shaped gilded edge of a mirror on a green wall'), '(max-width:1000px) 100vw, 48vw', 'r34')}</figure><figure class="da7">{s.img('rovere', t('Cornice in legno chiaro su un piano bianco', 'Light wooden frame on a white surface'), '(max-width:1000px) 100vw, 48vw', 'r43')}</figure></div></section>
''' + chiusura(t('Il colore giusto si vede dal vivo', 'The right colour is seen in person'), t('Dicci quale finitura ti interessa e chiedi se c’è un campione da spedire.', 'Tell us which finish you like and ask whether a sample can be sent.')), 'f-oro.webp')


def campo(ident, etichetta, controllo, nota='', errore=False, classe=''):
    n = f'<small>{nota}</small>' if nota else ''
    e = f'<span class="errore" id="{ident}-e" role="alert"></span>' if errore else ''
    return f'<div class="campo {classe}"><label for="{ident}">{etichetta}</label>{n}{controllo}{e}</div>'


def numero(ident, etichetta, val, mn, mx, passo=1):
    return campo(ident, etichetta, f'<input type="number" inputmode="decimal" id="{ident}" name="{ident}" value="{val}" min="{mn}" max="{mx}" step="{passo}">')


def componi():
    prof = ''.join(f'<label><input class="sr" type="radio" name="profilo" value="{k}"{" checked" if k == "cassetta" else ""}><svg viewBox="{v[1] / 2 - 35} -39 70 40" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><path d="{sezione(k)}"/></svg>{nome_profilo(k)}</label>' for k, v in PROFILI.items())
    fin = ''.join(f'<label><input class="sr" type="radio" name="finitura" value="{k}"{" checked" if k == "verdeoro" else ""}>{s.img("f-" + k, "", "80px")}{nome_finitura(k)}</label>' for k in FINITURE)
    gettoni = lambda nome, voci, sel: ''.join(f'<label><input class="sr" type="radio" name="{nome}" value="{k}"{" checked" if k == sel else ""}><span>{v[0 if s.lang == "it" else 1]}</span></label>' for k, v in voci.items())
    pareti = [('#dfe5e1', t('Salvia', 'Sage')), ('#f4f3ef', t('Bianco', 'White')), ('#7d2c25', t('Rosso', 'Red')), ('#2f4a42', t('Verde', 'Green')), ('#3a3d40', t('Antracite', 'Charcoal'))]
    par = ''.join(f'<label title="{n}"><input class="sr" type="radio" name="parete" value="{c}"{" checked" if not i else ""}><span style="background:{c}"></span><b class="sr">{n}</b></label>' for i, (c, n) in enumerate(pareti))
    q = lambda n: f'{s.su}img/q-{n}.webp'
    return pagina(t('Componi la cornice', 'Frame composer'), t('Scegli sezione, colore, effetto e misura, carica la foto del tuo quadro e guarda la cornice. Metri, barre e taglio si calcolano da soli.', 'Choose section, colour, effect and size, upload a photo of your picture and see the frame. Metres, lengths and cuts are worked out for you.'),
        f'''<section class="apre"><div class="w"><h1>{t('Componi la cornice', 'Compose your frame')}</h1><p class="guida">{t('La cornice si ridisegna mentre scegli, con luci e ombre calcolate sulla sezione vera dell’asta.', 'The frame redraws as you choose, with light and shade worked out from the real section of the moulding.')}</p></div></section>
<section class="stretta"><form id="comp" class="w comp"><div class="scena"><div class="tela"><canvas id="tela" role="img"></canvas></div>
<div class="barra2"><fieldset class="pareti"><legend class="sr">{t('Colore della parete', 'Wall colour')}</legend>{par}</fieldset><span class="file"><input type="file" accept="image/*" id="foto" aria-label="{t('Carica la foto del tuo quadro', 'Upload a photo of your picture')}"><span class="lk">{t('Usa la tua foto', 'Use your photo')}</span></span></div></div>
<div class="comandi"><fieldset><legend>{t('Sezione', 'Section')}</legend><div class="prox">{prof}</div></fieldset>
<fieldset><legend>{t('Colore', 'Colour')}</legend><div class="finx">{fin}</div></fieldset>
<fieldset><legend>{t('Effetto', 'Effect')}</legend><canvas class="striscia vicino" id="vicino" aria-hidden="true"></canvas><div class="gettoni">{gettoni('effetto', EFFETTI, 'liscia')}</div></fieldset>
<fieldset><legend>{t('Filo vicino al quadro', 'Edge next to the picture')}</legend><div class="gettoni">{gettoni('filo', FILI, 'no')}</div></fieldset>
<fieldset><legend>{t('Opera', 'Artwork')}</legend><div class="misure">{numero('largo', t('Larghezza, cm', 'Width, cm'), 70, 10, 250, .1)}{numero('alto', t('Altezza, cm', 'Height, cm'), 50, 10, 250, .1)}{numero('passe', t('Passe-partout, cm', 'Mat, cm'), 0, 0, 20, .5)}</div>
<div class="gruppo" style="margin-top:14px;align-items:end"><div class="campo" style="flex:1"><label for="soggetto">{t('Cosa c’è dentro', 'What goes inside')}</label><select id="soggetto" name="soggetto"><option value="parco" data-src="{q('parco')}">{t('Dipinto', 'Painting')}</option><option value="natura" data-src="{q('natura')}">{t('Natura morta', 'Still life')}</option><option value="blu" data-src="{q('blu')}">{t('Stampa', 'Print')}</option><option value="specchio">{t('Specchio', 'Mirror')}</option><option value="tuo" hidden disabled>{t('La tua immagine', 'Your image')}</option></select></div><button type="button" class="bt b2" id="gira">{t('Gira', 'Rotate')}</button></div>
<p style="margin-top:12px;color:var(--testo2)">{t('L’immagine che carichi resta sul tuo dispositivo: non viene inviata a nessuno.', 'The image you upload stays on your device: it is not sent to anyone.')}</p></fieldset>
<fieldset><legend>{t('Fornitura', 'Supply')}</legend><div class="misure">{numero('quante', t('Numero di cornici', 'Number of frames'), 10, 1, 500)}{numero('barra', t('Lunghezza asta, m', 'Moulding length, m'), 3, 1, 6, .05)}{numero('scorta', t('Scorta, %', 'Spare, %'), 5, 0, 30)}</div></fieldset></div></form></section>
<section class="conto" aria-live="polite" id="conto"><div class="w"><dl><div><dt>{t('Ingombro esterno', 'Outer size')}</dt><dd id="r-fuori"></dd></div><div><dt>{t('Luce', 'Sight size')}</dt><dd id="r-luce"></dd></div><div><dt>{t('Asta necessaria', 'Moulding needed')}</dt><dd id="r-metri"></dd></div><div><dt>{t('Aste da ordinare', 'Lengths to order')}</dt><dd id="r-barre"></dd></div></dl>
<div class="taglio-barra"><p id="r-barra-t">{t('Come tagliare la prima barra, in centimetri', 'How to cut the first length, in centimetres')}</p><div id="r-barra" role="img"></div></div><div class="sotto"><p id="r-nota"></p><a class="bt" id="r-chiedi" href="{s.link('contatti')}">{t('Chiedi un’offerta per questa cornice', 'Ask for a quote on this frame')}</a></div></div></section>
<section><div class="w due"><div class="a6 sp"><h2>{t('Come leggere il risultato', 'How to read the result')}</h2></div><div class="da7 sp"><p>{t('L’ingombro esterno è lo spazio che la cornice occupa sulla parete. La luce è la parte dell’opera che resta visibile: qualche millimetro per lato finisce sotto la battuta.', 'The outer size is the space the frame takes on the wall. The sight size is the part of the artwork you still see: a few millimetres per side sit under the rabbet.')}</p><p>{t('Sezioni, colori e conteggi sono un’indicazione per orientarti. Misure, codici e lunghezze effettive si confermano con l’offerta.', 'Sections, colours and counts are a guide. Actual sizes, codes and lengths are confirmed with the quote.')}</p>{s.freccia('guida', t('Vai alla guida tecnica', 'Go to the technical guide'))}</div></div></section>''',
        'esempi.webp', f'<script src="{s.versione("cornice.js")}"></script>')


def professionisti():
    blocchi = [
        ('corniciai', t('Corniciai e laboratori', 'Framers and workshops'), 'angolo', t('Tagli tu, qui chiedi le aste.', 'You do the cutting, ask here for the mouldings.'),
         [t('Sezione e larghezza dell’asta', 'Section and width of the moulding'), t('Finitura, con un campione se vuoi essere sicuro', 'Finish, with a sample if you want to be sure'), t('Metri o numero di barre: il compositore li calcola', 'Metres or number of lengths: the composer works them out'), t('Altezza utile della battuta', 'Usable rabbet depth')]),
        ('distributori', t('Distributori di aste', 'Moulding distributors'), 'tavole2', t('Quantità, continuità, imballo.', 'Volume, continuity, packing.'),
         [t('Elenco di profili e finiture che ti servono', 'List of profiles and finishes you need'), t('Quantità per codice e frequenza degli ordini', 'Quantity per item and how often you order'), t('Come vuoi i pacchi e le etichette', 'How you want bundles and labels'), t('Paese di destinazione e resa', 'Destination country and Incoterm')]),
        ('arredo', t('Specchi e arredo', 'Mirrors and furniture'), 'specchio', t('La cornice diventa parte del mobile.', 'The frame becomes part of the furniture.'),
         [t('Peso e spessore dello specchio', 'Weight and thickness of the mirror'), t('Misure finite e tolleranze', 'Finished sizes and tolerances'), t('Colore di riferimento, meglio con un campione fisico', 'Reference colour, ideally a physical sample'), t('Pezzi per serie', 'Pieces per run')]),
        ('progetti', t('Alberghi, gallerie, catene', 'Hotels, galleries, retail'), 'quadreria', t('Molte cornici uguali, in date precise.', 'Many matching frames, on set dates.'),
         [t('Numero di cornici per misura', 'Number of frames per size'), t('Vetro, specchio o solo cornice', 'Glass, mirror or frame only'), t('Calendario di cantiere o di apertura', 'Site or opening schedule'), t('Consegna unica o per stanza', 'Single delivery or room by room')]),
    ]
    ordine = [(t('Mandi profilo e finitura', 'You send profile and finish'), t('Un pezzo di asta, un disegno o la scheda del compositore.', 'A piece of moulding, a drawing or the composer’s sheet.')), (t('Ricevi campione e prezzo', 'You get a sample and a price'), t('Il prezzo è al metro, sul campione che vedi.', 'The price is per metre, for the sample you see.')),
              (t('Approvi il campione', 'You approve the sample'), t('Tienine un pezzo: è il riferimento per i riordini.', 'Keep a piece: it is the reference for repeat orders.')), (t('Parte la linea', 'The line starts'), t('Con l’ordine arriva anche la data di partenza della merce.', 'With the order you also get the dispatch date.'))]
    corpo = ''
    for i, (k, tit, img, sotto, punti_) in enumerate(blocchi):
        foto = f'<figure class="{"a6" if i % 2 == 0 else "da7"} prima">{s.img(img, "", "(max-width:1000px) 100vw, 48vw", "r43")}</figure>'
        testo = f'<div class="{"da8" if i % 2 == 0 else "a5"} sp"><h2>{tit}</h2><p class="guida">{sotto}</p><h3>{t("Cosa scrivere nella richiesta", "What to put in your enquiry")}</h3><ul class="righe">{"".join(f"<li style='padding:14px 0'>{p}</li>" for p in punti_)}</ul></div>'
        corpo += f'<section{" class='stretta'" if i else ""} id="{k}"><div class="w due">{foto + testo if i % 2 == 0 else testo + foto}</div></section>'
    return pagina(t('Professionisti', 'Trade'), t('Aste e cornici in legno per corniciai, distributori, produttori di specchi e arredo, alberghi e gallerie. Quali dati servono per ogni tipo di richiesta.', 'Wooden mouldings and frames for framers, distributors, mirror and furniture makers, hotels and galleries. Which details each enquiry needs.'),
        apre(t('Per chi lavora con le cornici', 'For people who work with frames'), t('Quattro mestieri, quattro richieste diverse. Trova la tua e arriva alla telefonata con tutto in mano.', 'Four trades, four different enquiries. Find yours and come to the call with everything to hand.')) + f'<section class="piena">{s.video("parete", t("Due cornici nere su una parete chiara", "Two black frames on a light wall"))}</section>' + corpo + f'''
<section class="salvia"><div class="w due"><div class="a5 sp"><h2>{t('Il primo ordine, in quattro passi', 'Your first order, in four steps')}</h2><p>{t('Per una finitura su misura funziona così.', 'This is how a made-to-order finish works.')}</p></div><ol class="passi da7">{''.join(f"<li><div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in ordine)}</ol></div></section>'''
        + chiusura(t('Pronto a chiedere un’offerta?', 'Ready to ask for a quote?'), t('Il modulo mette in ordine i dati. Poi basta una telefonata.', 'The form puts your details in order. Then one call is enough.')), 'quadreria.webp')


def guida():
    schema = f'''<svg class="schema" viewBox="0 0 620 400" role="img" aria-label="{t('Sezione di una cornice con vetro, opera e fondo nella battuta', 'Section of a frame with glass, artwork and backing in the rabbet')}">
<g transform="translate(60 300) scale(5.6)"><path fill="#17352c" d="{sezione('classica')}"/><path fill="#9fc3c4" d="M61.6-10h34v1.6h-34z"/><path fill="#f3ead6" stroke="#8e2f23" stroke-width=".3" d="M61.6-8.2h34v2.4h-34z"/><path fill="#b08b5e" d="M61.6-5.6h34v3.4h-34z"/></g>
<g stroke="#8e2f23" stroke-width="1.5" fill="none"><path d="M60 330h381M60 322v16M441 322v16"/><path d="M402 366h39M402 358v16M441 358v16M402 304v50"/></g>
<text x="250" y="352" text-anchor="middle">{t('Larghezza dell’asta', 'Moulding width')}</text><text x="452" y="371">{t('Battuta', 'Rabbet')}</text>
<text x="606" y="316" text-anchor="end">{t('Vetro, opera, fondo', 'Glass, artwork, backing')}</text><text x="500" y="190">{t('Luce', 'Sight')}</text><path stroke="#8e2f23" stroke-width="1.5" fill="none" d="M441 172v52M441 185h48M481 179l8 6-8 6"/></svg>'''
    passi = [(t('Misura l’opera, non la vecchia cornice', 'Measure the artwork, not the old frame'), t('Prendi larghezza e altezza in tre punti e usa la misura più grande. Per una tela includi il telaio e segna anche lo spessore.', 'Take width and height in three places and use the largest figure. For a canvas include the stretcher and note its depth.')),
             (t('Aggiungi il passe-partout', 'Add the mat'), t('Con un margine di 6 cm per lato, una stampa di 30 × 40 cm diventa un pacchetto di 42 × 52 cm. È questa la misura da incorniciare.', 'With a 6 cm margin on each side, a 30 × 40 cm print becomes a 42 × 52 cm package. That is the size to frame.')),
             (t('Lascia aria nella battuta', 'Leave room in the rabbet'), t('Il legno si muove con l’umidità: circa 2 mm in totale su ogni dimensione evitano che spinga contro il vetro.', 'Wood moves with humidity: about 2 mm in total on each dimension stops it pressing against the glass.')),
             (t('Calcola i metri', 'Work out the metres'), t('Somma larghezza e altezza del pacchetto, raddoppia, poi aggiungi otto volte la larghezza dell’asta. Quel di più serve ai quattro angoli a 45 gradi.', 'Add the package width and height, double it, then add eight times the moulding width. The extra covers the four mitred corners.')),
             (t('Controlla le barre', 'Check the lengths'), t('I pezzi corti si ricavano dagli avanzi dei lunghi. Il compositore prova i tagli e ti dice quante aste ordinare.', 'Short pieces come from the offcuts of long ones. The composer tries the cuts and tells you how many lengths to order.'))]
    mis = [('20 × 30', 26), ('30 × 40', 26), ('40 × 50', 40), ('50 × 70', 40), ('70 × 100', 46), ('100 × 140', 60)]
    righe = ''
    for m, w in mis:
        a, b = (int(x) for x in m.split(' × '))
        metri = (2 * (a + b) * 10 + 8 * w) / 1000
        righe += f'<tr><td>{m} cm</td><td>{w} mm</td><td>{format(metri, ".2f").replace(".", "," if s.lang == "it" else ".")} m</td></tr>'
    faq = [(t('Che differenza c’è tra luce e ingombro?', 'What is the difference between sight size and outer size?'), t('La luce è l’apertura interna, cioè quello che si vede. L’ingombro è la misura da bordo a bordo, cioè lo spazio sulla parete. In mezzo c’è due volte la larghezza dell’asta.', 'Sight size is the inner opening, what you see. Outer size is edge to edge, the space on the wall. Between them is twice the moulding width.')),
           (t('Quanto deve essere profonda la battuta?', 'How deep should the rabbet be?'), t('Quanto la somma di vetro, passe-partout, opera e fondo, più lo spazio per i fermi. Per una tela su telaio servono spesso 20 mm o più: in alternativa la tela può sporgere sul retro.', 'As deep as glass, mat, artwork and backing together, plus room for the fixings. A stretched canvas often needs 20 mm or more; otherwise it can project at the back.')),
           (t('Quale larghezza scelgo?', 'Which width should I choose?'), t('Come punto di partenza prova da un decimo a un quindicesimo del lato corto dell’opera. Poi guarda l’anteprima: il gusto conta più della regola.', 'As a starting point try between a tenth and a fifteenth of the short side. Then look at the preview: taste matters more than the rule.')),
           (t('Come si pulisce una cornice in legno?', 'How do I clean a wooden frame?'), t('Con un pennello morbido e asciutto. Su foglia e laccati niente acqua, alcol o spray: possono sollevare la superficie.', 'With a soft, dry brush. No water, alcohol or sprays on leaf and lacquer: they can lift the surface.')),
           (t('Dove è meglio non appenderla?', 'Where should I avoid hanging it?'), t('Sopra termosifoni e camini, in bagno e al sole diretto. Caldo e umidità aprono gli angoli.', 'Above radiators and fireplaces, in bathrooms and in direct sun. Heat and humidity open the corners.'))]
    return pagina(t('Guida tecnica alla cornice', 'Technical guide to frames'), t('Battuta, luce, ingombro, passe-partout e calcolo dei metri: la guida per misurare e ordinare una cornice in legno senza errori.', 'Rabbet, sight size, outer size, mats and metres: a guide to measuring and ordering a wooden frame without mistakes.'),
        apre(t('Misurare, scegliere, ordinare', 'Measure, choose, order'), t('Cinque passaggi, uno schema e una tabella da tenere in laboratorio.', 'Five steps, one drawing and a table to keep in the workshop.')) + f'''
<section class="salvia"><div class="w due"><div class="a5 sp"><h2>{t('Com’è fatta', 'How it is made')}</h2><p>{t('La battuta è lo scalino sul retro che trattiene vetro, opera e fondo. Copre pochi millimetri per lato: la parte che resta visibile si chiama luce.', 'The rabbet is the step at the back that holds glass, artwork and backing. It covers a few millimetres per side: what stays visible is called the sight size.')}</p></div><div class="da7">{schema}</div></div></section>
<section><div class="w due"><div class="a5 sp alto"><h2>{t('Cinque passaggi', 'Five steps')}</h2><p class="guida">{t('In formula: 2 × (larghezza + altezza) + 8 × larghezza dell’asta.', 'As a formula: 2 × (width + height) + 8 × moulding width.')}</p>{s.bottone('componi', t('Fallo calcolare al compositore', 'Let the composer do it'))}</div><ol class="passi da7">{''.join(f"<li><div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in passi)}</ol></div></section>
<section class="stretta"><div class="w"><div class="testata"><h2>{t('Metri per i formati più usati', 'Metres for common sizes')}</h2><p>{t('Per una cornice, senza passe-partout e senza sfrido.', 'For one frame, with no mat and no offcut.')}</p></div><div class="scorri"><table class="tab"><thead><tr><th scope="col">{t('Formato', 'Size')}</th><th scope="col">{t('Asta', 'Moulding')}</th><th scope="col">{t('Metri', 'Metres')}</th></tr></thead><tbody>{righe}</tbody></table></div><button type="button" class="bt b2 nostampa" data-stampa style="margin-top:30px">{t('Stampa la guida', 'Print the guide')}</button></div></section>
<section class="piena">{s.img('museo', t('Sala di museo con pareti rosse e quadri in cornici dorate', 'Museum room with red walls and pictures in gilded frames'))}</section>
<section class="nostampa"><div class="w due"><h2 class="a5 alto">{t('Domande frequenti', 'Common questions')}</h2><div class="da7">{''.join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in faq)}</div></div></section>
''' + chiusura(t('Un dubbio sulle misure?', 'Unsure about sizes?'), t('Meglio una telefonata prima del taglio che un’asta da buttare dopo.', 'Better one call before cutting than a wasted length after.')), 'telai.webp')


def export():
    voci = [('4414', t('Cornici in legno per quadri, fotografie, specchi e oggetti simili', 'Wooden frames for paintings, photographs, mirrors or similar objects')), ('4409', t('Legno profilato lungo i bordi o le facce, comprese le aste per cornici', 'Wood continuously shaped along its edges or faces, including mouldings for frames'))]
    mm = [(20, 26), (32, 40), (46, 60), (68, 80)]
    conv = ''.join(f'<tr><td>{a} mm</td><td>{a / 25.4:.2f}″</td><td>{b} mm</td><td>{b / 25.4:.2f}″</td></tr>' for a, b in mm)
    if s.lang == 'it':
        conv = conv.replace('.', ',')
    doc = [(t('Imballo in legno', 'Wood packaging'), t('Pallet e casse devono essere trattati e marchiati secondo lo standard ISPM 15. Vale per Stati Uniti, Canada e molti altri Paesi.', 'Pallets and crates must be treated and stamped to the ISPM 15 standard. This applies to the United States, Canada and many other countries.')),
           (t('Dichiarazione Lacey Act', 'Lacey Act declaration'), t('Per gli Stati Uniti chi importa dichiara specie e origine del legno. Le voci 4409 e 4414 sono tra quelle comprese. Chiedi questi dati insieme all’offerta.', 'For the United States the importer declares the species and origin of the wood. Headings 4409 and 4414 are among those covered. Ask for these details with your quote.')),
           (t('Resa e trasporto', 'Incoterm and transport'), t('Via mare la merce parte da Livorno, La Spezia o Genova. Indica porto o indirizzo di arrivo, resa preferita e se hai già uno spedizioniere.', 'Sea freight leaves from Livorno, La Spezia or Genoa. State the port or delivery address, your preferred Incoterm and whether you already have a forwarder.')),
           (t('Pacchi ed etichette', 'Bundles and labels'), t('Lunghezza massima gestibile in magazzino, pezzi per pacco, lingua e codice sulle etichette.', 'Maximum length your warehouse can handle, pieces per bundle, language and item code on labels.'))]
    return pagina('Export', t('Aste e cornici in legno italiane per importatori e distributori: codici doganali, imballo ISPM 15, Lacey Act e conversioni.', 'Italian wooden mouldings and frames for importers and distributors: customs codes, ISPM 15 packing, Lacey Act and conversions.'),
        apre(t('Dalla Toscana al Nord America', 'From Tuscany to North America'), t('Le aste e le cornici di Orsi Cornici viaggiano verso gli Stati Uniti e il Canada. Ecco cosa preparare prima di una spedizione.', 'Orsi Cornici mouldings and frames travel to the United States and Canada. Here is what to prepare before a shipment.')) + f'''
<section class="piena">{s.video('museo', t('Grande dipinto in cornice dorata in una sala di museo', 'Large painting in a gilded frame in a museum room'))}</section>
<section><div class="w"><div class="testata"><h2>{t('Prima di spedire', 'Before shipping')}</h2><p>{t('Quattro punti da chiarire insieme all’offerta, così la merce non si ferma in dogana.', 'Four points to settle with the quote, so goods are not held at customs.')}</p></div><ul class="righe">{''.join(f'<li><div class="riga"><h3>{a}</h3><p>{b}</p></div></li>' for a, b in doc)}</ul></div></section>
<section class="stretta"><div class="w due"><div class="a6 sp alto"><h2>{t('Voci doganali', 'Customs headings')}</h2><table class="tab"><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in voci)}</tbody></table><p style="color:var(--testo2)">{t('Le prime quattro cifre sono comuni in tutto il mondo. Il codice completo dipende dal Paese e dal prodotto: lo conferma lo spedizioniere.', 'The first four digits are the same worldwide. The full code depends on country and product: your forwarder confirms it.')}</p></div>
<div class="da7 sp alto"><h2>{t('Millimetri e pollici', 'Millimetres and inches')}</h2><table class="tab"><tbody>{conv}</tbody></table><p style="color:var(--testo2)">{t('1 metro corrisponde a 3,28 piedi.', '1 metre equals 3.28 feet.')}</p></div></div></section>
<section class="stretta"><div class="w"><figure>{s.img('parete-oro', t('Parete di galleria con cinque dipinti in cornici dorate', 'Gallery wall with five paintings in gilded frames'), '100vw')}</figure></div></section>
''' + chiusura(t('Importi aste o cornici?', 'Do you import mouldings or frames?'), t('Raccontaci mercato, quantità e profili. Partiamo da un campione.', 'Tell us your market, volumes and profiles. We can start from a sample.')), 'parete-oro.webp')


def domande():
    voci = [(t('A quale azienda devo scrivere?', 'Which company should I write to?'), t('Per aste e cornici in legno chiama Orsi Cornici. Per verniciare o finire profili, o per copiare una finitura, scrivi a Frameco. Il modulo dei contatti ti indirizza da solo.', 'For wooden mouldings and frames call Orsi Cornici. To paint or finish profiles, or to match a finish, write to Frameco. The contact form points you the right way.')),
            (t('Vendete ai privati?', 'Do you sell to private customers?'), t('Frameco lavora solo con aziende del settore. Per una cornice singola conviene un corniciaio della tua zona.', 'Frameco only works with trade customers. For a single frame, a local framer is the better choice.')),
            (t('Posso far verniciare i miei profili?', 'Can my own profiles be painted?'), t('Sì. Manda a Frameco un pezzo grezzo: legno e sagoma decidono quali finiture vengono bene.', 'Yes. Send Frameco a raw piece: wood and shape decide which finishes work well.')),
            (t('C’è un ordine minimo?', 'Is there a minimum order?'), t('Dipende dalla finitura, perché ogni colore richiede di preparare la linea. Indica i metri nella richiesta.', 'It depends on the finish, since each colour means setting up the line. State the metres in your enquiry.')),
            (t('In quanto tempo arriva la merce?', 'How long does delivery take?'), t('La data arriva insieme al prezzo. Cambia con i metri, il numero di passaggi e l’asciugatura.', 'You get the date with the price. It changes with the metres, the number of steps and drying time.')),
            (t('Come faccio a essere sicuro del colore?', 'How can I be sure of the colour?'), t('Chiedi un campione. I disegni del compositore aiutano a scegliere, ma il colore vero si giudica solo sul legno.', 'Ask for a sample. The composer’s drawings help you choose, but the real colour can only be judged on wood.')),
            (t('Quanti metri devo ordinare?', 'How many metres should I order?'), t('Il compositore taglia i lati sulle barre intere e aggiunge la scorta che decidi. Il 5% è un valore prudente.', 'The composer cuts the sides from whole lengths and adds the spare you choose. 5% is a cautious value.')),
            (t('Spedite all’estero?', 'Do you ship abroad?'), t('Sì. Nella pagina Export trovi codici doganali, imballo e documenti da preparare. Indica sempre paese e città di consegna.', 'Yes. The Export page lists customs headings, packing and documents to prepare. Always state the country and city of delivery.'))]
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in voci]}
    return pagina(t('Domande prima di ordinare', 'Questions before ordering'), t('Ordini minimi, tempi, campioni, metri, spedizioni all’estero e a quale azienda scrivere: le risposte prima di ordinare aste e cornici.', 'Minimum orders, lead times, samples, metres, shipping abroad and which company to write to: answers before ordering mouldings and frames.'),
        apre(t('Prima di ordinare', 'Before you order'), t('Otto risposte brevi. Se manca la tua domanda, una telefonata basta.', 'Eight short answers. If your question is missing, one call is enough.')) + f'''
<section class="stretta"><div class="w due"><figure class="a5 alto">{s.img('teste', t('Teste di aste color noce', 'Ends of walnut mouldings'), '(max-width:1000px) 100vw, 40vw', 'r11')}</figure><div class="da7 alto">{''.join(f"<details{' open' if not i else ''}><summary>{a}</summary><p>{b}</p></details>" for i, (a, b) in enumerate(voci))}</div></div></section>
''' + chiusura(t('Manca la tua domanda?', 'Is your question missing?'), t('Chiama l’azienda che ti serve o prepara la richiesta.', 'Call the company you need or prepare your enquiry.')), 'teste.webp', dati=ld)


def contatti():
    sel = lambda voci: ''.join(f'<option>{v}</option>' for v in voci)
    form = f'''<form class="modulo" data-oggetto="{t('Richiesta dal sito', 'Enquiry from the website')}" data-pronto="{t('Il testo è pronto. Copialo o tienilo davanti quando chiami Orsi Cornici allo 0571 668635.', 'Your text is ready. Copy it, or keep it in front of you when you call Orsi Cornici on +39 0571 668635.')}">
{campo('per', t('A chi scrivi', 'Who you are writing to'), f'<select id="per" name="per" data-destinatario><option value="orsi">{t("Orsi Cornici: aste e cornici", "Orsi Cornici: mouldings and frames")}</option><option value="frameco" data-mail="{F_MAIL}">{t("Frameco: verniciatura e finitura", "Frameco: painting and finishing")}</option></select>')}
{campo('tipo', t('Cosa ti serve', 'What you need'), f'<select id="tipo" name="tipo">{sel([t("Un’offerta", "A quote"), t("Un campione", "A sample"), t("Copiare una finitura che ho già", "Matching a finish I already have"), t("Verniciare i miei profili", "Painting my own profiles"), t("Una visita", "A visit"), t("Altro", "Something else")])}</select>')}
{campo('chi', t('Lavori come', 'You are a'), f'<select id="chi" name="chi">{sel([t("Corniciaio o laboratorio", "Framer or workshop"), t("Distributore o importatore", "Distributor or importer"), t("Produttore di specchi o arredo", "Mirror or furniture maker"), t("Albergo, galleria o negozio", "Hotel, gallery or shop"), t("Privato", "Private customer")])}</select>')}
{campo('nome', t('Nome e azienda', 'Name and company'), '<input type="text" id="nome" name="nome" autocomplete="name" required>', errore=True)}
{campo('recapito', t('Telefono o email', 'Phone or email'), '<input type="text" id="recapito" name="recapito" required>', errore=True, classe='tutto')}
{campo('messaggio', t('Richiesta', 'Enquiry'), f'<textarea id="messaggio" name="messaggio" required></textarea>', t('Profilo, finitura, misure, quantità, data e luogo di consegna.', 'Profile, finish, sizes, quantity, delivery date and place.'), True, 'tutto')}
<div class="tutto"><button type="submit" class="bt">{t('Prepara il testo', 'Prepare the text')}</button></div><div class="esito"></div></form>'''
    scheda = lambda nome, cosa, righe: f'<div><h2>{nome}</h2><p>{cosa}</p><dl class="sede">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in righe) + '</dl></div>'
    o = scheda('Orsi Cornici', t('Aste e cornici in legno', 'Wooden mouldings and frames'), [(t('Telefono', 'Phone'), f'<a class="tel" href="tel:{TEL_L}">{t(TEL, "+39 " + TEL)}</a>'), (t('Sede', 'Address'), f'Via Torino 2<br>50052 Certaldo (FI){t("", ", Italy")}<br><a class="lk" href="{MAPPA}" rel="noopener">{t("Apri la mappa", "Open the map")}{FRECCIA}</a>'), ('Fax', '+39 0571 663585')])
    f = scheda('Frameco', t('Verniciatura e finitura di aste', 'Painting and finishing of mouldings'), [(t('Telefono', 'Phone'), f'<a class="tel" href="tel:{F_TEL_L}">{t(F_TEL, "+39 " + F_TEL)}</a>'), (t('Stabilimento', 'Plant'), f'Via Milano 24<br>50052 Certaldo (FI){t("", ", Italy")}<br><a class="lk" href="{F_MAPPA}" rel="noopener">{t("Apri la mappa", "Open the map")}{FRECCIA}</a>'), ('Email', f'<a href="mailto:{F_MAIL}">{F_MAIL}</a>'), (t('Orari', 'Hours'), t('Dal lunedì al venerdì, 9-17', 'Monday to Friday, 9 am to 5 pm'))])
    return pagina(t('Contatti', 'Contacts'), t('Orsi Cornici, Via Torino 2, telefono 0571 668635. Frameco, Via Milano 24, telefono 335 610820. Certaldo (FI). Prepara qui la tua richiesta.', 'Orsi Cornici, Via Torino 2, phone +39 0571 668635. Frameco, Via Milano 24, phone +39 335 610820. Certaldo, Italy. Prepare your enquiry here.'),
        apre(t('Parliamone', 'Let’s talk'), t('Due aziende, due numeri. Se non sai quale chiamare, parti dal modulo.', 'Two companies, two numbers. If you are not sure which one to call, start from the form.')) + f'''
<section class="stretta" id="dove"><div class="w coppia sedi">{o}{f}</div></section>
<section class="salvia" id="richiesta"><div class="w due"><div class="a5 sp alto"><h2>{t('Prepara la richiesta', 'Prepare your enquiry')}</h2><p>{t('Per Frameco si apre un’email già scritta. Per Orsi Cornici ottieni un testo ordinato da copiare o da leggere al telefono. Se arrivi dal compositore, misure e quantità ci sono già.', 'For Frameco an email opens, already written. For Orsi Cornici you get a tidy text to copy or read out on the phone. If you come from the composer, sizes and quantities are already there.')}</p></div><div class="da7">{form}</div></div></section>
<section class="piena">{s.img('aerea', t('Lo stabilimento Frameco visto dall’alto, tra vigne e olivi', 'The Frameco plant from above, among vines and olive trees'))}</section>''',
        'sede.webp', f'<script>window.CorniceN={json.dumps(nomi(), ensure_ascii=False)}</script>')


def note():
    voci = [(t('Foto e filmati Frameco', 'Frameco photos and clips'), t('Le foto dello stabilimento e delle aste, e i filmati di levigatura, verniciatura in linea, spazzolatura e asciugatura, sono di Frameco.', 'The photos of the plant and mouldings, and the clips of sanding, line painting, brushing and drying, belong to Frameco.')),
            (t('Immagini di repertorio', 'Stock images'), t('Gallerie, musei, interni, il taglio dei listelli, tavole di legno e primi piani di cornici vengono da Pexels, con licenza gratuita anche per uso commerciale. Non mostrano prodotti di Orsi Cornici.', 'Galleries, museums, interiors, the cutting of wood strips, wooden boards and close-ups of frames come from Pexels, under a licence that is free for commercial use too. They do not show Orsi Cornici products.')),
            (t('Disegni di profili e finiture', 'Drawings of profiles and finishes'), t('Sezioni, angoli e aste sono disegnati dal sito a partire da otto forme di base. Danno un’idea, non sostituiscono il campione.', 'Sections, corners and mouldings are drawn by the website from eight basic shapes. They give an idea and do not replace a sample.')),
            (t('Quadri nel compositore', 'Pictures in the composer'), t('Il dipinto di esempio è un’opera antica di pubblico dominio.', 'The sample painting is an old work in the public domain.'))]
    return pagina(s.etichetta('note'), t('Quali foto e filmati sono delle aziende, quali sono di repertorio e come sono disegnati profili e finiture.', 'Which photos and clips belong to the companies, which are stock, and how profiles and finishes are drawn.'),
        apre(s.etichetta('note'), t('Che cosa è vero, che cosa è di esempio.', 'What is real and what is an example.')) + '<section class="stretta"><div class="w"><div class="prosa">' + ''.join(f'<h2>{a}</h2><p>{b}</p>' for a, b in voci) + '</div></div></section>')


def privacy():
    return pagina('Privacy', t('Informazioni sul trattamento dei dati nel sito di Orsi Cornici e Frameco.', 'How data is handled on the Orsi Cornici and Frameco website.'),
        apre('Privacy', t('Questo sito raccoglie il minimo indispensabile.', 'This site collects as little as possible.')) + f'''<section class="stretta"><div class="w"><div class="prosa">
<p>{t('Il sito non usa cookie di profilazione né strumenti di statistica. Il modulo dei contatti prepara un testo dentro il tuo browser e non lo invia a nessun server. Se scrivi a Frameco, il testo passa al tuo programma di posta.', 'The site uses no profiling cookies and no analytics tools. The contact form prepares a text inside your browser and does not send it to any server. If you write to Frameco, the text goes to your email program.')}</p>
<h2>{t('Immagini caricate', 'Uploaded images')}</h2><p>{t('La foto che scegli nel compositore resta sul tuo dispositivo e sparisce quando chiudi la pagina.', 'The photo you choose in the composer stays on your device and is gone when you close the page.')}</p>
<h2>{t('Servizi esterni', 'External services')}</h2><p>{t('I caratteri tipografici arrivano da Google Fonts, che riceve l’indirizzo IP di chi visita la pagina. La mappa si apre su Google Maps solo se premi il collegamento.', 'Typefaces are loaded from Google Fonts, which receives the visitor’s IP address. The map opens on Google Maps only if you follow the link.')}</p>
<h2>{t('Titolare', 'Data controller')}</h2><p>{t('Ogni azienda tratta i dati delle richieste che riceve.', 'Each company handles the data of the enquiries it receives.')}</p><p>Orsi Cornici S.r.l., Via Torino 2, 50052 Certaldo (FI){t('', ', Italy')}. {t('Telefono', 'Phone')} +39 {TEL}.</p><p>Frameco S.r.l., Via Milano 24, 50052 Certaldo (FI){t('', ', Italy')}. Email {F_MAIL}.</p>
<p>{t('Il testo completo dell’informativa sarà pubblicato dalle società prima della messa in linea definitiva.', 'The companies will publish the full privacy notice before the final launch.')}</p></div></div></section>''')


def nomi():
    return {l: {**{k: v[2][i] for k, v in PROFILI.items()}, **{k: v['nome'][i] for k, v in FINITURE.items()}, **{'e-' + k: v[i] for k, v in EFFETTI.items()}, **{'f-' + k: v[i] for k, v in FILI.items()}} for i, l in enumerate(('it', 'en'))}


def file_del_sito():
    (DIR / 'stile.css').write_text((QUI / 'comune.css').read_text() + '\n' + (QUI / 'orsi_frameco.css').read_text())
    (DIR / 'sito.js').write_text((QUI / 'comune.js').read_text() + (QUI / 'orsi_frameco.js').read_text())
    P = {k: {'w': v[1], 'z': punti(k)} for k, v in PROFILI.items()}
    F = {k: {a: b for a, b in v.items() if a != 'nome'} for k, v in FINITURE.items()}
    c = lambda o: json.dumps(o, separators=(',', ':'), ensure_ascii=False)
    (DIR / 'cornice.js').write_text((QUI / 'cornice.js').read_text() + f'Cornice.P={c(P)};\nCornice.F={c(F)};\nCornice.N={c(nomi())};\n')


# ------------------------------------------------------------------ rimandi dai due siti separati
VECCHI = {
    'orsi-cornici': {'': 'home', 'azienda': 'aziende', 'prodotti': 'prodotti', 'profili': 'profili', 'finiture': 'finiture', 'componi-la-cornice': 'componi', 'professionisti': 'professionisti', 'guida-tecnica': 'guida', 'export': 'export', 'contatti': 'contatti', 'privacy': 'privacy',
                     'en': 'home', 'en/company': 'aziende', 'en/products': 'prodotti', 'en/profiles': 'profili', 'en/finishes': 'finiture', 'en/frame-composer': 'componi', 'en/trade': 'professionisti', 'en/technical-guide': 'guida', 'en/export': 'export', 'en/contacts': 'contatti', 'en/privacy': 'privacy'},
    'frameco': {'': 'home', 'azienda': 'aziende#frameco', 'lavorazione': 'lavorazione', 'finiture': 'finiture', 'clienti': 'professionisti', 'qualita': 'qualita', 'metri': 'componi', 'campioni': 'contatti?a=frameco#richiesta', 'domande': 'domande', 'contatti': 'contatti', 'privacy': 'privacy', 'note': 'note',
                'en': 'home', 'en/company': 'aziende#frameco', 'en/process': 'lavorazione', 'en/finishes': 'finiture', 'en/customers': 'professionisti', 'en/quality': 'qualita', 'en/metres': 'componi', 'en/samples': 'contatti?a=frameco#richiesta', 'en/questions': 'domande', 'en/contact': 'contatti', 'en/privacy': 'privacy', 'en/notes': 'note'},
}


def rimandi():
    """I vecchi indirizzi portano alla pagina corrispondente del sito unico."""
    for vecchio, pagine in VECCHI.items():
        for da, a in pagine.items():
            lang = 'en' if da.split('/')[0] == 'en' else 'it'
            chiave = a.split('#')[0].split('?')[0]
            su = '../' * (1 + len([x for x in da.split('/') if x]))
            meta = f'{su}{DIR.name}/{s.percorso(chiave, lang)}{a[len(chiave):]}'
            testo = ('Questa pagina è ora nel sito di Orsi Cornici e Frameco', 'This page is now on the Orsi Cornici and Frameco website')[lang == 'en']
            f = RADICE / vecchio / da / 'index.html'
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n<title>{testo}</title>\n<meta http-equiv="refresh" content="0; url={meta}">\n</head>\n<body><p><a href="{meta}">{testo}</a></p></body>\n</html>\n', encoding='utf-8')
    print('rimandi:', sum(map(len, VECCHI.values())))


if __name__ == '__main__':
    file_del_sito()
    s.genera(globals())
    rimandi()
