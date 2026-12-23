"""C.A.V. Cooperativa Autotrasportatori Valdelsa, Poggibonsi. Testi, mezzi e zone vengono da cavtrasporti.it. Per rigenerare: python3 _generatore/istituzionali/cav.py
Le forme delle regioni (regioni.json) sono di @svg-maps/italy, licenza CC BY 4.0."""
import json, os
from pezzi_2b_cav import BASE, JS, Sito, campo, h

SAGOME = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'regioni.json')))
# id della sagoma: nome, zone coperte secondo l'elenco pubblicato dalla cooperativa
REGIONI = {
    'abruzzo': ('Abruzzo', ['Teramo', 'Abruzzo 2']), 'basilicata': ('Basilicata', ['Basilicata']), 'calabria': ('Calabria', ['Calabria']), 'campania': ('Campania', ['Campania 1', 'Campania 2', 'Campania 3']),
    'emilia-romagna': ('Emilia-Romagna', ['Emilia 1', 'Emilia 2', 'Emilia 3']), 'friuli-venezia-giulia': ('Friuli-Venezia Giulia', ['Friuli-Venezia Giulia']), 'lazio': ('Lazio', ['Lazio 1', 'Lazio 2', 'Lazio 3']),
    'liguria': ('Liguria', ['Liguria 1', 'La Spezia']), 'lombardy': ('Lombardia', ['Lombardia 1', 'Lombardia 2', 'Lombardia 3']), 'marche': ('Marche', ['Marche 1', 'Marche 2']), 'molise': ('Molise', ['Molise']),
    'piedmont': ('Piemonte', ['Piemonte 1', 'Piemonte 2']), 'apulia': ('Puglia', ['Puglia 1', 'Puglia 2', 'Puglia 3']), 'sardinia': ('Sardegna', ['Sardegna']), 'sicily': ('Sicilia', ['Sicilia 1', 'Sicilia 2']),
    'tuscany': ('Toscana', ['Valdelsa e sede', 'Toscana 2', 'Toscana 3', 'Versilia', 'Maremma', 'Mugello']), 'trentino-south-tyrol': ('Trentino-Alto Adige', ['Trentino-Alto Adige']), 'umbria': ('Umbria', ['Umbria']),
    'aosta-valley': ('Valle d’Aosta', ['Valle d’Aosta']), 'veneto': ('Veneto', ['Veneto 1', 'Veneto 2', 'Veneto 3', 'Veneto 4']),
}
ZONE = sum(len(z) for _, z in REGIONI.values())

