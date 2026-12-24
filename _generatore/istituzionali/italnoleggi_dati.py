"""Testi e regole del catalogo Italnoleggi. Le macchine stanno in italnoleggi_macchine.json."""
import json, os, re

MACCHINE = json.load(open(os.path.join(os.path.dirname(__file__), 'italnoleggi_macchine.json'), encoding='utf-8'))
PER_ID = {m['id']: m for m in MACCHINE}

# Famiglie: nome, frase breve, testo, macchina in copertina, cosa controllare prima di scegliere
FAMIGLIE = {
    'escavatori': ('Escavatori', 'Mini, cingolati, gommati e versioni speciali, da 1 a 55 tonnellate',
                   'Dai mini escavatori Takeuchi, che entrano in un giardino, ai cingolati Hidromek da cava. Ci sono anche le versioni a braccio lungo, quelle per la movimentazione dei materiali e i modelli da galleria.',
                   'takeuchi-tb260',
                   [('Quanto devi scavare in profondità?', 'Conta la profondità con il braccio che monta la macchina. Tieni mezzo metro di margine rispetto alla quota di progetto.'),
                    ('Da dove passa la macchina?', 'Misura il passaggio più stretto: cancello, vicolo o porta. I mini con carro allargabile passano stretti e poi si stabilizzano.'),
                    ('Lavori vicino a un muro?', 'Le versioni a girosagoma ridotta ruotano dentro l\'ingombro dei cingoli: servono in strada e accanto alle case.')]),
    'pale-e-terne': ('Pale e terne', 'Pale gommate, mini pale su ruote o cingoli, terne',
                     'Le pale gommate Weycor vanno dal piazzale all\'azienda agricola. Le mini pale Takeuchi lavorano negli spazi stretti. Le terne Hidromek scavano, caricano e si spostano da sole su strada.',
                     'weycor-ar-480s',
                     [('Che materiale carichi?', 'Il peso specifico decide la benna. Cippato e insilati vogliono benne grandi, ghiaia e terra bagnata benne più piccole.'),
                      ('A che altezza scarichi?', 'Controlla l\'altezza delle sponde del camion o del cassone, e confrontala con l\'altezza di scarico della macchina.'),
                      ('Che fondo trovi?', 'Su prato, sabbia e fango vanno meglio i cingoli. Su asfalto e piazzali le gomme.')]),
    'dumper': ('Dumper cingolati', 'Mini dumper da mezza tonnellata e cingolati fino a 20 tonnellate di portata',
               'I mini dumper Cormidi, Imer e T3KNOMAK passano dove il camion non arriva. I cingolati Morooka e Takeuchi portano fino a 20 tonnellate su terreni molli e in pendenza.',
               'cormidi-c85-new',
               [('Quanto materiale sposti in un giorno?', 'Dividi i metri cubi per la portata: capisci subito se conviene un mezzo più grande o un viaggio in più.'),
                ('Quanto è largo il passaggio?', 'I mini dumper passano nei vialetti e in molte porte. La larghezza del carro è nella scheda.'),
                ('Dove scarichi?', 'Il cassone Hi-Tip si alza e scarica dentro un cassone o un camion. Quello normale ribalta a terra.')]),
    'rulli': ('Rulli', 'Tandem, monotamburo, gommati, per scavi e a guida manuale',
              'La gamma Ammann dal rullo a guida manuale al monotamburo da oltre 20 tonnellate, più i modelli Imer per i lavori piccoli.',
              'ammann-arx-26-1-2',
              [('Compatti terra o asfalto?', 'Il monotamburo lavora terra e sottofondi. Il tandem finisce l\'asfalto. Il gommato chiude la superficie.'),
               ('Che spessore ha lo strato?', 'Più lo strato è alto, più serve forza centrifuga. Il valore è nella scheda di ogni modello.'),
               ('Quanto è larga la sede?', 'Scegli un tamburo più stretto della corsia, così sovrapponi le passate senza uscire dal bordo.')]),
    'strade': ('Macchine per strade', 'Finitrici, tagliasfalto e motor grader',
               'Finitrici Ammann gommate e cingolate, dalla mini per i marciapiedi a quelle per le corsie intere. Con i motor grader Hidromek e i tagliasfalto Imer.',
               'ammann-abg-4820',
               [('Quanto è larga la stesa?', 'Guarda la larghezza di base e quella massima: la differenza la fanno le estensioni del banco.'),
                ('Quante tonnellate all\'ora?', 'La capacità della finitrice deve reggere il ritmo dei camion, altrimenti la stesa si ferma.'),
                ('Come arriva in cantiere?', 'Le cingolate viaggiano sul carrellone, le gommate si spostano da sole per tratti brevi.')]),
    'piastre-e-costipatori': ('Piastre e costipatori', 'Piastre vibranti e vibrocostipatori per spazi stretti',
                              'Piastre monodirezionali e reversibili, costipatori a benzina, diesel e a batteria. Sono firmati Ammann e Imer.',
                              'ammann-apr-22-40',
                              [('Trincea o superficie?', 'Il costipatore batte il fondo degli scavi stretti. La piastra lavora sulle superfici larghe.'),
                               ('Ti serve tornare indietro?', 'Le piastre reversibili compattano nei due sensi: in trincea non devi girarle.'),
                               ('Lavori al chiuso o di notte?', 'I modelli a batteria non fanno fumo e fanno meno rumore.')]),
    'piattaforme-aeree': ('Piattaforme aeree', 'Autocarrate, cingolate, verticali e articolate, da 5 a 60 metri',
                          'Piattaforme Cela su autocarro e su cingoli, piattaforme verticali e articolate Imer. Coprono dal cambio di una lampada in magazzino alla manutenzione di una facciata alta.',
                          'imer-im-r-20-da',
                          [('A che altezza lavori?', 'L\'altezza di lavoro conta due metri in più del piano della cesta. Parti dal punto che devi raggiungere con le mani.'),
                           ('C\'è un ostacolo da scavalcare?', 'Con un braccio articolato passi sopra un tetto o una siepe. Una verticale sale solo in linea retta.'),
                           ('Su cosa appoggia?', 'Sui pavimenti delicati e nei cortili vanno bene i cingolati leggeri. Le autocarrate vogliono fondo portante.')]),
    'carrelli-elevatori': ('Carrelli e magazzino', 'Frontali elettrici e diesel, fuoristrada, transpallet, stoccatori',
                           'La gamma Hangcha: dal transpallet manuale al frontale da 18 tonnellate, con batterie al litio o al piombo e motori diesel.',
                           'hangcha-cpd-30-35-frontale-serie-xc-litio',
                           [('Quanto pesa il carico, e quanto è lungo?', 'La portata è riferita al baricentro del carico. Se il bancale è profondo, la portata reale scende.'),
                            ('A che altezza lo posi?', 'Misura l\'ultimo piano dello scaffale e aggiungi lo spazio per sfilare le forche.'),
                            ('Un turno o più turni?', 'Le batterie al litio si caricano nelle pause. Con quelle al piombo serve una sosta lunga o una batteria di scorta.')]),
    'edilizia': ('Attrezzature da cantiere', 'Betoniere, mescolatori, segatrici, elevatori e frantumatori',
                 'Le attrezzature che lavorano ogni giorno in un cantiere edile. Quasi tutte sono Imer; i frantumatori sono Crunchy.',
                 'imer-syntesi-190',
                 [('Che corrente hai in cantiere?', 'Molti modelli esistono in monofase e trifase. Controlla il quadro prima di scegliere.'),
                  ('Quanto impasto serve?', 'Guarda la resa per ciclo, non il volume della vasca.'),
                  ('Chi la sposta?', 'Il peso è in ogni scheda: sotto i 60 chili la spostano due persone, sopra serve un mezzo.')]),
    'proiezione-e-pompaggio': ('Intonacatrici e pompe', 'Intonacatrici, pompe per calcestruzzo e trasportatori per sottofondi',
                               'Macchine Imer per proiettare intonaco, pompare calcestruzzo e portare il sottofondo ai piani.',
                               'imer-koine-4-evo',
                               [('Che materiale usi?', 'Premiscelato in sacchi, da silo o impasto fatto sul posto: ogni macchina ne accetta alcuni.'),
                                ('A che distanza pompi?', 'Somma la lunghezza della tubazione e i piani da salire, e confrontala con la scheda.'),
                                ('C\'è la trifase?', 'Diversi modelli la richiedono. In alternativa valutiamo un gruppo elettrogeno.')]),
    'energia': ('Gruppi elettrogeni', 'Generatori a benzina e diesel, motopompe',
                'Generatori Imer fino a 16 kVA, aperti o silenziati, per dare corrente dove non arriva.',
                'imer-silentstar-20',
                [('Quanti kW attacchi insieme?', 'Somma le macchine accese nello stesso momento. I motori elettrici assorbono di più quando partono.'),
                 ('Quante ore al giorno?', 'Per poche ore va bene la benzina. Per giornate intere conviene il diesel.'),
                 ('Ci sono case vicine?', 'Con un modello silenziato lavori senza disturbare.')]),
    'pulizia': ('Pulizia industriale', 'Lavasciuga pavimenti e spazzatrici',
                'Spazzatrici e lavasciuga RCM e Gruppo Selini, con operatore a terra o a bordo, per magazzini, officine e piazzali.',
                'rcm-mille-d',
                [('Polvere o sporco che si attacca?', 'La spazzatrice raccoglie polvere e trucioli. La lavasciuga lava e asciuga nello stesso passaggio.'),
                 ('Quanti metri quadri?', 'Sopra qualche migliaio di metri conviene una macchina con operatore a bordo.'),
                 ('Al chiuso o all\'aperto?', 'Al chiuso serve l\'elettrico. All\'aperto vanno anche i modelli a motore.')]),
    'usato': ('Usato', 'Furgoni usati', 'I veicoli commerciali usati disponibili in questo momento.', 'renault-master-furgone-l2h2', []),
}

