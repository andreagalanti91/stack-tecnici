"""Sito Frameco, italiano e inglese. Uso: python3 _generatore/istituzionali/frameco.py"""
import json
from pezzi_italnoleggi_frameco import *

MAIL, TEL, TELH = 'filippo@frameco.it', '+39 335 610820', '+39335610820'
VIA, CITTA = 'Via Milano 24', '50052 Certaldo (FI)'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Frameco+Via+Milano+24+Certaldo'
L = 'it'

# chiave: (percorso it, percorso en, nome it, nome en)
PAG = {'home': ('', 'en/', 'Home', 'Home'),
       'azienda': ('azienda/', 'en/company/', 'Azienda', 'Company'),
       'lavorazione': ('lavorazione/', 'en/process/', 'Lavorazione', 'Process'),
       'finiture': ('finiture/', 'en/finishes/', 'Finiture', 'Finishes'),
       'clienti': ('clienti/', 'en/customers/', 'Per chi lavoriamo', 'Who we work for'),
       'qualita': ('qualita/', 'en/quality/', 'Qualità', 'Quality'),
       'metri': ('metri/', 'en/metres/', 'Calcolo dei metri', 'Metre calculator'),
       'campioni': ('campioni/', 'en/samples/', 'Campioni', 'Samples'),
       'domande': ('domande/', 'en/questions/', 'Domande', 'Questions'),
       'contatti': ('contatti/', 'en/contact/', 'Contatti', 'Contact'),
       'privacy': ('privacy/', 'en/privacy/', 'Privacy', 'Privacy'),
       'note': ('note/', 'en/notes/', 'Note su foto e video', 'Photo and video notes')}


def T(it, en):
    return it if L == 'it' else en


def P(k):
    return '@/' + PAG[k][0 if L == 'it' else 1]


def N(k):
    return PAG[k][2 if L == 'it' else 3]


class Frameco(SitoLingue):
    def testata(self, attiva):
        def a(k):
            return f'<li><a href="{P(k)}"{" aria-current=page" if attiva == k else ""}>{T("Clienti", "Customers") if k == "clienti" else N(k)}</a></li>'
        l2, p2 = self.altra
        return (f'<header class="nav"><div class="nav-in"><a class="logo" href="{P("home")}"><img src="@/img/logo_b.svg" width="310" height="81" alt="Frameco, {T("pagina iniziale", "home page")}"></a>'
                f'<nav id="menu" aria-label="{T("Principale", "Main")}"><ul>{"".join(a(k) for k in ("lavorazione", "finiture", "metri", "clienti", "qualita", "azienda", "contatti"))}</ul></nav>'
                f'<a class="lingua" href="@/{p2}" lang="{l2}" hreflang="{l2}" aria-label="{"Read in English" if l2 == "en" else "Leggi in italiano"}">{l2.upper()}</a>'
                f'<a class="btn nav-c" href="{P("campioni")}">{T("Chiedi un campione", "Ask for a sample")}</a>'
                f'<button class="nav-apri" type="button" aria-expanded="false" aria-controls="menu" aria-label="{T("Apri il menu", "Open the menu")}"><i></i><i></i></button></div></header>')

    def piede(self):
        def li(*k):
            return '<ul>' + ''.join(f'<li><a href="{P(x)}">{N(x)}</a></li>' for x in k) + '</ul>'
        return ('<footer class="piede"><div class="in"><img class="p-logo" src="@/img/logo_w.svg" width="310" height="81" alt="Frameco">'
                f'<div class="p-c"><address>Frameco srl<br>{VIA}<br>{CITTA}, {T("Italia", "Italy")}</address><p><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a><br>{T("Lunedì-venerdì, 9-17", "Monday to Friday, 9 am to 5 pm")}</p>'
                f'{li("lavorazione", "finiture", "campioni", "metri")}{li("clienti", "qualita", "azienda", "domande", "contatti")}</div>'
                f'<p class="p-f"><span>Frameco srl, {T("P. IVA", "VAT")} 06470200483</span><a href="{P("privacy")}">Privacy</a><a href="{P("note")}">{N("note")}</a></p></div></footer>')

    def pag(self, k, titolo, descr, corpo, ld=None, prima=''):
        mio, altro = (0, 1) if L == 'it' else (1, 0)
        if L == 'en':
            for a, b in ((' <span class="fac">facoltativo</span>', ' <span class="fac">optional</span>'), ("Ho letto l'<a href", 'I have read the <a href'), ('">informativa privacy</a>', '">privacy notice</a>'),
                         ('aria-label="Metti in pausa il video"', 'aria-label="Pause the video"'), ('aria-label="Percorso"', 'aria-label="Breadcrumb"')):
                corpo = corpo.replace(a, b)
        self.pagina(PAG[k][mio], titolo, descr, corpo, k, ld, 'p-' + k, L, ('en' if L == 'it' else 'it', PAG[k][altro]), prima)


S = Frameco('frameco', 'Frameco', '#231712', "<path d='M17 14h31v9H27v10h16v9H27v12H17z' fill='#f2b21b'/>", 'family=Albert+Sans:wght@400;500;700&family=Antonio:wght@500;600',
            {'@type': 'LocalBusiness', 'name': 'Frameco srl', 'telephone': TELH, 'email': MAIL, 'vatID': 'IT06470200483', 'openingHours': 'Mo-Fr 09:00-17:00',
             'address': {'@type': 'PostalAddress', 'streetAddress': VIA, 'addressLocality': 'Certaldo', 'addressRegion': 'FI', 'postalCode': '50052', 'addressCountry': 'IT'},
             'geo': {'@type': 'GeoCoordinates', 'latitude': 43.53402, 'longitude': 11.062256}})
I = lambda *a, **k: img(S, *a, **k)