CSS = BASE + """
:root{--titoli:'Archivo',Arial,sans-serif;--testo:'Archivo',Arial,sans-serif;--ink:#12193f;--tenue:#525a78;--blu:#22318f;--scuro:#192470;--giallo:#ffd21f;--grigio:#edf0f5;--bordo:#a3abc2;--fuoco:#e08a00;--lato:clamp(20px,4vw,64px);--largo:1520px}
h1,h2,h3{font-variation-settings:'wdth' 112;font-weight:750;letter-spacing:-.022em}
h1{font-size:clamp(36px,4.3vw,70px);line-height:1.02}
.testa.bassa h1{font-size:clamp(34px,3.7vw,60px)}
h2{font-size:clamp(30px,3.5vw,54px)}
h3{font-size:clamp(20px,1.6vw,25px);letter-spacing:-.01em;line-height:1.2}
.grande{font-size:clamp(20px,1.5vw,24px);line-height:1.5}
.nav{box-shadow:0 1px 0 #d9deea}
.nav .logo img{width:78px;height:auto}.nav .logo b{font:italic 750 16.5px/1.12 var(--titoli);font-variation-settings:'wdth' 118;letter-spacing:.02em;color:var(--blu)}
.nav nav a{font-weight:600;font-size:16.5px}.nav nav a[aria-current]{color:var(--blu);box-shadow:inset 0 -3px 0 var(--giallo)}
.btn{background:var(--giallo);color:var(--ink)}.btn:hover{background:#ffe270}
.btn.blu{background:var(--blu);color:#fff}.btn.blu:hover{background:var(--scuro)}
.btn.vuoto{background:none;box-shadow:inset 0 0 0 2px currentColor;color:inherit}.btn.vuoto:hover{background:rgba(255,255,255,.14)}.chiaro .btn.vuoto:hover{background:var(--grigio)}
.tasti{display:flex;flex-wrap:wrap;gap:12px}
.sez{padding-block:clamp(64px,8vw,132px)}.grigio{background:var(--grigio)}
/* Il telone: blu, con le cinghie in basso come sulle fiancate dei camion */
.telo{background:var(--blu);color:#fff;position:relative;padding-bottom:clamp(100px,10vw,150px)}
.telo::after{content:"";position:absolute;left:0;right:0;bottom:0;height:44px;background:repeating-linear-gradient(90deg,transparent 0 34px,#dfe4f2 34px 39px,transparent 39px 74px) 0 0/auto 30px repeat-x,linear-gradient(#c9cfdd,#aeb6c9) 0 100%/100% 14px no-repeat}
.testa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}
.testa .telo{padding:clamp(48px,6vw,110px) clamp(28px,4vw,76px) clamp(110px,10vw,150px) var(--lato);display:grid;gap:24px;align-content:center;justify-items:start;min-height:min(80svh,820px)}
.testa .telo p{max-width:46ch}.testa .vid{height:100%}.testa .vid video,.testa>div>img{position:absolute;inset:0;height:100%}.testa>div:last-child{position:relative;overflow:hidden}
.testa.bassa .telo{min-height:min(56svh,560px)}
.due{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(32px,5.5vw,100px);align-items:center}
.due.gira>:first-child{order:2}.due>div{display:grid;gap:22px;justify-items:start}.due p,.colonna p{max-width:60ch}.colonna{display:grid;gap:20px;justify-items:start}
.capo{display:grid;gap:18px;margin-bottom:clamp(30px,4vw,56px)}.capo h2{max-width:22ch}.capo p{max-width:60ch}
.pieno{width:100%;height:min(74vh,800px);object-fit:cover}.pieno.vid video{position:absolute;inset:0}
.elenco{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(32px,5vw,90px)}
.elenco li{padding-block:24px;border-top:2px solid var(--blu);display:grid;gap:8px;align-content:start}.elenco p{color:var(--tenue);max-width:52ch}
.telo .elenco li{border-color:rgba(255,255,255,.4)}.telo .elenco p{color:#d8def5}
.viaggio{counter-reset:v;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0}
.viaggio li{counter-increment:v;padding:0 26px 0 0;display:grid;gap:12px;align-content:start}
.viaggio li::before{content:counter(v);display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--giallo);color:var(--ink);font-weight:800;position:relative;z-index:1}
.viaggio{position:relative}.viaggio::before{content:"";position:absolute;left:0;right:0;top:21px;border-top:4px dashed currentColor;opacity:.4}
.viaggio p{color:var(--tenue)}.telo .viaggio p{color:#d8def5}
.conf{overflow-x:auto}.conf table{border-collapse:collapse;width:100%;min-width:640px;text-align:left}.conf th,.conf td{padding:20px 24px 20px 0;border-bottom:1px solid var(--bordo);vertical-align:top}.conf thead th{font-size:24px;border-bottom:3px solid var(--blu)}.conf tbody th{width:20%}
@media (max-width:700px){.conf table{min-width:0}.conf table,.conf tbody,.conf tr,.conf tbody th,.conf td{display:block;width:auto}.conf thead{display:none}.conf tr{padding-block:20px;border-bottom:1px solid var(--bordo)}.conf tbody th{border:0;padding:0 0 12px;font-size:20px}.conf td{border:0;padding:0 0 10px}.conf tbody td::before{display:block;color:var(--blu);font-weight:700;content:'Groupage'}.conf tbody td:last-child::before{content:'Carico completo'}}
.mezzo{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(24px,4vw,72px);align-items:center;padding-block:clamp(28px,4vw,60px);border-top:1px solid var(--bordo)}
.mezzo img{width:100%;aspect-ratio:16/9;object-fit:cover}.mezzo div{display:grid;gap:14px;justify-items:start}
.zone{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,90px);align-items:start}
.italia{width:100%;max-height:86vh;margin-inline:auto}
.italia path{fill:#4a5bc0;stroke:var(--blu);stroke-width:2;cursor:pointer;transition:fill .15s}
.italia path:hover{fill:#7e8de0}.italia path.si{fill:var(--giallo)}.italia path:focus-visible{outline:none;stroke:#fff;stroke-width:4}
.pannello{position:sticky;top:120px;display:grid;gap:22px;justify-items:start}
.pannello .nome{font-size:clamp(38px,4.5vw,72px);font-weight:750;font-variation-settings:'wdth' 112;letter-spacing:-.022em;line-height:1.04}
.pannello ul{display:flex;flex-wrap:wrap;gap:8px}.pannello li{background:var(--scuro);padding:9px 15px;font-weight:600}
.pannello .campo{width:100%;max-width:420px}.pannello select{color:var(--ink)}
.regioni{columns:3;column-gap:60px}.regioni li{break-inside:avoid;padding-block:14px;border-top:1px solid var(--bordo)}.regioni b{display:block}.regioni span{color:var(--tenue)}
.anni{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,3vw,56px)}.anni li{display:grid;gap:14px;align-content:start;border-top:6px solid var(--giallo);padding-top:22px}.voce{font-size:clamp(20px,1.6vw,25px)}.anni h3{font-size:clamp(40px,5vw,80px);line-height:1;font-weight:750;color:var(--blu);letter-spacing:-.035em}
.uffici{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(20px,2.5vw,40px)}.uffici li{display:grid;gap:6px;align-content:start;border-top:2px solid var(--blu);padding-top:18px}.uffici a{overflow-wrap:anywhere;display:inline-flex;align-items:center;min-height:44px}
details{width:100%;border-top:1px solid var(--bordo)}details:last-of-type{border-bottom:1px solid var(--bordo)}summary{cursor:pointer;padding:22px 44px 22px 0;font-weight:700;font-size:20px;list-style:none;position:relative}summary::-webkit-details-marker{display:none}
summary::after{content:"";position:absolute;right:8px;top:30px;width:11px;height:11px;border:solid var(--blu);border-width:0 3px 3px 0;transform:rotate(45deg)}details[open] summary::after{transform:translateY(5px) rotate(225deg)}details p{padding-bottom:26px;max-width:64ch}
.volume{background:var(--grigio);padding:clamp(20px,2.5vw,34px);display:grid;gap:16px;border:0}.volume legend{float:left;font-weight:700;font-size:21px;width:100%}
.riga{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) 48px;gap:10px;align-items:end}.riga label{display:grid;gap:4px;font-size:16px;font-weight:600}.riga input{padding-inline:10px!important}.riga button{height:52px;font-size:26px;line-height:1}
.totale{font-size:clamp(24px,2.2vw,32px);font-weight:750}.agg{justify-self:start;min-height:46px;padding:8px 18px;font-weight:700;box-shadow:inset 0 0 0 2px var(--blu);color:var(--blu)}.agg:hover{background:#fff}
.spunta{display:flex;gap:12px;align-items:center;min-height:44px;cursor:pointer}.spunta input{width:22px;height:22px;accent-color:var(--blu);flex:none}
footer{background:var(--scuro);color:#fff;padding-block:clamp(48px,6vw,84px) 32px}footer .w{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.3fr;gap:40px}footer a{text-decoration:none}footer a:hover{text-decoration:underline}footer nav a{display:block;padding:7px 0}
footer .colonna{align-content:start}.testa .vid video[poster$='c-autostrada.jpg']{object-position:22% 50%}.mezzo img[src$='tre-assi.jpg']{object-position:left}
footer .scritta{font:italic 750 clamp(22px,2vw,30px)/1.12 var(--titoli);font-variation-settings:'wdth' 118}
footer .fine{grid-column:1/-1;border-top:1px solid #4c5ab0;padding-top:22px;font-size:16px;color:#ccd3f2;display:flex;flex-wrap:wrap;gap:8px 32px;justify-content:space-between}
@media (max-width:480px){.nav .logo b{display:none}}
@media (max-width:360px){.riga label{font-size:13px!important}}
@media (max-width:1000px){body{font-size:17px}.testa,.due,.zone,.mezzo{grid-template-columns:minmax(0,1fr)}.testa .telo,.testa.bassa .telo{min-height:0;padding-right:var(--lato);padding-top:52px}.testa>div:last-child{height:58vw;min-height:260px}.due.gira>:first-child{order:0}
.elenco,.anni{grid-template-columns:minmax(0,1fr)}.viaggio{grid-template-columns:minmax(0,1fr);gap:28px}.viaggio li{grid-template-columns:46px 1fr;gap:4px 20px;padding:0}.viaggio li>*{grid-column:2}.viaggio li::before{grid-row:1/3}.viaggio::before{left:21px;right:auto;top:0;bottom:30px;border-top:0;border-left:4px dashed currentColor}
.uffici{grid-template-columns:repeat(2,minmax(0,1fr))}.regioni{columns:2}.pannello{position:static}.zone .italia{max-height:none;max-width:520px}.pieno{height:58vh}footer .w{grid-template-columns:1fr 1fr}footer .colonna,footer address{grid-column:1/-1}}
@media (max-width:640px){.regioni{columns:1}.uffici{grid-template-columns:minmax(0,1fr)}.riga{grid-template-columns:repeat(4,minmax(0,1fr)) 36px;gap:6px}.riga label{font-size:15px}.riga input{padding-inline:6px!important}}
"""

