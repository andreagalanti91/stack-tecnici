"""Dati di Pellenc Italia: attrezzi, batterie, autonomie, colture, rete vendita, notizie.
Fonti: pellencitalia.com e catalogo Pellenc 2025-2026 (pagine 22-26 e 124-129), dicembre 2026."""

LAVORI = [  # chiave, nome, cosa si fa
 ('potatura', 'Potare', 'Vite, olivo, frutteto, alberi'),
 ('legatura', 'Legare', 'Tralci, impianti, sostegni'),
 ('raccolta', 'Raccogliere olive', 'Dalla rete al frantoio'),
 ('diserbo', 'Zappare e diserbare', 'Senza prodotti chimici'),
 ('erba', "Tagliare l'erba", 'Prati, scarpate, sottobosco'),
 ('siepi', 'Tagliare le siepi', 'Forma e rifinitura'),
 ('pulizia', 'Soffiare e spazzare', 'Foglie, viali, neve'),
 ('energia', 'Alimentare e ricaricare', 'Batterie, caricatori, armadi'),
]

# Autonomie dichiarate nel catalogo Pellenc 2025-2026, pagine 22-23. (testo, ore minime, ore massime); un giorno vale 8 ore.
_g3, _g25, _g15 = ('fino a 3 giorni', 8, 24), ('fino a 2 giorni e mezzo', 8, 20), ('fino a 1 giorno e mezzo', 4, 12)
_BP = {'1500': ('da 1 a 3 ore', 1, 3), '1200': ('da 1 a 2 ore e 30', 1, 2.5), '750': ('da 1 a 1 ora e 30', 1, 1.5), 'a520': ('da 30 min a 1 ora', .5, 1)}
_RA = {'1500': ('da 2 a 5 ore', 2, 5), '1200': ('da 1 ora e 45 a 4 ore', 1.75, 4), '750': ('da 1 a 2 ore e 30', 1, 2.5)}
_SO = {'1500': ('da 2 a 6 ore', 2, 6), '1200': ('da 1 ora e 45 a 5 ore', 1.75, 5), '750': ('da 1 a 3 ore', 1, 3)}
_LU = {'1500': _g3, '1200': _g25, '750': _g15}
AUTONOMIA = {
 'airion-backpack': _BP,
 'excelion-2': _BP,
 'excelion-e': {**_BP, '400e': ('da 30 min a 2 ore', .5, 2), '200e': ('da 15 min a 1 ora', .25, 1)},
 'rasion-3': {**_RA, 'a520': ('da 45 min a 2 ore', .75, 2)},
 'rasion-2': {**_RA, 'a520': ('da 45 min a 2 ore', .75, 2)},
 'cleanion': _RA,
 'airion-3': {**_SO, 'a520': ('da 45 min a 2 ore', .75, 2), 'a260': ('da 30 min a 2 ore', .5, 2)},
 'airion-e': {**_SO, 'a520': ('da 45 min a 2 ore', .75, 2), '400e': ('da 20 min a 2 ore', .33, 2), '200e': ('da 10 min a 1 ora', .17, 1)},
 'excelion-alpha': {**_SO, 'a520': ('da 1 ora e 30 a 3 ore e 30', 1.5, 3.5), 'a260': ('da 40 min a 1 ora e 45', .67, 1.75)},
 'helion-3': {**_LU, 'a520': ('da 4 a 6 ore', 4, 6), 'a260': ('da 2 a 3 ore', 2, 3), '250': ('da 1 ora e 30 a 3 ore', 1.5, 3)},
 'helion-alpha': {**_LU, 'a520': ('da 4 a 6 ore', 4, 6), 'a260': ('da 2 a 3 ore', 2, 3), '250': ('da 1 ora e 30 a 3 ore', 1.5, 3)},
 'helion-e': {**_LU, 'a520': ('da 4 a 6 ore', 4, 6), 'a260': ('da 2 a 3 ore', 2, 3), '200e': ('da 1 ora e 30 a 3 ore', 1.5, 3)},
 'cultivion': {**_LU, 'a520': ('da 4 a 6 ore', 4, 6), 'a260': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5), '250': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5)},
 'cultivion-alpha': {**_LU, 'a520': ('da 4 a 6 ore', 4, 6), 'a260': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5), '250': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5)},
 'selion-m12': {**_LU, 'a520': ('da 4 a 5 ore', 4, 5), 'a260': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5), '250': ('da 40 min a 2 ore', .67, 2)},
 'selion-asta': {**_LU, 'a520': ('da 4 a 5 ore', 4, 5), 'a260': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5), '250': ('da 40 min a 2 ore', .67, 2)},
 'selion-c21': {**_LU, 'a520': ('da 4 a 5 ore', 4, 5), 'a260': ('da 1 ora e 30 a 2 ore e 30', 1.5, 2.5), '250': ('da 40 min a 2 ore', .67, 2)},
 'c35': {'250': ('da 12 a 15 ore', 12, 15), '150': ('12 ore', 12, 12)},
 'c45': {'250': ('da 12 a 15 ore', 12, 15), '150p': ('9 ore', 9, 9)},
 'c3x': {'lite': ('da 2 a 4 ore', 2, 4)},
 'f3x': {'lite': ('una giornata, fino a 13.000 legature', 8, 8)},
 'm32c': {'made': ('da 2 a 4 ore', 2, 4)},
 'power-48': {'m': ('7 ore', 7, 7), 'l': ('12 ore', 12, 12)},
}

BATTERIE = [  # chiave, nome, tipo, Wh, V, kg, W max, cicli, ricarica completa più rapida
 ('1500', 'ULiB 1500', 'A zaino', '1.491 / 1.527', '43,2 / 43,6', '7,5', '3.000', '1.300', '7 ore, 90% in 5'),
 ('1200', 'ULiB 1200', 'A zaino', '1.221', '43,6', '6,3', '3.000', '1.300', '5 ore e 30, 90% in 4'),
 ('750', 'ULiB 750', 'A zaino', '745', '43,2', '4,5', '2.500', '800', '3 ore'),
 ('a520', 'Alpha 520', "A bordo dell'attrezzo o a zaino", '520', '43,2', '3,6', '2.500', '800', '2 ore e 30, 70% in 1'),
 ('a260', 'Alpha 260', "A bordo dell'attrezzo o a zaino", '260', '43,2', '2,6', '2.500', '800', '1 ora e 45, 70% in 30 min'),
 ('250', 'ULiB 250 EVO', 'In cintura', '250', '43,2', '1,7', '1.730', '1.000', '3 ore e 30'),
 ('150p', 'ULiB 150P EVO', 'In cintura', '130', '43,2', '0,845', '1.730', '800', ''),
 ('150', 'ULiB 150 EVO', 'In cintura', '150', '43,2', '0,845', '865', '800', ''),
 ('400e', 'ULiB 400 E', "A bordo dell'attrezzo", '', '', '', '', '', ''),
 ('200e', 'ULiB 200 E', "A bordo dell'attrezzo", '', '', '', '', '', ''),
 ('l', 'Power Pack L', 'A zaino, per Power 48', '745 / 773', '43,2 / 44,4', '4,89', '2.500', '800', ''),
 ('m', 'Power Pack M', 'A zaino, per Power 48', '447', '43,2', '2,93', '2.500', '800', ''),
 ('lite', 'Alpha Lite', "A bordo dell'attrezzo", '30,2', '10,8', '0,210', '', '', '1 ora e 30, 70% in 1'),
 ('made', 'Batteria M32C', "A bordo dell'attrezzo", '', '', '', '', '', ''),
]