# Finiture della scheda: colore, colore che riaffiora, venatura, metallo
FIN = {'naturale': ('Legno naturale', 'Natural wood', '#d8b27e', '#b98b55', 1.1, 0), 'noce': ('Noce scuro', 'Dark walnut', '#4a2c1e', '#8a5a3a', .9, 0), 'mogano': ('Mogano', 'Mahogany', '#7a3420', '#4c1c10', .8, 0),
       'bianco': ('Bianco', 'White', '#e9e7e1', '#a98f63', .3, 0), 'cenere': ('Grigio cenere', 'Ash grey', '#9b9992', '#5e5a53', .6, 0), 'nero': ('Nero', 'Black', '#262322', '#80766a', .4, 0),
       'blu': ('Blu notte', 'Midnight blue', '#22324a', '#9aa7b5', .35, 0), 'verde': ('Verde salvia', 'Sage green', '#7f8f79', '#d9d3c0', .35, 0),
       'argento': ('Argento', 'Silver', '#b9bcbe', '#77706a', .3, 1), 'oro': ('Oro', 'Gold', '#c0953f', '#6e3a22', .3, 1)}
SAG = {'bombata': ('Bombata', 'Rounded'), 'gola': ('Gola', 'Scoop'), 'piatta': ('Piatta', 'Flat'), 'cassetta': ('Cassetta', 'Cassetta')}
EFF = {'liscia': ('Liscia', 'Smooth'), 'spazzolata': ('Spazzolata', 'Brushed'), 'lucida': ('Lucida', 'Glossy'), 'vena': ('Vena a vista', 'Visible grain')}
FILI = {'no': ('Senza filo', 'No sight edge'), 'oro': ('Filo oro', 'Gold sight edge'), 'argento': ('Filo argento', 'Silver sight edge'), 'nero': ('Filo nero', 'Black sight edge')}
RACK = [('bombata', 'bianco', 'spazzolata', 'oro'), ('gola', 'noce', 'liscia', 'no'), ('cassetta', 'nero', 'lucida', 'argento'), ('piatta', 'naturale', 'vena', 'no'), ('gola', 'oro', 'liscia', 'nero'), ('cassetta', 'verde', 'spazzolata', 'no'),
        ('bombata', 'mogano', 'lucida', 'oro'), ('piatta', 'cenere', 'spazzolata', 'no'), ('cassetta', 'argento', 'spazzolata', 'nero'), ('gola', 'blu', 'liscia', 'argento')]
EF_O = {'liscia': {}, 'spazzolata': {'spazzola': 1}, 'lucida': {'lucido': 1, 'vena': .15}, 'vena': {'vena': 1.5}}
FILO_C = {'no': '', 'oro': '#c39a4a', 'argento': '#c3c5c6', 'nero': '#1c1a19'}


def opz(s, f, ef, fi, seme=1):
    x = FIN[f]
    return {**dict(sagoma=s, base=x[2], sotto=x[3], vena=x[4], metallo=x[5], lucido=.55 if x[5] else .12, filo='' if s == 'piatta' else FILO_C[fi], seme=seme), **EF_O[ef]}


def tela(o, classe='asta'):
    return f'<canvas class="{classe}" data-o="{e(json.dumps(o))}" aria-hidden="true"></canvas>'


def nome_fin(s, f, ef, fi):
    i = 0 if L == 'it' else 1
    return SAG[s][i], FIN[f][i], EFF[ef][i], '' if fi == 'no' else FILI[fi][i]


def rack(voci):
    r = ''
    for n, (s, f, ef, fi) in enumerate(voci):
        a = nome_fin(s, f, ef, fi)
        r += (f'<li><a href="{P("finiture")}?sagoma={s}&amp;finitura={f}&amp;effetto={ef}&amp;filo={fi}#studio">{tela(opz(s, f, ef, fi, n + 2))}<span><b>{a[1]}, {a[2].lower()}</b><small>{T("Sagoma", "Profile")} {a[0].lower()}{", " + a[3].lower() if a[3] else ""}</small></span></a></li>')
    return f'<ul class="rack">{r}</ul>'


FASI = [('Legno grezzo', 'Raw wood', dict(sagoma='bombata', base='#dcb988', sotto='#b98b55', vena=1.5, seme=5)),
        ('Levigatura', 'Sanding', dict(sagoma='bombata', base='#e3c496', sotto='', vena=.8, seme=5)),
        ('Fondo', 'Primer', dict(sagoma='bombata', base='#8d6a48', sotto='', vena=.35, seme=5)),
        ('Colore', 'Colour', dict(sagoma='bombata', base='#e7e4dd', sotto='', vena=.12, seme=5)),
        ('Spazzolatura', 'Brushing', dict(sagoma='bombata', base='#e7e4dd', sotto='#94774c', vena=.3, spazzola=1.1, seme=5)),
        ('Filo e protezione', 'Sight edge and topcoat', dict(sagoma='bombata', base='#e7e4dd', sotto='#94774c', vena=.3, spazzola=1.1, filo='#b88d3e', lucido=.4, seme=5))]


def linea():
    li = ''.join(f'<li>{T(a, b)}</li>' for a, b, _ in FASI)
    return (f'<div class="linea" tabindex="0" role="region" aria-label="{T("Le fasi della linea", "Stages of the line")}"><canvas data-fasi="{e(json.dumps([o for _, _, o in FASI]))}" role="img" aria-label="{T("Un\'asta scorre lungo la linea: da legno grezzo diventa bianca, spazzolata e con il filo oro", "A moulding runs along the line: from raw wood it becomes white, brushed and gold edged")}"></canvas><ol>{li}</ol></div>')


def testa(k, h1, intro):
    return f'<div class="testa"><div class="in">{briciole(("Home", PAG["home"][0 if L == "it" else 1]), (N(k), None))}<h1>{h1}</h1><p class="intro">{intro}</p></div></div>'


def mod(oggetto, campi, invio):
    return modulo(MAIL, oggetto, campi, invio, P('privacy'))