# Misura che conta di più per scegliere, famiglia per famiglia: etichetta, unità, campi della scheda, divisore
MISURE = {
    'escavatori': ('Profondità di scavo', 'm', ('Profondità di scavo',), 1000),
    'piattaforme-aeree': ('Altezza di lavoro', 'm', ('Altezza di lavoro',), 1),
    'carrelli-elevatori': ('Portata', 't', ('Portata',), 1000),
    'dumper': ('Portata', 't', ('Capacità operativa', 'Portata massima cassone', 'Carico utile'), 1),
    'energia': ('Potenza', 'kVA', ('Potenza max',), 1),
}


def numeri(s):
    r = []
    for a in re.findall(r'\d+(?:[.,]\d+)*', s):
        r.append(float(a.replace('.', '').replace(',', '.')) if ',' in a or re.fullmatch(r'\d{1,3}\.\d{3}', a) else float(a))
    return r


def misura_chiave(m):
    """Il valore massimo del campo che conta per la famiglia, oppure None."""
    if m['fam'] not in MISURE:
        return None
    _, unita, campi, div = MISURE[m['fam']]
    for c in campi:
        for k, v in m['dati']:
            if k.startswith(c):
                if m['fam'] == 'carrelli-elevatori':
                    n = [float(x) for x in re.findall(r'(\d+) kg', v)]
                elif m['fam'] == 'escavatori':
                    n = numeri(v)[:1]
                elif m['fam'] == 'dumper' and 'kg' in v:
                    n = [x / 1000 for x in numeri(v)[:1]]
                else:
                    n = numeri(v) if m['fam'] == 'piattaforme-aeree' else numeri(v)[:1]
                if n:
                    return round(max(n) / div, 2)
    return None