S = 'agri', 'green'
# slug: nome, tipo, lavori, settori, titolo, testo, foto(alt), punti, dati (tabella), video, dettaglio(sagoma, testo), garanzia, chiave autonomia
P = {}
def p(slug, nome, tipo, lavori, settori, titolo, testo, foto, punti, dati, video=(), sagoma=None, larga=None, extra='', auto=None, breve=()):
    P[slug] = dict(slug=slug, nome=nome, tipo=tipo, lavori=lavori, settori=settori, titolo=titolo, testo=testo, foto=foto, punti=punti, dati=dati,
                   video=video, sagoma=sagoma, larga=larga, extra=extra, auto=auto or [slug], breve=breve)

p('f3x', 'F3X', 'Legatrice', ['legatura'], ['vigneto', 'frutteto'],
  'Lega 120 volte al minuto e pesa meno di 850 grammi',
  "La quarta generazione di legatrici Pellenc nasce in due versioni. La V25 ha l'apertura a becco dei modelli Fixion, per le legature rapide e ravvicinate del vigneto a spalliera. La H35 apre in orizzontale fino a 35 mm, per rami voluminosi, legature a croce, tubi di irrigazione e palizzate.",
  ['Legatrice F3X V25 in uso su un tralcio di vite', "Legatrice F3X H35 che chiude il filo attorno a un tralcio sul filo dell'impianto", 'F3X H35 in un vigneto a pergola', 'F3X con bobina a cintura', 'F3X H35 su una vite alta', 'Cambio della batteria Alpha Lite'],
  [('Fino a 13.000 legature', 'con una sola carica della batteria Alpha Lite, la stessa della forbice C3X.'),
   ('Otto serraggi', "da 1,5 a 12 giri di filo, per tenere il tralcio senza segnarlo."),
   ('Due bobine', 'integrata da 80 metri per muoversi liberi, a cintura da 200 metri per non fermarsi.'),
   ('Connessa di serie', "via NFC all'app Pellenc: statistiche, regolazioni e avvisi di manutenzione.")],
  dict(col=['F3X V25', 'F3X H35'], righe=[('Apertura', '25 mm', '35 mm'), ('Peso con batteria', '845 g', '850 g'), ('Peso con batteria, avvolgitore e bobina da 80 m', '1.095 g', '1.100 g'),
   ('Legature per carica', '13.000', '13.000'), ('Velocità', '120 legature al minuto', '120 legature al minuto'), ('Legature con bobina da 200 m', '1.500', '1.200'), ('Legature con bobina da 80 m', '600', '480'),
   ('Serraggio', '8 livelli, da 1,5 a 12 giri', '8 livelli, da 1,5 a 12 giri'), ('Garanzia', '2 + 3 anni', '2 + 3 anni')]),
  sagoma=('s-f3x-v25', 'F3X V25, apertura a becco da 25 mm', 's-f3x-h35', 'F3X H35, apertura orizzontale da 35 mm'), larga='larga-f3x', breve=('120', 'legature al minuto'), extra='fili')

p('c3x', 'C3X', 'Forbice con batteria a bordo', ['potatura'], ['vigneto', 'frutteto', 'oliveto', 'verde'],
  'Nessun cavo, 35 millimetri di taglio',
  "Forbice professionale con la batteria nell'impugnatura: 955 grammi in tutto e piena libertà di movimento tra i rami di vigneti, frutteti e oliveti. La semiapertura si attiva con un sensore, le lame sono di due tipi, Piuma e Standard.",
  ['Forbice C3X al taglio di un ramo in pieno sole', 'Potatura invernale di una vite con la C3X', 'C3X impugnata su un ramo di olivo', 'C3X durante la potatura alta', 'C3X al fianco del potatore', 'C3X in vigna con la batteria a bordo'],
  [("Activ'Security", 'arresta la lama appena la forbice sente il contatto con la mano. Brevetto Pellenc.'),
   ('955 grammi', 'batteria compresa, con il peso raccolto attorno al polso.'),
   ('Connessa', "all'app Pellenc su iOS e Android, per tagli, statistiche e parco macchine."),
   ('Una batteria, due attrezzi', 'la Alpha Lite alimenta anche la legatrice F3X.')],
  dict(col=['C3X'], righe=[('Diametro di taglio', '35 mm'), ('Peso con batteria', '955 g'), ('Semiapertura', 'Sì, con sensore'), ("Sistema antitaglio Activ'Security", 'Sì'), ('Indicatore di carica', 'Sulla forbice'), ('Autonomia media', '2-4 ore, da 3.000 a 4.000 tagli'), ('Ricarica completa', '1 ora e 30'), ('Garanzia', '2 + 3 anni')]),
  video=(('XYrENppms1w', 'La C3X al lavoro'), ('Zhjxzbtid6o', 'Come è nato il progetto C3X'), ('B8M_CThZ1nU', 'Uso e regolazioni della C3X')), sagoma=('s-c3x', 'C3X con batteria Alpha Lite'), larga='larga-c3x', breve=('35 mm', 'di taglio'), extra='activ')

p('c35-c45', 'C35 e C45', 'Forbici con batteria in cintura', ['potatura'], ['vigneto', 'frutteto', 'oliveto', 'verde'],
  "Una giornata di potatura, senza cambiare batteria",
  "Il peso della batteria sta in cintura, in mano restano 720 grammi con la C35 e 865 con la C45. La testa di taglio passa rami fino a 35 e 45 millimetri. Il motore brushless rende il 93% e la manutenzione arriva ogni 400 ore.",
  ['Forbice C35 con la spia Activ Security accesa', 'Forbice C35 su un ramo di melo', 'Potatura della vite con la C35', 'C45 con batteria in cintura', 'Forbice C35 in un frutteto'],
  [("Activ'Security", "ferma la lama al contatto con la mano, con o senza guanti. Brevetto Pellenc."),
   ('Quattro modi di lavoro', 'e quattro regolazioni, con un grilletto ottico che segue il dito.'),
   ('Sotto la pioggia', 'le batterie ULiB 150 e 150P sono protette IP54.'),
   ("Ingrassatore integrato", 'nel perno della lama, senza smontare nulla.')],
  dict(col=['C35', 'C45'], righe=[('Diametro di taglio', '35 mm', '45 mm'), ('Apertura della lama', '57 mm', '67 mm'), ('Peso', '720 g', '865 g'), ('Lunghezza', '265 mm', '295 mm'), ('Velocità del motore', '23.000 giri/min', '23.000 giri/min'), ('Potenza sonora', '74 dB', '74 dB'), ('Batterie', 'ULiB 150 / 250', 'ULiB 150P / 250'), ('Garanzia', '2 + 3 anni', '2 + 3 anni')]),
  video=(('ng3JMuLHwBM', 'Forbici C35 e C45'), ('sumgPCtcQC4', 'Uso e regolazioni della C35')), sagoma=('s-c35-c45', 'Testa di taglio della C35'), larga='larga-c35-c45', auto=['c35', 'c45'], breve=('45 mm', 'di taglio'), extra='activ')

