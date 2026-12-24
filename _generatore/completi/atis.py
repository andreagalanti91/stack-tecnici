"""ATIS, Montaione: sito completo. Lancia: python3 _generatore/completi/atis.py
Fonti, codici dei filmati e dati da confermare: atis-crocetti.md"""
import os, re
import telaio
from telaio import Sito, QUI, ico, campo, h

TEC = [
 ('Stampaggio a iniezione', 'tecnologie/iniezione/', 'Il cuore del reparto: 22 presse da 100 a 1800 tonnellate'),
 ('Iniezione assistita da gas', 'tecnologie/gas/', "L'azoto svuota il pezzo: più leggero, stabile e senza ritiri"),
 ('Costampaggio', 'tecnologie/costampaggio/', 'Metallo e plastica, o plastiche diverse, in un pezzo solo'),
 ('Stampaggio bicomponente', 'tecnologie/bicomponente/', 'Due colori o due materiali nello stesso stampo'),
]
AZ = [('Chi siamo', 'azienda/', ''), ('Storia', 'azienda/storia/', ''), ('I Care', 'azienda/i-care/', ''), ('Certificazioni', 'azienda/certificazioni/', ''), ('Codice etico', 'azienda/codice-etico/', ''), ('Lavora con noi', 'azienda/lavora-con-noi/', '')]
MENU = [('Azienda', None, AZ), ('Tecnologie', None, [('Panoramica', 'tecnologie/', '')] + TEC + [('Materiali', 'materiali/', 'PP, PE, nylon, ABS e tecnopolimeri')]),
        ('Servizi', None, [('Tutti i servizi', 'servizi/', 'Dalla consulenza alla consegna'), ('Ingegnerizzazione', 'servizi/ingegnerizzazione/', 'Progetto, prototipo e stampo'), ('Customer Lead Time', 'servizi/customer-lead-time/', 'Il magazzino lo facciamo noi'), ('Controllo qualità', 'servizi/qualita/', 'Pezzi pronti per la linea')]),
        ('Settori', 'settori/'), ('Strumenti', 'strumenti/'), ('Contatti', 'contatti/')]
MENU_EN = [('Company', 'en/#company'), ('Technologies', 'en/#technologies'), ('Services', 'en/#services'), ('Contact', 'en/#contact')]
MENU_DE = [('Unternehmen', 'de/#unternehmen'), ('Technologien', 'de/#technologien'), ('Leistungen', 'de/#leistungen'), ('Kontakt', 'de/#kontakt')]
TEL, MAIL = '0571 69391', 'info@atis-srl.it'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=ATIS+Srl+Via+Comiti+1+Montaione'

def marchio(s=None, chiaro=False):
    """Marchio ridisegnato in vettoriale da quello del sito attuale: va sostituito con il file originale."""
    c = '#fff' if chiaro else '#121816'
    return (f'<svg viewBox="0 0 408 163" role="img" aria-label="ATIS">'
            '<path fill="#6cb657" d="M61 1h44q3 0 4 3l20 58h-22q-3 0-6-4-3-3-7-3H70q-4 0-7 3-3 4-6 4H37Q43 38 57 4q1-3 4-3zM35 66h96l13 33q-20 1-42 1v61H66v-61q-22 0-44-1zM21 104l37 1-20 57H0zM110 104h36l20 56h-35z"/>'
            f'<text x="174" y="160" font-family="Hanken,Arial,sans-serif" font-weight="800" font-size="110" letter-spacing="-5" fill="{c}">ATIS</text></svg>')

def piede(s):
    l = lambda v: ''.join(f'<li><a href="{s.u(p)}">{t}</a></li>' for t, p, *_ in v)
    dati = '<div class="fine"><span>ATIS Srl, P. IVA 01435640485, REA 270045, capitale sociale 10.400,00 euro i.v.</span>'
    lingue = f'<li><a lang="it" href="{s.u()}">Italiano</a></li><li><a lang="en" href="{s.u("en/")}">English</a></li><li><a lang="de" href="{s.u("de/")}">Deutsch</a></li>'
    if s.lang != 'it':
        return f'<footer><div class="largo"><div class="griglia"><div>{marchio(chiaro=True).replace("<svg", "<svg width=130")}<address>Via Comiti 1<br>50050 Montaione (FI), {"Italien" if s.lang == "de" else "Italy"}</address></div><div><ul><li><a href="tel:+39057169391">+39 0571 69391</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul></div><div><ul>{lingue}</ul></div></div><div class="fine"><span>ATIS Srl, VAT IT01435640485</span></div></div></footer>'
    return f"""<footer><div class="largo"><div class="griglia">
<div>{marchio(chiaro=True).replace('<svg', '<svg width="130"')}<address>Via Comiti 1<br>50050 Montaione (FI)</address><ul style="margin-top:14px">{lingue}</ul></div>
<div><h2>Tecnologie</h2><ul>{l(TEC)}<li><a href="{s.u('materiali/')}">Materiali</a></li></ul></div>
<div><h2>Azienda</h2><ul>{l(AZ)}<li><a href="{s.u('magazine/')}">ATIS Magazine</a></li></ul></div>
<div><h2>Contatti</h2><ul><li><a href="tel:+39057169391">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{MAPPA}" target="_blank" rel="noopener">Apri la mappa</a></li><li><a href="https://www.linkedin.com/company/28158927/" target="_blank" rel="noopener">LinkedIn</a></li></ul></div>
</div>{dati}<span>Filmati e foto di ambiente sono illustrativi. <a href="{s.u('privacy/')}">Privacy e cookie</a></span></div></div></footer>"""

def azione(s):
    altre = [x for x in (('it', '', 'Italiano'), ('en', 'en/', 'English'), ('de', 'de/', 'Deutsch')) if x[0] != s.lang]
    ling = '<div class="lingue">' + ''.join(f'<a lang="{c}" hreflang="{c}" href="{s.u(p)}" aria-label="{n}">{c.upper()}</a>' for c, p, n in altre) + '</div>'
    b = {'it': ('contatti/', 'Chiedi un preventivo'), 'en': ('en/#contact', 'Request a quote'), 'de': ('de/#kontakt', 'Angebot anfragen')}[s.lang]
    return f'{ling}<a class="btn" href="{s.u(b[0])}">{b[1]}</a>'

LD = {'@type': 'Organization', 'name': 'ATIS Srl', 'telephone': '+39 0571 69391', 'faxNumber': '+39 0571 69392', 'email': MAIL, 'vatID': 'IT01435640485',
      'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Comiti 1', 'postalCode': '50050', 'addressLocality': 'Montaione', 'addressRegion': 'FI', 'addressCountry': 'IT'}}
leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
s = Sito('atis', 'ATIS', '#1b6638', 'A', leggi('atis.css'), leggi('atis.js'), MENU, piede, lambda s: marchio(), azione, 'hanken.woff2', LD)
# le etichette dei filmati anche in tedesco
js = telaio.BASEJS.replace("en ? 'Pause video' : 'Ferma il filmato'", "en ? 'Pause video' : d.documentElement.lang === 'de' ? 'Video anhalten' : 'Ferma il filmato'").replace("en ? 'Play video' : 'Avvia il filmato'", "en ? 'Play video' : d.documentElement.lang === 'de' ? 'Video abspielen' : 'Avvia il filmato'")
s._scrivi('sito.js', js + leggi('atis.js'))
u, img, video = s.u, s.img, s.video

def fig(n, alt, did='', sizes='(max-width:1000px) 100vw, 52vw'): return f'<figure>{img(n, alt, sizes)}{f"<figcaption>{did}</figcaption>" if did else ""}</figure>'
def titolo(t, intro, br, az=''): return f'<section class="titolo largo">{s.briciole(br)}<h1>{t}</h1><div class="sotto-t"><p class="intro">{intro}</p>{f"<div>{az}</div>" if az else ""}</div></section>'
def panor(x): return f'<div class="panoramica">{x}</div>'
def va(p, t): return f'<a class="va" href="{u(p)}">{t}{ico("freccia")}</a>'
def btn(p, t, c=''): return f'<a class="btn {c}" href="{u(p)}">{t}</a>'
def lista(v): return '<ul class="lista">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
def capo(t, x=''): return f'<div class="capo"><h2>{t}</h2>{f"<p>{x}</p>" if x else ""}</div>'
def righe(v): return '<ul class="righe">' + ''.join(f'<li><a href="{u(p)}"><h3>{t}</h3><p>{d}</p>{ico("freccia")}</a></li>' for t, p, d in v) + '</ul>'
def chiusa(t='Hai un disegno, o anche solo un’idea del pezzo?', x="Scrivici che cosa deve fare, quanti pezzi ti servono e quando. L'ufficio tecnico ti risponde con una prima valutazione di fattibilità."):
    return f'<section class="sez buio"><div class="largo chiusa"><div><h2>{t}</h2><p class="intro">{x}</p><div class="fila">{btn("contatti/", "Chiedi un preventivo")}</div></div><div><a class="grande" href="tel:+39057169391">{TEL}</a><a class="grande" href="mailto:{MAIL}">{MAIL}</a></div></div></section>'