def it(n, dec=2):
    s = f'{n:,.{dec}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')
    return re.sub(r',?0+$', '', s) if ',' in s else s


def peso_leggibile(kg):
    if kg is None:
        return ''
    return it(kg / 1000) + ' t' if kg >= 1000 else it(kg, 1) + ' kg'


# Marchi con macchine a catalogo: chiave, nome, logo, ruolo, testo
MARCHI = {
    'takeuchi': ('Takeuchi', 'l-takeuchi.webp', 'Concessionario in Campania e centro assistenza autorizzato', 'Mini escavatori, escavatori compatti, mini pale e dumper cingolati. Vanno dal mini da una tonnellata al cingolato da 15.'),
    'hidromek': ('Hidromek', 'l-hidromek.webp', 'Distributore e centro assistenza autorizzato', 'Escavatori cingolati e gommati, terne, pale e motor grader. Dai modelli da città a quelli da cava, con versioni a braccio lungo e da demolizione.'),
    'weycor': ('Weycor', 'l-weycor.webp', 'Distributore per il centro-sud e le isole, centro assistenza autorizzato', 'Pale gommate, comprese le versioni agricole. Sono costruite da Atlas Weyhausen.'),
    'ammann': ('Ammann', 'l-ammann.webp', 'Concessionario e centro assistenza autorizzato', 'Tutto per compattare e stendere: rulli, piastre, costipatori e finitrici.'),
    'morooka': ('Morooka', None, 'Distributore', 'Dumper cingolati per terreni molli e in pendenza, anche con cassone rotante.'),
    'cormidi': ('Cormidi', 'l-cormidi.webp', 'Concessionario in Campania e centro assistenza autorizzato', 'Mini dumper e mini pale cingolate, anche elettrici.'),
    'cela': ('Cela', 'l-cela.webp', 'Concessionario e centro assistenza autorizzato', 'Piattaforme aeree a doppio braccio telescopico, su autocarro o su cingoli.'),
    'imer': ('Imer', 'l-imer.webp', 'Concessionario e centro assistenza autorizzato', 'Betoniere, intonacatrici, elevatori, generatori e piattaforme aeree. È il marchio con più modelli nel nostro catalogo.'),
    'hangcha': ('Hangcha', 'l-hangcha.webp', 'Concessionario e centro assistenza autorizzato', 'Carrelli elevatori elettrici e diesel, stoccatori e transpallet.'),
    'rcm': ('RCM', None, '', 'Spazzatrici e lavasciuga per ambienti industriali.'),
    'gruppo-selini': ('Gruppo Selini', None, '', 'Lavasciuga pavimenti con operatore a terra o a bordo.'),
    't3knomak': ('T3KNOMAK', None, '', 'Mini dumper e mini pale cingolate compatte.'),
    'crunchy': ('Crunchy', None, '', 'Frantumatori compatti: le macerie si riducono sul posto.'),
}
ALTRI_MARCHI = [('Sinoboom', 'l-sinoboom.webp', 'Distributore e centro assistenza autorizzato', 'Piattaforme aeree'),
                ('Faresin', 'l-faresin.webp', 'Concessionario e centro assistenza autorizzato', 'Sollevatori telescopici'),
                ('Kinshofer Cangini', 'l-kinshofer.webp', 'Concessionario e centro assistenza autorizzato', 'Benne e attacchi rapidi'),
                ('Vistarini', 'l-vistarini.webp', 'Concessionario e centro assistenza autorizzato', 'Attrezzature per escavatori e pale'),
                ('Oil & Steel', 'l-oilsteel.webp', 'Centro assistenza autorizzato', 'Piattaforme aeree autocarrate')]