p('m32c', 'M32C', 'Forbice con batteria a bordo', ['potatura'], ['vigneto', 'frutteto', 'verde'],
  'La forbice a bordo più accessibile della gamma',
  'Design, testa di taglio e grilletto sono stati rivisti dalla ricerca Pellenc per la potatura in vigneto, frutteto e verde. La semiapertura si comanda direttamente dal grilletto.',
  ['Forbice M32C su un ramo', 'Potatura con la M32C', 'Dettaglio della lama della M32C', 'Valigetta della M32C con batterie e caricatore'],
  [('32 millimetri', 'di taglio, con una testa che entra bene tra i rami.'), ('Grilletto progressivo', "per seguire l'apertura della lama con naturalezza."), ('Due batterie', 'nella valigetta, da scambiare durante la giornata.'), ('955 grammi', 'con la batteria a bordo.')],
  dict(col=['M32C'], righe=[('Diametro di taglio', '32 mm'), ('Peso con batteria', '955 g'), ('Semiapertura', 'Sì, dal grilletto'), ("Sistema antitaglio Activ'Security", 'No'), ('Autonomia', '2-4 ore'), ('Garanzia', '2 anni')]),
  larga='larga-m32c', breve=('32 mm', 'di taglio'))

p('power-48', 'Power 48', 'Pettine per olive', ['raccolta'], ['oliveto'],
  'Raccoglie fino a otto volte più in fretta della mano',
  "Pettine vibrante con dita in fibra di carbonio, asta in alluminio e motore da 480 watt. Due velocità: ridotta per le olive da tavola e quelle che si staccano facilmente, massima per le più tenaci. A vuoto rallenta da solo, accelera quando tocca i rami.",
  ['Raccolta delle olive con il pettine Power 48', 'Olive che cadono sotto il pettine Power 48', "Power 48 e batteria Power Pack accanto all'olivo", 'Power 48 a terra sotto gli olivi con le due teste', "Il pettine tra le fronde contro il cielo"],
  [('Due teste', 'SOLO per la massima produttività, DUO per ridurre le vibrazioni. Si cambiano in meno di due minuti.'),
   ('Due aste', 'fissa da 2,2 metri o telescopica da 2,3 a 3,1.'),
   ('Rispetto della pianta', 'dita in carbonio, con copridita in silicone per i frutti delicati.'),
   ('Anche a 12 volt', 'con il convertitore 12/44 V si collega a una batteria comune.')],
  dict(col=['P230 fissa', 'T220-300 telescopica'], righe=[('Lunghezza con testa SOLO', '220 cm', '230-310 cm'), ('Lunghezza con testa DUO', '224 cm', '234-314 cm'), ('Peso con testa SOLO', '2,6 kg', '3,1 kg'), ('Peso con testa DUO', '2,75 kg', '3,25 kg'), ('Potenza massima', '480 W', '480 W'), ('Testa SOLO', '335 mm, 840 colpi/min', '335 mm, 840 colpi/min'), ('Testa DUO', '490 mm, 900 colpi/min', '490 mm, 900 colpi/min')]),
  video=(('Oc-ruRas7Ug', 'Power 48 in oliveto'),), sagoma=('s-power-48', 'Power 48 con testa SOLO'), larga='larga-power-48', breve=('Fino a 8 volte', 'la raccolta a mano'))

p('selion-m12', 'Selion M12 EVO', 'Motosega da potatura', ['potatura'], ['vigneto', 'frutteto', 'oliveto', 'verde', 'alberi'],
  '1,95 kg in una mano sola',
  'Compatta, entra tra i rami dove una motosega normale non passa. Motore da 1.200 watt, equivalente a 30 cm³, in presa diretta e senza frizione. Pensata per la potatura di precisione di viti, piante da frutto, alberi ornamentali e siepi robuste.',
  ['Selion M12 su un ramo di grosso diametro', 'Dettaglio della barra della Selion M12 nel taglio'],
  [('Freno elettronico', 'in caso di caduta o rimbalzo agisce otto volte più in fretta di quello di una motosega a scoppio.'), ('Doppio impulso', "per l'accensione, così non parte per sbaglio."), ('Software di taglio', 'dosa lo sforzo e migliora la precisione.'), ('Meno olio', 'fino al 30% in meno per la catena.')],
  dict(col=['Selion M12 EVO'], righe=[('Potenza', '1.200 W'), ('Peso', '1,95 kg'), ('Barra', '15 cm, 6"'), ('Catena', '25AP, 1,3 mm, 42 maglie'), ('Pressione sonora', '84 dB(A)'), ('Potenza sonora garantita', '98 dB(A)'), ('Vibrazioni', '< 2,5 m/s²'), ('Autonomia con ULiB 250', 'Fino a 2 ore')]),
  video=(('vnEe8DohpBI', 'Selion M12 in vigna'), ('aMIR53yHv3s', 'Motoseghe Selion Evolution')), sagoma=('s-selion-m12', 'Selion M12 EVO'), breve=('1,95 kg', 'in mano'))

p('selion-asta', 'Selion Asta EVO', 'Motosega su asta', ['potatura'], ['oliveto', 'frutteto', 'verde', 'alberi'],
  'Rami fino a 4,5 metri, con i piedi a terra',
  "Motosega telescopica in carbonio e alluminio per la potatura alta in olivicoltura, nel verde e nei lavori forestali. La testa si inclina da -45° a +90° e la catena si tende da sola.",
  ['Selion Asta su un ramo di olivo', 'Potatura alta con la Selion Asta', 'Testa della Selion Asta tra i rami', 'Regolazione della barra della Selion Asta', "Testa della Selion Asta pronta all'uso"],
  [('Due lunghezze', '175-225 cm oppure 220-300 cm.'), ('Testa inclinabile', 'in più posizioni, con snodo in acciaio.'), ('Catena sempre tesa', 'grazie al tendicatena automatico brevettato.'), ('Software di taglio', 'che dosa lo sforzo quando la catena entra nel legno.')],
  dict(col=['T175/225', 'T220/300'], righe=[('Lunghezza', '175-225 cm', '220-300 cm'), ('Peso', '3,25 kg', '3,60 kg'), ('Potenza', '1.200 W', '1.200 W'), ('Barra', '24 cm, 9,4"', '24 cm, 9,4"'), ('Velocità della catena', '10,3 m/s', '10,3 m/s'), ('Inclinazione della testa', 'da -45° a +90°', 'da -45° a +90°'), ("Serbatoio dell'olio", '25 cl', '25 cl')]),
  video=(('aMIR53yHv3s', 'Motoseghe Selion Evolution'),), sagoma=('s-selion-asta', 'Selion Asta EVO telescopica'), breve=('4,5 m', 'di altezza'))