VOCI = [('', 'Home'), ('cooperativa', 'La cooperativa'), ('mobili', 'Mobili'), ('servizi', 'Servizi'), ('mezzi', 'Mezzi'), ('zone', 'Zone'), ('spedizione', 'Stato spedizione'), ('contatti', 'Contatti')]
IND = 'Via G. Leopardi 26, 53036 Poggibonsi (SI)'
PIEDE = f"""<footer><div class="w"><div class="colonna"><p class="scritta">CAV<br>Autotrasporti<br>Logistica</p><p>Cooperativa Autotrasportatori Valdelsa, dal 1967.</p></div>
<nav aria-label="Pagine">{''.join(f'<a href="@/{c}/">{n}</a>' for c, n in VOCI if c)}<a href="@/preventivo/">Preventivo</a></nav>
<nav aria-label="Social"><a href="https://it-it.facebook.com/CavAutotrasporti" target="_blank" rel="noopener">Facebook</a><a href="https://www.linkedin.com/company/cav-trasporti" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.youtube.com/channel/UC4Zzch2ozYlyMc9G8mirUKA" target="_blank" rel="noopener">YouTube</a></nav>
<address><p>Via G. Leopardi 26<br>53036 Poggibonsi (SI)</p><p style="margin-top:14px"><a href="tel:+390577937407">0577 937407</a><br><a href="mailto:info@cavtrasporti.it">info@cavtrasporti.it</a></p></address>
<div class="fine"><span>C.A.V. Società Cooperativa, P. IVA 00118230523, REA SI-62304</span><a href="@/privacy/">Privacy</a></div></div></footer>"""

S = Sito('cav-autotrasporti', 'C.A.V. Autotrasporti Logistica', VOCI[1:], CSS, 'family=Archivo:ital,wdth,wght@0,62..125,400..800;1,62..125,400..800', '#22318f', 'CAV',
         '<img src="@/img/logo.png" width="252" height="251" alt=""><b>Autotrasporti<br>Logistica</b>', PIEDE, ('preventivo/', 'Preventivo'), '0577 937407',
         {'@type': 'MovingCompany', 'name': 'C.A.V. Cooperativa Autotrasportatori Valdelsa', 'description': 'Ritiro e distribuzione di mobili e complementi d’arredo in tutta Italia', 'foundingDate': '1967', 'vatID': 'IT00118230523',
          'telephone': '+39 0577 937407', 'email': 'info@cavtrasporti.it', 'areaServed': 'IT', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Via G. Leopardi 26', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'},
          'sameAs': ['https://it-it.facebook.com/CavAutotrasporti', 'https://www.linkedin.com/company/cav-trasporti']})


def italia(attiva=True):
    p = ''.join(f'<path d="{SAGOME[k]}" data-regione="{k}"' + (f' tabindex="0" role="button" aria-label="{h(n)}"' if attiva else '') + f'><title>{h(n)}</title></path>' for k, (n, _) in REGIONI.items())
    return f'<svg class="italia" viewBox="0 0 610 793" {"role=group aria-label=" + chr(34) + "Mappa delle regioni" + chr(34) if attiva else "aria-hidden=true"}>{p}</svg>'


def chiusura(titolo, testo):
    return f'<section class="telo sez"><div class="w due"><h2>{titolo}</h2><div><p class="grande">{testo}</p><div class="tasti"><a class="btn" href="@/preventivo/">Preventivo</a><a class="btn vuoto" href="tel:+390577937407">0577 937407</a></div></div></div></section>'