# Pagine per lavoro
LAVORI = [
    ('scavi', 'Scavi e movimento terra', 'scavo', 'Braccio di una terna che scava in un cantiere all\'aperto',
     'Fondazioni, trincee, sbancamenti, piscine',
     'Per scavare bene servono tre macchine che si parlano: una che scava, una che carica, una che porta via. Qui le trovi insieme, dalla più piccola in su.',
     ['takeuchi-tb210r', 'takeuchi-tb217r', 'takeuchi-tb260', 'takeuchi-tb290-2-monolitico', 'hidromek-hmk-145-nlc-sr-monolitico', 'hidromek-hmk-230-nlc-monolitico', 'takeuchi-tl8r2', 'morooka-mst80cr'],
     [('Giardino o vicolo', 'Un mini da 1 a 2 tonnellate con un mini dumper: passano da un cancello pedonale largo.'),
      ('Villetta o piccola palazzina', 'Un escavatore da 5 a 9 tonnellate e una mini pala cingolata per caricare e rinterrare.'),
      ('Sbancamento', 'Un cingolato oltre le 14 tonnellate e un dumper cingolato, se il fondo non regge i camion.')],
     ['escavatori', 'pale-e-terne', 'dumper'], 'mmt'),
    ('strade', 'Strade e asfalti', 'strada', 'Rullo che compatta l\'asfalto appena steso in una via di città',
     'Tagli, sottofondi, stesa e compattazione',
     'Dal taglio della vecchia pavimentazione alla rullatura finale. Se il cantiere è su strada aperta, i tempi contano: ti aiutiamo a dimensionare le macchine sul numero di camion.',
     ['ammann-abg-1570', 'ammann-abg-4820', 'ammann-arx-26-1-2', 'ammann-arx-90-2c', 'ammann-ars-130', 'ammann-apr-22-40', 'ammann-atr-59', 'hidromek-hmk-600-mg'],
     [('Ripristino di una trincea', 'Tagliasfalto, costipatore sul fondo e un tandem piccolo per la chiusura.'),
      ('Marciapiede o ciclabile', 'Una mini finitrice e un rullo sotto le 3 tonnellate.'),
      ('Corsia intera', 'Finitrice cingolata, tandem da 9 tonnellate e monotamburo sul sottofondo.')],
     ['strade', 'rulli', 'piastre-e-costipatori'], None),
    ('quota', 'Lavori in quota', 'quota', 'Operaio nella cesta di una piattaforma aerea vicino a una linea elettrica',
     'Facciate, tetti, impianti, potature',
     'Una piattaforma aerea fa risparmiare il ponteggio quando il lavoro dura pochi giorni. Partiamo da tre misure: altezza, sbraccio e fondo su cui appoggia.',
     ['imer-im-4080-im-5080', 'imer-serie-im-122-ac', 'imer-im-r-13-t', 'imer-im-r-20-da', 'cela-dt-truck-25', 'cela-dt-truck-30', 'cela-dt-crawler-40', 'cela-dt-truck-60'],
     [('Dentro un capannone', 'Una verticale elettrica: sale dritta, non fa fumo e non segna il pavimento.'),
      ('Facciata con cortile stretto', 'Una cingolata leggera: passa dal portone e si stabilizza sul posto.'),
      ('Tetto o linea lungo strada', 'Una autocarrata: arrivi, lavori e riparti nella stessa giornata.')],
     ['piattaforme-aeree'], 'ple'),
    ('edilizia', 'Edilizia e ristrutturazioni', 'gru', 'Due operai in una cesta guidano un elemento sollevato dalla gru',
     'Case, palazzine, rifacimenti',
     'Impasti, intonaci, materiali da portare ai piani, corrente dove manca. Le attrezzature giuste tolgono ore di fatica e fanno rispettare i tempi.',
     ['imer-syntesi-190', 'imer-koine-4-evo', 'imer-booster-15', 'imer-mover-270d-evo', 'imer-silentstar-20', 'crunchy-plus', 'takeuchi-tb210r', 'cormidi-c55'],
     [('Un appartamento', 'Intonacatrice, elevatore a cavalletto e una segatrice. Quasi tutto a 230 volt.'),
      ('Una palazzina', 'Pompa per calcestruzzo, trasportatore per sottofondi e un generatore.'),
      ('Una demolizione', 'Mini escavatore, mini dumper e frantumatore: le macerie si riducono sul posto.')],
     ['edilizia', 'proiezione-e-pompaggio', 'energia'], None),
    ('magazzino', 'Magazzino e logistica', 'magazzino', 'Carrello elevatore visto dall\'alto mentre un gruppo organizza il lavoro in magazzino',
     'Carico, scarico, stoccaggio, picking',
     'Il carrello giusto dipende dal bancale più pesante, dallo scaffale più alto e dalla corsia più stretta. Dacci queste tre misure e ti diciamo quale.',
     ['hangcha-hpt', 'hangcha-xb-20-litio', 'hangcha-cdd-15-ws', 'hangcha-cdd-12-20', 'hangcha-cpds-frontale-elettrico-serie-a-3-ruote', 'hangcha-cpd-30-35-frontale-serie-xc-litio', 'hangcha-cpcd-30-35-frontale-serie-xf-diesel', 'imer-easy-up-5-picking'],
     [('Furgoni e negozi', 'Transpallet elettrico leggero e uno stoccatore per il primo piano di scaffale.'),
      ('Magazzino con scaffali', 'Frontale elettrico a tre ruote: gira in poco spazio e non fa fumo.'),
      ('Piazzale e carichi pesanti', 'Frontale diesel o elettrico da 5 tonnellate in su.')],
     ['carrelli-elevatori'], 'carrelli'),
    ('verde', 'Agricoltura e verde', 'carico', 'Pala gommata che carica terra su un camion in una cava',
     'Aziende agricole, parchi, giardini, vigne',
     'Trattori a parte, in campagna servono macchine che caricano, scavano e portano anche quando la terra è bagnata. Da qui i cingoli e le pale nella versione agricola.',
     ['weycor-ar-480-agrarline', 'weycor-ar-680-agrarline', 'takeuchi-tl8r2', 't3knomak-sl-25', 'cormidi-c85-new', 'takeuchi-tb217r', 'cela-dt-crawler-22', 'morooka-mst80cr'],
     [('Stalla e fienile', 'Pala gommata agricola con forche o benna grande.'),
      ('Parco o giardino', 'Mini escavatore e mini dumper: poca pressione sul prato.'),
      ('Potature alte', 'Piattaforma cingolata: si stabilizza anche in pendenza.')],
     ['pale-e-terne', 'dumper', 'piattaforme-aeree'], 'mmt'),
    ('pulizia', 'Pulizia di fabbriche e piazzali', None, '',
     'Capannoni, officine, parcheggi, piazzali',
     'Spazzare a mano mille metri quadri richiede ore. Con la macchina giusta è un giro di pochi minuti, e la polvere finisce nel filtro invece che nell\'aria.',
     ['gruppo-selini-nr860p', 'rcm-byte-ii-612-t', 'rcm-tera-1303t', 'rcm-mille-d', 'rcm-supra-e', 'rcm-brava-900'],
     [('Officina e negozio', 'Lavasciuga con operatore a terra: passa tra i banchi.'),
      ('Magazzino grande', 'Lavasciuga con operatore a bordo.'),
      ('Piazzale', 'Spazzatrice a motore con scarico in quota.')],
     ['pulizia'], None),
]