p('selion-c21', 'Selion C21 EVO', 'Motosega per tree climbing', ['potatura'], ['alberi', 'verde'],
  'Duemila watt, 2,55 kg, appesi a una corda',
  "La motosega per chi pota in quota: potenza equivalente a 45 cm³, impugnatura protetta e connettore rapido per montarla quando si è già dentro la chioma. La catena rallenta al contatto con il legno, per dosare lo sforzo senza bloccare il motore.",
  ['Selion C21 appoggiata su un tronco tagliato', 'Potatore in tree climbing con la Selion C21', 'Taglio in quota con la Selion C21', "La Selion C21 agganciata all'imbrago"],
  [('Quattro sicurezze', 'sensore di rimbalzo, freno elettronico, autodiagnosi e accensione a doppio impulso.'), ('Freno immediato', 'otto volte più rapido di quello di una motosega a scoppio.'), ('Tensione laterale', 'della catena, con chiave integrata.'), ('Una giornata', 'di lavoro in tree climbing con la batteria a zaino.')],
  dict(col=['Selion C21 HD EVO'], righe=[('Potenza', '2.000 W'), ('Peso', '2,55 kg'), ('Barra', '28 cm, 11"'), ('Velocità della catena', '14,5 m/s'), ('Catena', '25AP, 1,3 mm, 70 maglie'), ('Equivalenza motore a scoppio', '45 cm³')]),
  video=(('aMIR53yHv3s', 'Motoseghe Selion Evolution'),), sagoma=('s-selion-c21', 'Selion C21 HD EVO'), breve=('2.000 W', 'di potenza'))

p('cultivion', 'Cultivion', 'Zappatrice sarchiatrice', ['diserbo'], ['vigneto', 'oliveto', 'frutteto', 'verde'],
  'Zappa al piede della vite, fino a 885 colpi al minuto',
  "Lavora la terra oscillando, in superficie o in profondità, e si usa camminando all'indietro per non calpestare il suolo appena mosso. È l'alternativa meccanica ai diserbanti lungo i filari, sotto gli olivi e nelle aiuole.",
  ['Cultivion lungo un filare', 'Lama del Cultivion al piede della vite', 'Cultivion in un giardino storico', 'Cultivion lungo un roseto', 'Cultivion su terreno incolto', 'Cultivion tra le lavande'],
  [('Cinque lame', 'da 8, 16 e 22 cm, più la lama a V per i solchi e quella da diserbo.'), ('Nove inclinazioni', "dell'utensile, per la superficie o la profondità."), ('Stabile', 'non tira in avanti come una motozappa e non va forzato.'), ('Meno acqua', 'una zappatura equivale a due innaffiature.')],
  dict(col=['Cultivion'], righe=[('Potenza', '380 W'), ('Peso', '3,1 kg'), ('Cadenza', 'da 800 a 885 colpi/min'), ('Velocità', '4'), ('Lame', '5'), ('Inclinazioni', '9'), ('Pressione sonora', '82 dB(A)')]),
  video=(('ihKmC432-FE', 'Cultivion in vigna'), ('5H6J9J8p3H0', 'Cultivion nel verde')), sagoma=('s-cultivion', 'Cultivion con asta in alluminio'), larga='larga-cultivion', breve=('885', 'colpi al minuto'))

p('cultivion-alpha', 'Cultivion Alpha', 'Zappatrice con batteria a bordo', ['diserbo'], ['vigneto', 'oliveto', 'frutteto', 'verde'],
  'La stessa zappa, con la batteria sul manico',
  "Si accende con un pulsante e si parte. La batteria Alpha sta sull'attrezzo; con il contrappeso e il cavo rapido lavora anche con le ULiB a zaino. Tre velocità: la prima per orticoltura e giovani viti, la seconda per parchi e giardini, la terza per i terreni soffici.",
  ['Cultivion Alpha al piede di una vite', 'Cultivion Alpha tra i filari'],
  [('Quattro lame', 'intercambiabili, da 8, 16 e 22 cm e a V.'), ('Due modalità', 'a grilletto premuto o in continuo.'), ('Nove inclinazioni', "per ogni profondità di lavoro."), ('Batteria condivisa', 'con tagliaerba, tagliasiepi e soffiatori Pellenc.')],
  dict(col=['Cultivion Alpha'], righe=[('Potenza', '380 W'), ('Peso senza batteria', '4 kg'), ('Peso con Alpha 260', '6,5 kg'), ('Velocità 1 / 2 / 3', '500 / 765 / 887 colpi/min'), ('Lame', '4'), ('Inclinazioni', '9')]),
  video=(('qRUuIzQnoZc', 'Cultivion Alpha al lavoro'), ('ifyn8dvB4So', 'Uso del Cultivion Alpha')), sagoma=('s-cultivion-alpha', 'Cultivion Alpha con batteria a bordo'), breve=('9', 'inclinazioni'))

p('helion-3', 'Helion 3', 'Tagliasiepi', ['siepi'], ['verde'],
  'Tre lame, si cambiano in un minuto',
  "Dal contenimento alla rifinitura con lo stesso attrezzo: la lamina da 51, 63 o 75 cm si sostituisce in un minuto. Taglia rami fino a 3 cm e, se si blocca, inverte la rotazione e si libera da solo.",
  ['Helion 3 su una siepe verticale', 'Helion 3 tra gli arbusti', "Impugnatura anteriore dell'Helion 3", "Denti della lamina dell'Helion 3"],
  [('Marchio LONGTIME', 'per durata e riparabilità, dal 2023.'), ('Impugnatura orientabile', 'di 90° per parte.'), ('Quattro velocità', 'da 3.200 a 3.800 colpi al minuto.'), ('IP54', 'si lavora anche con la pioggia.')],
  dict(col=['Helion 3'], righe=[('Potenza', '1.200 W'), ('Lamine', '51 / 63 / 75 cm'), ('Peso con lamina', '3,4 / 3,55 / 3,7 kg'), ("Apertura dei denti", '33 mm'), ('Distanza tra i denti', '40 mm'), ('Velocità', 'da 3.200 a 3.800 colpi/min'), ('Pressione sonora', '80 dB(A)'), ('Potenza sonora garantita', '93 dB(A)'), ('Vibrazioni', '3,4 m/s²')]),
  video=(('bYvsRnawZZg', 'Helion 3 al lavoro'), ('sWN65RRMg3s', "Uso e manutenzione dell'Helion 3")), sagoma=('s-helion-3', 'Helion 3'), larga='larga-helion-3', breve=('Rami fino a 3 cm', ''))