def testa(titolo, testo, lato, bassa=True, sotto=''):
    return f'<section class="testa{" bassa" if bassa else ""}"><div class="telo"><h1>{titolo}</h1><p class="grande">{testo}</p>{sotto}</div><div>{lato}</div></section>'


S.pagina('', 'C.A.V. Autotrasporti Logistica, trasporto di mobili in tutta Italia', 'Cooperativa di autotrasportatori di Poggibonsi, dal 1967. Ritiro e distribuzione di mobili e complementi d’arredo in tutta Italia.',
testa('Portiamo i mobili in tutta Italia, dal 1967', 'Siamo la cooperativa degli autotrasportatori della Valdelsa. Ritiriamo dalle aziende dell’arredamento e consegniamo a negozi e privati.', S.video('c-autostrada', subito=True), False,
      '<div class="tasti"><a class="btn" href="@/preventivo/">Preventivo</a><a class="btn vuoto" href="@/zone/">Zone di consegna</a></div>') + f"""
<section class="sez"><div class="w due"><h2>Cinquanta autotrasportatori, sessanta mezzi, una cooperativa</h2><div class="chiaro"><p class="grande">Chi guida il camion è spesso socio dell’azienda. Per questo la merce viene trattata come la tratterebbe il proprietario.</p><p>Lavoriamo su misura del cliente, con consegne settimanali, automezzi di ogni portata e uno staff che segue la spedizione dal ritiro alla firma.</p><a class="btn blu" href="@/cooperativa/">La cooperativa</a></div></div></section>
{S.foto('autostrada.jpg', 'Camion C.A.V. in autostrada tra le colline al tramonto', 'pieno')}
<section class="sez grigio"><div class="w"><div class="capo"><h2>Il viaggio di un mobile</h2></div><ol class="viaggio"><li><h3>Ritiro in azienda</h3><p>In tutto il territorio nazionale.</p></li><li><h3>Carico a mano</h3><p>La merce viene movimentata a mano, pezzo per pezzo.</p></li><li><h3>Viaggio</h3><p>Assicurazione all risk sul valore e spedizione tracciata.</p></li><li><h3>Consegna</h3><p>A negozi, aziende o direttamente a casa del cliente.</p></li></ol><p style="margin-top:44px"><a class="btn blu" href="@/mobili/">Trasporto mobili</a></p></div></section>
<section class="due" style="gap:0;align-items:stretch">{S.video('c-fabbrica', 'quadro')}<div style="padding:clamp(48px,6vw,110px) var(--lato);align-content:center"><h2>Siamo cresciuti insieme alle fabbriche del mobile</h2><p class="grande">La Valdelsa produce arredamento da generazioni. C.A.V. è nata per portarlo ai clienti, prima qui vicino e poi in tutto il Paese.</p><div class="chiaro"><a class="btn vuoto" href="@/servizi/">Tutti i servizi</a></div></div></section>
<section class="telo sez"><div class="w zone"><div class="pannello" style="position:static"><h2>Tutte le venti regioni, {ZONE} zone</h2><p class="grande" style="max-width:44ch">Ogni zona ha il suo autotrasportatore, che conosce strade, orari e clienti. Scegliete la regione per vedere come la copriamo.</p><a class="btn" href="@/zone/">Zone di consegna</a></div><a href="@/zone/" tabindex="-1" aria-hidden="true">{italia(False)}</a></div></section>
<section class="sez"><div class="w due gira">{S.foto('furgone.jpg', 'Furgone C.A.V. per le consegne giornaliere', sizes='(max-width:1000px) 100vw, 50vw')}<div class="chiaro"><h2>Dal bilico al furgone</h2><p class="grande">Il mezzo si sceglie in base al carico e alla strada.</p><p>Autotreni per i volumi grandi, motrici a due e tre assi per la distribuzione, furgoni per le consegne di ogni giorno.</p><a class="btn blu" href="@/mezzi/">I mezzi</a></div></div></section>
{chiusura('Quanto costa spedire il vostro arredo?', 'Indicate partenza, arrivo e misure: calcoliamo il volume e vi rispondiamo con un preventivo.')}
""")

S.pagina('cooperativa', 'La cooperativa, C.A.V. dal 1967', 'Dal 1967 gli autotrasportatori della Valdelsa lavorano insieme. La storia di C.A.V. e come funziona la cooperativa.',
testa('Autotrasportatori, soci, vicini di casa', 'Nel 1967 un gruppo di autotrasportatori della Valdelsa decide di lavorare insieme. Lo facciamo ancora.', S.foto('cabina.jpg', 'Cabina e telone di un camion C.A.V. nel piazzale di Poggibonsi', subito=True, sizes='(max-width:1000px) 100vw, 55vw')) + f"""
<section class="sez"><div class="w"><h2 class="sr">La storia</h2><ol class="anni"><li><h3>1967</h3><p>Ad agosto nasce il primo gruppo di trasportatori associati, per servire le più importanti aziende della Valdelsa.</p></li><li><h3>1970</h3><p>Il gruppo prende il nome che porta oggi: Cooperativa Autotrasportatori Valdelsa, C.A.V.</p></li><li><h3>Anni ’90</h3><p>Dal mobile locale al mercato nazionale. Nuove collaborazioni commerciali e un servizio completo: ritiro, gestione logistica, distribuzione.</p></li></ol></div></section>
{S.foto('mezzi.jpg', 'I camion della cooperativa nel piazzale')}
<section class="sez grigio"><div class="w due"><h2>Che cosa cambia per chi spedisce</h2><ul class="elenco" style="grid-template-columns:minmax(0,1fr)"><li><h3>Un solo interlocutore</h3><p>Chiamate la sede di Poggibonsi, che organizza ritiro, viaggio e consegna.</p></li><li><h3>Persone che restano</h3><p>Cinquanta autotrasportatori associati, specializzati nel mobile e nel complemento d’arredo.</p></li><li><h3>Una zona, una persona</h3><p>Chi consegna in una zona la conosce, perché ci torna.</p></li></ul></div></section>
<section class="sez"><div class="w due gira">{S.video('c-autista', 'quadro')}<div class="chiaro"><h2>Guidate un camion e cercate una squadra?</h2><p class="grande">Una cooperativa vive di chi ci entra.</p><p>Raccontateci chi siete, che mezzo avete e in quale zona lavorate.</p><a class="btn blu" href="mailto:info@cavtrasporti.it?subject=Vorrei%20lavorare%20con%20C.A.V.">Scrivete alla cooperativa</a></div></div></section>
{chiusura('Mettiamoci in viaggio', 'Parlateci di che cosa producete e di dove deve arrivare.')}
""")