# Corsi secondo l'Accordo Stato-Regioni del 17 aprile 2025
CORSI = [
    ('ple', 'Piattaforme aeree', 'corso-ple.webp', 'Corso pratico in capannone con una piattaforma aerea al lavoro',
     [('Con stabilizzatori', 8, '4 ore di teoria e 4 di pratica'), ('Senza stabilizzatori', 8, '4 ore di teoria e 4 di pratica'), ('Tutti e due i tipi', 10, '4 ore di teoria e 6 di pratica')]),
    ('carrelli', 'Carrelli elevatori', 'carrellista.webp', 'Un carrellista riceve istruzioni accanto a un bancale',
     [('Carrelli industriali', 12, '8 ore di teoria e 4 di pratica'), ('Tutti i tipi, compresi telescopici e rotativi', 16, '8 ore di teoria e 8 di pratica')]),
    ('mmt', 'Escavatori, pale e terne', 'joystick.webp', 'Mano sul joystick di un escavatore',
     [('Escavatori idraulici, compresi i mini', 10, '4 ore di teoria e 6 di pratica'), ('Caricatori frontali', 10, '4 ore di teoria e 6 di pratica'), ('Terne', 10, '4 ore di teoria e 6 di pratica'),
      ('Autoribaltabili a cingoli', 10, '4 ore di teoria e 6 di pratica'), ('Escavatori, caricatori e terne insieme', 16, '4 ore di teoria e 12 di pratica')]),
    ('pompe', 'Pompe per calcestruzzo', None, '', [('Autopompe', 14, '7 ore di teoria e 7 di pratica')]),
]