p('helion-alpha', 'Helion Alpha', 'Tagliasiepi su asta', ['siepi'], ['verde'],
  'Siepi alte senza scala, 240 cm di attrezzo',
  "La batteria a bordo fa da contrappeso alla lama. Dieci posizioni, da -90° a +45°, e una lama disassata che permette di camminare di fianco alla siepe vedendo bene il taglio. La testa si ripiega per il trasporto.",
  ["Helion Alpha su una siepe formale", 'Helion Alpha in un parco', "Corpo e batteria dell'Helion Alpha", "Lama dell'Helion Alpha"],
  [('Tagli da 33 mm', 'con denti alti 23 mm.'), ('Dieci posizioni', "della lama, regolabili con un pulsante."), ('Due batterie', 'Alpha 260 per la leggerezza, 520 per la durata.'), ('Ripiegabile', 'a 180° per il trasporto.')],
  dict(col=['Helion Alpha'], righe=[('Potenza', '1.200 W'), ('Peso senza batteria', '3,9 kg'), ('Peso con Alpha 260', '6,4 kg'), ('Lunghezza', '240 cm'), ('Lama', '51 cm'), ('Apertura dei denti', '33 mm'), ('Velocità', '3.200 / 3.500 / 3.800 colpi/min')]),
  video=(('XZVZv4qI6lQ', 'La gamma Alpha'),), breve=('240 cm', 'di lunghezza'))

p('excelion-2', 'Excelion 2', 'Decespugliatore', ['erba'], ['verde', 'oliveto', 'vigneto'],
  "Pesa il 30% in meno di un decespugliatore a scoppio",
  "Decespuglia, trincia, falcia e taglia con cinque configurazioni di testa. L'impugnatura mostra in tempo reale velocità, autonomia rimasta e avvisi di manutenzione. Con la testa City Cut diserba vialetti e bordi stradali senza lanciare sassi.",
  ['Excelion 2 lungo un muro a secco', 'Excelion 2 sul bordo di una strada', 'Testa di taglio Excelion 2 nel verde', "Schermo dell'impugnatura intelligente", 'Excelion 2 sotto gli alberi'],
  [('6.600 giri', 'in Boost, con filo da 3 mm e 420 mm di taglio.'), ('Due impugnature', 'a manubrio, DH, o rotonda, LH.'), ('City Cut', "la testa per l'ambiente urbano, senza proiezioni."), ('IP54', 'lavora anche sotto la pioggia.')],
  dict(col=['DH, a manubrio', 'LH, rotonda'], righe=[('Diametro di taglio con filo', '420 mm', '420 mm'), ('Peso con testa e carter', '6,5 kg', '5,5 kg'), ('Peso senza testa', '5,9 kg', '4,9 kg'), ('Velocità', '3.000 / 4.200 / 5.400 giri/min', '3.000 / 4.200 / 5.400 giri/min'), ('Boost', '6.600 giri/min', '6.600 giri/min'), ('Filo', 'da 2,4 a 3 mm', 'da 2,4 a 3 mm'), ('Lunghezza', '187 cm', '187 cm')]),
  video=(('wJueAWy-Nv4', 'Excelion 2 al lavoro'),), sagoma=('s-excelion-2', 'Excelion 2, versioni DH e LH'), breve=('6.600', 'giri al minuto'))

p('excelion-alpha', 'Excelion Alpha', 'Tagliaerba con batteria a bordo', ['erba'], ['verde'],
  'Erba alta, fossi e rifiniture, tutto in un attrezzo',
  "Quaranta centimetri di taglio e fino a 6.400 giri con filo da 3 mm. La batteria Alpha 520 sta sull'attrezzo e dura in media tre ore; la cinghia si appoggia alla spalla e lascia libero il collo.",
  ['Excelion Alpha lungo un bordo di bambù', "Batteria a bordo dell'Excelion Alpha", 'Excelion Alpha con batteria', "Carter dell'Excelion Alpha", "Testa Alpha Cut"],
  [('Tre velocità', '4.000, 5.800 e 6.400 giri al minuto.'), ('Testa Alpha Cut', 'con cambio rapido del filo.'), ('Impugnatura', "rotonda, regolabile e invertibile."), ('Contrappeso', 'opzionale, per lavorare con le batterie a zaino.')],
  dict(col=['Excelion Alpha'], righe=[('Potenza', '900 W'), ('Diametro di taglio', '400 mm'), ('Peso con testa e carter', '3,6 kg'), ('Velocità', '4.000 / 5.800 / 6.400 giri/min'), ('Lunghezza', '189 cm')]),
  video=(('XZVZv4qI6lQ', 'La gamma Alpha'),), breve=('400 mm', 'di taglio'))

p('gamma-e', 'Gamma E', 'Decespugliatore, tagliasiepi, soffiatore', ['erba', 'siepi', 'pulizia'], ['verde'],
  "L'essenziale professionale, tre attrezzi e due batterie",
  "Excelion E, Helion E e Airion E: la gamma Essential presentata a EIMA 2024. Batteria a bordo ULiB 200 E o 400 E, comandi semplici, prezzo più accessibile. Quando serve più autonomia si collegano alle ULiB a zaino.",
  ['Excelion E al lavoro su erba alta', 'Helion E su una siepe', 'Airion E con le foglie secche', 'Excelion E in un giardino', "Impugnatura dell'Helion E", 'Airion E', 'Squadra di giardinieri con la gamma E'],
  [('Excelion E', 'decespugliatore da 460 mm, 5.400 giri, a manubrio o rotondo.'), ('Helion E', 'tagliasiepi con lama da 63 cm e impugnatura orientabile.'), ('Airion E', 'soffiatore da 23 N in Boost, 18 N di lavoro.'), ('Schermo LED', 'con carica residua e tre velocità.')],
  dict(col=['Excelion E', 'Helion E', 'Airion E'], righe=[('Lavoro', 'Decespugliare', 'Tagliare siepi', 'Soffiare'), ('Taglio o spinta', '460 mm', '63 cm, apertura 26 mm', '23 N in Boost'), ('Velocità', '5.400 giri/min', 'da 2.800 a 3.800 colpi/min', "60 m/s d'aria in Boost"), ('Peso con batteria', '7,4 kg LH, 8,4 kg DH', '5,4 kg con 200 E', '4,4 kg con 400 E'), ('Autonomia a bordo', 'fino a 2 ore con 400 E', 'fino a 3 ore con 200 E', 'fino a 2 ore con 400 E')]),
  larga='larga-gamma-e', auto=['excelion-e', 'helion-e', 'airion-e'], breve=('3', 'attrezzi, 2 batterie'))

