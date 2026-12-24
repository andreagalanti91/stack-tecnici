"""Crocetti: registro dei lavori, ripreso dal sito attuale dell'impresa.
Un lavoro con almeno una foto in crocetti/img ha la sua scheda; gli altri compaiono solo nel registro.
Per aggiungere una scheda basta mettere la foto nella cartella e scriverla qui."""

# comune: (latitudine, longitudine) per lo schema della Valdelsa
COMUNI = {
 'Certaldo': (43.5478, 11.0411), 'Castelfiorentino': (43.6053, 10.9694), 'Gambassi Terme': (43.5385, 10.9525),
 'San Gimignano': (43.4677, 11.0435), 'Poggibonsi': (43.4703, 11.1475), "Colle di Val d'Elsa": (43.4222, 11.1260),
 'Castellina in Chianti': (43.4697, 11.2886), 'Tavarnelle': (43.5600, 11.1720), "Vico d'Elsa": (43.5130, 11.0900),
 'Empoli': (43.7186, 10.9467), 'Firenze': (43.7696, 11.2558),
}
CAT = {
 'civili': ('Edifici civili', 'attivita/edifici-civili/'),
 'industriali': ('Edifici industriali', 'attivita/edifici-industriali/'),
 'restauri': ('Ristrutturazioni e restauri', 'attivita/ristrutturazioni-restauri/'),
 'urbanizzazioni': ('Urbanizzazioni e movimento terra', 'attivita/urbanizzazioni-movimento-terra/'),
}
def L(slug, titolo, cat, comune, testo='', foto=(), committente='', progetto='', luogo='', data=''):
    return dict(slug=slug, titolo=titolo, cat=cat, comune=comune, testo=testo, foto=list(foto), committente=committente, progetto=progetto, luogo=luogo, data=data)