S.pagina('mobili', 'Trasporto di mobili e complementi d’arredo, C.A.V.', 'Ritiro in azienda, movimentazione manuale, assicurazione all risk e consegna a negozi e privati: il trasporto dei mobili secondo C.A.V.',
testa('I mobili sono il nostro mestiere', 'Un’anta graffiata è una consegna da rifare. Per questo carichiamo a mano e affidiamo l’arredo a chi trasporta arredo da sempre.', S.video('c-imballo', subito=True)) + f"""
<section class="sez"><div class="w"><div class="capo"><h2>Dalla fabbrica alla stanza giusta</h2></div><ul class="elenco"><li><h3>Ritiro presso il produttore</h3><p>Passiamo in azienda, in tutto il territorio nazionale.</p></li><li><h3>Gestione interamente manuale</h3><p>Ogni collo passa dalle mani di chi lo trasporta, con l’attenzione che chiede un mobile finito.</p></li><li><h3>Assicurazione all risk</h3><p>La copertura è sul valore della merce.</p></li><li><h3>Consegna diretta a privati</h3><p>Il cliente finale riceve a casa, senza passaggi intermedi per il negozio.</p></li><li><h3>Contrassegno su richiesta</h3><p>Riscuotiamo noi il pagamento alla consegna, se vi serve.</p></li><li><h3>Tracciabilità</h3><p>Dalla sede si può sapere a che punto è la spedizione.</p></li></ul></div></section>
{S.video('c-casa', 'pieno')}
<section class="sez grigio"><div class="w due"><h2>Lavoriamo con chi produce e con chi vende arredo</h2><div><p class="grande">Mobilifici, produttori di complementi, negozi di arredamento.</p><p>Con il groupage spedite anche pochi colli verso molte destinazioni. Con il carico completo il mezzo è tutto vostro.</p><div class="chiaro"><a class="btn vuoto" href="@/servizi/#confronto">Groupage o carico completo</a></div></div></div></section>
<section class="sez"><div class="w due">{S.foto('due-assi.jpg', 'Motrice a due assi con telone blu C.A.V.', sizes='(max-width:1000px) 100vw, 45vw')}<div><h2>Che cosa preparare prima del ritiro</h2><ul class="elenco" style="grid-template-columns:minmax(0,1fr);width:100%"><li><h3>Le misure dei colli imballati</h3><p>Servono per scegliere il mezzo. Il modulo del preventivo calcola il volume da solo.</p></li><li><h3>L’indirizzo di consegna completo</h3><p>Con piano e telefono di chi riceve, se la consegna è a un privato.</p></li><li><h3>Eventuale contrassegno</h3><p>L’importo da riscuotere e il modo di pagamento.</p></li></ul></div></div></section>
{chiusura('Avete un carico da far partire?', 'Bastano misure, partenza e arrivo.')}
""")

FAQ = [('Consegnate anche a casa dei privati?', 'Sì, facciamo consegne dirette a privati, oltre che a negozi e aziende.'),
       ('Posso spedire pochi colli?', 'Sì. Il groupage serve proprio a questo: unisce spedizioni grandi e piccole di clienti diversi verso molte destinazioni in Italia.'),
       ('Andate all’estero?', 'Facciamo viaggi in tutti i Paesi europei con carichi completi.'),
       ('La merce è assicurata?', 'Sì, con un’assicurazione all risk sul valore della merce.'),
       ('Potete incassare voi il pagamento?', 'Sì, su richiesta riscuotiamo il contrassegno alla consegna.')]