p('rasion-3', 'Rasion 3 Easy', 'Rasaerba semovente', ['erba'], ['verde'],
  '5.400 metri quadrati con una carica',
  "Larghezza di taglio di 60 cm, doppia lama e 28 kg di peso: si solleva e si trasporta senza rampe. Rispetto alla versione precedente taglia anche a 85 e 95 mm, ha paraurti laterali, cesto nuovo e supporto delle lame rinforzato.",
  ['Rasion 3 in un parco pubblico', 'Rasion 3 al tramonto', 'Rasion 3 con cesto su un prato', 'Dettaglio delle ruote del Rasion 3'],
  [('Zero Turn', 'gira su sé stesso, con ruote anteriori libere o fisse.'), ('Otto altezze', 'da 30 a 95 mm, con regolazione centralizzata.'), ('Silenzioso', '85 dB(A) alla postazione, per lavorare vicino alle case.'), ('ICC opzionale', "il sensore a infrarossi adegua le lame alla densità dell'erba.")],
  dict(col=['Rasion 3 Easy'], righe=[('Larghezza di taglio', '60 cm'), ('Peso senza batteria e cesto', '28 kg'), ('Cesto', '70 litri'), ('Superficie con ULiB 1500', '5.400 m²'), ('Potenza massima', '1.600 W'), ('Altezze', '30/35/40/50/60/70/85/95 mm'), ('Lame', 'da 3.000 a 5.000 giri/min'), ('Avanzamento', '2/3/4/5 km/h'), ('Vibrazioni', '0,7 m/s²'), ('Potenza sonora', '95 dB(A)'), ('Protezione', 'IPX4')]),
  video=(('Q1l3dQoixSI', 'Rasion 3 al lavoro'),), sagoma=('s-rasion-3', 'Rasion 3 Easy con cesto'), larga='larga-rasion-3', breve=('5.400 m²', 'per carica'))

p('rasion-2', 'Rasion 2', 'Rasaerba semovente', ['erba'], ['verde'],
  'Due versioni, Easy manuale e Smart elettronica',
  "Sessanta centimetri di taglio e 93 dB di potenza sonora massima. La Smart aggiunge schermo, retromarcia, freno elettrico e regolazione elettronica dell'altezza.",
  ['Rasion 2 su un prato', 'Rasion 2 in un giardino', 'Rasion 2 sotto gli alberi', 'Le versioni Smart ed Easy', 'Cambio della batteria del Rasion 2', 'Rasion 2 con cesto'],
  [('Boost', '5.000 giri con doppio impulso sulla leva.'), ('Si pulisce da solo', "invertendo la rotazione delle lame."), ('IP54', 'si lavora anche con la pioggia.'), ('Meno di 30 kg', "per caricarlo e spostarlo.")],
  dict(col=['Rasion 2 Smart', 'Rasion 2 Easy'], righe=[('Larghezza di taglio', '60 cm', '60 cm'), ('Peso senza batteria e cesto', '30 kg', '28 kg'), ('Superficie con ULiB 1500', '5.400 m²', '5.400 m²'), ('Potenza massima', '1.600 W', '1.600 W'), ('Altezze', '25/35/45/55/65/75 mm', '25/35/45/55/65/75 mm'), ('Regolazione altezza', 'Elettronica', 'Manuale'), ('Freno di stazionamento', 'Elettrico', 'Manuale'), ('Avanzamento', '2/3/4/5 km/h', '2/3/4/5 km/h'), ('Vibrazioni', '0,7 m/s²', '0,7 m/s²')]),
  video=(('uBReeljqEiA', 'Rasion 2 al lavoro'),), breve=('60 cm', 'di taglio'))

p('airion-3', 'Airion 3', 'Soffiatore a mano', ['pulizia'], ['verde'],
  'Si usa senza cuffie, 79 dB(A)',
  "L'aspirazione a gomito, brevettata, abbassa il rumore e tiene il polso dritto. In mano pesa 2,55 kg e spinge fino a 17,5 newton: abbastanza per staccare le foglie bagnate da terra.",
  ['Airion 3 in un viale di foglie', "Airion 3, l'aspirazione a gomito", 'Airion 3 con le foglie autunnali', "Airion 3 con batteria a zaino"],
  [('Marchio LONGTIME', 'per durata e riparabilità, dal 2023.'), ('Quattro bocchettoni', 'tondo, piatto, ergonomico e con raschietto.'), ('Quattro velocità più Boost', 'dal grilletto progressivo.'), ('Corpo in magnesio', 'e protezione IP54.')],
  dict(col=['Airion 3'], righe=[('Spinta', '17,5 N in Boost, 13,5 N in velocità 4'), ("Portata d'aria", '920 m³/h in Boost'), ("Velocità dell'aria", '63 m/s, 69 con bocchettone piatto'), ('Potenza massima', '940 W'), ('Peso in mano', '2,55 kg'), ('Pressione sonora', '79 dB(A)'), ('A 15 metri', 'meno di 65 dB(A)'), ('Vibrazioni', '< 2,5 m/s²')]),
  video=(('vM9aW-3fDoI', 'Airion 3 al lavoro'),), sagoma=('s-airion-3', 'Airion 3'), breve=('79 dB(A)', "all'orecchio"))

p('airion-backpack', 'Airion Backpack', 'Soffiatore dorsale', ['pulizia'], ['verde'],
  '27 newton sulla schiena, 10 decibel in meno',
  "Il più potente dei soffiatori Pellenc: 1.455 metri cubi d'aria all'ora, con 10 decibel in meno e un decimo delle vibrazioni di un dorsale a scoppio. L'impugnatura mostra l'autonomia rimasta e tiene la velocità costante.",
  ['Airion Backpack in un parco in autunno', 'Airion Backpack su un viale', 'Batteria e telaio dell’Airion Backpack', 'Il bocchettone in posizione di riposo', "Schermo dell'impugnatura intelligente"],
  [('Impugnatura intelligente', 'con autonomia, cruise control e avvisi di manutenzione.'), ('Telaio articolato', 'che scarica le spalle e segue il busto.'), ('Turbina assiale', 'da 1.750 watt.'), ('Batteria a sgancio rapido', 'ULiB 1500, 1200, 750 o Alpha 520.')],
  dict(col=['Airion Backpack'], righe=[('Spinta', '27 N in Boost, 18,7 N in velocità 4'), ("Portata d'aria", '1.455 m³/h, 1.280 con bocchettone'), ("Velocità dell'aria", '75 m/s in Boost'), ('Potenza massima', '1.750 W'), ('Peso senza batteria', '6,8 kg, 7,7 con bocchettone'), ('Pressione sonora', '80,5 dB(A)'), ('Vibrazioni', '0,2 m/s²')]),
  video=(('B9U4E-GKsT0', 'Airion Backpack al lavoro'),), sagoma=('s-airion-backpack', 'Airion Backpack'), larga='larga-airion-backpack', breve=('27 N', 'di spinta'))