def scala():
    X = lambda t: round((t - 100) / 1700 * 1000, 1)
    tacche = ''.join(f'<path d="M{X(t)} {8 if t in (100, 500, 1000, 1500, 1800) else 26}V46" stroke="{"#74bd60" if t in (100, 1800) else "#aeb9b4"}" stroke-width="{2 if t in (100, 500, 1000, 1500, 1800) else 1}" vector-effect="non-scaling-stroke"/>' for t in range(100, 1801, 50))
    num = ''.join(f'<li class="{"" if t in (100, 1800) else "m" if t in (500, 1500) else "c"}" style="left:{X(t) / 10}%">{t} t</li>' for t in (100, 500, 1000, 1500, 1800))
    return f'<section class="scala"><div class="largo"><p><b>22 presse</b>da 100 a 1800 tonnellate</p><div class="riga" role="img" aria-label="Forza di chiusura delle presse: da 100 a 1800 tonnellate"><svg viewBox="0 0 1000 46" preserveAspectRatio="none" aria-hidden="true">{tacche}<path d="M0 46H1000" stroke="#74bd60" stroke-width="3" vector-effect="non-scaling-stroke"/></svg><ol aria-hidden="true">{num}</ol></div></div></section>'

# ---------------------------------------------------------------- schemi in sezione
ST, PL, PL2, ME, GA = '#9aa7a1', '#4f9f3f', '#1c3a5e', '#d08a2e', '#ffffff'
def stampo(cav, aperto=0):
    a = aperto
    return f'<svg viewBox="0 0 320 220" aria-hidden="true"><path d="M40 {20 - a}h240v{90}H40z" fill="{ST}"/><path d="M40 {110 + a}h240v90H40z" fill="{ST}"/><path d="M150 {20 - a}h20l-6 {60}h-8z" fill="{"#fff" if a else PL}" opacity="{0 if a else 1}"/>{cav}</svg>'
CAV = '<rect x="70" y="80" width="180" height="60" rx="24" fill="{}"/>'
SCHEMI = {
 'gas': ([stampo(CAV.format('#eef2ef') + f'<path d="M94 80h96q14 30 0 60H94q-24-4-24-30t24-30z" fill="{PL}"/>'),
          stampo(CAV.format(PL) + f'<rect x="92" y="96" width="126" height="28" rx="14" fill="{GA}"/><path d="M20 110h72" stroke="{GA}" stroke-width="7"/><path d="M4 110h30M24 101l11 9-11 9" stroke="#121816" stroke-width="3" fill="none"/>'),
          f'<svg viewBox="0 0 320 220" aria-hidden="true"><rect x="60" y="74" width="200" height="72" rx="30" fill="{PL}"/><rect x="84" y="95" width="152" height="30" rx="15" fill="{GA}"/></svg>'],
         [('Il materiale entra', 'La plastica fusa riempie solo una parte della cavità.'), ('Entra l’azoto', 'Il gas spinge il materiale contro le pareti dello stampo e svuota il centro.'), ('Il pezzo è cavo', 'Fuori la superficie è piena e regolare, dentro resta il canale vuoto.')],
         [(PL, 'Plastica'), (GA, 'Azoto'), (ST, 'Stampo')]),
 'co': ([stampo(CAV.format('#eef2ef') + f'<rect x="120" y="60" width="26" height="74" rx="3" fill="{ME}"/><rect x="176" y="60" width="26" height="74" rx="3" fill="{ME}"/>', 14),
         stampo(CAV.format(PL) + f'<rect x="120" y="66" width="26" height="60" rx="3" fill="{ME}"/><rect x="176" y="66" width="26" height="60" rx="3" fill="{ME}"/>'),
         f'<svg viewBox="0 0 320 220" aria-hidden="true"><rect x="60" y="84" width="200" height="66" rx="26" fill="{PL}"/><rect x="116" y="60" width="30" height="70" rx="3" fill="{ME}"/><rect x="178" y="60" width="30" height="70" rx="3" fill="{ME}"/></svg>'],
        [('Si posa l’inserto', 'Boccole, perni o lamiere vengono messi nello stampo aperto.'), ('Si inietta la plastica', 'Il materiale avvolge l’inserto e lo blocca raffreddandosi.'), ('Esce un pezzo unico', 'L’inserto è già in posizione: non servono viti né colla.')],
        [(PL, 'Plastica'), (ME, 'Inserto in metallo'), (ST, 'Stampo')]),
 'bi': ([stampo(CAV.format('#eef2ef') + f'<path d="M94 110h156v6q0 24-24 24H94q-24 0-24-24v-6z" fill="{PL2}"/>'),
         stampo(CAV.format(PL2) + f'<path d="M70 110v-6q0-24 24-24h132q24 0 24 24v6z" fill="{PL}"/>'),
         f'<svg viewBox="0 0 320 220" aria-hidden="true"><rect x="60" y="74" width="200" height="72" rx="30" fill="{PL2}"/><path d="M60 112v-8q0-30 30-30h140q30 0 30 30v8z" fill="{PL}"/></svg>'],
        [('Primo materiale', 'Si forma la base, per esempio la parte rigida.'), ('Secondo materiale', 'Nello stesso stampo si inietta il secondo colore o la seconda plastica.'), ('Pezzo finito', 'I due materiali sono già uniti: si salta l’assemblaggio.')],
        [(PL2, 'Primo materiale'), (PL, 'Secondo materiale'), (ST, 'Stampo')]),
}
def schema(k):
    d, t, l = SCHEMI[k]
    return '<ol class="schema">' + ''.join(f'<li>{a}<h3>{b}</h3><p>{c}</p></li>' for a, (b, c) in zip(d, t)) + '</ol><ul class="legenda">' + ''.join(f'<li><i style="background:{c};box-shadow:inset 0 0 0 1px #87928d"></i>{n}</li>' for c, n in l) + '</ul>'

# ---------------------------------------------------------------- Home
SETT = [('Automotive', 'pannello-porta', 'Pannello porta di un’auto', 'Componenti per interni e parti tecniche, con i controlli che il settore richiede.'),
        ('Moto e scooter', 'comando-moto', 'Comandi e strumentazione di uno scooter', 'Particolari estetici e strutturali per il settore motoristico.'),
        ('Casalinghi ed elettrodomestici', 'contenitori', 'Contenitori da cucina trasparenti con coperchio arancione', 'Pezzi a vista e parti funzionali, in grandi e piccole serie.'),
        ('Packaging e imballaggi', 'pezzi-bianchi', 'Piccoli componenti bianchi in plastica stampata', 'Tappi, contenitori e imballi studiati sul prodotto.'),
        ('Componentistica industriale', 'ingranaggi', 'Ingranaggi neri in primo piano', 'Articoli tecnici in tecnopolimero, anche con inserti in metallo.')]