def corso_macchina(m):
    """(corso, frase) oppure None se l'accordo non chiede un'abilitazione specifica."""
    g, f = m['gruppo'], m['fam']
    if f == 'piattaforme-aeree':
        return 'ple', 'piattaforme aeree, 8 o 10 ore'
    if f == 'escavatori':
        return 'mmt', 'escavatori, 10 ore'
    if g == 'Terne':
        return 'mmt', 'terne, 10 ore'
    if g == 'Pale gommate':
        return 'mmt', 'caricatori frontali, 10 ore'
    if g.startswith('Carrelli'):
        return 'carrelli', 'carrelli elevatori, da 12 ore'
    if g == 'Dumper cingolati' and (m['peso'] or 0) >= 4500:
        return 'mmt', 'autoribaltabili a cingoli, 10 ore'
    return None


SEDI = [('Napoli', 'Filiale di Napoli', 'Via Passanti Flocco 209', '80040 Poggiomarino (NA)', '0815 283 932', '+390815283932', 'poggiomarino@italnoleggi.com'),
        ('Salerno', 'Filiale di Salerno', 'Via delle Industrie 19', '84092 Bellizzi (SA)', '0815 283 932', '+390815283932', 'bellizzi@italnoleggi.com'),
        ('Toscana', 'Sede legale', 'Via Salceto 91', '53036 Poggibonsi (SI)', '0577 1649000', '+3905771649000', 'info@italnoleggi.com')]

DEALER = [('Italnoleggi, filiale di Napoli', 'Via Passanti Flocco 209, Poggiomarino (NA)', '0815 283 932', 'Noleggio, assistenza, vendita, formazione'),
          ('Italnoleggi, filiale di Salerno', 'Via delle Industrie 19, Bellizzi (SA)', '0815 283 932', 'Noleggio, assistenza, vendita, formazione'),
          ('Menditti S.r.l.', 'Via Napoli 498, Maddaloni (CE)', '', ''),
          ('Procidamacchine S.r.l.', 'Via Pigna, San Cipriano Picentino (SA)', '', ''),
          ('Sidersan S.p.a.', 'Via Valfortore 2, Benevento', '0824 21911', '')]