p('cleanion', 'Cleanion', 'Spazzatrice', ['pulizia'], ['verde'],
  'Foglie, ghiaia e neve, con una sola macchina',
  "Spazza marciapiedi, viali, cortili di scuole, campi sportivi e parcheggi; d'inverno, con la lama spazzaneve, tiene liberi i passaggi. Le ruote motrici superano i marciapiedi e girano sul posto.",
  ['Cleanion su un viale', 'Cleanion tra le foglie', 'La spazzola del Cleanion', 'Comandi e schermo del Cleanion', 'Cleanion visto di fronte'],
  [('100 cm di lavoro', 'e fino a 4.600 m² per carica.'), ('Spazzola reversibile', 'con quattro velocità, da 100 a 200 giri.'), ('Sgancio rapido', "per cambiare attrezzo o riporlo."), ('Cinque accessori', 'lama neve, spingi foglie, raccoglitore, telo, catene.')],
  dict(col=['Cleanion'], righe=[('Larghezza di lavoro', '100 cm'), ('Superficie per carica', 'fino a 4.600 m²'), ('Potenza', '1.400 W'), ('Peso con batteria', 'circa 100 kg'), ('Dimensioni', '100 x 160 x 100 cm'), ('Spazzola', '4 velocità, da 100 a 200 giri/min'), ('Protezione', 'IP54')]),
  sagoma=('s-cleanion', 'Cleanion e manubrio con schermo'), breve=('100 cm', 'di lavoro'))

COLTURE = {
 'vigneto': dict(nome='Vigneto', video='potatura', titolo='In vigna, dalla potatura al germoglio',
   testo="Nel vigneto il lavoro a mano si concentra in pochi mesi e la fatica sta tutta nel polso. Forbici, legatrici e zappatrici a batteria tolgono sforzo proprio lì.",
   passi=[('Dicembre - marzo', 'Potatura secca', 'La C3X per chi vuole muoversi senza cavo, la C35 per la giornata intera, la Selion M12 per i tagli sul legno vecchio.', ['c3x', 'c35-c45', 'selion-m12']),
          ('Febbraio - aprile', 'Legatura', 'La F3X V25 per il tralcio a spalliera, la H35 per i pali, i tubi e le legature a croce.', ['f3x']),
          ('Aprile - luglio', 'Lavorazione del sottofila', "Cultivion rompe la crosta e toglie le erbe al piede del ceppo, senza diserbanti.", ['cultivion', 'cultivion-alpha']),
          ('Maggio - settembre', 'Capezzagne e scarpate', 'Excelion 2 per i bordi e i passaggi dove il trattore non arriva.', ['excelion-2'])]),
 'oliveto': dict(nome='Oliveto', video='olivi', titolo='In oliveto, dalla potatura alla raccolta',
   testo="Due stagioni opposte, la stessa schiena. Per la potatura contano l'altezza e la precisione, per la raccolta la velocità e il peso in mano.",
   passi=[('Febbraio - aprile', 'Potatura di riforma e di produzione', "Selion Asta per la chioma alta, con i piedi a terra; C45 per i rami fino a 45 mm.", ['selion-asta', 'c35-c45', 'selion-m12']),
          ('Aprile - settembre', 'Erba e polloni', "Excelion 2 sotto la chioma, Cultivion attorno al tronco dei giovani impianti.", ['excelion-2', 'cultivion']),
          ('Ottobre - dicembre', 'Raccolta', "Power 48: due teste e due aste, fino a 12 ore con la Power Pack L.", ['power-48'])]),
 'frutteto': dict(nome='Frutteto', video='inverno', titolo='In frutteto, taglio netto e legature precise',
   testo="Rami di diametro diverso, impianti con fili e tubi, terreno da tenere pulito: qui servono attrezzi che cambiano mestiere in fretta.",
   passi=[('Dicembre - marzo', 'Potatura', 'C35 e C45 per la giornata piena, Selion M12 e Asta sui rami più grossi e più alti.', ['c35-c45', 'c3x', 'selion-m12', 'selion-asta']),
          ('Marzo - maggio', 'Legatura di rami e impianti', "La F3X H35 abbraccia rami, tubi di irrigazione e pali fino a 35 mm.", ['f3x']),
          ('Aprile - agosto', 'Pulizia della fila', 'Cultivion smuove la terra attorno al tronco, con nove inclinazioni della lama.', ['cultivion', 'cultivion-alpha'])]),
 'verde': dict(nome='Verde pubblico e giardini', video='parco', titolo='In città si lavora presto, e in silenzio',
   testo="Scuole, ospedali, centri storici, condomini: il cantiere del verde sta sotto le finestre degli altri. Attrezzi silenziosi e senza scarico rendono più semplice lavorare vicino alle persone.",
   passi=[('Marzo - ottobre', 'Prati e bordi', 'Rasion 3 fino a 5.400 m² per carica, Excelion 2 con testa City Cut sui bordi.', ['rasion-3', 'rasion-2', 'excelion-2']),
          ('Maggio - settembre', 'Siepi', 'Helion 3 per il fronte, Helion Alpha per la parte alta.', ['helion-3', 'helion-alpha', 'gamma-e']),
          ('Ottobre - dicembre', 'Foglie', "Airion Backpack sui viali, Airion 3 vicino alle case.", ['airion-backpack', 'airion-3']),
          ('Dicembre - febbraio', 'Marciapiedi e neve', 'Cleanion con lama spazzaneve.', ['cleanion'])]),
 'alberi': dict(nome='Alberi e tree climbing', video='siepi', titolo='In quota conta ogni etto',
   testo="Chi lavora in pianta porta tutto addosso. Motoseghe leggere, batteria a zaino e un connettore che si stacca al volo.",
   passi=[('In chioma', 'Taglio in tree climbing', "Selion C21: 2.000 watt in 2,55 kg, freno elettronico otto volte più rapido.", ['selion-c21', 'selion-m12']),
          ('Da terra', 'Rami fino a 4,5 metri', "Selion Asta, con testa inclinabile da -45° a +90°.", ['selion-asta']),
          ('A fine lavoro', 'Pulizia del cantiere', "Airion Backpack per segatura e ramaglia.", ['airion-backpack'])]),
}