S.pagina('servizi', 'Servizi di trasporto e logistica, C.A.V.', 'Groupage, carichi completi in Europa, consegne settimanali, consegna a privati, contrassegno e assicurazione all risk.',
testa('Servizi di trasporto e logistica', 'Dal singolo collo al bilico pieno, in Italia e in Europa.', S.video('c-strada', subito=True)) + f"""
<section class="sez" id="confronto"><div class="w"><div class="capo"><h2>Groupage o carico completo?</h2><p class="grande">Sono i due modi di spedire con noi. Ecco quando conviene l’uno o l’altro.</p></div>
<div class="conf" tabindex="0" role="region" aria-label="Confronto tra groupage e carico completo"><table><thead><tr><td></td><th scope="col">Groupage</th><th scope="col">Carico completo</th></tr></thead><tbody><tr><th scope="row">Che cos’è</th><td>La vostra merce viaggia insieme a quella di altri clienti.</td><td>Il mezzo viaggia solo per voi.</td></tr><tr><th scope="row">Quantità</th><td>Piccole e grandi, anche pochi colli.</td><td>Un camion pieno.</td></tr><tr><th scope="row">Destinazioni</th><td>Molte, in tutta Italia.</td><td>Italia e tutti i Paesi europei.</td></tr><tr><th scope="row">Adatto a</th><td>Chi consegna a molti negozi o privati.</td><td>Chi rifornisce un cliente o un cantiere.</td></tr></tbody></table></div></div></section>
<section class="telo sez"><div class="w"><div class="capo"><h2>Che cosa è compreso e che cosa si può chiedere</h2></div><ul class="elenco"><li><h3>Consegne settimanali</h3><p>Partenze regolari, con 60 mezzi a disposizione.</p></li><li><h3>Ritiro in tutta Italia</h3><p>Veniamo a prendere la merce dove si trova.</p></li><li><h3>Gestione manuale</h3><p>Le merci vengono gestite interamente a mano.</p></li><li><h3>Assicurazione all risk</h3><p>Sul valore della merce trasportata.</p></li><li><h3>Tracciabilità delle spedizioni</h3><p>Per sapere sempre a che punto è la consegna.</p></li><li><h3>Uno staff al vostro servizio</h3><p>Persone che conoscono i clienti e rispondono al telefono.</p></li><li><h3>Consegna diretta a privati</h3><p>Fino a casa del vostro cliente.</p></li><li><h3>Contrassegno</h3><p>Riscossione alla consegna, su richiesta.</p></li></ul></div></section>
<section class="sez"><div class="w due" style="align-items:start"><h2>Domande frequenti</h2><div style="display:block;width:100%">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</div></div></section>
{chiusura('Ditemi cosa, da dove, a dove'.replace('Ditemi', 'Diteci'), 'Al resto pensiamo noi, e vi rispondiamo con un preventivo.')}
""")

MEZZI = [('Bilico', 'bilico.jpg', 'Bilico C.A.V. con telone blu', 'Per i carichi completi e le lunghe distanze, in Italia e in Europa.'), ('Motrice a tre assi', 'tre-assi.jpg', 'Motrice a tre assi con cabina gialla e cassone C.A.V.', 'Per i volumi importanti, quando il bilico non passa.'),
         ('Motrice a due assi', 'due-assi.jpg', 'Motrice a due assi C.A.V.', 'Per la distribuzione nelle zone, con più consegne nello stesso giro.'), ('Furgone', 'furgone.jpg', 'Furgone C.A.V.', 'Per le consegne giornaliere e le strade strette.')]
S.pagina('mezzi', 'I mezzi, C.A.V. Autotrasporti', 'Sessanta mezzi tra bilici, motrici a due e tre assi e furgoni per ogni esigenza di carico.',
testa('Sessanta mezzi, per ogni carico', 'Autotreni, motrici di varie dimensioni e furgoni. Li riconoscete dal telone.', S.foto('autostrada.jpg', 'Camion C.A.V. in autostrada', subito=True, sizes='(max-width:1000px) 100vw, 55vw')) + f"""
<section class="sez"><div class="w">{''.join(f'<article class="mezzo">{S.foto(f, alt, "", sizes="(max-width:1000px) 100vw, 58vw")}<div><h2>{n}</h2><p class="grande">{t}</p></div></article>' for n, f, alt, t in MEZZI)}</div></section>
{chiusura('Non sapete quale mezzo serve?', 'Mandateci le misure dei colli: lo scegliamo noi.')}
""")

S.pagina('zone', 'Zone di consegna in Italia, C.A.V.', f'C.A.V. consegna in tutte le venti regioni italiane, divise in {ZONE} zone. Scegliete la vostra sulla mappa.', f"""
<section class="telo" style="padding-top:clamp(40px,5vw,80px)" data-mappa><div class="w zone"><div class="pannello"><h1>Zone di consegna</h1><p class="grande">Toccate una regione sulla mappa o sceglietela dall’elenco.</p>
<div class="campo"><label for="regione">Regione</label><select id="regione">{''.join(f'<option value="{k}"{" selected" if k == "tuscany" else ""}>{n}</option>' for k, (n, _) in REGIONI.items())}</select></div>
<div role="status"><p class="nome">Toscana</p><p class="conta" style="margin-top:8px">6 zone</p></div><ul class="lista">{''.join(f'<li>{z}</li>' for z in REGIONI['tuscany'][1])}</ul><a class="btn" data-prev href="@/preventivo/">Preventivo per questa regione</a></div>{italia()}</div></section>
<section class="sez"><div class="w"><div class="capo"><h2>Tutte le regioni</h2><p>Per sapere chi consegna nella vostra zona chiamate la sede: <a href="tel:+390577937407">0577 937407</a>.</p></div><ul class="regioni">{''.join(f'<li><b>{n}</b><span>{", ".join(z) if len(z) > 1 else "Una zona"}</span></li>' for n, z in REGIONI.values())}</ul></div></section>
{S.video('c-autostrada', 'pieno')}
<section class="sez grigio"><div class="w due"><h2>E fuori dall’Italia?</h2><div><p class="grande">Con i carichi completi raggiungiamo tutti i Paesi europei.</p><a class="btn blu" href="@/preventivo/">Preventivo</a></div></div></section>
<script type="application/json" id="zone">{json.dumps({k: [n, z] for k, (n, z) in REGIONI.items()}, ensure_ascii=False)}</script>
""")