LAVORI = [
 # --- civili
 L('casa-in-bioarchitettura', 'Casa in bioarchitettura', 'civili', 'Certaldo', 'Una casa nuova nel centro abitato, con struttura in cemento armato, pareti in laterizio e facciata rivestita in pietra. Le foto raccontano il cantiere dal primo solaio alla fine dei lavori.',
   [('abitazione-bioarchitettura-05', 'Facciata finita, rivestita in pietra chiara'), ('abitazione-bioarchitettura-07', 'Terrazzi e parapetti in vetro della casa finita'), ('abitazione-bioarchitettura-02', 'Armatura in acciaio di un solaio'), ('abitazione-bioarchitettura-01', 'Operai che posano i laterizi del solaio'), ('abitazione-bioarchitettura-13', 'Telaio in cemento armato con le pareti in laterizio'), ('abitazione-bioarchitettura-12', 'Facciata con i ponteggi montati')], 'Privato', 'Geom. Massimo Calosi, Ing. Marcello Pisanu'),
 L('locali-parrocchiali-agrestone', 'Locali parrocchiali di Agrestone', 'civili', "Colle di Val d'Elsa", 'Un edificio nuovo per la parrocchia, con una lunga facciata curva e finestre a nastro su due piani.',
   [('arcidiocesi-siena-agrestone-01', 'Facciata curva dei nuovi locali parrocchiali')], 'Arcidiocesi di Siena', luogo='Agrestone'),
 L('funicolare-di-certaldo', 'Stazioni della funicolare', 'civili', 'Certaldo', 'Le stazioni della funicolare che collega la parte bassa di Certaldo al borgo alto. È uno dei lavori che i certaldesi e i visitatori usano ogni giorno.',
   [('funicolare-certaldo-02', 'Carrozza della funicolare di Certaldo lungo il binario, con la stazione in alto')], 'Comune di Certaldo', 'Prof. Arch. Guido Ferrara'),
 L('complesso-residenziale-tavarnelle', 'Complesso residenziale', 'civili', 'Tavarnelle', 'Case a schiera con ingresso indipendente, giardino privato e copertura in laterizio.',
   [('appatamenti-tavarnelle-03', 'Case a schiera con giardini e vialetto in comune')], 'Magnum Immobiliare Srl', 'Geom. Paolo Gianni'),
 L('residenze-montemaggiori', 'Residenze bifamiliari Montemaggiori', 'civili', 'Castelfiorentino', 'Edifici bifamiliari su più livelli, disposti lungo il pendio sopra il paese.',
   [('appartamento-montemaggiori-castelfiorentino-02', 'Residenze a Montemaggiori con tetti in laterizio e, sullo sfondo, il paese')], 'Elios Immobiliare Srl', 'Arch. Paolo Gambassi', 'Montemaggiori'),
 L('casa-san-vito', 'Casa a San Vito', 'civili', 'Certaldo', 'Un’abitazione con un ampio portico in legno e laterizio affacciato sul giardino.',
   [('appartamento-san-vito-04', 'Portico in legno e laterizio di una casa di campagna')], 'Privato', 'Arch. Alessandro Bologni, Ing. Massimo Paolini', 'San Vito'),
 L('abitazioni-badia-a-cerreto', 'Abitazioni a Badia a Cerreto', 'civili', 'Gambassi Terme', 'Abitazioni affiancate con giardini recintati, nel borgo di Badia a Cerreto.',
   [('appartamenti-badia-cerreto-gambassi-01', 'Case con facciate color pastello e siepi curate')], 'Privato', luogo='Badia a Cerreto'),
 L('casa-in-collina', 'Casa in collina', 'civili', 'Certaldo', 'Un’abitazione privata nella campagna di Certaldo, qui durante la costruzione della struttura.',
   [('casa-collina-1', 'Cantiere di una casa in collina con gru a torre')], 'Privato'),
 L('stadio-castellani', 'Stadio Carlo Castellani', 'civili', 'Empoli', committente='FC Empoli Calcio', progetto='U.T.C. Empoli', data='Consegna: 11 aprile 2015'),
 L('stadio-lotti', 'Stadio Lotti', 'civili', 'Poggibonsi', committente='Comune di Poggibonsi', progetto='Ing. Cinzia Bandinelli, Ing. Leonardo Cameli'),
 L('stadio-certaldo', 'Tribuna in cemento armato dello stadio', 'civili', 'Certaldo', committente='Comune di Certaldo'),
 L('centro-direzionale', 'Centro direzionale', 'civili', 'Poggibonsi', committente='Razional Srl'),
 L('ex-pastificio', 'Ex pastificio Neri e Venturi', 'civili', 'Certaldo', committente='Privato', progetto='Arch. Fabio Campatelli'),
 L('abitazione-vico', 'Abitazione', 'civili', "Vico d'Elsa", committente='Privato', progetto='Arch. Gianni Vivoli'),
 L('ex-cellini', 'Appartamenti ex Cellini', 'civili', 'Certaldo'),
 # --- industriali
 L('capannone-termoplast', 'Nuovo capannone Termoplast', 'industriali', 'Certaldo', 'Un capannone a grande altezza, con pareti in pannelli metallici, luce naturale dal tetto e finestre a tutta altezza sulla testata.',
   [('termoplast-01', 'Interno del capannone con lucernari e vetrate in fondo'), ('termoplast-04', 'Esterno del capannone al tramonto durante la sistemazione del piazzale')], 'Termoplast'),
 L('fiorentini-firenze', 'Sede Fiorentini Firenze', 'industriali', "Colle di Val d'Elsa", 'La sede di un’azienda alimentare in zona industriale, con ingresso vetrato e spazi per ricevere il pubblico.',
   [('capannone-belvedere-colledivaldelsa-04', 'Ingresso vetrato della sede Fiorentini Firenze'), ('capannone-belvedere-colledivaldelsa-01', 'Atrio con antica macina in pietra e parete vetrata')], 'Fiorentini Firenze Spa', 'Geom. Marco Cellesi', 'Belvedere'),
 L('frantoio-bonamici', 'Nuovo frantoio Bonamici', 'industriali', '', 'La costruzione del nuovo frantoio, in mezzo agli olivi e ai boschi.',
   [('nuovo-frantoio-bonamici-8', 'Cantiere del nuovo frantoio visto dal campo, con gru e strutture in elevazione')], 'Frantoio Bonamici'),
 L('moritem', 'Moritem', 'industriali', 'Tavarnelle', 'Scavi, fondazioni e piazzali per un insediamento produttivo nella zona di Sambuca.',
   [('moritem-02', 'Scavo e fondazioni con escavatore al lavoro')], 'Moritem', luogo='Sambuca'),
 L('omc', 'OMC', 'industriali', 'Castelfiorentino', 'Un pavimento industriale in calcestruzzo, qui con l’armatura pronta prima del getto.',
   [('omc-03', 'Armatura del pavimento industriale prima del getto')], 'OMC'),
 L('italcol', 'Italcol', 'industriali', 'Castelfiorentino', 'Un edificio produttivo alto, con scale e passerelle esterne in acciaio.',
   [('italcol', 'Edificio industriale con scala esterna in acciaio')], 'Italcol S.p.A.', 'Ing. Ademaro Tofanelli'),
 L('eurospin', 'Supermercato Eurospin', 'industriali', 'Certaldo', committente='Eurospin Tirrenica Spa'),
 L('termoplast-vignacce', 'Termoplast, Vignacce', 'industriali', 'Gambassi Terme', committente='Termoplast', progetto='Geom. Paolo Renieri', luogo='Vignacce'),
 L('dema', 'Dema', 'industriali', 'Certaldo', committente='Dema', progetto='Arch. Carlo Liparini', luogo='Bassetto'),
 L('cantine-del-chianti', 'Cantine del Chianti', 'industriali', ''),
 # --- restauri
 L('chiesa-san-tommaso', 'Chiesa di San Tommaso', 'restauri', 'Certaldo', 'Il rifacimento della copertura e il consolidamento delle volte di una chiesa nel centro di Certaldo.',
   [('chiesa-san-tommaso-certaldo-06', 'Facciata della chiesa coperta dai ponteggi e dai teli'), ('chiesa-san-tommaso-certaldo-08', 'Operai che stendono le fasce di rinforzo sopra la volta'), ('chiesa-san-tommaso-certaldo-03', 'Volta della chiesa vista dal sottotetto'), ('chiesa-san-tommaso-certaldo-15', 'Autogru al lavoro accanto alla chiesa'), ('chiesa-san-tommaso-certaldo-05', 'La chiesa con le due gru a torre')], 'Propositura di San Tommaso Apostolo', 'Arch. Lucia Masini, Ing. Paolo Fiaschi'),
 L('canonica-castellina', 'Canonica in pietra', 'restauri', 'Castellina in Chianti', 'La ristrutturazione di una vecchia canonica. La muratura in pietra è rimasta a vista, con infissi nuovi e copertura in laterizio.',
   [('ristrutturazione-canonica-castellina-in-chianti-02', 'Facciata in pietra della canonica ristrutturata')]),
 L('ex-consorzio', 'Ex Consorzio', 'restauri', 'San Gimignano', 'Il recupero di un edificio in pietra e dei suoi interni: travi in legno a vista, archi e pavimenti nuovi.',
   [('ristrutturazione-ex-consorzio-sangimignano-2', 'Interno ristrutturato con travi in legno e aperture ad arco'), ('ristrutturazione-ex-consorzio-sangimignano-1', 'Facciata in pietra dell’ex Consorzio')]),
 L('torre-rivellino', 'Torre Rivellino', 'restauri', 'Certaldo', 'Il restauro degli interni di una torre. Una scala in ferro e pietra collega i piani e prende luce da una grande finestra ad arco.',
   [('restauro-torre-rivellino-certaldo-3', 'Scala e grande finestra ad arco nella torre restaurata'), ('restauro-torre-rivellino-certaldo-8', 'La scala della torre vista dall’alto')]),
 L('podere-san-gimignano', 'Podere a San Gimignano', 'restauri', 'San Gimignano', 'La ristrutturazione di un podere. Una parte di parete in pietra è stata lasciata a vista dentro ambienti chiari e lisci.',
   [('ristrutturazione-podere-sangimignano-6', 'Parete in pietra lasciata a vista in un ambiente ristrutturato'), ('ristrutturazione-podere-sangimignano-7', 'Passaggio tra due stanze con impianti predisposti')]),
 L('il-borghetto', 'Il Borghetto', 'restauri', 'San Gimignano', 'Il recupero di un complesso rurale nella campagna di San Gimignano, con corte pavimentata in cotto.',
   [('borghetto-01', 'Edificio rurale color ocra con corte in cotto')], progetto='Ing. Domenico Barucci'),
 L('casa-colonica-sciano', 'Casa colonica a Sciano', 'restauri', 'Certaldo', 'La ristrutturazione di una casa colonica in pietra con loggia ad archi.',
   [('sciano-02', 'Casa colonica in pietra con loggia ad archi')], progetto='Geom. Francesco Diamante', luogo='Sciano'),
 L('sede-dia', 'Sede D.I.A., Lungarno Vespucci', 'restauri', 'Firenze', 'Lavori in un palazzo storico sul lungarno, sede della Direzione Investigativa Antimafia.',
   [('dia-01', 'Facciata del palazzo storico sul lungarno Vespucci')], progetto='Arch. Eros Tori', luogo='Lungarno Vespucci'),
 L('chiesa-san-francesco', 'Chiesa di San Francesco', 'restauri', 'Castelfiorentino', progetto='Arch. Fabio Campatelli, Prof. Ing. Natale Gucci (strutture)'),
 L('chiesa-badia-a-cerreto', 'Chiesa di Badia a Cerreto', 'restauri', 'Gambassi Terme', luogo='Badia a Cerreto'),
 # --- urbanizzazioni
 L('praticelli', 'Urbanizzazione Praticelli', 'urbanizzazioni', 'Castelfiorentino', 'Strade, marciapiedi, muretti e reti per una nuova zona residenziale.',
   [('urbanizzazione-praticelli-02', 'Strada nuova con marciapiede in costruzione'), ('urbanizzazione-praticelli-03', 'Operaio Crocetti che posa i mattoni di un gradino')], luogo='Praticelli'),
 L('strade-poggibonsi', 'Manutenzione delle strade', 'urbanizzazioni', 'Poggibonsi', committente='Comune di Poggibonsi'),
 L('steccaia', 'Steccaia', 'urbanizzazioni', 'San Gimignano', progetto='Geom. Mauro Signorini'),
 L('cimabue', 'Cimabue', 'urbanizzazioni', 'Certaldo', progetto='Arch. Sergio Carpitelli, Sergio Perini'),
 L('canonica-certaldo', 'Canonica', 'urbanizzazioni', 'Certaldo'),
 L('san-quirico', 'San Quirico', 'urbanizzazioni', ''),
]
for x in LAVORI: x['scheda'] = f"lavori/{x['slug']}/" if x['foto'] else ''
