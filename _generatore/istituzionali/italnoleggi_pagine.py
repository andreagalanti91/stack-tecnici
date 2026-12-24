"""Pagine di servizio del sito Italnoleggi: lavori, marchi, assistenza, corsi, azienda, contatti."""
from pezzi_italnoleggi_frameco import *
from italnoleggi_dati import *

HOME = ('Home', '')


def costruisci(G):
    S, testa, scena, invito, IMG, scheda, INVITO, foto = G.S, G.testa, G.scena, G.invito, G.IMG, G.scheda, G.INVITO, G.foto
    MAIL, TEL, TELH = G.MAIL, G.TEL, G.TELH
    griglia = lambda ids: '<ul class="macs quattro">' + ''.join(scheda(PER_ID[i]) for i in ids) + '</ul>'
    sedi_opz = ['Napoli (Poggiomarino)', 'Salerno (Bellizzi)', 'Toscana (Poggibonsi)']

    # ---- lavori
    righe = ''.join(f'<li><a href="@/lavori/{l[0]}/"><b>{l[1]}</b><span>{l[4]}</span></a></li>' for l in LAVORI)
    S.pagina('lavori/', 'Macchine per tipo di lavoro | Italnoleggi', 'Scavi, strade, quota, edilizia, magazzino, agricoltura e pulizia: le macchine giuste per ogni lavoro.',
             testa([HOME, ('Per lavoro', None)], 'Che lavoro devi fare?', 'Scegli il lavoro. Trovi le macchine adatte, le domande da farsi prima e il patentino richiesto.')
             + f'<div class="in"><ul class="righe grandi-r">{righe}</ul></div>' + INVITO, 'lavori')
    for i, (k, n, vid, alt, breve, intro, ids, casi, fam, corso) in enumerate(LAVORI):
        bri = briciole(HOME, ('Per lavoro', 'lavori/'), (n, None))
        if vid:
            b = scena(vid, alt, n, intro, bri=bri)
        else:
            b = f'<div class="testa con-foto"><div class="in">{bri}<h1>{n}</h1><div class="testa-t"><p class="intro">{intro}</p></div><figure class="palco">{foto(PER_ID["rcm-supra-e"], piccola=False, pigra=False)}</figure></div></div>'
        b += '<section class="sez"><div class="in"><h2 class="medio">Che cosa serve, caso per caso</h2><dl class="dom3">' + ''.join(f'<div><dt>{a}</dt><dd>{t}</dd></div>' for a, t in casi) + '</dl></div></section>'
        b += f'<section class="sez sotto"><div class="in"><h2 class="medio">Macchine consigliate</h2>{griglia([x for x in ids if x in PER_ID])}<p class="azioni">' + ''.join(f'<a class="btn vuoto" href="@/macchine/{x}/">Tutti: {FAMIGLIE[x][0].lower()}</a>' for x in fam) + '</p></div></section>'
        voci = [v for x in fam for v in FAMIGLIE[x][4]][:4]
        c = next((c for c in CORSI if c[0] == corso), None)
        lato = (f'<aside class="nota"><h3>Il patentino</h3><p>Per queste macchine serve l\'abilitazione. Il corso dura da {min(x[1] for x in c[4])} a {max(x[1] for x in c[4])} ore, secondo il tipo.</p><p><a class="link" href="@/formazione/#{corso}">Vedi i corsi</a></p></aside>' if c else
                '<aside class="nota"><h3>Chi la usa</h3><p>Per la maggior parte di queste macchine non c\'è un patentino specifico. Il datore di lavoro deve comunque formare chi le usa: alla consegna spieghiamo comandi e controlli.</p><p><a class="link" href="@/formazione/">Vedi i corsi</a></p></aside>')
        b += f'<section class="sez grigia"><div class="in due"><div><h2 class="medio">Le domande da farsi prima</h2>{domande(voci)}</div>{lato}</div></section>'
        succ = LAVORI[(i + 1) % len(LAVORI)]
        b += INVITO + f'<nav class="in poi" aria-label="Altri lavori"><a href="@/lavori/{succ[0]}/"><small>Prossimo lavoro</small><b>{succ[1]}</b></a></nav>'
        S.pagina(f'lavori/{k}/', f'{n}: macchine a noleggio e in vendita | Italnoleggi', f'{breve}. {casi[0][0]}, {casi[1][0].lower()}, {casi[2][0].lower()}: quali macchine servono.', b, 'lavori')

    # ---- noleggio
    nol = sorted((m for m in MACCHINE if m['nol']), key=lambda m: m['peso'] or 0)
    q = [('Quanto dura il noleggio minimo?', 'Lo decidiamo con te in base alla macchina e alla distanza. Scrivi le date nella richiesta e ti proponiamo la formula più conveniente.'),
         ('La macchina che cerco non è tra quelle a noleggio', 'Chiedi lo stesso. Il parco cambia spesso e i nostri dealer hanno altri mezzi.'),
         ('Chi si occupa della manutenzione?', 'Noi. Ogni mezzo viene controllato e provato quando rientra, e durante il noleggio ti assiste la nostra officina.'),
         ('Cosa succede se si guasta?', 'Chiami l\'assistenza. Se si rompe il motore interveniamo entro 24 ore, e se il danno è grave sostituiamo il mezzo.')]
    b = scena('carico', 'Pala gommata che carica terra su un camion', 'Noleggio', 'Prendi la macchina per i giorni che ti servono. Consegna, assistenza e ritiro li facciamo noi.', '<p class="azioni"><a class="btn chiaro" href="@/lista/">Prepara la richiesta</a></p>', bri=briciole(HOME, ('Noleggio', None)))
    b += ('<section class="sez"><div class="in due"><div><h2>Dalla richiesta al ritiro</h2></div><ol class="passi"><li><h3>Ci descrivi il lavoro</h3><p>Al telefono, per email o con la lista cantiere. Se serve, il sopralluogo è gratuito.</p></li>'
          '<li><h3>Ricevi il preventivo</h3><p>Con la macchina, le date, il trasporto e gli accessori.</p></li><li><h3>Consegniamo in cantiere</h3><p>Il nostro personale scarica il mezzo e spiega come si usa.</p></li><li><h3>Lavori con l\'officina alle spalle</h3><p>Assistenza telefonica sempre disponibile e furgone attrezzato.</p></li><li><h3>Veniamo a riprenderla</h3><p>A fine lavoro la ritiriamo e la controlliamo.</p></li></ol></div></section>')
    b += f'<section class="sez sotto"><div class="in"><div class="tit"><h2>In catalogo noleggio</h2><p>{len(nol)} modelli, dal più leggero al più pesante. Per tutti gli altri chiedi la disponibilità.</p></div>{griglia([m["id"] for m in nol])}</div></section>'
    b += f'<section class="sez grigia"><div class="in due"><h2>Domande sul noleggio</h2>{domande(q)}</div></section>' + INVITO
    S.pagina('noleggio/', 'Noleggio macchine da cantiere con consegna | Italnoleggi', 'Noleggio di escavatori, piattaforme, dumper e attrezzature con consegna, assistenza e ritiro in tutta Italia. Preventivo e sopralluogo gratuiti.', b, 'servizi', [ld_domande(q)])

    # ---- assistenza
    b = scena('officina', 'Meccanico al lavoro sul motore di un mezzo pesante', 'Assistenza', 'Una squadra al telefono, furgoni attrezzati e due officine. La stessa assistenza per chi noleggia, per chi compra e per chi ha una macchina presa altrove.', f'<p class="azioni"><a class="btn chiaro" href="tel:{TELH}">Chiama {TEL}</a></p>', bri=briciole(HOME, ('Assistenza', None)))
    b += ('<section class="alterna"><article>' + IMG('telefono.webp', 'Tecnico al telefono con un computer portatile in officina') + '<div><h2>First Care, la prima risposta</h2><p>È una squadra preparata a rispondere a tutte le chiamate. Prova a risolvere il problema al telefono, nel modo più rapido.</p><p>Se serve un intervento, passa all\'officina i dati già raccolti: chi arriva in cantiere sa cosa è successo e che ricambi portare.</p></div></article>'
          '<article>' + IMG('motore.webp', 'Sostituzione del filtro dell\'aria su un motore diesel') + '<div><h2>L\'officina mobile</h2><p>I furgoni officina raggiungono il cantiere. Il tecnico ripara il guasto, poi controlla tutta la macchina secondo il manuale di uso e manutenzione.</p><p>Alla fine compila il rapporto di intervento con i lavori eseguiti, e tu lo firmi. Il responsabile di officina lo rivede al rientro.</p></div></article>'
          '<article>' + IMG('ruota.webp', 'Meccanico che stringe la ruota di un carrello elevatore') + '<div><h2>L\'officina in sede</h2><p>Ripariamo anche macchine di terzi: attrezzature edili piccole e grandi, piattaforme aeree, movimento terra.</p><p>Ogni mezzo a noleggio viene controllato e provato appena rientra, così è pronto per il cantiere successivo.</p></div></article></section>')
    b += ('<section class="sez blu"><div class="in due"><h2>Due impegni precisi</h2><dl class="fatti"><div><dt>24 ore</dt><dd>Se si rompe il motore, l\'intervento è garantito entro le 24 ore.</dd></div><div><dt>Sostituzione</dt><dd>Se il danno è grave, ti portiamo un altro mezzo.</dd></div></dl></div></section>')
    aut = ['Hidromek', 'Takeuchi', 'Weycor', 'Ammann', 'Cormidi', 'Kinshofer Cangini', 'Vistarini', 'Sinoboom', 'Cela', 'Oil & Steel', 'Imer Equipment', 'Imer Access', 'Faresin', 'Hangcha']
    b += ('<section class="sez"><div class="in due"><div><h2>Centro assistenza autorizzato</h2><p>Ci hanno autorizzato 14 costruttori.</p></div><ul class="elenco due-c">' + ''.join(f'<li>{e(a)}</li>' for a in aut) + '</ul></div></section>')
    b += ('<section class="sez grigia" id="richiesta"><div class="in due"><div><h2>Chiedi un intervento</h2><p>Se la macchina è ferma, chiama: è più veloce. Per il resto scrivi qui.</p><p><a class="grande-t" href="tel:' + TELH + '">' + TEL + '</a></p></div>'
          + modulo(MAIL, 'Richiesta di assistenza', [campo('Macchina e modello', 'Macchina e modello', obbl=True), campo('Numero di serie', 'Numero di serie'), campo('La macchina è ferma', 'La macchina è ferma?', opzioni=['Sì', 'No, ma lavora male', 'No, è una manutenzione']), campo('Luogo', 'Dove si trova', obbl=True),
                          campo('Nome', 'Nome e azienda', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Problema', 'Che cosa succede', righe=4, obbl=True)], 'Invia la richiesta') + '</div></section>')
    S.pagina('assistenza/', 'Assistenza e officina mobile per macchine da cantiere | Italnoleggi', 'First Care al telefono, furgoni officina in cantiere, officina autorizzata per 14 marchi. Intervento entro 24 ore se si rompe il motore.', b, 'servizi')

    # ---- trasporto
    b = scena('strada', 'Rullo che lavora in una strada di città', 'Consegna e ritiro', 'Portiamo le macchine in cantiere e le veniamo a riprendere, in tutta Italia. Il trasporto lo fa il nostro personale, non un corriere.', bri=briciole(HOME, ('Consegna e ritiro', None)))
    b += ('<section class="sez"><div class="in due"><h2>Chi consegna sa come funziona la macchina</h2><div class="prosa"><p>Chi guida il mezzo è un nostro dipendente, scelto e formato. Conosce il funzionamento delle macchine e le regole di carico e scarico.</p><p>In cantiere scarica, mostra i comandi e i controlli da fare ogni giorno, e si accerta che chi la userà abbia capito.</p></div></div></section>'
          '<section class="sez grigia"><div class="in"><h2>Come preparare il cantiere</h2><dl class="dom3"><div><dt>L\'accesso</dt><dd>Dicci quanto è largo il passaggio e se ci sono limiti di peso o di orario sulla strada.</dd></div><div><dt>Lo spazio</dt><dd>Serve un\'area piana e portante per scaricare. Per i mezzi grandi calcola lo spazio di un autocarro con rimorchio.</dd></div><div><dt>Una persona</dt><dd>Chi riceve la macchina firma il documento e segue la spiegazione. Meglio se è chi la userà.</dd></div></dl></div></section>') + INVITO
    S.pagina('trasporto/', 'Consegna e ritiro in cantiere in tutta Italia | Italnoleggi', 'Trasporto di macchine da cantiere con personale interno formato, su tutto il territorio nazionale.', b, 'servizi')

    # ---- prova
    opz = [f[0] for k, f in FAMIGLIE.items() if k != 'usato']
    b = (testa([HOME, ('Prova la macchina', None)], 'Provala prima di decidere', 'Il test è gratuito. Puoi venire da noi, oppure portiamo la macchina nella tua azienda e la provi sul lavoro vero.')
         + '<figure class="larga-f">' + IMG('fila.webp', 'Fila di escavatori Takeuchi rossi e bianchi in un capannone', pigra=False) + '</figure>'
         + '<section class="sez"><div class="in due"><div><h2>Prenota la prova</h2><p>Scrivi quale macchina ti interessa e dove vuoi provarla. Ti richiamiamo per fissare il giorno.</p><h3>Che cosa portare</h3><ul class="punti"><li>Scarpe di sicurezza e casco</li><li>Il patentino, se la macchina lo richiede</li><li>Le misure del tuo lavoro: profondità, altezza, passaggi</li></ul></div>'
         + modulo(MAIL, 'Prova gratuita di una macchina', [campo('Macchina', 'Macchina', obbl=True), campo('Dove', 'Dove vuoi provarla', opzioni=['Nella vostra filiale di Napoli', 'Nella vostra filiale di Salerno', 'Nella mia azienda']), campo('Nome', 'Nome e azienda', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Note', 'Che lavoro devi fare', righe=4)], 'Prenota la prova') + '</div></section>')
    S.pagina('prova-macchina/', 'Prova gratuita di una macchina | Italnoleggi', 'Test drive gratuito di escavatori, pale, piattaforme e carrelli, in sede o nella tua azienda.', b, 'servizi')

    # ---- formazione
    blocchi = ''
    for k, n, f, alt, cc in CORSI:
        r = ''.join(f'<li><span>{a}</span><b>{o} ore</b><small>{d}</small></li>' for a, o, d in cc)
        im = IMG(f, alt) if f else '<div class="palco">' + foto(PER_ID['imer-booster-15'], alt='') + '</div>'
        blocchi += f'<article class="corso" id="{k}">{im}<div><h3>{n}</h3><ul>{r}</ul></div></article>'
    fam_o = ''.join(f'<option value="{k}">{FAMIGLIE[k][0]}</option>' for k in FAMIGLIE if k != 'usato')
    q = [('Quanto dura il patentino?', 'Cinque anni. Poi serve un corso di aggiornamento di almeno 4 ore.'),
         ('Ho il patentino vecchio. Vale ancora?', 'I corsi fatti con l\'accordo del 2012 restano validi fino alla loro scadenza. Portaci l\'attestato e controlliamo la data.'),
         ('Il patentino basta?', 'No. Il datore di lavoro deve anche addestrare chi usa la macchina su quel modello preciso.'),
         ('Dove si fanno i corsi?', 'Nelle filiali di Poggiomarino e Bellizzi. Le date si fissano quando si forma il gruppo: scrivici e ti avvisiamo.')]
    b = (testa([HOME, ('Formazione', None)], 'Corsi e patentini', 'Corsi teorici e pratici con docenti specializzati, sulle stesse macchine che noleggiamo. Le durate seguono l\'Accordo Stato-Regioni del 17 aprile 2025.')
         + f'<section class="sez sotto"><div class="in"><form class="scegli-p" id="patentino"><p><label for="pat">Che macchina devi usare?</label><select id="pat"><option value="">Scegli il tipo di macchina</option>{fam_o}</select></p><p class="pat-r" role="status">Ti diciamo se serve il patentino e quante ore dura il corso.</p></form></div></section>'
         + f'<section class="sez sotto"><div class="in"><h2>I corsi di abilitazione</h2><div class="corsi">{blocchi}</div></div></section>'
         + '<section class="sez blu"><div class="in due"><h2>Hai già il patentino?</h2><div><p>Ogni cinque anni serve l\'aggiornamento, di almeno 4 ore. Teniamo corsi per piattaforme, gru, carrelli, movimento terra e trattori.</p><p class="azioni"><a class="btn chiaro" href="#iscrizione">Chiedi le prossime date</a></p></div></div></section>'
         + f'<section class="sez"><div class="in due"><h2>Domande frequenti</h2>{domande(q)}</div></section>'
         + '<section class="sez grigia" id="iscrizione"><div class="in due"><div><h2>Chiedi le prossime date</h2><p>Per le aziende organizziamo anche gruppi dedicati.</p></div>'
         + modulo('poggiomarino@italnoleggi.com', 'Corso di formazione', [campo('Corso', 'Corso', opzioni=[c[1] for c in CORSI] + ['Aggiornamento', 'Altro']), campo('Persone', 'Quante persone', 'number'), campo('Sede', 'Sede preferita', opzioni=['Poggiomarino (NA)', 'Bellizzi (SA)', 'Nella mia azienda']), campo('Nome', 'Nome e azienda', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Note', 'Note', righe=3)], 'Invia la richiesta') + '</div></section>')
    S.pagina('formazione/', 'Corsi e patentini per macchine da cantiere | Italnoleggi', 'Corsi di abilitazione e aggiornamento per piattaforme aeree, carrelli elevatori, escavatori, pale e terne a Poggiomarino e Bellizzi.', b, 'servizi', [ld_domande(q)])

    # ---- marchi
    def n_mod(v):
        return sum(m['marca'] == v for m in MACCHINE)
    li = ''.join(f'<li><a href="@/marchi/{k}/"><span class="lg">{IMG(v[1], "") if v[1] else f"<b class=nome-m>{v[0]}</b>"}</span><span><b>{v[0]}</b><small>{n_mod(v[0])} modelli{". " + v[2] if v[2] else ""}</small></span></a></li>' for k, v in MARCHI.items())
    al = ''.join(f'<li><span class="lg">{IMG(v[1], "")}</span><span><b>{e(v[0])}</b><small>{v[3]}. {v[2]}</small></span></li>' for v in ALTRI_MARCHI)
    b = (testa([HOME, ('Marchi', None)], 'I marchi che trattiamo', 'Per ogni marchio ti diciamo che ruolo abbiamo: distributore, concessionario o centro assistenza.')
         + f'<section class="sez sotto"><div class="in"><ul class="marchi">{li}</ul></div></section><section class="sez grigia" id="altri"><div class="in"><div class="tit"><h2>Altri marchi, su richiesta</h2><p>Non sono ancora nel catalogo online. Chiedi il modello che ti serve: siamo concessionari anche Carmix e Komplet.</p></div><ul class="marchi">{al}</ul></div></section>' + INVITO)
    S.pagina('marchi/', 'Marchi distribuiti e assistiti | Italnoleggi', 'Takeuchi, Hidromek, Weycor, Ammann, Morooka, Cormidi, Cela, Imer, Hangcha: vendita, noleggio e assistenza autorizzata.', b, 'azienda')
    for k, (n, lg, ruolo, testo) in MARCHI.items():
        ms = sorted((m for m in MACCHINE if m['marca'] == n), key=lambda m: (list(FAMIGLIE).index(m['fam']), m['peso'] or 9e9))
        fam = list(dict.fromkeys(m['fam'] for m in ms))
        logo = f'<div class="logo-m">{IMG(lg, n, pigra=False)}</div>' if lg else ''
        b = testa([HOME, ('Marchi', 'marchi/'), (n, None)], n, testo, f'{"<p class=ruolo>" + ruolo + ".</p>" if ruolo else ""}{logo}')
        b += f'<section class="sez sotto"><div class="in"><h2 class="medio">{len(ms)} modelli</h2>{G.griglia(ms, None if len(fam) > 1 else fam[0])}</div></section>' + INVITO
        S.pagina(f'marchi/{k}/', f'{n}: macchine e assistenza | Italnoleggi', f'{len(ms)} macchine {n} in catalogo. {ruolo + ". " if ruolo else ""}{testo}'[:170], b, 'azienda')

    # ---- confronta, lista
    b = (testa([HOME, ('Confronta', None)], 'Confronta le macchine', 'Scegli due o tre macchine. I dati sono messi uno accanto all\'altro, e i valori diversi sono evidenziati.')
         + '<section class="sez sotto"><div class="in"><form class="cf-cerca" id="cf-cerca"><label for="cf-q">Aggiungi una macchina</label><input id="cf-q" type="search" autocomplete="off" placeholder="Scrivi il modello, per esempio TB260"><div class="sugg" hidden></div></form>'
         '<div class="cf" id="cf" aria-live="polite"><p class="vuoto-m">Non hai ancora scelto nessuna macchina. Cercane una qui sopra, oppure parti da un esempio.</p></div>'
         '<p class="azioni" id="cf-es"><a class="btn vuoto" href="?m=takeuchi-tb210r,takeuchi-tb217r,takeuchi-tb260">Tre mini Takeuchi</a><a class="btn vuoto" href="?m=imer-im-r-20-da,cela-dt-crawler-22">Due piattaforme cingolate</a></p><noscript><p>Per il confronto serve JavaScript. I dati completi sono in ogni scheda del <a href="@/macchine/">catalogo</a>.</p></noscript></div></section>' + INVITO)
    S.pagina('confronta/', 'Confronta macchine da cantiere | Italnoleggi', 'Metti a confronto peso, potenza, profondità di scavo, altezza e portata di due o tre macchine.', b, 'macchine')
    b = (testa([HOME, ('Lista cantiere', None)], 'Lista cantiere', 'Una richiesta sola per tutte le macchine. La lista resta su questo dispositivo finché non la svuoti.')
         + '<section class="sez sotto"><div class="in due larga-d"><div><ul class="lista" id="lista"></ul><div id="lista-v"><p>La lista è vuota. Aggiungi le macchine dal catalogo con il pulsante "Aggiungi alla lista".</p><p class="azioni"><a class="btn" href="@/macchine/">Apri il catalogo</a><a class="btn vuoto" href="@/lavori/">Parti dal lavoro</a></p></div>'
         '<p id="lista-z" hidden><a class="link" href="@/macchine/">Aggiungi altre macchine</a> <button class="link" type="button" id="svuota">Svuota la lista</button></p></div>'
         + modulo(MAIL, 'Richiesta per il cantiere', [campo('Dal', 'Dal', 'date'), campo('Al', 'Al', 'date'), campo('Luogo del cantiere', 'Luogo del cantiere', obbl=True), campo('Consegna', 'Consegna', opzioni=['In cantiere, con ritiro a fine lavoro', 'Ritiro io in filiale', 'Da decidere']), campo('Filiale', 'Filiale più vicina', opzioni=sedi_opz),
                          campo('Nome', 'Nome e azienda', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Email', 'Email', 'email', False, 'email'), campo('Note', 'Che lavoro devi fare', righe=4)], 'Invia la richiesta').replace('class="modulo"', 'class="modulo" id="m-lista"') + '</div></section>')
    S.pagina('lista/', 'Lista cantiere: una richiesta per più macchine | Italnoleggi', 'Metti insieme le macchine che ti servono, scrivi date e luogo e chiedi un preventivo unico.', b, 'lista')

    # ---- azienda
    b = (testa([HOME, ('Chi siamo', None)], 'Noleggio, vendita e officina sotto lo stesso tetto', 'Italnoleggi si occupa di noleggio, assistenza e vendita di attrezzature e macchinari per i settori edile, industriale, logistico, agricolo e commerciale.')
         + '<figure class="larga-f">' + IMG('fila.webp', 'Fila di escavatori Takeuchi rossi e bianchi in un capannone Italnoleggi', pigra=False) + '</figure>'
         '<section class="sez"><div class="in due"><h2>Come lavoriamo</h2><div class="prosa"><p>Il nostro obiettivo è offrire un servizio completo e di qualità a un costo giusto. Per questo miglioriamo di continuo i processi e aggiorniamo il parco macchine, così le attrezzature restano in linea con le norme.</p><p>Le due filiali operative sono il punto di riferimento dei dealer affiliati. Ognuna ha un\'officina fissa per ogni tipo di assistenza e una mobile per il soccorso in cantiere.</p><p>Un referente commerciale segue ogni cliente, dal primo sopralluogo al dopo vendita.</p></div></div></section>'
         f'<section class="sez blu"><div class="in"><dl class="fatti quattro"><div><dt>{len(MACCHINE) - 3}</dt><dd>macchine in catalogo</dd></div><div><dt>13</dt><dd>marchi con schede online</dd></div><div><dt>14</dt><dd>marchi con assistenza autorizzata</dd></div><div><dt>2</dt><dd>filiali con officina fissa e mobile</dd></div></dl></div></section>'
         '<section class="sez"><div class="in due"><h2>T3KNOMAK, la nostra selezione compatta</h2><div class="prosa"><p>Sono mini dumper e mini pale cingolate per giardinieri, vivaisti e piccole imprese. Passano nei vialetti e lavorano sui terreni morbidi.</p><p class="azioni"><a class="btn vuoto" href="@/marchi/t3knomak/">Vedi i modelli</a></p></div></div></section>' + G.sedi_blocco() + INVITO)
    S.pagina('azienda/', 'Chi siamo | Italnoleggi', 'Italnoleggi: noleggio, vendita e assistenza di macchine per edilizia, industria, logistica e agricoltura. Due filiali in Campania e sede legale a Poggibonsi.', b, 'azienda')

    ev = [('Polo Fieristico M.M.T.', '30 maggio, 2 giugno 2026', 'Santa Maria di Castellabate (SA)', '120 mila metri quadri con campo prova di macchine movimento terra e area per le prove di abilità.', 'polo.webp', 'Locandina del Polo Fieristico M.M.T. 2026'),
          ('Verde Parco Expo', '24, 26 aprile 2026', 'Castelnuovo Cilento (SA)', 'Prima edizione della fiera dell\'agricoltura, del giardinaggio e del fai da te, nel cuore del Cilento.', 'verde.webp', 'Locandina di Verde Parco Expo 2026'),
          ('Machine Village', '6, 8 maggio 2022', 'Poggiomarino (NA)', 'La prima esposizione organizzata da noi: movimento terra, piattaforme aeree e accessori, con dimostrazioni nel campo prove.', 'village.webp', 'Locandina di Machine Village')]
    b = (testa([HOME, ('Eventi e fiere', None)], 'Eventi e fiere', 'Alle fiere di settore portiamo le macchine da vedere e da provare. Qui trovi le ultime a cui abbiamo partecipato.')
         + '<section class="sez sotto"><div class="in"><ul class="eventi">' + ''.join(f'<li>{IMG(i, a)}<div><h2>{n}</h2><p class="ev-d">{d.replace(", ", "-", 1) if d[0] == "2" or d[0] == "6" else "30 maggio - 2 giugno 2026"}<br>{l}</p><p>{t}</p></div></li>' for n, d, l, t, i, a in ev) + '</ul></div></section>'
         + invito('Vuoi provare una macchina senza aspettare la fiera?', 'La prova è gratuita tutto l\'anno, in filiale o nella tua azienda.', '<a class="btn" href="@/prova-macchina/">Prenota una prova</a>'))
    S.pagina('eventi/', 'Eventi e fiere | Italnoleggi', 'Le fiere di macchine movimento terra e agricoltura con Italnoleggi: Polo Fieristico M.M.T., Verde Parco Expo, Machine Village.', b, 'azienda')

    dl = ''.join(f'<li><h2>{n}</h2><p>{i}</p>{f"<p><a href=tel:+39{t.replace(chr(32), str())}>{t}</a></p>" if t else ""}{f"<p class=mini>{s}</p>" if s else ""}</li>' for n, i, t, s in DEALER)
    b = (testa([HOME, ('Sedi e dealer', None)], 'Sedi e dealer', 'Le due filiali e i dealer affiliati in Campania. Per le altre regioni parti dal nostro numero: organizziamo noi la consegna.')
         + f'<section class="sez sotto"><div class="in"><ul class="dealer">{dl}</ul></div></section>'
         + '<section class="sez grigia"><div class="in due"><div><h2>Diventa dealer</h2><p>Hai un\'officina o un punto vendita di macchine? Scrivici zona e attività: ti contatta un nostro responsabile.</p></div>'
         + modulo(MAIL, 'Candidatura dealer', [campo('Azienda', 'Azienda', obbl=True, autoc='organization'), campo('Zona', 'Provincia', obbl=True), campo('Nome', 'Nome e cognome', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Attività', 'Di che cosa ti occupi', righe=4)], 'Invia la candidatura') + '</div></section>')
    S.pagina('dealer/', 'Sedi e dealer in Campania | Italnoleggi', 'Filiali di Poggiomarino e Bellizzi e dealer affiliati a Maddaloni, San Cipriano Picentino e Benevento.', b, 'azienda')

    b = (testa([HOME, ('Lavora con noi', None)], 'Lavora con noi', 'Cerchiamo persone che conoscono le macchine o che vogliono impararle. Manda la tua candidatura, anche se non c\'è una posizione aperta.')
         + '<section class="spezza">' + video('mani', 'Mani con i guanti da lavoro su un motore') + '<div class="spezza-t"><h2>In officina, in cantiere, al banco</h2><p>Il lavoro si divide tra riparazioni in sede, interventi con il furgone officina, trasporti, consulenza ai clienti e corsi. Chi consegna le macchine riceve una formazione interna.</p></div></section>'
         + '<section class="sez"><div class="in due"><div><h2>Candidati</h2><p>Allega il curriculum all\'email che si apre dopo l\'invio.</p></div>'
         + modulo(MAIL, 'Candidatura', [campo('Area', 'Area', opzioni=['Officina', 'Trasporti e consegne', 'Commerciale', 'Amministrazione', 'Formazione', 'Altro']), campo('Sede', 'Sede preferita', opzioni=sedi_opz), campo('Nome', 'Nome e cognome', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'), campo('Email', 'Email', 'email', True, 'email'), campo('Presentazione', 'Presentati in poche righe', righe=5)], 'Prepara l\'email') + '</div></section>')
    S.pagina('lavora-con-noi/', 'Lavora con noi | Italnoleggi', 'Candidature per officina, trasporti, vendita e formazione nelle sedi di Poggiomarino, Bellizzi e Poggibonsi.', b, 'azienda')

    b = (testa([HOME, ('Contatti', None)], 'Contatti', 'Per una macchina ferma o un preventivo urgente, chiama. Per il resto scrivici: il preventivo e il sopralluogo sono gratuiti.')
         + G.sedi_blocco().replace('class="sez"', 'class="sez sotto"') + '<section class="sez grigia"><div class="in due"><div><h2>Chiedi un preventivo</h2><p>Più ci racconti del lavoro, più la risposta è precisa. Se ti servono più macchine, usa la <a href="@/lista/">lista cantiere</a>.</p></div>'
         + modulo(MAIL, 'Richiesta di preventivo', [campo('Macchina', 'Macchina o tipo di macchina', obbl=True), campo('Mi serve per', 'Mi serve per', opzioni=['Noleggio', 'Acquisto nuovo', 'Acquisto usato', 'Non so ancora']), campo('Luogo', 'Luogo del cantiere'), campo('Filiale', 'Filiale più vicina', opzioni=sedi_opz), campo('Nome', 'Nome e azienda', obbl=True, autoc='name'), campo('Telefono', 'Telefono', 'tel', True, 'tel'),
                          campo('Messaggio', 'Che lavoro devi fare', righe=4)], 'Invia la richiesta') + '</div></section>')
    S.pagina('contatti/', 'Contatti e preventivi | Italnoleggi', 'Filiali di Poggiomarino e Bellizzi, sede legale a Poggibonsi. Telefono, email, mappe e richiesta di preventivo gratuito.', b, 'contatti')

    def testo(p, t, d, corpo):
        S.pagina(p, f'{t} | Italnoleggi', d, testa([HOME, (t, None)], t, d) + f'<div class="in prosa legale">{corpo}</div>', '')
    testo('privacy/', 'Privacy', 'Come trattiamo i dati di chi ci scrive da questo sito.',
          '<h2>Chi tratta i dati</h2><p>Italnoleggi S.r.l., Via Salceto 91, 53036 Poggibonsi (SI), P. IVA 06633341216. Per qualsiasi richiesta: <a href="mailto:info@italnoleggi.com">info@italnoleggi.com</a>.</p>'
          '<h2>Quali dati e perché</h2><p>I moduli del sito non salvano nulla su un server: preparano un\'email nel tuo programma di posta. Riceviamo solo quello che decidi di inviare, e lo usiamo per risponderti e preparare il preventivo.</p>'
          '<h2>Per quanto tempo</h2><p>Teniamo le richieste per il tempo che serve a gestirle e per gli obblighi di legge se diventano un contratto.</p>'
          '<h2>I tuoi diritti</h2><p>Puoi chiedere di vedere, correggere o cancellare i tuoi dati, e puoi rivolgerti al Garante per la protezione dei dati personali.</p><p class="mini">Testo di base per l\'anteprima: prima della pubblicazione definitiva va sostituito con l\'informativa ufficiale dell\'azienda.</p>')
    testo('cookie/', 'Cookie', 'Questo sito non usa cookie di profilazione né statistiche.',
          '<h2>Che cosa resta sul tuo dispositivo</h2><p>Solo la lista cantiere, se la usi. È salvata nella memoria del browser, non ci arriva finché non la invii, e puoi svuotarla quando vuoi dalla pagina <a href="@/lista/">Lista cantiere</a>.</p><h2>Servizi esterni</h2><p>I caratteri tipografici arrivano da Google Fonts. Le mappe e i social si aprono solo se tocchi il collegamento.</p>')
    testo('note/', 'Note su dati e immagini', 'Da dove vengono i dati tecnici, le foto e i video.',
          '<h2>Dati tecnici</h2><p>Vengono dal catalogo Italnoleggi. I costruttori aggiornano spesso i modelli: prima dell\'ordine fa fede la scheda ufficiale.</p><h2>Foto e video</h2><p>Le foto delle macchine sono quelle del catalogo Italnoleggi. I video mostrano lavori di settore, non cantieri dell\'azienda: vengono da Pexels, con licenza gratuita anche per uso commerciale.</p><h2>Marchi</h2><p>I marchi e i loghi appartengono ai rispettivi proprietari.</p><h2>Durata dei corsi</h2><p>Le ore indicate seguono l\'Accordo Stato-Regioni del 17 aprile 2025.</p>')