def home():
    return f"""<section class="apre">{video('robot','Braccio robotizzato che preleva pezzi in un reparto di produzione',True)}<div class="largo"><h1>La cura si vede al montaggio</h1>
<div><p class="intro">Stampiamo componenti in plastica su 22 presse, da 100 a 1800 tonnellate. Li controlliamo in sede e te li mandiamo pronti per la linea.</p><div class="fila">{btn('contatti/','Chiedi un preventivo')}{btn('tecnologie/','Le tecnologie','b')}</div></div></div></section>
{scala()}
<section class="sez"><div class="largo duo"><div class="t"><h2>Organizzati come una grande, flessibili come una piccola</h2><p class="intro">Seguiamo grandi commesse automotive e progetti di nicchia con la stessa cura, perché il lavoro decisivo lo facciamo prima di accendere la pressa.</p><p>Studiamo i materiali, correggiamo il disegno dove serve e trasformiamo l'idea in un prototipo. Così in produzione gli imprevisti sono pochi e i tempi quelli concordati.</p>{va('azienda/','Conosci l’azienda')}</div>{fig('pezzo-blu','Tastatore che misura un pezzo blu stampato in ATIS','Un pezzo stampato in ATIS durante il controllo dimensionale')}</div></section>
<section class="sez tenue"><div class="largo">{capo('Quattro modi di stampare','La tecnologia si sceglie in base al pezzo: peso, estetica, inserti, numero di materiali.')}{righe(TEC)}</div></section>
<section class="panoramica">{video('granuli','Granuli di plastica che scendono in una tramoggia')}</section>
<section class="sez"><div class="largo">{capo('Per chi stampiamo','Siamo partiti dai componenti per mobili. Oggi lavoriamo per settori molto diversi, con clienti come Piaggio, Dab e Inalfa.')}
<ul class="mosaico">{''.join(f'<li><a href="{u("settori/")}#{re.sub("[^a-z]+","-",t.lower())}"><span class="foto" style="display:block">{img(n, a, "(max-width:620px) 100vw, 50vw")}</span><h3>{t}</h3><p>{d}</p></a></li>' for t, n, a, d in SETT)}</ul></div></section>
<section class="sez buio"><div class="largo duo gira"><div>{video('magazzino','Corsia di un magazzino con scaffalature alte')}</div><div class="t"><h2>Il magazzino lo facciamo noi</h2><p class="intro">Oltre 14.000 metri quadrati coperti, usati soprattutto per lo stoccaggio.</p><p>Concludiamo la produzione, conserviamo i componenti e te li mandiamo nelle quantità e nei giorni concordati. Tu ricevi solo quello che monti.</p>{va('servizi/customer-lead-time/','Come funziona il Customer Lead Time')}</div></div></section>
<section class="sez"><div class="largo">{capo('Prova a stimare la pressa','Inserisci le misure del pezzo e il materiale: hai subito un’idea della forza di chiusura necessaria.')}{pressa()}</div></section>
{chiusa()}"""

def pressa():
    n = lambda i, l, v, e='': f'<div class="campo"><label for="{i}">{l}</label><input id="{i}" inputmode="decimal" value="{v}" autocomplete="off" {e}></div>'
    return f"""<div class="arnese"><form id="pressa" aria-label="Stima della forza di chiusura"><div class="coppia">{n('lun','Lunghezza, mm','320')}{n('lar','Larghezza, mm','210')}</div>
<div class="coppia">{n('pieno','Superficie piena, %','80')}{n('imp','Impronte','1')}</div>
<div class="campo"><label for="mat">Materiale</label><select id="mat"><option value="pp">Polipropilene o polietilene</option><option value="abs">ABS</option><option value="pa">Nylon</option><option value="tec">Tecnopolimeri</option></select></div></form>
<div class="out"><p>Forza di chiusura indicativa</p><p class="val" id="p-val" aria-live="polite">–</p><div><div class="barra"><i id="p-barra"></i></div><ol aria-hidden="true"><li>100 t</li><li>1800 t</li></ol></div><dl><div><dt>Area proiettata totale</dt><dd id="p-area">–</dd></div></dl><p id="p-esito"></p><p><a class="va" id="porta" href="{u('contatti/')}">Porta questi dati nella richiesta{ico('freccia')}</a></p></div></div>
<p class="nota" style="margin-top:20px">Calcolo di massima: area vista dall'alto per una pressione tipica del materiale, tra 0,28 e 1,12 tonnellate per centimetro quadrato. Spessori, percorso del flusso e punto di iniezione possono spostare il risultato: la scelta vera si fa sul modello 3D.</p>"""

s.pagina('', 'ATIS, stampaggio di componenti in plastica a Montaione', 'Progettazione, stampaggio a iniezione e magazzino di componenti in plastica per automotive, casalinghi e industria. 22 presse da 100 a 1800 tonnellate.', home)

# ---------------------------------------------------------------- Azienda
s.pagina('azienda/', 'Chi siamo', 'ATIS stampa componenti in plastica a Montaione: 22 presse, oltre 14.000 metri quadrati coperti, ufficio tecnico e controllo qualità interni.', lambda: f"""{titolo('Cura dei dettagli e grandi capacità produttive','ATIS è specializzata nello stampaggio di materie plastiche. Abbiamo investito in macchine e competenze per seguire progetti complessi, restando agili nelle decisioni.',[('Azienda',''),])}
{panor(video('robot-linea','Robot giallo al lavoro su una linea automatica',True))}
<section class="sez"><div class="largo"><h2 class="sr">I numeri</h2><dl class="cifre"><div><dt>presse a iniezione</dt><dd>22</dd></div><div><dt>tonnellate, la pressa più grande</dt><dd>1800</dd></div><div><dt>metri quadrati coperti</dt><dd>14.000</dd></div><div><dt>metri quadrati di sede</dt><dd>30.000</dd></div></dl></div></section>
<section class="sez tenue"><div class="largo duo"><div class="t"><h2>Il metodo comincia prima della produzione</h2><p class="intro">Conoscere i materiali e saper leggere un progetto conta quanto avere la pressa giusta.</p><p>Nella fase iniziale mettiamo a disposizione la nostra esperienza: dalla scelta della plastica alla forma del pezzo, fino al prototipo. È così che sono nate collaborazioni lunghe con grandi industrie italiane ed estere, e anche lavori di nicchia in cui i volumi sono piccoli e la precisione è alta.</p>{va('servizi/ingegnerizzazione/','Come lavora l’ufficio tecnico')}</div>{fig('stampi-scaffale','Stampi in acciaio ordinati su una scaffalatura')}</div></section>
<section class="sez"><div class="largo duo gira">{fig('superficie-nera','Superficie nera goffrata di un componente stampato','Finitura goffrata di un componente ATIS')}<div class="t"><h2>Tutto dentro la stessa sede</h2><p>Stampaggio, controlli, eventuali correzioni e magazzino sono nello stesso posto. I tempi si accorciano e ogni componente arriva pronto per la catena di montaggio.</p>{lista(['Ufficio progettazione e prototipi','Reparto stampaggio con 22 presse','Controllo qualità interno','Magazzino dedicato ai clienti'])}</div></div></section>
<section class="sez tenue stretta"><div class="largo">{righe([(t,p,d) for (t,p,_),d in zip(AZ[1:],['Dal laboratorio con una sola pressa a oggi','Il nostro modo di lavorare, in due parole','ISO 9001 e la norma dell’automotive','Le regole che valgono per tutti noi','Le persone che cerchiamo'])])}</div></section>
{chiusa()}""", briciole=[('Azienda', 'azienda/')])
B = lambda t: [('Azienda', 'azienda/'), (t, '')]

s.pagina('azienda/storia/', 'Storia', 'Da un laboratorio artigiano degli anni Sessanta con una sola pressa a un’azienda con 22 presse e clienti automotive.', lambda: f"""{titolo('Una sola pressa, e le dosi fatte a mano','Negli anni Sessanta la plastica era una novità e il mercato era pieno di energia. Noi abbiamo cominciato così.',B('Storia'))}
{panor(video('granuli-mano','Mano che raccoglie granuli di polimero da un contenitore',True))}
<section class="sez"><div class="largo"><h2 class="sr">Le tappe</h2><ol class="tempi">
<li><b>Anni Sessanta</b><p>Nasce un piccolo laboratorio artigiano. Lavora la plastica soprattutto per il settore dell'arredamento, con un'unica pressa per ogni tipo di lavorazione.</p></li>
<li><b>Primi anni Settanta</b><p>Il laboratorio diventa azienda. La sede si sposta vicino a Castelfiorentino e si allarga, arrivano macchine più precise.</p></li>
<li><b>Dal 1998</b><p>Inizia il percorso delle certificazioni: prima la ISO 9001, poi la norma specifica per l'automotive.</p></li>
<li><b>Oggi</b><p>22 presse da 100 a 1800 tonnellate, un ufficio tecnico interno e clienti in Italia e all'estero.</p></li></ol></div></section>
<section class="sez tenue"><div class="largo duo"><div class="t"><h2>Quello che non è cambiato</h2><p class="intro">Conoscere a fondo i materiali e capire bene ogni progetto era decisivo allora e lo è ancora.</p><p>Nel tempo sono cambiati i settori: casalinghi, elettrodomestici, motori, industria, automotive. È rimasta l'abitudine di guardare il pezzo prima della commessa.</p></div>{fig('pezzo-controllo','Punta di misura al centro di un pezzo blu')}</div></section>
{chiusa()}""", briciole=B('Storia'))