S.pagina('spedizione', 'Stato della spedizione, C.A.V.', 'Chiedete all’ufficio spedizioni di C.A.V. a che punto è la vostra consegna.', f"""
<section class="sez"><div class="w due" style="align-items:start"><div><h1>A che punto è la spedizione?</h1><p class="grande">Mandateci i dati del documento di trasporto: l’ufficio spedizioni vi dice dove si trova la merce e quando arriva.</p><p>Se la consegna è prevista per oggi, conviene chiamare.</p><div class="tasti chiaro"><a class="btn blu" href="tel:+390577937407">0577 937407</a><a class="btn vuoto" href="mailto:spedizioni@cavtrasporti.it">spedizioni@cavtrasporti.it</a></div></div>
<form data-mail="spedizioni@cavtrasporti.it" data-oggetto="Stato della spedizione">
<div class="campi">{campo('ddt', 'Numero del documento di trasporto', serve=True, aiuto='È in alto sul DDT')}{campo('data', 'Data del documento', 'date', aiuto='Aiuta a trovarla prima')}</div>
<div class="campi">{campo('mittente', 'Azienda mittente', serve=True)}{campo('localita', 'Località di consegna', serve=True)}</div>
<div class="campi">{campo('nome', 'Nome e cognome', serve=True, extra='autocomplete="name"')}{campo('email', 'Email', 'email', True, extra='autocomplete="email"')}</div>
{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}
<button class="btn">Prepara l’email</button><p class="esito" role="status"></p><p class="bric">Questo modulo non salva i dati nel sito. <a href="@/privacy/">Privacy</a></p></form></div></section>
{S.video('c-autista', 'pieno')}
""")

regioni = sorted(n for n, _ in REGIONI.values())
S.pagina('preventivo', 'Preventivo per il trasporto, C.A.V.', 'Chiedete un preventivo a C.A.V.: partenza, arrivo, misure dei colli e calcolo automatico del volume.', f"""
<section class="sez"><div class="w due" style="align-items:start"><div><h1>Preventivo</h1><p class="grande">Più dati abbiamo, più il prezzo è preciso. Le misure sono quelle dei colli imballati.</p><p>Il modulo prepara un’email con tutto: la controllate e la inviate dal vostro programma di posta.</p><p>Preferite parlarne? Ufficio commerciale, Dario Pratesi: <a href="tel:+390577937407">0577 937407</a>, <a href="mailto:dario@cavtrasporti.it">dario@cavtrasporti.it</a>.</p>{S.foto('tre-assi.jpg', 'Motrice a tre assi C.A.V.', sizes='(max-width:1000px) 100vw, 45vw', subito=True)}</div>
<form data-mail="info@cavtrasporti.it" data-oggetto="Richiesta di preventivo">
<div class="campi">{campo('partenza', 'Partenza', serve=True, aiuto='Comune e provincia')}{campo('arrivo', 'Arrivo', serve=True, aiuto='Comune e provincia')}</div>
<div class="campi">{campo('regione', 'Regione di arrivo', scelte=regioni + ['Estero, in Europa'])}{campo('servizio', 'Tipo di trasporto', scelte=['Groupage', 'Carico completo', 'Non lo so ancora'])}</div>
{campo('merce', 'Che cosa spedite', serve=True, aiuto='Per esempio: tre armadi smontati e sei sedie')}
<fieldset class="volume" data-volume hidden><legend>Calcolo del volume</legend><p>Misure in centimetri.</p><div class="righe" style="display:grid;gap:12px"></div><button class="agg" type="button">Aggiungi un collo</button><p class="totale" role="status">0 m³</p><input type="hidden" name="Colli"><input type="hidden" name="Volume totale"></fieldset>
<fieldset data-nome="Servizi richiesti" style="border:0;padding:0"><legend style="font-weight:600">Servizi richiesti</legend>{''.join(f'<label class="spunta"><input type="checkbox" value="{x}">{x}</label>' for x in ('Consegna a un privato', 'Contrassegno', 'Ritiro in azienda'))}</fieldset>
<div class="campi">{campo('azienda', 'Azienda', extra='autocomplete="organization"')}{campo('nome', 'Nome e cognome', serve=True, extra='autocomplete="name"')}</div>
<div class="campi">{campo('email', 'Email', 'email', True, extra='autocomplete="email"')}{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}</div>
{campo('note', 'Note', 'area', righe=3)}
<button class="btn">Prepara l’email</button><p class="esito" role="status"></p><p class="bric">Questo modulo non salva i dati nel sito. <a href="@/privacy/">Privacy</a></p></form></div></section>
""")

UFFICI = [('Spedizioni', '', 'spedizioni'), ('Commerciale', 'Dario Pratesi', 'dario'), ('Amministrazione', 'Laura Ricci', 'laura'), ('Fatturazione', 'Nadia Fioravanti', 'nadia'), ('Fatturazione', 'Gianluca Cappelletti', 'gianluca'), ('Informazioni', '', 'info')]
S.pagina('contatti', 'Contatti, C.A.V. Poggibonsi', f'C.A.V. Autotrasporti Logistica, {IND}. Telefono 0577 937407, email info@cavtrasporti.it.',
testa('Contatti', f'{IND}<br>Telefono <a href="tel:+390577937407">0577 937407</a><br>Fax 0577 935832', S.foto('due-assi.jpg', 'Motrice C.A.V. con telone blu', subito=True, sizes='(max-width:1000px) 100vw, 55vw'), sotto='<div class="tasti"><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=Via+Leopardi+26+53036+Poggibonsi" target="_blank" rel="noopener">Apri in Google Maps</a></div>') + f"""
<section class="sez"><div class="w"><div class="capo"><h2>L’ufficio giusto, subito</h2></div><ul class="uffici" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{''.join(f'<li><h3>{u}</h3>{f"<p>{n}</p>" if n else ""}<a href="mailto:{m}@cavtrasporti.it">{m}@cavtrasporti.it</a></li>' for u, n, m in UFFICI)}</ul></div></section>
<section class="sez grigio"><div class="w due" style="align-items:start"><h2>Scrivete un messaggio</h2><form data-mail="info@cavtrasporti.it" data-oggetto="Messaggio dal sito"><div class="campi">{campo('nome', 'Nome e cognome', serve=True, extra='autocomplete="name"')}{campo('email', 'Email', 'email', True, extra='autocomplete="email"')}</div>{campo('messaggio', 'Messaggio', 'area', True)}<button class="btn">Prepara l’email</button><p class="esito" role="status"></p><p class="bric">Questo modulo non salva i dati nel sito. <a href="@/privacy/">Privacy</a></p></form></div></section>
""")