def invito(t=None, p=None):
    return (f'<section class="invito"><div class="in"><h2>{t or T("Mandaci la tua asta", "Send us your moulding")}</h2><div><p>{p or T("Spediscici un pezzo di profilo grezzo o la foto di una finitura. Ti rispondiamo con un campione e un prezzo al metro.", "Send a piece of raw profile or a photo of a finish. We reply with a sample and a price per metre.")}</p>'
            f'<p class="azioni"><a class="btn scuro" href="{P("campioni")}">{T("Chiedi un campione", "Ask for a sample")}</a><a class="btn vuoto" href="tel:{TELH}">{T("Chiama", "Call")} {TEL}</a></p></div></div></section>')


def pagine():
    # ---- home
    b = (f'<section class="eroe">{I("aste.webp", T("Aste bianche spazzolate con il filo oro, viste di testa", "Brushed white mouldings with a gold edge, seen end on"), pigra=False)}<div class="in"><h1>{T("<span>La finitura</span> <span>fa la cornice</span>", "<span>The finish</span> <span>makes the frame</span>")}</h1>'
         f'<p>{T("Verniciamo e finiamo aste in legno per chi produce e vende cornici. Sette linee e artigiani specializzati, a Certaldo dagli anni Settanta.", "We paint and finish wooden mouldings for frame makers and distributors. Seven lines and skilled craftspeople, in Certaldo, Tuscany, since the 1970s.")}</p>'
         f'<p class="azioni"><a class="btn" href="{P("campioni")}">{T("Chiedi un campione", "Ask for a sample")}</a><a class="btn chiaro" href="{P("finiture")}">{T("Vedi le finiture", "See the finishes")}</a></p></div></section>')
    b += (f'<section class="sez linea-s"><div class="in tit"><h2>{T("Entra legno grezzo, esce una cornice da finire", "Raw wood goes in, a finished moulding comes out")}</h2><p>{T("L\'asta corre in linea e cambia aspetto a ogni stazione. Il numero di passaggi e il loro ordine dipendono dalla finitura che scegli.", "The moulding runs along the line and changes at every station. The number and order of steps depend on the finish you choose.")}</p></div>{linea()}<p class="in"><a class="link" href="{P("lavorazione")}">{T("Guarda la lavorazione passo per passo", "Follow the process step by step")}</a></p></section>').replace('una cornice da finire', 'un\'asta finita')
    b += (f'<section class="mezzo scuro">{video("cabina", T("Un\'asta passa sotto gli ugelli di verniciatura nello stabilimento Frameco", "A moulding passes under the paint nozzles in the Frameco plant"))}<div class="mezzo-t"><dl class="cifre"><div><dt>7</dt><dd>{T("linee di verniciatura e finitura", "painting and finishing lines")}</dd></div>'
          f'<div><dt>100.000</dt><dd>{T("metri di profili: la capacità di lavorazione in continuo", "metres of profiles: our continuous processing capacity")}</dd></div></dl><p>{T("Nello stesso stabilimento passano il piccolo lotto e la commessa lunga. Le macchine tengono il ritmo, le persone controllano ogni passaggio.", "Small batches and long runs go through the same plant. The machines keep the pace, people check every step.")}</p></div></section>').replace('100.000', T('100.000', '100,000'))
    b += f'<section class="sez"><div class="in tit"><h2>{T("Finiture sullo scaffale", "Finishes on the rack")}</h2><p>{T("Sei esempi per farti un\'idea. Toccane uno per aprirlo nella scheda e cambiare sagoma, colore ed effetto.", "Six examples to give you an idea. Tap one to open it in the finish sheet and change profile, colour and effect.")}</p></div>{rack(RACK[:6])}<p class="in"><a class="btn vuoto" href="{P("finiture")}">{T("Componi la tua finitura", "Build your own finish")}</a></p></section>'
    b += (f'<section class="in trio"><a href="{P("metri")}"><h2>{T("Quanti metri ti servono?", "How many metres do you need?")}</h2><p>{T("Scrivi misure e quantità: il calcolo taglia i pezzi sulle barre vere e ti dà metri, barre e sfrido.", "Enter sizes and quantities: the calculator cuts the pieces on real bars and gives you metres, bars and waste.")}</p><span class="link">{N("metri")}</span></a>'
          f'<a href="{P("clienti")}"><h2>{T("Vendiamo solo ad aziende", "We only sell to the trade")}</h2><p>{T("Produttori di cornici, distributori di aste, aziende di arredo. Parli con noi, senza intermediari.", "Frame makers, moulding distributors, furnishing companies. You deal with us directly.")}</p><span class="link">{N("clienti")}</span></a></section>')
    b += (f'<section class="larga destra">{video("parete", T("Cornici appese a una parete chiara mentre passa una persona", "Frames on a light wall as a person walks by"))}<div class="in"><h2>{T("Quello che si vede, alla fine, è la superficie", "In the end, what people see is the surface")}</h2><p>{T("Un difetto sull\'asta diventa un difetto su ogni cornice. Per questo la controlliamo prima, durante e dopo.", "A flaw in the moulding becomes a flaw in every frame. So we check before, during and after.")}</p><p><a class="btn chiaro" href="{P("qualita")}">{T("Come controlliamo", "How we check")}</a></p></div></section>') + invito()
    S.pag('home', T('Frameco: verniciatura e finitura di aste per cornici, Certaldo', 'Frameco: painting and finishing of picture frame mouldings, Italy'), T('Verniciamo e finiamo profili in legno per produttori e distributori di cornici. Sette linee a Certaldo, in Toscana.', 'We paint and finish wooden profiles for frame makers and distributors. Seven lines in Certaldo, Tuscany.'), b,
          prima='<link rel="preload" as="image" href="@/img/aste.webp" fetchpriority="high">\n')

    # ---- lavorazione
    passi = [('taglio', 'v', T('Listelli di legno chiaro pronti per la lavorazione', 'Light wood strips ready to be worked'), T('Arriva il legno', 'The wood arrives'), T('I profili grezzi entrano in reparto e vengono controllati: dritti, puliti, della sagoma giusta. Usiamo materiali di prima scelta.', 'Raw profiles enter the plant and are checked: straight, clean, the right shape. We use first choice materials.')),
             ('levigatura', 'v', T('Una mola leviga l\'asta mentre scorre in linea', 'A wheel sands the moulding as it runs along the line'), T('Levigatura', 'Sanding'), T('Mole sagomate seguono il profilo mentre l\'asta scorre. Il legno diventa liscio e il fondo aderisce meglio.', 'Shaped wheels follow the profile as the moulding runs. The wood gets smooth and the primer holds better.')),
             ('cabina', 'v', T('Ugelli che spruzzano la vernice su un\'asta in movimento', 'Nozzles spraying paint on a moving moulding'), T('Fondo e colore', 'Primer and colour'), T('Gli ugelli coprono l\'asta da più angoli in un solo passaggio. Così il colore è uguale dal primo metro all\'ultimo.', 'Nozzles coat the moulding from several angles in one pass, so the colour is the same from the first metre to the last.')),
             ('spazzola', 'v', T('Una testa rotante spazzola la superficie dell\'asta', 'A rotating head brushes the surface of the moulding'), T('Effetti', 'Effects'), T('Spazzole e ruote aprono la superficie e fanno riaffiorare il legno o lo strato sotto. Qui nascono gli effetti spazzolati e consumati.', 'Brushes and wheels open the surface and bring back the wood or the layer below. This is where brushed and worn effects are made.')),
             ('scaffali', 'v', T('Aste bianche in asciugatura sugli scaffali mobili', 'White mouldings drying on mobile racks'), T('Asciugatura', 'Drying'), T('Le aste riposano distanziate sugli scaffali mobili. Nessuna tocca l\'altra, e la vernice asciuga in modo uniforme.', 'Mouldings rest apart on mobile racks. None touches another, and the paint dries evenly.')),
             ('pila', 'i', T('Aste finite color noce accatastate nel magazzino Frameco', 'Finished walnut mouldings stacked in the Frameco warehouse'), T('Controllo e partenza', 'Check and dispatch'), T('Un\'ultima verifica a mano, poi le aste vanno nel magazzino e sono pronte per la spedizione.', 'One last check by hand, then the mouldings go to the warehouse, ready to ship.'))]
    b = testa('lavorazione', T('Dal legno grezzo all\'asta finita', 'From raw wood to finished moulding'), T('Sei passaggi, tutti nello stesso stabilimento. I filmati della lavorazione in linea sono girati nel nostro reparto.', 'Six steps, all in the same plant. The clips of the line were filmed on our own floor.')) + linea()
    b += '<ol class="passi">' + ''.join(f'<li>{video(n, a) if t == "v" else I(n + ".webp", a)}<div><h2>{h}</h2><p>{p}</p></div></li>' for n, t, a, h, p in passi) + '</ol>'
    b += (f'<section class="sez grigia"><div class="in due"><h2>{T("Che cosa ci serve per partire", "What we need to start")}</h2><ul class="punti"><li>{T("Il profilo: un pezzo grezzo o il disegno in sezione.", "The profile: a raw piece or a section drawing.")}</li><li>{T("La finitura: un campione, una foto o la scheda che componi nella pagina finiture.", "The finish: a sample, a photo or the sheet you build on the finishes page.")}</li>'
          f'<li>{T("I metri: quanti per lotto e quanti in un anno.", "The metres: how many per batch and how many in a year.")}</li><li>{T("La data in cui ti servono.", "The date you need them by.")}</li></ul></div></section>') + invito()
    S.pag('lavorazione', T('Come verniciamo le aste per cornici | Frameco', 'How we paint frame mouldings | Frameco'), T('Levigatura, fondo, colore, effetti, asciugatura e controllo: le fasi di lavorazione delle aste nello stabilimento Frameco.', 'Sanding, primer, colour, effects, drying and checking: how mouldings are finished in the Frameco plant.'), b)

    # ---- finiture
    i = 0 if L == 'it' else 1

    def gruppo(nome, leg, voci, sel, colori=False):
        return f'<fieldset class="{"colori" if colori else "scelte"}"><legend>{leg}</legend><div>' + ''.join(
            f'<label><input type="radio" name="{nome}" value="{k}" data-n="{e(v[i])}"{" checked" if k == sel else ""}>' + (f'<i style="background:{v[2]}"></i>' if colori else '') + f'<span>{v[i]}</span></label>' for k, v in voci.items()) + '</div></fieldset>'
    fj = {k: {'c': v[2], 's': v[3], 'v': v[4], 'm': v[5]} for k, v in FIN.items()}
    b = testa('finiture', T('Componi la finitura', 'Build the finish'), T('Scegli sagoma, colore ed effetto. L\'asta qui sotto cambia subito, e la descrizione finisce già scritta nella richiesta di campione.', 'Choose profile, colour and effect. The moulding below changes at once, and the description goes straight into your sample request.'))
    b += (f'<form class="studio" id="studio" data-fin="{e(json.dumps(fj))}" data-mail="{MAIL}" data-oggetto="{T("Richiesta campione", "Sample request")}"><canvas id="studio-asta" role="img" aria-label="{T("Anteprima dell\'asta", "Moulding preview")}"></canvas>'
          f'<div class="in studio-c"><div class="studio-s">{gruppo("sagoma", T("Sagoma", "Profile"), SAG, "bombata")}{gruppo("finitura", T("Colore", "Colour"), FIN, "bianco", True)}{gruppo("effetto", T("Effetto", "Effect"), EFF, "spazzolata")}{gruppo("filo", T("Filo interno", "Sight edge"), FILI, "oro")}</div>'
          f'<div class="studio-r"><svg id="studio-taglio" viewBox="0 0 220 160" aria-hidden="true"><path/></svg><h2>{T("La tua scheda", "Your sheet")}</h2><p id="studio-r" role="status"></p><input type="hidden" name="{T("Finitura", "Finish")}">'
          + campo(T('Nome e azienda', 'Name and company'), T('Nome e azienda', 'Name and company'), obbl=True, autoc='organization') + campo(T('Metri', 'Metres'), T('Metri indicativi', 'Approximate metres')) + f'<button class="btn" type="submit">{T("Chiedi il campione", "Ask for the sample")}</button><p class="esito" role="status"></p>'
          f'<p class="mini">{T("Il disegno è indicativo: il colore vero si giudica solo sul campione in legno.", "The drawing is a guide: the real colour can only be judged on a wooden sample.")}</p></div></div></form>')
    b += f'<section class="sez"><div class="in tit"><h2>{T("Dieci punti di partenza", "Ten starting points")}</h2><p>{T("Non sono un catalogo chiuso. Lavoriamo sul tuo campione, anche per rifare una finitura che già vendi.", "This is not a closed catalogue. We work from your sample, also to match a finish you already sell.")}</p></div>{rack(RACK)}</section>'
    b += (f'<section class="mezzo">{video("spruzzo", T("Verniciatura a spruzzo su un pezzo di legno", "Spray painting a piece of wood"))}<div class="mezzo-t"><h2>{T("Vuoi copiare una finitura?", "Need to match a finish?")}</h2><p>{T("Mandaci un pezzo di almeno 20 centimetri. Studiamo gli strati, prepariamo una prova e te la spediamo prima di avviare la linea.", "Send us a piece at least 20 centimetres long. We study the layers, make a trial and ship it to you before starting the line.")}</p><p><a class="btn" href="{P("campioni")}">{T("Come spedire il pezzo", "How to send the piece")}</a></p></div></section>') + invito()
    S.pag('finiture', T('Finiture per aste di cornici: componi la tua | Frameco', 'Finishes for frame mouldings: build your own | Frameco'), T('Scegli sagoma, colore ed effetto e guarda subito l\'asta. Finiture lisce, spazzolate, lucide, oro e argento.', 'Choose profile, colour and effect and see the moulding at once. Smooth, brushed, glossy, gold and silver finishes.'), b)

    # ---- clienti
    chi = [(T('Produttori di cornici', 'Frame makers'), T('Ricevi le aste già finite e pensi solo a taglio e montaggio. Oppure ci mandi i tuoi profili e noi li verniciamo.', 'You receive finished mouldings and only cut and join. Or you send us your profiles and we paint them.')),
           (T('Distributori di aste', 'Moulding distributors'), T('Collezioni complete con lo stesso colore su sagome diverse, e riassortimenti uguali al primo lotto.', 'Full collections with the same colour across different profiles, and repeat orders that match the first batch.')),
           (T('Aziende di arredo', 'Furnishing companies'), T('Profili per specchi, quadri e pannelli, con la finitura abbinata ai tuoi mobili.', 'Profiles for mirrors, pictures and panels, with a finish matched to your furniture.')),
           (T('Importatori', 'Importers'), T('Parliamo italiano e inglese. Scrivici il paese di destinazione e organizziamo la spedizione con il tuo corriere o il nostro.', 'We speak Italian and English. Tell us the destination and we arrange shipping with your carrier or ours.'))]
    b = testa('clienti', T('Lavoriamo per chi lavora con le cornici', 'We work for the framing trade'), T('Vendiamo direttamente alle aziende. Non abbiamo un negozio e non vendiamo cornici finite al pubblico.', 'We sell directly to companies. We have no shop and do not sell finished frames to the public.'))
    b += f'<section class="larga bassa">{video("parete", T("Due cornici nere su una parete chiara", "Two black frames on a light wall"))}</section><section class="sez"><div class="in"><dl class="chi">' + ''.join(f'<div><dt>{a}</dt><dd>{c}</dd></div>' for a, c in chi) + '</dl></div></section>'
    b += f'<section class="sez grigia"><div class="in due"><h2>{T("Il primo ordine, in quattro passi", "Your first order in four steps")}</h2><ol class="ordine"><li>{T("Ci mandi profilo e finitura.", "You send us the profile and the finish.")}</li><li>{T("Prepariamo un campione e il prezzo al metro.", "We make a sample and a price per metre.")}</li><li>{T("Approvi il campione: resta da noi come riferimento.", "You approve the sample: we keep it as the reference.")}</li><li>{T("Avviamo la linea e ti diciamo la data di partenza.", "We start the line and give you the dispatch date.")}</li></ol></div></section>' + invito()
    S.pag('clienti', T('Per produttori e distributori di cornici | Frameco', 'For frame makers and distributors | Frameco'), T('Aste verniciate per produttori di cornici, distributori, aziende di arredo e importatori. Vendita diretta alle aziende.', 'Finished mouldings for frame makers, distributors, furnishing companies and importers. Direct trade sales.'), b)

    # ---- qualità
    b = testa('qualita', T('Qualità, persone, macchine', 'Quality, people, machines'), T('Tre impegni che teniamo dagli inizi, e che si vedono sull\'asta.', 'Three commitments we have kept from the start, and that show on the moulding.'))
    b += '<div class="alterna">' + ''.join(f'<article>{m}<div><h2>{h}</h2><p>{p}</p><p>{q}</p></div></article>' for m, h, p, q in [
        (I('profili.webp', T('Teste di aste color noce ancora da rifilare', 'Ends of walnut mouldings still to be trimmed')), T('Materiali di prima scelta', 'First choice materials'), T('Usiamo legno e vernici di prima scelta, e li affidiamo ad artigiani specializzati.', 'We use first choice wood and paints, in the hands of specialised craftspeople.'), T('Il controllo è a occhio e a mano, su ogni lotto: colore, filo, spigoli.', 'Every batch is checked by eye and by hand: colour, edge, corners.')),
        (I('reparto.webp', T('Il reparto Frameco con le aste sugli scaffali', 'The Frameco floor with mouldings on racks')), T('Rispetto per chi lavora', 'Respect for people at work'), T('Teniamo ai diritti e alla sicurezza di chi lavora con noi, e scegliamo i collaboratori con lo stesso criterio.', 'We care about the rights and safety of the people who work with us, and choose our partners by the same rule.'), T('Con i clienti vale la lealtà: se una finitura non può venire bene su un profilo, te lo diciamo prima.', 'With customers it is about loyalty: if a finish cannot work on a profile, we tell you beforehand.')),
        (I('ruote.webp', T('Ruote di gomma che guidano un\'asta lungo la linea', 'Rubber wheels guiding a moulding along the line')), T('Macchine sempre aggiornate', 'Machines kept up to date'), T('Seguiamo le nuove tecnologie, formiamo il personale e investiamo in nuovi macchinari.', 'We follow new technologies, train our staff and invest in new machinery.'), T('Il processo cambia quando serve, il campione approvato no: resta il riferimento per ogni riordino.', 'The process changes when it needs to; the approved sample does not. It stays the reference for every repeat order.'))]) + '</div>' + invito()
    S.pag('qualita', T('Qualità, etica e tecnologia | Frameco', 'Quality, ethics and technology | Frameco'), T('Materiali di prima scelta, sicurezza sul lavoro e investimenti in nuove macchine: come lavora Frameco.', 'First choice materials, safety at work and investment in new machines: how Frameco works.'), b)

    # ---- metri
    def num(k, et, val, passo, un, mn=1):
        return f'<p class="campo"><label for="m-{k}">{et}</label><span class="un"><input id="m-{k}" name="{k}" type="number" inputmode="decimal" min="{mn}" step="{passo}" value="{val}" required><i>{un}</i></span></p>'
    b = testa('metri', T('Quanti metri di asta servono?', 'How many metres of moulding?'), T('Il calcolo taglia i lati sulle barre intere, come faresti in laboratorio, e conta lo spessore della lama.', 'The calculator cuts the sides from whole bars, as you would in the workshop, and allows for the blade.'))
    b += (f'<section class="in metri"><form id="metri" novalidate>{num("w", T("Larghezza del quadro", "Picture width"), 50, "any", "cm")}{num("h", T("Altezza del quadro", "Picture height"), 70, "any", "cm")}{num("a", T("Larghezza dell\'asta", "Moulding width"), 40, "any", "mm")}{num("q", T("Quante cornici", "How many frames"), 100, 1, T("pezzi", "pcs"))}{num("b", T("Lunghezza della barra", "Bar length"), 3, "any", "m")}{num("s", T("Scorta per difetti", "Spare for defects"), 5, 1, "%", 0)}<p id="m-err" role="alert" hidden></p></form>'
          f'<div id="m-ris"><p class="m-g"><span>{T("Metri da ordinare", "Metres to order")}</span><b id="m-tot" role="status"></b></p><dl><div><dt>{T("Barre", "Bars")}</dt><dd id="m-bar"></dd></div><div><dt>{T("Metri netti", "Net metres")}</dt><dd id="m-net"></dd></div><div><dt>{T("Scarto", "Waste")}</dt><dd id="m-sfr"></dd></div></dl>'
          f'<p id="m-lati"></p><p class="m-bt">{T("Così si taglia la prima barra, in centimetri", "How the first bar is cut, in centimetres")}</p><div id="m-barra" role="img"></div><p><a class="btn" id="m-chiedi" data-h="{P("campioni")}" href="{P("campioni")}">{T("Chiedi il prezzo per questi metri", "Ask a price for these metres")}</a></p></div></section>')
    q = [(T('Che misura devo scrivere?', 'Which size should I enter?'), T('Quella del quadro, cioè la battuta interna. Il calcolo aggiunge la larghezza dell\'asta sui due lati di ogni pezzo.', 'The picture size, that is the inner rebate. The calculator adds the moulding width at both ends of each piece.')),
         (T('Quanto è lunga una barra?', 'How long is a bar?'), T('Dipende dal profilo. Abbiamo messo 3 metri come esempio: cambia il valore se le tue barre sono diverse.', 'It depends on the profile. We put 3 metres as an example: change it if your bars are different.')),
         (T('Perché aggiungere una scorta?', 'Why add a spare?'), T('Per i nodi, gli errori di taglio e i riordini piccoli. Il 5% è un valore prudente: decidi tu.', 'For knots, cutting mistakes and small repeats. 5% is a cautious value: it is up to you.'))]
    b += f'<section class="sez"><div class="in due"><h2>{T("Come usare il calcolo", "Using the calculator")}</h2>{domande(q)}</div></section>' + invito()
    S.pag('metri', T('Calcolo dei metri di asta per cornici | Frameco', 'Frame moulding metre calculator | Frameco'), T('Calcola metri, barre e scarto per le tue cornici, con il taglio reale sulle barre intere.', 'Work out metres, bars and waste for your frames, cutting from whole bars.'), b, [ld_domande(q)])

    # ---- campioni
    b = testa('campioni', T('Chiedi un campione', 'Ask for a sample'), T('Una finitura si decide con l\'asta in mano. Dicci che cosa cerchi, oppure spediscici un pezzo da copiare.', 'You choose a finish with the moulding in your hand. Tell us what you need, or send us a piece to match.'))
    b += (f'<section class="in camp" id="modulo"><div>{I("aste-t.webp", T("Aste bianche spazzolate viste di testa", "Brushed white mouldings seen end on"), pigra=False)}<h2>{T("Per spedirci un pezzo", "To send us a piece")}</h2><address>Frameco srl<br>{VIA}<br>{CITTA}, {T("Italia", "Italy")}</address><p>{T("Bastano 20 centimetri. Scrivi sul retro il nome dell\'azienda e un telefono.", "20 centimetres are enough. Write your company name and a phone number on the back.")}</p></div>'
          + mod(T('Richiesta campione', 'Sample request'), [campo(T('Che cosa ti serve', 'What you need'), T('Che cosa ti serve', 'What do you need'), opzioni=[T('Un campione di finitura', 'A finish sample'), T('Copiare una finitura che ho già', 'Matching a finish I already have'), T('Verniciare i miei profili grezzi', 'Painting my raw profiles'), T('Un prezzo al metro', 'A price per metre')], largo=True),
                 campo(T('Finitura', 'Finish'), T('Finitura', 'Finish')), campo(T('Metri', 'Metres'), T('Metri', 'Metres')), campo(T('Azienda', 'Company'), T('Azienda', 'Company'), obbl=True, autoc='organization'), campo(T('Nome', 'Name'), T('Nome', 'Name'), obbl=True, autoc='name'), campo('Email', 'Email', 'email', True, 'email'), campo(T('Telefono', 'Phone'), T('Telefono', 'Phone'), 'tel', False, 'tel'),
                 campo(T('Messaggio', 'Message'), T('Messaggio', 'Message'), righe=4)], T('Invia la richiesta', 'Send the request')) + '</section>')
    S.pag('campioni', T('Richiedi un campione di finitura | Frameco', 'Request a finish sample | Frameco'), T('Chiedi un campione di asta verniciata o spedisci un pezzo da copiare allo stabilimento di Certaldo.', 'Ask for a finished moulding sample or send a piece to match to the plant in Certaldo.'), b)

    # ---- azienda
    b = testa('azienda', T('A Certaldo dagli anni Settanta', 'In Certaldo since the 1970s'), T('Frameco è tra i leader mondiali nella verniciatura e finitura di profili in legno per cornici.', 'Frameco is a world leader in the painting and finishing of wooden framing profiles.'))
    b += (f'<figure class="sede">{I("sede.webp", T("Lo stabilimento Frameco visto dall\'alto, tra le colline di Certaldo", "The Frameco plant from above, among the hills of Certaldo"), pigra=False)}</figure>'
          f'<section class="sez"><div class="in due"><h2>{T("Uno stabilimento, sette linee", "One plant, seven lines")}</h2><div class="prosa"><p>{T("L\'azienda nasce a Certaldo, tra Firenze e Siena, negli anni Settanta. Da allora fa una cosa sola: trasforma aste di legno grezzo in profili pronti per diventare cornici.", "The company was founded in Certaldo, between Florence and Siena, in the 1970s. Since then it has done one thing: turning raw wooden mouldings into profiles ready to become frames.")}</p><p>{T("Oggi lo stabilimento ha sette linee di verniciatura e finitura, con i sistemi più moderni del settore. Le macchine e gli artigiani insieme possono lavorare in continuo 100.000 metri di profili.", "Today the plant has seven painting and finishing lines, with the most modern systems in the sector. Machines and craftspeople together can continually process 100,000 metres of profiles.")}</p></div></div></section>'
          f'<section class="in foto">{I("scaffali.webp", T("Reparto Frameco con gli scaffali mobili per l\'asciugatura", "Frameco floor with mobile drying racks"))}{I("ugelli.webp", T("Ugelli di verniciatura sopra un\'asta", "Paint nozzles above a moulding"))}</section>'
          f'<section class="sez"><div class="in due"><h2>{T("Vieni a vedere la linea", "Come and see the line")}</h2><div class="prosa"><p>{T("Se lavori nel settore, puoi visitarci: siamo aperti dal lunedì al venerdì, dalle 9 alle 17. Chiamaci prima, così ti facciamo trovare le finiture che ti interessano.", "If you work in the trade, you can visit us: we are open Monday to Friday, 9 am to 5 pm. Call first, so we can have the finishes you want to see ready.")}</p><p><a class="btn" href="{P("contatti")}">{T("Organizza la visita", "Arrange a visit")}</a></p></div></div></section>') + invito()
    S.pag('azienda', T('Chi siamo: aste per cornici da Certaldo | Frameco', 'About us: frame mouldings from Certaldo | Frameco'), T('Nata a Certaldo negli anni Settanta, Frameco vernicia e finisce profili in legno per cornici con sette linee.', 'Founded in Certaldo in the 1970s, Frameco paints and finishes wooden framing profiles on seven lines.'), b)

    # ---- domande
    q = [(T('Vendete ai privati?', 'Do you sell to private customers?'), T('No, lavoriamo solo con aziende del settore. Se sei un privato, un corniciaio della tua zona può aiutarti.', 'No, we only work with trade customers. If you are a private customer, a local framer can help you.')),
         (T('Potete verniciare i miei profili?', 'Can you paint my own profiles?'), T('Sì. Mandaci un pezzo grezzo: controlliamo legno e sagoma e ti diciamo quali finiture vengono bene.', 'Yes. Send us a raw piece: we check wood and shape and tell you which finishes work well.')),
         (T('C\'è un ordine minimo?', 'Is there a minimum order?'), T('Dipende dalla finitura, perché ogni colore richiede di preparare la linea. Scrivici i metri e ti rispondiamo con precisione.', 'It depends on the finish, since each colour means setting up the line. Tell us the metres and we will give you a clear answer.')),
         (T('Il secondo lotto sarà uguale al primo?', 'Will the second batch match the first?'), T('Teniamo il campione che hai approvato e confrontiamo ogni riordino con quello.', 'We keep the sample you approved and compare every repeat order with it.')),
         (T('In quanto tempo consegnate?', 'What is your delivery time?'), T('Ti diamo la data insieme al prezzo. Cambia con i metri, il numero di passaggi e l\'asciugatura.', 'We give you the date with the price. It changes with the metres, the number of steps and drying.')),
         (T('Spedite all\'estero?', 'Do you ship abroad?'), T('Sì. Scrivici in italiano o in inglese, con il paese e la città di consegna.', 'Yes. Write to us in Italian or English, with the country and city of delivery.'))]
    b = testa('domande', T('Domande prima di ordinare', 'Questions before ordering'), T('Le risposte alle cose che ci chiedono più spesso. Se manca la tua, scrivici.', 'Answers to what we are asked most often. If yours is missing, write to us.')) + f'<section class="sez sotto"><div class="in due"><div>{I("profili.webp", T("Teste di aste color noce", "Ends of walnut mouldings"))}</div>{domande(q)}</div></section>' + invito()
    S.pag('domande', T('Domande frequenti | Frameco', 'Frequently asked questions | Frameco'), T('Ordini minimi, tempi, riordini, spedizioni all\'estero e verniciatura di profili del cliente.', 'Minimum orders, lead times, repeat orders, shipping abroad and painting customer profiles.'), b, [ld_domande(q)])

    # ---- contatti
    b = testa('contatti', T('Contatti', 'Contact'), T('Rispondiamo dal lunedì al venerdì, dalle 9 alle 17.', 'We answer Monday to Friday, 9 am to 5 pm, Italian time.'))
    b += (f'<section class="in cont"><div><p class="cont-g"><a href="tel:{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a></p><h2>{T("Lo stabilimento", "The plant")}</h2><address>Frameco srl<br>{VIA}<br>{CITTA}, {T("Italia", "Italy")}</address><p><a class="link" href="{MAPPA}" target="_blank" rel="noopener">{T("Apri la mappa", "Open the map")}</a></p>{I("aerea.webp", T("Stabilimento Frameco visto dall\'alto", "The Frameco plant from above"))}</div>'
          + mod(T('Contatto dal sito', 'Message from the website'), [campo(T('Azienda', 'Company'), T('Azienda', 'Company'), obbl=True, autoc='organization'), campo(T('Nome', 'Name'), T('Nome', 'Name'), obbl=True, autoc='name'), campo('Email', 'Email', 'email', True, 'email'), campo(T('Telefono', 'Phone'), T('Telefono', 'Phone'), 'tel', False, 'tel'),
                 campo(T('Argomento', 'Subject'), T('Argomento', 'Subject'), opzioni=[T('Preventivo', 'Quote'), T('Campione', 'Sample'), T('Visita allo stabilimento', 'Visit to the plant'), T('Altro', 'Other')], largo=True), campo(T('Messaggio', 'Message'), T('Messaggio', 'Message'), righe=5, obbl=True)], T('Invia il messaggio', 'Send the message')) + '</section>')
    S.pag('contatti', T('Contatti | Frameco, Certaldo', 'Contact | Frameco, Certaldo'), T('Telefono, email, orari e indirizzo dello stabilimento Frameco in Via Milano 24 a Certaldo.', 'Phone, email, opening hours and address of the Frameco plant in Via Milano 24, Certaldo.'), b)

    legale = lambda k, t, d, c: S.pag(k, f'{t} | Frameco', d, testa(k, t, d) + f'<div class="in prosa legale">{c}</div>')
    legale('privacy', 'Privacy', T('Come trattiamo i dati di chi ci scrive da questo sito.', 'How we handle the data of people who write to us from this website.'),
           T(f'<h2>Chi tratta i dati</h2><p>Frameco srl, {VIA}, {CITTA}. Per qualsiasi richiesta: <a href="mailto:{MAIL}">{MAIL}</a>.</p><h2>Quali dati e perché</h2><p>I moduli non salvano nulla su un server: preparano un\'email nel tuo programma di posta. Riceviamo solo quello che decidi di inviare, e lo usiamo per risponderti.</p><h2>Cookie</h2><p>Il sito non usa cookie. I caratteri tipografici arrivano da Google Fonts.</p><h2>I tuoi diritti</h2><p>Puoi chiedere di vedere, correggere o cancellare i tuoi dati, e puoi rivolgerti al Garante per la protezione dei dati personali.</p><p class="mini">Testo di base per l\'anteprima: prima della pubblicazione definitiva va sostituito con l\'informativa ufficiale dell\'azienda.</p>',
             f'<h2>Who handles the data</h2><p>Frameco srl, {VIA}, {CITTA}, Italy. For any request: <a href="mailto:{MAIL}">{MAIL}</a>.</p><h2>Which data and why</h2><p>The forms do not store anything on a server: they prepare an email in your own email program. We only receive what you choose to send, and use it to answer you.</p><h2>Cookies</h2><p>This website uses no cookies. Typefaces are loaded from Google Fonts.</p><h2>Your rights</h2><p>You can ask to see, correct or delete your data, and you can contact the Italian data protection authority.</p><p class="mini">Basic text for this preview: before final publication it must be replaced with the company\'s official notice.</p>'))
    legale('note', N('note'), T('Che cosa è girato da noi e che cosa no.', 'What was filmed by us and what was not.'),
           T('<h2>Foto e filmati Frameco</h2><p>Le foto dello stabilimento e delle aste, e i filmati di levigatura, verniciatura in linea, spazzolatura e asciugatura, sono di Frameco.</p><h2>Filmati di repertorio</h2><p>Le cornici alla parete, i listelli di legno e la verniciatura a spruzzo a mano vengono da Pexels, con licenza gratuita anche per uso commerciale.</p><h2>Disegni delle finiture</h2><p>Le aste nella pagina finiture e nella linea di lavorazione sono disegnate dal sito. Danno un\'idea, non sostituiscono il campione.</p>',
             '<h2>Frameco photos and clips</h2><p>The photos of the plant and mouldings, and the clips of sanding, line painting, brushing and drying, belong to Frameco.</p><h2>Stock clips</h2><p>The frames on the wall, the wood strips and the hand spraying come from Pexels, under a licence that is free for commercial use too.</p><h2>Finish drawings</h2><p>The mouldings on the finishes page and on the line are drawn by the website. They give an idea and do not replace a sample.</p>'))


if __name__ == '__main__':
    for L in ('it', 'en'):
        pagine()
    S.pulisci()
    print(len(S.pagine), 'pagine')