s.pagina('azienda/i-care/', 'I Care', 'I Care è il principio con cui lavoriamo: accuratezza, rispetto dei tempi, attenzione alle persone e all’ambiente.', lambda: f"""{titolo('I Care: prendersi cura del lavoro','È la frase che ci descrive meglio. Vuol dire accuratezza, rispetto per quello che facciamo e per quello che il cliente si aspetta.',B('I Care'))}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><ul class="righe">
<li><div class="r"><h2 style="font-size:clamp(25px,2.2vw,36px)">Qualità prima dei volumi</h2><p>Preferiamo fare bene i pezzi che ci impegniamo a fare, nei tempi promessi. La crescita viene dopo.</p></div></li>
<li><div class="r"><h2 style="font-size:clamp(25px,2.2vw,36px)">Persone messe in condizione di lavorare bene</h2><p>L'organizzazione interna serve a questo: ognuno ha gli strumenti e le informazioni per rispettare gli standard richiesti.</p></div></li>
<li><div class="r"><h2 style="font-size:clamp(25px,2.2vw,36px)">Ambiente</h2><p>Abbiamo investito sulla sede per ridurne l'impatto e renderla quasi autonoma dal punto di vista energetico. Anche la tecnologia aiuta: l'iniezione assistita da gas consuma circa il 30% di energia in meno per ciclo.</p></div></li>
<li><div class="r"><h2 style="font-size:clamp(25px,2.2vw,36px)">Etica</h2><p>Collaboratori, clienti e fornitori trovano le stesse regole, scritte nel codice etico. {va('azienda/codice-etico/','Leggi di che cosa parla')}</p></div></li></ul></section>
{panor(img('superficie-nera','Dettaglio di una superficie stampata nera'))}{chiusa()}""", briciole=B('I Care'))

s.pagina('azienda/certificazioni/', 'Certificazioni', 'ATIS è certificata ISO 9001 e secondo la norma di qualità dell’automotive da oltre vent’anni.', lambda: f"""{titolo('Certificati da oltre vent’anni','Mantenere gli stessi standard per tanto tempo è la garanzia più concreta che possiamo dare a chi ci sceglie per la prima volta.',B('Certificazioni'))}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><ul class="righe">
<li><div class="r"><h2 style="font-size:clamp(28px,2.6vw,44px)">ISO 9001</h2><p>Riguarda il sistema di gestione della qualità: come pianifichiamo il lavoro, lo controlliamo e correggiamo quello che non va.</p></div></li>
<li><div class="r"><h2 style="font-size:clamp(28px,2.6vw,44px)">ISO/TS 16949</h2><p>È la norma di qualità nata per i fornitori dell'automotive, oggi pubblicata come IATF 16949. Chiede di prevenire i difetti e di tenere sotto controllo ogni variazione del processo.</p></div></li></ul>
<p class="nota" style="margin-top:30px">Ti serve una copia dei certificati in corso di validità per la qualifica fornitori? {va('contatti/','Chiedila al nostro ufficio')}</p></section>
<section class="sez tenue"><div class="largo duo"><div class="t"><h2>Che cosa cambia per te</h2>{lista(['Ogni lotto segue controlli concordati prima di partire','La documentazione per l’omologazione del componente è già prevista','I pezzi arrivano in linea già verificati'])}{va('servizi/qualita/','Il controllo qualità')}</div>{fig('calibro','Calibro appoggiato su un piano di lavoro in metallo')}</div></section>{chiusa()}""", briciole=B('Certificazioni'))

s.pagina('azienda/codice-etico/', 'Codice etico', 'Il codice etico di ATIS: regole di correttezza, sostenibilità, rispetto dei diritti e trasparenza.', lambda: f"""{titolo('La guida di ogni nostra scelta','Il codice etico raccoglie i principi con cui trattiamo collaboratori, clienti, fornitori e la comunità in cui lavoriamo.',B('Codice etico'))}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><ul class="righe">
{''.join(f'<li><div class="r"><h2 style="font-size:clamp(25px,2.2vw,36px)">{t}</h2><p>{x}</p></div></li>' for t,x in [('Eticità','Le decisioni aziendali rispettano le persone e le imprese che lavorano con noi.'),('Sostenibilità','Teniamo conto dell’effetto delle nostre attività sull’ambiente e sul territorio.'),('Rispetto dei diritti','Vale per chi lavora in azienda e lungo tutta la catena di fornitura.'),('Trasparenza e chiarezza','Impegni, tempi e condizioni sono scritti e comprensibili.')])}</ul>
<p style="margin-top:34px"><a class="btn" href="mailto:{MAIL}?subject=Richiesta%20codice%20etico">Chiedi il documento completo</a></p></section>{chiusa()}""", briciole=B('Codice etico'))

s.pagina('azienda/lavora-con-noi/', 'Lavora con noi', 'Candidati in ATIS: cerchiamo persone con competenze nello stampaggio, nella progettazione e nella qualità.', lambda: f"""{titolo('Le persone valgono più delle macchine','Cerchiamo chi ha voglia di far crescere l’azienda con le proprie capacità, in un gruppo organizzato e abituato a collaborare.',B('Lavora con noi'))}
{panor(video('linea','Linea automatica di assemblaggio in movimento',True))}
<section class="sez"><div class="largo modulo"><div><h2>Mandaci la tua candidatura</h2><p style="margin:16px 0 34px;max-width:56ch">Compila i campi: si apre il tuo programma di posta con il messaggio pronto. Ricordati di allegare il curriculum.</p>
<form data-mail="{MAIL}" data-oggetto="Candidatura dal sito"><div class="coppia">{campo('nome','Nome e cognome',req=True,extra='autocomplete="name"')}{campo('email','Email','email',True,'autocomplete="email"')}</div><div class="coppia">{campo('tel','Telefono','tel',extra='autocomplete="tel"')}{campo('ruolo','Ruolo che ti interessa')}</div>{campo('messaggio','La tua esperienza, in breve','area',True)}<button class="btn" type="submit">Prepara la candidatura</button><p class="esito" role="status"></p></form></div>
<div class="t"><h2 style="font-size:clamp(25px,2.2vw,36px)">Che cosa trovi</h2>{lista(['Una squadra che collabora','Un’organizzazione strutturata, con la versatilità di una piccola impresa','Clienti solidi in settori diversi','Un lavoro in cui la cura conta più della quantità'])}</div></div></section>""", briciole=B('Lavora con noi'))

# ---------------------------------------------------------------- Tecnologie
s.pagina('tecnologie/', 'Tecnologie', 'Stampaggio a iniezione, iniezione assistita da gas, costampaggio e bicomponente su 22 presse da 100 a 1800 tonnellate.', lambda: f"""{titolo('Una tecnologia per ogni pezzo','Lavoriamo polipropilene, polietilene, nylon, ABS e tecnopolimeri, con tecniche diverse a seconda di quello che il componente deve fare.',[('Tecnologie','')])}
{panor(video('stampo','Fresa che lavora il metallo di uno stampo',True))}{scala()}
<section class="sez"><div class="largo"><h2 class="sr">Le tecnologie</h2>{righe(TEC + [('Materiali', 'materiali/', 'Come si scelgono le plastiche, con una tabella per confrontarle')])}</div></section>
<section class="sez tenue"><div class="largo">{capo('Quale scegliere')}<div class="scorri" tabindex="0" role="region" aria-label="Tabella delle tecnologie"><table class="tab impila"><thead><tr><th scope="col">Se il pezzo</th><th scope="col">Conviene valutare</th><th scope="col">Perché</th></tr></thead><tbody>
{''.join(f'<tr><th scope="row" style="white-space:normal">{a}</th><td data-t="Conviene valutare"><a href="{u(p)}">{b}</a></td><td data-t="Perché">{c}</td></tr>' for a,b,p,c in [('è spesso, lungo o deve pesare poco','Iniezione assistita da gas','tecnologie/gas/','Il centro resta vuoto e la superficie non fa ritiri.'),('ha boccole, perni o parti metalliche','Costampaggio','tecnologie/costampaggio/','L’inserto è bloccato nella plastica già in stampo.'),('unisce due colori o parti rigide e morbide','Bicomponente','tecnologie/bicomponente/','I due materiali escono uniti, senza montaggio.'),('è di un solo materiale','Stampaggio a iniezione','tecnologie/iniezione/','È il processo più rapido ed economico in serie.')])}</tbody></table></div></div></section>{chiusa()}""", briciole=[('Tecnologie', 'tecnologie/')])
T = lambda t: [('Tecnologie', 'tecnologie/'), (t, '')]
def altre(qui): return f'<section class="sez stretta"><div class="largo"><h2 style="margin-bottom:28px;font-size:clamp(26px,2.2vw,36px)">Le altre tecnologie</h2>{righe([x for x in TEC if x[1] != qui])}</div></section>'