S.pagina('privacy', 'Privacy, C.A.V.', 'Come C.A.V. tratta i dati di chi scrive dal sito.', f"""
<section class="sez"><div class="w colonna"><h1>Privacy</h1><p>Il titolare dei dati è C.A.V. Cooperativa Autotrasportatori Valdelsa, {IND}, <a href="mailto:info@cavtrasporti.it">info@cavtrasporti.it</a>.</p>
<h2 class="voce">I moduli</h2><p>I moduli non inviano e non conservano dati nel sito: preparano un’email nel vostro programma di posta. I dati arrivano a C.A.V. solo quando la inviate.</p>
<h2 class="voce">Che cosa resta nel vostro browser</h2><p>Solo la scelta di fermare le animazioni, se la fate. Potete cancellarla dalle impostazioni del browser.</p>
<h2 class="voce">Servizi esterni</h2><p>I caratteri delle pagine arrivano da Google Fonts. Il collegamento alla mappa apre Google Maps in una nuova scheda.</p>
<h2 class="voce">Informativa completa</h2><p>L’informativa in vigore è pubblicata sul <a href="https://www.cavtrasporti.it/_files/cav_privacy.pdf" target="_blank" rel="noopener">sito attuale della cooperativa (PDF)</a>.</p><h2 class="voce">Crediti</h2><p>Le forme delle regioni nella mappa sono di <a href="https://github.com/VictorCazanave/svg-maps" target="_blank" rel="noopener">svg-maps</a>, con licenza <a href="https://creativecommons.org/licenses/by/4.0/deed.it" target="_blank" rel="noopener">CC BY 4.0</a>, qui ricolorate.</p></div></section>
""")

S.scrivi('stile.css', CSS + "\n.quadro{aspect-ratio:4/3}.due>.vid{display:block}\n")
S.scrivi('sito.js', JS + r"""
/* Mappa delle zone e calcolo del volume */
(function () {
  'use strict';
  var d = document, mappa = d.querySelector('[data-mappa]');
  if (mappa) {
    var ZONE = JSON.parse(d.getElementById('zone').textContent), scelta = d.getElementById('regione'), vie = [].slice.call(mappa.querySelectorAll('path')), prev = mappa.querySelector('[data-prev]'), base = prev.getAttribute('href');
    var mostra = function (k) {
      var r = ZONE[k], ul = mappa.querySelector('.lista'); scelta.value = k;
      vie.forEach(function (p) { var si = p.dataset.regione === k; p.classList.toggle('si', si); p.setAttribute('aria-pressed', si); });
      mappa.querySelector('.nome').textContent = r[0]; mappa.querySelector('.conta').textContent = r[1].length === 1 ? 'Una zona unica' : r[1].length + ' zone';
      ul.textContent = ''; ul.hidden = r[1].length === 1; r[1].forEach(function (z) { var li = d.createElement('li'); li.textContent = z; ul.appendChild(li); });
      prev.setAttribute('href', base + '?regione=' + encodeURIComponent(r[0]));
    };
    vie.forEach(function (p) {
      p.addEventListener('click', function () { mostra(p.dataset.regione); });
      p.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); mostra(p.dataset.regione); } });
    });
    scelta.addEventListener('change', function () { mostra(scelta.value); }); mostra('tuscany');
  }

  var arrivo = d.getElementById('regione'), chiesta = new URLSearchParams(location.search).get('regione');
  if (!mappa && arrivo && chiesta) [].forEach.call(arrivo.options, function (o) { if (o.text === chiesta) arrivo.value = o.value; });

  var vol = d.querySelector('[data-volume]');
  if (vol) {
    var righe = vol.querySelector('.righe'), NOMI = ['Lungh.', 'Largh.', 'Alt.', 'Pezzi'];
    var numero = function (v) { return parseFloat(String(v).replace(',', '.')) || 0; };
    var conta = function () {
      var tot = 0, testo = [];
      [].forEach.call(righe.children, function (r) { var n = [].map.call(r.querySelectorAll('input'), function (i) { return numero(i.value); }), m = n[0] * n[1] * n[2] * n[3] / 1e6; if (m > 0) { tot += m; testo.push(n[3] + ' da ' + n.slice(0, 3).join(' x ') + ' cm'); } });
      var t = tot.toLocaleString('it-IT', { maximumFractionDigits: 2 }) + ' m³';
      vol.querySelector('.totale').textContent = t; vol.querySelector('[name=Colli]').value = testo.join('; '); vol.querySelector('[name="Volume totale"]').value = tot ? t : '';
    };
    var aggiungi = function (fuoco) {
      var r = d.createElement('div'); r.className = 'riga';
      NOMI.forEach(function (n, i) { var l = d.createElement('label'), c = d.createElement('input'); l.textContent = n; c.type = 'text'; c.inputMode = 'decimal'; if (i === 3) c.value = '1'; l.appendChild(c); r.appendChild(l); });
      var b = d.createElement('button'); b.type = 'button'; b.textContent = '×'; b.setAttribute('aria-label', 'Togli questo collo');
      b.onclick = function () { if (righe.children.length > 1) r.remove(); else [].forEach.call(r.querySelectorAll('input'), function (c, i) { c.value = i === 3 ? '1' : ''; }); conta(); };
      r.appendChild(b); righe.appendChild(r); if (fuoco) r.querySelector('input').focus();
    };
    vol.hidden = false; aggiungi(); righe.addEventListener('input', conta); vol.querySelector('.agg').addEventListener('click', function () { aggiungi(true); });
  }
})();
""")