MESI = ['Gen', 'Feb', 'Mar', 'Apr', 'Mag', 'Giu', 'Lug', 'Ago', 'Set', 'Ott', 'Nov', 'Dic']
CALENDARIO = [  # coltura, lavoro, mesi, attrezzi
 ('Vigneto', 'Potatura secca', [12, 1, 2, 3], ['c3x', 'c35-c45', 'm32c']),
 ('Vigneto', 'Legatura', [2, 3, 4], ['f3x']),
 ('Vigneto', 'Sottofila e diserbo meccanico', [4, 5, 6, 7], ['cultivion', 'cultivion-alpha']),
 ('Oliveto', 'Potatura', [2, 3, 4], ['selion-asta', 'c35-c45']),
 ('Oliveto', 'Raccolta', [10, 11, 12], ['power-48']),
 ('Frutteto', 'Potatura', [12, 1, 2, 3], ['c35-c45', 'selion-m12']),
 ('Verde', 'Prati', [3, 4, 5, 6, 7, 8, 9, 10], ['rasion-3', 'excelion-2']),
 ('Verde', 'Siepi', [5, 6, 7, 8, 9], ['helion-3', 'helion-alpha']),
 ('Verde', 'Foglie', [10, 11, 12], ['airion-backpack', 'airion-3']),
 ('Verde', 'Spazzamento e neve', [12, 1, 2], ['cleanion']),
]

RETE = [  # agente, regioni (chiavi di regioni.json)
 ("Antonio D'Onofrio", ['aosta-valley', 'piedmont', 'liguria']),
 ('Davide Enerli', ['lombardy', 'sardinia']),
 ('Paolo Vecchi', ['veneto', 'friuli-venezia-giulia', 'emilia-romagna']),
 ('Riccardo Bencini', ['trentino-south-tyrol', 'tuscany']),
 ('Alessandro Menicacci', ['umbria', 'lazio']),
 ('Gianluigi Carlini', ['marche', 'abruzzo']),
 ('Giovanni Fuzio', ['molise', 'apulia', 'basilicata']),
 ('Matteo Citro', ['campania', 'calabria']),
 ('Francesco Lomardo', ['sicily']),
]

PREMI = [
 ('2024', 'LONGTIME', 'C3X, C35 e C45', 'Durata e riparabilità certificate'),
 ('2023', 'LONGTIME', 'Helion 3, Airion 3, ULiB 1200 e 1500', 'Primo fabbricante di utensili e batterie professionali a riceverlo'),
 ('2023', 'SITEVI, bronzo, e Demopark, argento', 'Securion', 'Stoccaggio sicuro delle batterie'),
 ('2022', 'Salon Vert, primo premio', 'C35 e C45', 'Categoria nuove tecnologie'),
 ('2018', 'EIMA International, menzione', 'Gamma Alpha', 'Innovazione tecnica'),
 ('2017', 'EIMA International, premio', 'Airion 2', 'Innovazione'),
 ('2016', 'Enovitis, Technological Innovation Award', 'Prunion e Vinion', 'Forbici elettriche'),
 ('2015', 'Agrilevante, premio', 'City Cut ed Excelion 2000', 'Innovazione tecnica'),
 ('2014', "Premio Imprese e Ambiente, Ministero francese dell'Ambiente", 'Concetto zero emissioni', 'Prodotti ecologici'),
 ('2011', "Décibel d'or", 'Airion', 'Consiglio nazionale francese contro il rumore'),
]

NEWS = [
 ('nuova-legatrice-f3x', '2025-10-03', 'Arriva la legatrice F3X, in due versioni', 'f3x-2', 'Mano che lega un tralcio con la F3X',
  ["È la quarta generazione di legatrici a batteria Pellenc. La V25 riprende l'apertura a becco dei modelli Fixion, con 25 mm di diametro, ed è pensata per i vigneti a spalliera. La H35 introduce l'apertura orizzontale da 35 mm, per impianti di irrigazione, tondini e legature incrociate.",
   "La batteria Alpha Lite, la stessa della forbice C3X, basta per 13.000 legature. I livelli di serraggio sono otto. La connessione NFC porta parametri e statistiche sull'app Pellenc.", "La F3X si prova e si acquista dai rivenditori autorizzati."], 'f3x'),
 ('gamma-essential', '2025-01-20', 'Gamma E: tre attrezzi per il verde, due batterie nuove', 'gamma-e-7', 'Tre giardinieri con gli attrezzi della gamma E',
  ["Presentata in anteprima a EIMA 2024, la gamma Essential comprende il decespugliatore Excelion E, a impugnatura singola o doppia, il tagliasiepi Helion E, il soffiatore Airion E e le batterie ULiB 200 E e 400 E.",
   "Le batterie stanno a bordo dell'attrezzo. Chi ha già una ULiB a zaino può usarla anche con la nuova gamma."], 'gamma-e'),
 ('longtime-forbici', '2024-09-25', 'Marchio LONGTIME anche per le forbici C3X, C35 e C45', 'c35-c45-1', 'Forbice C35',
  ["Il marchio europeo indipendente LONGTIME riconosce i prodotti progettati per durare ed essere riparati. Dopo Helion 3, Airion 3 e le batterie ULiB 1200 e 1500, nel 2024 lo ricevono anche le tre forbici professionali Pellenc.",
   "L'ispezione è stata condotta da APAVE Certification. La garanzia di questi prodotti si estende fino a cinque anni, con la regolare manutenzione prevista.",
   "I ricambi per gli utensili a batteria restano disponibili per 10 anni, e fino a 25 per le grandi macchine, dalla data di immissione sul mercato."], 'c35-c45'),
 ('quattro-certificazioni', '2024-06-13', 'Quattro certificazioni per Pellenc Italia', 'inaugurazione', 'Il pubblico al taglio del nastro',
  ["Qualità, ambiente, sicurezza e parità di genere: Pellenc Italia ha conseguito ISO 9001:2015, ISO 14001:2015, ISO 45001:2018 e UNI/PdR 125:2022.", "L'ente di certificazione è TÜV Rheinland Italia. Il percorso è stato seguito da Serafinelli Consulting di Poggibonsi."], None),
 ('fedelta-al-lavoro', '2023-10-24', 'Premio Fedeltà al lavoro della Camera di Commercio', 'demo', 'Dimostrazione degli attrezzi Pellenc',
  ["Il 23 ottobre 2023 Pellenc Italia ha ritirato a Siena il premio istituito dalla Camera di Commercio di Arezzo e Siena, nella sezione dedicata all'impegno imprenditoriale.",
   "La motivazione: \"per essersi affermata in oltre 25 anni di attività sul territorio nazionale, quale azienda ad elevata specializzazione e competenza tecnica\"."], None),
 ('cinquant-anni', '2023-07-10', 'Pellenc, cinquant’anni dal 1973', 'giardino', 'Giardiniere al lavoro con un attrezzo Pellenc',
  ["Il gruppo ha festeggiato in Francia i primi cinquant'anni insieme a oltre 800 persone arrivate dalle filiali di tutto il mondo: dalle macchine vendemmiatrici agli attrezzi a batteria.", "In quell'occasione Pellenc Italia è stata indicata come filiale trainante per lo sviluppo degli attrezzi a batteria."], None),
]