s.pagina('tecnologie/iniezione/', 'Stampaggio a iniezione', 'Stampaggio a iniezione di componenti in plastica su 22 presse da 100 a 1800 tonnellate, da pezzi piccolissimi a grandi dimensioni.', lambda: f"""{titolo('Stampaggio a iniezione','La plastica fusa entra nello stampo chiuso, si raffredda e diventa pezzo. Lo facciamo su 22 presse, per componenti piccolissimi o di grandi dimensioni.',T('Stampaggio a iniezione'),btn('strumenti/','Stima la pressa'))}
{panor(video('granuli','Granuli di plastica che scendono in una tramoggia',True))}{scala()}
<section class="sez"><div class="largo duo"><div class="t"><h2>Pensato per commesse complesse</h2><p class="intro">Volumi alti, precisione, consegne fisse: è il lavoro che facciamo ogni giorno.</p><p>Prima di partire definiamo insieme i parametri di controllo. In produzione ogni pezzo viene valutato rispetto a quei parametri e parte solo se li rispetta.</p>{va('servizi/qualita/','Come controlliamo')}</div>{fig('pezzi-bianchi','Componenti bianchi stampati a iniezione')}</div></section>
{altre('tecnologie/iniezione/')}{chiusa()}""", briciole=T('Stampaggio a iniezione'))

def tecnica(p, t, descr, intro, k, h2, testo, elenco, n, alt, extra=''):
    s.pagina(p, t, descr, lambda: f"""{titolo(t,intro,T(t))}
<section class="sez tenue"><div class="largo">{capo('Come funziona, in sezione','Tre momenti del ciclo, visti tagliando lo stampo a metà.')}{schema(k)}</div></section>
<section class="sez"><div class="largo duo"><div class="t"><h2>{h2}</h2><p>{testo}</p>{lista(elenco)}</div>{fig(n, alt)}</div></section>{extra}{altre(p)}{chiusa()}""", briciole=T(t))
tecnica('tecnologie/gas/', 'Iniezione assistita da gas', 'Gas Assisted Injection Moulding: l’azoto svuota il pezzo. Componenti leggeri, stabili, senza ritiri e con meno energia per ciclo.', 'Insieme alla plastica si inietta azoto puro. Il gas svuota il pezzo dall’interno: il materiale resta solo dove serve, all’esterno.', 'gas',
 'Leggero e resistente', 'È la soluzione per pezzi spessi come maniglie, leve, telai e profili, che stampati pieni peserebbero troppo e mostrerebbero avvallamenti.',
 ['Nessun ritiro visibile del materiale', 'Stabilità dimensionale e planarità molto alte', 'Raffreddamento più rapido', 'Articoli più leggeri', 'Circa 30% di energia in meno per ogni ciclo'], 'maniglia-auto', 'Maniglia interna di un’auto')
tecnica('tecnologie/costampaggio/', 'Costampaggio', 'Costampaggio metallo e plastica, plastica su plastica, multicolore e multicomponente.', 'Un inserto entra nello stampo e la plastica gli si forma attorno. Metallo e polimero, o plastiche diverse, diventano un solo componente.', 'co',
 'Che cosa possiamo unire', 'Usiamo presse ad alta efficienza meccanica e micrometrica, che posizionano e avvolgono l’inserto con precisione.',
 ['Metallo e plastica a iniezione', 'Oggetti in plastica dentro altri accessori plastici', 'Colate di plastica su pezzi di altre materie plastiche', 'Unione di due oggetti in plastica', 'Leghe diverse con materiali plastici', 'Costampaggio multicolore e multicomponente'], 'ingranaggi', 'Ingranaggi neri con anima in metallo')
tecnica('tecnologie/bicomponente/', 'Stampaggio bicomponente', 'Due materiali o due colori iniettati nello stesso stampo: estetica, precisione e meno assemblaggio.', 'Due plastiche diverse vengono iniettate nello stesso stampo. Colori, parti rigide e parti morbide escono già unite.', 'bi',
 'Meno passaggi, pezzo più pulito', 'I due materiali si saldano mentre si formano. Le giunzioni sono precise e si evitano incollaggi e montaggi successivi.',
 ['Forte resa estetica', 'Grande precisione nelle giunzioni', 'Più funzioni in un solo componente', 'Niente assemblaggio, tempi più brevi'], 'comandi-porta', 'Comandi e rivestimento nero di una portiera')

MAT = [('PP', 'Polipropilene', 'urti leggero umido economico', 'Leggero, resiste a molti agenti chimici, sopporta pieghe ripetute.', 'Contenitori, cerniere integrate, interni auto'),
       ('PE', 'Polietilene', 'urti leggero umido economico freddo', 'Flessibile e tenace anche alle basse temperature.', 'Tappi, imballaggi, casalinghi'),
       ('PA', 'Nylon', 'calore attrito meccanica urti', 'Robusto, regge calore e attrito. Assorbe umidità: va previsto nel progetto.', 'Ingranaggi, boccole, parti sotto carico'),
       ('ABS', 'ABS', 'estetica urti meccanica', 'Rigido, con superfici regolari. Si vernicia e si finisce bene.', 'Carter, scocche, parti a vista'),
       ('Tecno', 'Tecnopolimeri', 'calore attrito meccanica estetica', 'Famiglia di materiali ad alte prestazioni, anche caricati con fibre.', 'Componenti tecnici che sostituiscono il metallo')]
ESI = [('urti', 'Resiste agli urti'), ('calore', 'Lavora al caldo'), ('attrito', 'Scorre o ingrana'), ('estetica', 'Resta a vista'), ('umido', 'Sta a contatto con l’acqua'), ('leggero', 'Deve pesare poco'), ('meccanica', 'Porta un carico')]
s.pagina('materiali/', 'Materiali', 'Polipropilene, polietilene, nylon, ABS e tecnopolimeri: come si scelgono i materiali per lo stampaggio a iniezione.', lambda: f"""{titolo('Prima il materiale, poi la forma','La plastica giusta dipende da dove andrà il pezzo e da che cosa dovrà sopportare. Scegli le esigenze e guarda quali restano.',[('Materiali','')])}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><div class="filtri" id="esigenze" role="group" aria-label="Esigenze del pezzo">{''.join(f'<button type="button" aria-pressed="false" data-q="{k}">{t}</button>' for k,t in ESI)}</div><p id="m-esito" role="status" style="margin-bottom:26px;font-weight:600">Scegli una o più esigenze per restringere la scelta.</p>
<table class="tab impila" id="materiali"><thead><tr><th scope="col">Materiale</th><th scope="col">Come si comporta</th><th scope="col">Usi tipici</th></tr></thead><tbody>{''.join(f'<tr data-q="{q}" data-nome="{n.lower() if n not in ("ABS",) else n}"><th scope="row">{n}</th><td data-t="Come si comporta">{x}</td><td data-t="Usi tipici">{y}</td></tr>' for _,n,q,x,y in MAT)}</tbody></table>
<p class="nota" style="margin-top:26px">Sono indicazioni generali. Ogni famiglia ha molti gradi, con additivi e cariche diversi: la scelta finale la fa l'ufficio tecnico insieme a te.</p></section>
{panor(video('granuli-mano','Mano che raccoglie granuli di polimero'))}{chiusa('Non sai quale materiale scegliere?','Descrivici l’ambiente in cui lavora il pezzo e gli sforzi che riceve. Ti proponiamo noi il materiale, con le alternative.')}""", briciole=[('Materiali', 'materiali/')])

# ---------------------------------------------------------------- Servizi
s.pagina('servizi/', 'Servizi', 'Consulenza, progettazione, ingegnerizzazione, prototipi, imballaggio, produzione, magazzino e controllo qualità per componenti in plastica.', lambda: f"""{titolo('Dalla consulenza alla consegna','Puoi affidarci tutto il percorso o solo una parte. Questo è l’ordine in cui di solito si lavora.',[('Servizi','')])}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><ol class="fasi">
{''.join(f'<li><h2 style="font-size:clamp(24px,2vw,34px)">{t}</h2><p>{x}</p></li>' for t,x in [
('Consulenza','Ti indichiamo le tecniche e le soluzioni più adatte al risultato che cerchi: resa estetica, durata, flessibilità.'),
('Progettazione','Un ufficio interno affianca il tuo o progetta il componente da zero. Se ci mandi un disegno, segnaliamo i miglioramenti possibili.'),
('Ingegnerizzazione','È il passaggio dal progetto al pezzo producibile. Qui si vedono le difficoltà in anticipo e si risolvono prima del prototipo.'),
('Prototipazione','Realizziamo prototipi per nuove linee o per esigenze specifiche, così puoi verificare il pezzo prima di fare lo stampo definitivo.'),
('Imballaggio','Studiamo il layout degli imballi sul componente: arriva integro e i costi di spedizione restano sotto controllo.'),
('Produzione','22 presse e un’organizzazione interna pensata per rispettare i tempi e gli standard richiesti dal progetto.'),
('Controllo qualità','Verifichiamo i pezzi internamente, secondo parametri concordati. Ricevi articoli pronti da montare.'),
('Customer Lead Time','Teniamo noi il magazzino e pianifichiamo quantità e cadenza delle consegne su quello che ti serve davvero.')])}</ol></section>
<section class="sez tenue"><div class="largo">{capo('I tre servizi che ci chiedono di più')}{righe([('Ingegnerizzazione','servizi/ingegnerizzazione/','Progetto 3D, prototipi e stampi seguiti da un unico ufficio'),('Customer Lead Time','servizi/customer-lead-time/','Produciamo, conserviamo e consegniamo quando ti serve'),('Controllo qualità','servizi/qualita/','Ogni pezzo valutato sui parametri concordati')])}</div></section>{chiusa()}""", briciole=[('Servizi', 'servizi/')])
S = lambda t: [('Servizi', 'servizi/'), (t, '')]
s.pagina('servizi/ingegnerizzazione/', 'Ingegnerizzazione', 'Progettazione 3D, prototipi, progettazione e realizzazione degli stampi, layout dell’imballo: l’ufficio tecnico di ATIS.', lambda: f"""{titolo('Dall’idea al progetto esecutivo','L’ingegnerizzazione è una delle fasi più importanti e una delle nostre specialità. È qui che si decidono qualità, costi e tempi.',S('Ingegnerizzazione'))}
{panor(video('cad','Modello 3D di un macchinario sullo schermo di un progettista',True))}
<section class="sez"><div class="largo duo"><div class="t"><h2>Un ufficio che ti segue in ogni fase</h2><p class="intro">Tecniche di produzione, materiali, stampi: le risposte arrivano dallo stesso gruppo di persone.</p><p>In questo modo gli imprevisti si riducono al minimo e tempi e qualità restano quelli previsti dal progetto.</p></div><div>{lista(['Progettazione e disegno 3D','Prototipi','Progettazione e realizzazione degli stampi','Studio del layout di imballaggio','Consegna del prodotto finito nei tempi richiesti'])}</div></div></section>
<section class="sez buio"><div class="largo">{capo('Che cosa controlliamo su un disegno')}<ul class="righe"><li><div class="r"><h3>Criticità del prodotto finito</h3><p>Partecipiamo agli studi iniziali e segnaliamo i punti deboli prima che diventino costi.</p></div></li><li><div class="r"><h3>Materia prima</h3><p>Cerchiamo l'equilibrio fra costo, prestazioni e lavorabilità.</p></div></li><li><div class="r"><h3>Comportamento in stampo</h3><p>Analizziamo i fattori che influenzano l'iniezione e la funzionalità del pezzo.</p></div></li><li><div class="r"><h3>Documentazione</h3><p>Prepariamo i documenti necessari all'omologazione del componente.</p></div></li></ul></div></section>
<section class="sez"><div class="largo duo gira">{fig('stampi-scaffale','Stampi ordinati in magazzino')}<div class="t"><h2>Che cosa ci serve per partire</h2>{lista(['Un file 3D o un disegno, anche di massima','La funzione del pezzo e dove viene montato','I pezzi previsti per anno','Eventuali norme o capitolati da rispettare'])}{btn('contatti/','Invia il progetto')}</div></div></section>""", briciole=S('Ingegnerizzazione'))

def scorta():
    n = lambda i, l, v, a='': f'<div class="campo"><label for="{i}">{l}</label><input id="{i}" inputmode="decimal" value="{v}" autocomplete="off"></div>'
    return f"""<div class="arnese"><form id="scorta" aria-label="Piano delle consegne">{n('mese','Pezzi che monti in un mese','10000')}{n('cons','Consegne al mese','4')}{n('sic','Scorta di sicurezza, in settimane','2')}</form>
<div class="out"><p>A ogni consegna ricevi</p><p class="val" id="s-val" aria-live="polite">–</p><div class="colonne" id="s-col" aria-hidden="true"></div><dl><div><dt>Frequenza</dt><dd id="s-ogni">–</dd></div><div><dt>Scorta di sicurezza in ATIS</dt><dd id="s-sic">–</dd></div><div><dt>Magazzino massimo in ATIS</dt><dd id="s-max">–</dd></div></dl></div></div>"""
s.pagina('servizi/customer-lead-time/', 'Customer Lead Time', 'ATIS produce, conserva i componenti in oltre 14.000 metri quadrati coperti e consegna nelle quantità e nei giorni concordati.', lambda: f"""{titolo('Ricevi solo i pezzi che monti','Produciamo il lotto completo, lo teniamo nel nostro magazzino e te lo consegniamo a cadenza, secondo il tuo piano di montaggio.',S('Customer Lead Time'))}
{panor(video('magazzino','Corsia di un magazzino industriale',True))}
<section class="sez"><div class="largo"><ol class="fasi"><li><h2 style="font-size:clamp(24px,2vw,34px)">Pianifichiamo</h2><p>Definiamo insieme quantità, cadenza e scorta minima per ogni componente.</p></li><li><h2 style="font-size:clamp(24px,2vw,34px)">Produciamo e controlliamo</h2><p>Chiudiamo tutto il ciclo produttivo, così il materiale è pronto prima che ti serva.</p></li><li><h2 style="font-size:clamp(24px,2vw,34px)">Conserviamo</h2><p>I pezzi restano al sicuro da noi e non occupano spazio nella tua sede.</p></li><li><h2 style="font-size:clamp(24px,2vw,34px)">Consegniamo</h2><p>Spediamo negli slot concordati. Il tuo assemblaggio non si ferma.</p></li></ol></div></section>
<section class="sez tenue"><div class="largo">{capo('Prova con i tuoi numeri','Un esempio per capire quanto arriverebbe a ogni consegna e quanto resterebbe da noi.')}{scorta()}<p class="nota" style="margin-top:20px">Le colonne mostrano il magazzino in ATIS prima di ogni consegna del mese. È una simulazione: il piano vero si concorda sulla commessa.</p></div></section>{chiusa()}""", briciole=S('Customer Lead Time'))
s.pagina('servizi/qualita/', 'Controllo qualità', 'Controllo qualità interno su ogni componente, secondo parametri concordati con il cliente. Certificazioni ISO 9001 e automotive.', lambda: f"""{titolo('Pronti per la catena di montaggio','Il nostro obiettivo è semplice da dire: ogni componente deve poter essere montato appena arriva da te.',S('Controllo qualità'))}
{panor(img('pezzo-blu','Tastatore che misura un pezzo blu stampato in ATIS',subito=True))}
<section class="sez"><div class="largo duo" style="align-items:start"><div class="t"><h2>Un controllo interno, dall’inizio alla fine</h2><p class="intro">Il sistema monitora, valuta e certifica la conformità di ogni accessorio rispetto al livello atteso.</p><p>Se un pezzo va corretto lo facciamo qui, senza spostarlo. I tempi si accorciano e la responsabilità resta una sola.</p></div><div>{lista(['Parametri di accettazione concordati con te','Misure dimensionali e verifica della superficie','Eventuali modifiche eseguite internamente','Documentazione per la tua qualifica fornitori'])}{va('azienda/certificazioni/','Le certificazioni')}</div></div></section>{chiusa()}""", briciole=S('Controllo qualità'))

# ---------------------------------------------------------------- Settori
FILM = {'Automotive': None, 'Moto e scooter': 'moto'}
DET = {'Automotive': ('È il settore in cui ci siamo specializzati di più. Collaboriamo da anni con fornitori e costruttori, dalla prototipazione alla consegna in cadenza.', ['Rivestimenti e particolari interni', 'Componenti con inserti metallici', 'Documentazione per l’omologazione']),
       'Moto e scooter': ('Carter, supporti e parti a vista devono resistere a vibrazioni, sole e pioggia. Scegliamo materiali e finiture di conseguenza.', ['Parti estetiche', 'Particolari strutturali alleggeriti', 'Costampaggi con metallo']),
       'Casalinghi ed elettrodomestici': ('Qui contano la superficie, il colore e la ripetibilità: il millesimo pezzo deve essere uguale al primo.', ['Contenitori e accessori', 'Scocche e manopole', 'Pezzi bicolore']),
       'Packaging e imballaggi': ('Produciamo imballi e li studiamo anche per proteggere i componenti che stampiamo.', ['Tappi e chiusure', 'Contenitori', 'Imballi su misura del prodotto']),
       'Componentistica industriale': ('Articoli tecnici per pompe, macchine e impianti, dove il tecnopolimero può prendere il posto del metallo.', ['Ingranaggi e boccole', 'Corpi e supporti', 'Piccole serie accurate'])}
s.pagina('settori/', 'Settori', 'Componenti in plastica per automotive, moto e scooter, casalinghi, elettrodomestici, packaging e industria.', lambda: titolo('Specializzati nel pezzo, versatili nei settori','Lavoriamo su componenti grandi e piccolissimi, per mercati con esigenze molto diverse.',[('Settori','')]) + ''.join(f"""<section class="sez{' tenue' if i % 2 == 0 else ''}" id="{re.sub('[^a-z]+','-',t.lower())}"><div class="largo duo{' gira' if i % 2 else ''}">{'<div class="t">' if i % 2 == 0 else ''}{f'<h2>{t}</h2><p class="intro">{DET[t][0]}</p>{lista(DET[t][1])}</div>' if i % 2 == 0 else ''}{f'<div>{video(FILM[t], a)}</div>' if FILM.get(t) else fig(n, a)}{f'<div class="t"><h2>{t}</h2><p class="intro">{DET[t][0]}</p>{lista(DET[t][1])}</div>' if i % 2 else ''}</div></section>""" for i, (t, n, a, _) in enumerate(SETT)) + chiusa(), briciole=[('Settori', 'settori/')])

s.pagina('strumenti/', 'Strumenti', 'Calcolo indicativo della forza di chiusura per lo stampaggio a iniezione e simulazione delle consegne programmate.', lambda: f"""{titolo('Due conti utili prima di chiamarci','Servono a farti un’idea. Se vuoi, i dati del primo passano direttamente nella richiesta di preventivo.',[('Strumenti','')])}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><h2 style="margin-bottom:32px">Che pressa serve per il tuo pezzo?</h2>{pressa()}</section>
<section class="sez tenue"><div class="largo"><h2 style="margin-bottom:32px">Quanti pezzi per ogni consegna?</h2>{scorta()}<p class="nota" style="margin-top:20px">Le colonne mostrano il magazzino in ATIS prima di ogni consegna del mese.</p></div></section>
<section class="sez"><div class="largo">{righe([('Quale materiale scegliere','materiali/','Parti dalle esigenze del pezzo e confronta cinque famiglie di plastiche')])}</div></section>{chiusa()}""", briciole=[('Strumenti', 'strumenti/')])

# ---------------------------------------------------------------- Magazine
ART = [('certificati-da-venti-anni', 'Certificati da venti anni', '3 settembre 2018', '2018-09-03', 'calibro', 'Calibro su un piano di lavoro', "Nel 2018 abbiamo festeggiato i venti anni di certificazione ISO.",
        ['Siamo certificati ISO 9001 e ISO/TS 16949, la norma specifica per il settore automotive. È quella che ci ha aiutato a entrare in questo mercato e a proporci come partner specializzato.', 'Per noi è un risultato importante. Dimostra quanto abbiamo investito nell’organizzazione del lavoro e nella ricerca di standard produttivi alti.', 'Mantenere questi standard per tanto tempo è un motivo di orgoglio. È anche una garanzia per i clienti di oggi e per chi ci sceglie per la prima volta.']),
       ('mercato-materie-plastiche', 'Il mercato delle materie plastiche: alcuni dati', '18 luglio 2018', '2018-07-18', 'pezzi-bianchi', 'Componenti bianchi in plastica', 'I numeri europei dal rapporto Plastics the Facts di PlasticsEurope.',
        ['Cinque Paesi esprimono circa il 60% della domanda europea di materie plastiche: Germania, Italia, Francia, Spagna e Regno Unito. La sola Germania vale circa il 25%.', 'La produzione complessiva, contando i 28 Paesi UE di allora più Norvegia e Svizzera, era stimata in 60 milioni di tonnellate. In crescita, ma sotto il picco di 65 milioni del 2007.', 'L’Europa produceva così circa un quinto della plastica mondiale. I dati si riferiscono all’edizione disponibile nel luglio 2018.']),
       ('nuova-partnership-automotive', 'Nuova partnership in ambito automotive', '16 marzo 2017', '2017-03-16', 'pannello-porta', 'Pannello porta di un’auto', 'Oltre 10.000 pezzi al mese per un nuovo modello di auto.',
        ['Abbiamo iniziato a collaborare con un’importante azienda automotive per la fornitura di componenti stampati a iniezione. Saranno montati su un nuovo modello destinato al mercato europeo.', 'La fornitura prevede oltre 10.000 pezzi al mese. Abbiamo seguito la prototipazione e l’ingegnerizzazione, prima dell’avvio della produzione.', 'Il cliente ci ha scelti per il supporto in fase di progetto e per il servizio di Customer Lead Time, costruito sulle sue necessità.'])]
s.pagina('magazine/', 'ATIS Magazine', 'Notizie, dati di settore e approfondimenti da ATIS.', lambda: f"""{titolo('ATIS Magazine','Commesse, macchinari e dati del settore, raccontati da noi.',[('Magazine','')])}
<section class="largo" style="padding-bottom:clamp(72px,8.6vw,148px)"><ul class="news">{''.join(f'<li><a href="{u("magazine/"+p+"/")}"><span class="foto" style="display:block">{img(n,a,"(max-width:1000px) 100vw, 33vw")}</span><time datetime="{iso}">{d}</time><h2 style="font-size:clamp(22px,1.7vw,28px)">{t}</h2><p style="margin-top:10px;color:var(--tenue)">{x}</p></a></li>' for p,t,d,iso,n,a,x,_ in ART)}</ul></section>{chiusa()}""", briciole=[('Magazine', 'magazine/')])
for p, t, d, iso, n, a, x, testo in ART:
    s.pagina(f'magazine/{p}/', t, x, lambda: f"""{titolo(t, x, [('Magazine','magazine/'),(t,'')])}{panor(img(n, a, subito=True))}
<section class="sez"><div class="largo"><article class="prosa"><time class="data" datetime="{iso}">{d}</time>{''.join(f'<p>{y}</p>' for y in testo)}<p>{va('magazine/','Tutti gli articoli')}</p></article></div></section>{chiusa()}""", briciole=[('Magazine', 'magazine/'), (t, '')])

# ---------------------------------------------------------------- Contatti, privacy
s.pagina('contatti/', 'Contatti e preventivi', 'Chiedi un preventivo per lo stampaggio di componenti in plastica. ATIS Srl, Via Comiti 1, Montaione (FI), telefono 0571 69391.', lambda: f"""{titolo('Raccontaci il pezzo','Bastano poche informazioni. Se hai un disegno o un file 3D, allegalo alla mail che si apre.',[('Contatti','')])}
<section class="largo modulo" style="padding-bottom:clamp(72px,8.6vw,148px)"><form data-mail="{MAIL}" data-oggetto="Richiesta di preventivo dal sito">
<fieldset data-nome="A che punto sei"><legend>A che punto sei?</legend><div class="scelte">{''.join(f'<label><input type="radio" name="fase" value="{x}"{" checked" if i == 0 else ""}>{x}</label>' for i,x in enumerate(['Ho un disegno o un file 3D','Ho un’idea da sviluppare','Ho già lo stampo','Cerco un nuovo fornitore']))}</div></fieldset>
<fieldset data-nome="Settore"><legend>Settore</legend><div class="scelte">{''.join(f'<label><input type="radio" name="settore" value="{t}">{t}</label>' for t,*_ in SETT)}<label><input type="radio" name="settore" value="Altro">Altro</label></div></fieldset>
<div class="coppia">{campo('pezzi','Pezzi per anno',extra='inputmode="numeric"')}{campo('quando','Quando ti servono')}</div>
{campo('messaggio','Descrivi il componente','area',True,aiuto='A che cosa serve, misure indicative, materiale se lo conosci.')}
<div class="coppia">{campo('azienda','Azienda',req=True,extra='autocomplete="organization"')}{campo('nome','Nome e cognome',req=True,extra='autocomplete="name"')}</div>
<div class="coppia">{campo('email','Email','email',True,'autocomplete="email"')}{campo('tel','Telefono','tel',extra='autocomplete="tel"')}</div>
<button class="btn" type="submit">Prepara la richiesta</button><p class="esito" role="status"></p><p class="nota">Il modulo prepara un messaggio nel tuo programma di posta. Niente viene inviato finché non premi invio tu.</p></form>
<dl class="recapiti"><div><dt>Telefono</dt><dd><a href="tel:+39057169391">{TEL}</a></dd></div><div><dt>Fax</dt><dd>0571 69392</dd></div><div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Sede</dt><dd>Via Comiti 1<br>50050 Montaione (FI)<br><a href="{MAPPA}" target="_blank" rel="noopener">Apri la mappa</a></dd></div><div><dt>Orario degli uffici</dt><dd>8:30–12:30<br>14:30–18:30</dd></div></dl></section>""", briciole=[('Contatti', 'contatti/')])
s.pagina('privacy/', 'Privacy e cookie', 'Informazioni su dati personali e cookie.', lambda: f"""{titolo('Privacy e cookie','Questa è una proposta di sito. Prima della pubblicazione definitiva va inserita l’informativa ufficiale dell’azienda.',[('Privacy','')])}
<section class="largo prosa" style="margin-inline:auto;padding-bottom:clamp(72px,8.6vw,148px)"><h2 style="margin-top:0">Moduli</h2><p>I moduli preparano un messaggio nel tuo programma di posta. Il sito non riceve e non conserva i dati che scrivi.</p><h2>Calcolatori</h2><p>I conti si fanno nel tuo browser. I numeri che inserisci non vengono inviati.</p><h2>Cookie</h2><p>Il sito non usa cookie di profilazione né strumenti di statistica. Caratteri, foto e filmati sono caricati dallo stesso sito.</p><h2>Titolare</h2><p>ATIS Srl, Via Comiti 1, 50050 Montaione (FI), {MAIL}.</p></section>""", briciole=[('Privacy', 'privacy/')])

# ---------------------------------------------------------------- Inglese e tedesco
def estera(L):
    r = ''.join(f'<li><div class="r"><h3>{t}</h3><p>{x}</p></div></li>' for t, x in L['tec']); sv = ''.join(f'<li><h3>{t}</h3><p>{x}</p></li>' for t, x in L['serv'])
    return f"""<section class="apre">{video('robot',L['alt'],True)}<div class="largo"><h1>{L['h1']}</h1><div><p class="intro">{L['intro']}</p><div class="fila"><a class="btn" href="#{L['c']}">{L['cta']}</a></div></div></div></section>
<section class="sez" id="{L['a']}"><div class="largo duo"><div class="t"><h2>{L['a2']}</h2><p class="intro">{L['at']}</p><p>{L['ap']}</p></div>{fig('pezzo-blu',L['fa'])}</div></section>
<section class="sez tenue stretta"><div class="largo"><h2 class="sr">{L['num']}</h2><dl class="cifre">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in L['cifre'])}</dl></div></section>
<section class="sez" id="{L['t']}"><div class="largo"><div class="capo"><h2>{L['t2']}</h2><p>{L['tp']}</p></div><ul class="righe">{r}</ul></div></section>
{panor(video('granuli',L['gr']))}
<section class="sez tenue" id="{L['s']}"><div class="largo"><div class="capo"><h2>{L['s2']}</h2><p>{L['sp']}</p></div><ol class="fasi">{sv}</ol></div></section>
<section class="sez buio" id="{L['c']}"><div class="largo chiusa"><div><h2>{L['c2']}</h2><p class="intro">{L['cp']}</p></div><div><a class="grande" href="tel:+39057169391">+39 0571 69391</a><a class="grande" href="mailto:{MAIL}">{MAIL}</a></div></div></section>"""
EN = dict(alt='Robot arm picking parts on a production line', h1='Care shows on the assembly line', intro='We mould plastic components on 22 presses, from 100 to 1800 tonnes. We check them in house and send them ready to fit. In Tuscany, since the 1960s.', cta='Request a quote', a='company', t='technologies', s='services', c='contact',
 a2='Structured like a large supplier, flexible like a small one', at='We run large automotive orders and niche projects with the same care.', ap='We study materials, improve the drawing where needed and turn an idea into a prototype. Our customers have included Piaggio, Dab and Inalfa.', fa='Probe measuring a blue part moulded by ATIS',
 num='Key figures', cifre=[('injection presses','22'),('tonnes, our largest press','1800'),('covered square metres','14,000'),('square metres in total','30,000')],
 t2='Four ways to mould', tp='We work with polypropylene, polyethylene, nylon, ABS and engineering polymers.', tec=[('Injection moulding','22 presses from 100 to 1800 tonnes, for very small and very large parts.'),('Gas-assisted injection moulding','Nitrogen hollows out the part: lighter, stable, no sink marks and about 30% less energy per cycle.'),('Overmoulding','Metal and plastic, or different plastics, joined in one component.'),('Two-component moulding','Two colours or two materials in the same mould, with no assembly.')], gr='Plastic granules pouring into a hopper',
 s2='From advice to delivery', sp='Choose the whole process or only the part you need.', serv=[('Consultancy and design','An in-house team works with yours, or designs the part from scratch.'),('Engineering and prototypes','We find and solve problems before the final mould is made.'),('Production and quality control','Every part is checked in house against agreed parameters. ISO 9001 and automotive quality standards.'),('Customer Lead Time','We hold the stock and deliver the quantities you need, on the agreed days.')],
 c2='Do you have a drawing, or just an idea?', cp='Tell us what the part has to do, how many you need and when. ATIS Srl, Via Comiti 1, 50050 Montaione (FI), Italy.')
DE = dict(alt='Roboterarm entnimmt Teile an einer Produktionslinie', h1='Sorgfalt zeigt sich in der Montage', intro='Wir fertigen Kunststoffteile auf 22 Spritzgießmaschinen von 100 bis 1800 Tonnen. Wir prüfen sie im Haus und liefern sie montagefertig. In der Toskana, seit den 1960er Jahren.', cta='Angebot anfragen', a='unternehmen', t='technologien', s='leistungen', c='kontakt',
 a2='Organisiert wie ein großer, flexibel wie ein kleiner Betrieb', at='Große Automotive-Aufträge und Nischenprojekte betreuen wir mit derselben Sorgfalt.', ap='Wir prüfen Werkstoffe, verbessern die Zeichnung, wo es nötig ist, und machen aus einer Idee einen Prototyp. Zu unseren Kunden zählten Piaggio, Dab und Inalfa.', fa='Messtaster prüft ein blaues Teil von ATIS',
 num='Zahlen', cifre=[('Spritzgießmaschinen','22'),('Tonnen, unsere größte Maschine','1800'),('Quadratmeter überdacht','14.000'),('Quadratmeter Gesamtfläche','30.000')],
 t2='Vier Verfahren', tp='Wir verarbeiten Polypropylen, Polyethylen, Nylon, ABS und technische Kunststoffe.', tec=[('Spritzguss','22 Maschinen von 100 bis 1800 Tonnen, für sehr kleine und sehr große Teile.'),('Gasinnendruck-Spritzguss','Stickstoff höhlt das Teil aus: leichter, formstabil, ohne Einfallstellen und mit rund 30 % weniger Energie pro Zyklus.'),('Umspritzen','Metall und Kunststoff oder verschiedene Kunststoffe in einem Bauteil.'),('Zweikomponenten-Spritzguss','Zwei Farben oder zwei Werkstoffe in einem Werkzeug, ohne Montage.')], gr='Kunststoffgranulat fällt in einen Trichter',
 s2='Von der Beratung bis zur Lieferung', sp='Sie können uns den ganzen Ablauf anvertrauen oder nur einen Teil.', serv=[('Beratung und Konstruktion','Unser Team arbeitet mit Ihrem zusammen oder konstruiert das Teil von Grund auf.'),('Engineering und Prototypen','Probleme lösen wir, bevor das endgültige Werkzeug gebaut wird.'),('Produktion und Qualitätskontrolle','Jedes Teil wird im Haus nach vereinbarten Merkmalen geprüft. ISO 9001 und Qualitätsnorm der Automobilindustrie.'),('Customer Lead Time','Wir halten den Bestand und liefern die benötigten Mengen an den vereinbarten Tagen.')],
 c2='Haben Sie eine Zeichnung oder erst eine Idee?', cp='Schreiben Sie uns, was das Teil leisten muss, wie viele Sie brauchen und wann. ATIS Srl, Via Comiti 1, 50050 Montaione (FI), Italien.')
s.pagina('en/', 'Plastic injection moulding in Tuscany', 'Design, injection moulding and stock management of plastic components. 22 presses from 100 to 1800 tonnes.', lambda: estera(EN), lang='en', menu=MENU_EN)
s.pagina('de/', 'Kunststoffspritzguss in der Toskana', 'Entwicklung, Spritzguss und Lagerung von Kunststoffteilen. 22 Maschinen von 100 bis 1800 Tonnen.', lambda: estera(DE), lang='de', menu=MENU_DE)
p = os.path.join(s.dir, 'de/index.html'); t = open(p, encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(t.replace('Vai al contenuto', 'Zum Inhalt').replace('aria-label="Principale"', 'aria-label="Hauptmenü"').replace('Ferma il filmato', 'Video anhalten').replace('aria-label="Menu"', 'aria-label="Menü"'))
p = os.path.join(s.dir, 'en/index.html'); t = open(p, encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(t.replace('aria-label="Principale"', 'aria-label="Main"').replace('Ferma il filmato', 'Pause video'))
print(len(s.pagine), 'pagine')
