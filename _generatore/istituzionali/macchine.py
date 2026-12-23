"""Dati delle macchine F.L.M Tech, dal sito attuale flmtech.it (confrontati con le schede Fagima delle stesse macchine).

x: corse X disponibili in mm. appoggi: dove si monta il pezzo, con i limiti usati dal selettore
(assi, x, y, z del pezzo in mm; kg = peso massimo; kgm2 = carico per metro quadro).
"""
CNC3 = 'Heidenhain TNC 640, Siemens 840D, Fanuc 31i'

FAMIGLIE = {
    'jazz': ('Jazz', 'Jazz', 'Compatte, con tavola rotobasculante', 'Compact, with a tilting-rotary table'),
    'studio': ('Studio', 'Studio', 'Cinque assi continui con motori torque', 'Five-axis machining with torque motors'),
    'montante': ('Kreos e Derby', 'Kreos and Derby', 'Montante mobile, per pezzi lunghi', 'Travelling column, for long parts'),
    'dominus': ('Dominus', 'Dominus', 'Le grandi, per stampi, energia e aerospazio', 'The large ones, for moulds, energy and aerospace'),
    'vf': ('VF', 'VF', 'Da lastra, per accessori moda e serie', 'From plate, for fashion accessories and series work'),
}

MACCHINE = {
    'jazz-r': dict(
        nome='Jazz R', fam='jazz', assi='5', x=[650], y=650, z=550, naso='170–720', rapidi='45', peso=9000,
        breve=('La 5 assi più piccola della gamma, con la porta laterale per il robot.', 'The smallest 5-axis in the range, with a side door for the robot.'),
        testo=[('Jazz R ha una carenatura integrale e una tavola rotobasculante al centro. La porta frontale scorre su due guide; una seconda porta sul lato destro facilita il carico e il fissaggio dei pezzi.', 'Jazz R has a full enclosure with a tilting-rotary table at its centre. The front door slides on two guides; a second door on the right-hand side makes loading and clamping easier.'),
               ('Quella porta è pensata anche per l’automazione: cambio pallet, robot e magazzini utensili aggiuntivi da affiancare a quello standard da 40 posti.', 'That door is also designed for automation: pallet changers, robots and extra tool magazines alongside the standard 40-position one.')],
        appoggi=[dict(assi=[3, 4, 5], x=600, y=600, z=550, kg=500, n=('tavola rotobasculante', 'tilting-rotary table'))],
        kw=17, nm=108.6, rpm=12000, cono='ISO40', utensili=40, carico='500 kg', tavola='600 × 600',
        gruppi=['corse', 'rotobasculante6', 'mandrino40', 'utensili40', 'cncjazz'], dmp=True, sett=['meccanica', 'stampi'], foto=['jazz-r', 'jazz-r-2']),
    'jazz-m': dict(
        nome='Jazz M', fam='jazz', assi='3 → 5', x=[1550], y=650, z=550, naso='170–720', rapidi='45', peso=13000,
        breve=('Tavola fissa e tavola rotobasculante nella stessa macchina.', 'Fixed table and tilting-rotary table in one machine.'),
        testo=[('Jazz M unisce le qualità delle altre due Jazz. Ha la doppia area di lavoro della Jazz L, con una tavola fissa e una rotobasculante, in un ingombro vicino a quello della Jazz R.', 'Jazz M combines the strengths of the other two. It has the double work area of the Jazz L, with a fixed table and a tilting-rotary table, in a footprint close to the Jazz R.'),
               ('Dalla Jazz R riprende la porta laterale, utile per l’asservimento con robot e per i cambi pallet automatici.', 'From the Jazz R it takes the side door, useful for robot loading and automatic pallet changers.')],
        appoggi=[dict(assi=[3], x=800, y=650, z=550, kgm2=1000, n=('tavola fissa', 'fixed table')), dict(assi=[4, 5], x=600, y=600, z=550, kg=500, n=('tavola rotobasculante', 'tilting-rotary table'))],
        kw=17, nm=108.6, rpm=12000, cono='ISO40', utensili=40, carico='1000 kg/m²', tavola='800 × 800 + 600 × 600',
        gruppi=['corse', 'fissa8', 'rotobasculante6', 'mandrino40', 'utensili40', 'cncjazz'], dmp=True, sett=['meccanica', 'stampi'], foto=['jazz-m']),
    'jazz-l': dict(
        nome='Jazz L', fam='jazz', assi='3 → 5', x=[2000], y=650, z=550, naso='170–720', rapidi='45', peso=15000,
        breve=('Due porte e due zone: mentre una lavora, l’altra si carica.', 'Two doors and two zones: while one works, the other is loaded.'),
        testo=[('Jazz L porta il progetto Jazz a due metri di corsa. Dentro trovano posto una tavola fissa e una rotobasculante, servite da due porte frontali che scorrono su due guide.', 'Jazz L takes the Jazz concept to two metres of travel. Inside there is room for a fixed table and a tilting-rotary table, served by two front doors on two guides.'),
               ('Si può lavorare in pendolare. Tra gli optional ci sono la paratia che divide la zona di lavoro e un secondo magazzino utensili, già predisposto sul lato opposto a quello standard.', 'It can work in pendulum mode. Options include a partition that divides the work area and a second tool magazine, already provided for on the side opposite the standard one.')],
        appoggi=[dict(assi=[3], x=1250, y=650, z=550, kgm2=1000, n=('tavola fissa', 'fixed table')), dict(assi=[4, 5], x=600, y=600, z=550, kg=500, n=('tavola rotobasculante', 'tilting-rotary table'))],
        kw=17, nm=108.6, rpm=12000, cono='ISO40', utensili=40, carico='1000 kg/m²', tavola='1250 × 800 + 600 × 600',
        gruppi=['corse', 'fissa12', 'rotobasculante6', 'mandrino40', 'utensili40', 'cncjazz'], dmp=True, sett=['meccanica', 'stampi'], foto=['jazz-l', 'jazz-l-2']),
    'studio-800': dict(
        nome='Studio 800', fam='studio', assi='5', x=[900], y=835, z=700, naso='153', rapidi='50 / 50 / 40', peso=18000,
        breve=('Tavola da 800 mm con due motori torque e mandrino da 15.000 giri.', '800 mm table with two torque motors and a 15,000 rpm spindle.'),
        testo=[('Studio 800 nasce dall’esperienza nei centri di lavoro a montante mobile e la porta in una macchina compatta per pezzi di medie dimensioni. Le strutture rigide e l’elevata dinamica riducono i tempi ciclo.', 'Studio 800 grew out of experience with travelling-column machining centres, brought into a compact machine for medium-sized parts. Rigid structures and high dynamics shorten cycle times.'),
               ('La tavola rotobasculante è di produzione italiana, ha un piatto da 800 mm ed è mossa da due motori torque. Tutti gli assi scorrono su guide a rulli a quattro contatti obliqui. La carenatura separa in modo netto la zona asciutta dalla zona bagnata.', 'The tilting-rotary table is made in Italy, has an 800 mm plate and is driven by two torque motors. All axes run on roller guides with four-point angular contact. The enclosure cleanly separates the dry area from the wet one.')],
        appoggi=[dict(assi=[3, 4, 5], x=800, y=800, z=700, kg=850, n=('tavola rotobasculante', 'tilting-rotary table'))],
        kw=50, nm=217, rpm=15000, cono='HSK63', utensili=60, carico='850 kg', tavola='Ø 800',
        gruppi=['corse', 'rotobasculante8', 'mandrino63', 'utensili60', 'cnc3'], sett=['meccanica', 'stampi', 'aerospazio'], foto=['studio-800']),
    'kreos': dict(
        nome='Kreos', fam='montante', assi='3 → 4 → 5', x=[2700, 4000], y=830, z=850, naso='25–875 / 280–1130', rapidi='50', peso=None,
        breve=('Montante mobile in poco spazio, senza fondazioni complesse.', 'Travelling column in little space, with no complex foundations.'),
        testo=[('Kreos porta il montante mobile nel segmento più richiesto delle 5 assi. Il basamento monolitico ha un’elevata portata e non richiede fondazioni complesse. Tutti e tre gli assi scorrono su guide a ricircolo di rulli.', 'Kreos brings the travelling column to the most requested segment of 5-axis machines. The monolithic base carries heavy loads and needs no complex foundations. All three axes run on recirculating roller guides.'),
               ('Il carro che porta il montante ospita anche il magazzino utensili e il braccio di scambio. La componentistica è in gran parte di origine italiana e l’allestimento si personalizza, fino alle extracorse sull’asse X.', 'The carriage that moves the column also holds the tool magazine and the exchange arm. Most components are of Italian origin and the build can be customised, including longer X travels.')],
        appoggi=[dict(assi=[3, 4, 5], x=4000, y=830, z=850, kgm2=1500, n=('tavola fissa', 'fixed table'))],
        kw=31, nm=159, rpm=12000, cono='ISO40', utensili=42, carico='1500 kg/m²', tavola='2800 / 4100',
        gruppi=['corse', 'tavolakreos', 'testakreos', 'mandrinoe40', 'utensili42', 'cnc3'], dmp=True, sett=['meccanica', 'energia', 'aerospazio'], foto=['kreos', 'kreos-2']),
    'derby': dict(
        nome='Derby', titolo='Derby 300, 400, 600', fam='montante', assi='3 → 4 → 5', x=[2000, 3000, 4000], y=1000, z=1000, naso='25–1025', rapidi='40', peso=None,
        breve=('Un metro in Y e in Z, tavola da 2500 kg al metro quadro.', 'One metre in Y and in Z, with a table rated at 2500 kg per square metre.'),
        testo=[('Derby ha strutture molto rigide e nessuna caduta sull’asse Y. Rapidi e accelerazioni elevati riducono i tempi ciclo, soprattutto sui pezzi grandi. È disponibile in tre corse X.', 'Derby has very rigid structures and no droop on the Y axis. High rapids and accelerations shorten cycle times, above all on large parts. It comes in three X travels.'),
               ('Il basamento è un monolite in minerale legato con la tavola in ghisa annessa. La protezione anteriore separa la zona asciutta da quella di lavoro. Si può aggiungere un kit di tornitura e fresatura.', 'The base is a mineral-composite monolith with its cast-iron table. The front guard separates the dry area from the work area. A turning and milling kit can be added.')],
        appoggi=[dict(assi=[3, 4, 5], x=4000, y=1000, z=1000, kgm2=2500, n=('tavola fissa', 'fixed table'))],
        kw=47.5, nm=195, rpm=12000, cono='ISO40 / ISO50', utensili=42, carico='2500 kg/m²', tavola='1000 × 2200 / 3200 / 4200',
        gruppi=['corse', 'tavoladerby', 'testaderby', 'rotante800', 'mandrinoderby', 'utensiliderby', 'cncderby'], sett=['energia', 'aerospazio', 'meccanica', 'navale'], foto=['derby', 'derby-2']),
    'derby-ex9': dict(
        nome='Derby EX9', fam='montante', assi='3 → 4 → 5', x=[6000, 9000], y=1000, z=1000, naso='25–1025', rapidi='40', peso=None,
        breve=('La Derby estesa: fino a nove metri di corsa X.', 'The extended Derby: up to nine metres of X travel.'),
        testo=[('Derby EX9 porta il progetto Derby a sei o nove metri di corsa. Nasce da macchine sviluppate insieme al cliente, quindi l’allungamento dell’asse X è solo una delle differenze.', 'Derby EX9 takes the Derby concept to six or nine metres of travel. It comes from machines developed together with customers, so the longer X axis is only one of the differences.'),
               ('Sull’asse X un doppio motore con cremagliera sostituisce la vite. Le porte telescopiche si muovono da sole e sono protette da fotocellule. Telecamere interne con un monitor dedicato aiutano a controllare la lavorazione. Altre soluzioni si studiano sul singolo impiego.', 'On the X axis a double motor with rack replaces the ballscrew. The telescopic doors move automatically and are protected by photocells. Internal cameras with a dedicated monitor help you follow the machining. Further solutions are designed around each use.')],
        appoggi=[dict(assi=[3, 4, 5], x=9000, y=1000, z=1000, n=('tavola fissa', 'fixed table'))],
        kw=47.5, nm=195, rpm=12000, cono='ISO40 / HSK63 / ISO50 / HSK100', utensili=None, carico='', tavola='',
        gruppi=['corse', 'testaderby', 'rotante800', 'mandrinoderby', 'allestimentoex9'], sett=['energia', 'aerospazio', 'navale'], foto=['derby-2']),
    'dominus': dict(
        nome='Dominus', fam='dominus', assi='3 → 4 → 5', x=[2200, 3200, 4000, 5000, 6000], y=1200, z=1000, naso='25–1025 / 260–1360', rapidi='40', peso=None,
        breve=('Cinque corse fino a sei metri e tavola da 4000 kg al metro quadro.', 'Five travels up to six metres and a table rated at 4000 kg per square metre.'),
        testo=[('Dominus copre una gamma ampia di lavori, dalla serie allo stampo. È costruita su un carro longitudinale con tavola fissa: una scelta che dà stabilità e precisione nella fresatura ad alte prestazioni. Il trasportatore di trucioli è progettato sulla tavola.', 'Dominus covers a wide range of work, from series production to moulds. It is built on a longitudinal carriage with a fixed table, a choice that gives stability and precision in high-performance milling. The chip conveyor is designed around the table.'),
               ('Le righe ottiche assolute pressurizzate controllano la posizione degli assi. I mandrini lavorano leghe leggere come l’alluminio e acciai legati, per aerospazio, navale, energia e meccanica generale.', 'Pressurised absolute optical scales control axis position. The spindles machine light alloys such as aluminium as well as alloy steels, for aerospace, marine, energy and general engineering.')],
        appoggi=[dict(assi=[3, 4, 5], x=6000, y=1200, z=1000, kgm2=4000, n=('tavola fissa', 'fixed table'))],
        kw=38, nm=180, rpm=8000, cono='ISO50 (ISO40)', utensili=40, carico='4000 kg/m²', tavola='1200 × 6300 max',
        gruppi=['corse', 'tavoladominus', 'testadominus', 'mandrino50', 'utensili50', 'cnc3'], sett=['aerospazio', 'navale', 'energia', 'meccanica', 'stampi'], foto=['dominus', 'dominus-2']),
    'dominus-big': dict(
        nome='Dominus Big', fam='dominus', assi='3 → 4 → 5', x=[2200, 3200, 4000, 5000, 6000], y=1200, z=1200, zopt=1500, naso='25–1225 / 360–1560', rapidi='40', peso=None,
        breve=('Asse Z da 1200 mm, fino a 1500 su richiesta.', '1200 mm on the Z axis, up to 1500 on request.'),
        testo=[('Dominus Big ha le stesse corse X e Y di Dominus, ma cresce in altezza. L’asse Z passa a 1200 mm, con un’opzione fino a 1500. Lo permette una colonna molto più robusta, mossa da due viti a sfere con due motori sincronizzati.', 'Dominus Big has the same X and Y travels as Dominus but grows in height. The Z axis goes to 1200 mm, with an option up to 1500. A much stronger column makes this possible, moved by two ballscrews with two synchronised motors.'),
               ('La colonna è dimensionata anche per un mandrino da 400 Nm con testa birotativa. Dalla corsa di 4000 mm l’asse X usa pignone e cremagliera al posto della vite.', 'The column is also sized for a 400 Nm spindle with a two-axis rotary head. From the 4000 mm travel upwards the X axis uses rack and pinion instead of a ballscrew.')],
        appoggi=[dict(assi=[3, 4, 5], x=6000, y=1200, z=1500, kgm2=4000, n=('tavola fissa', 'fixed table'))],
        kw=38, nm=180, rpm=8000, cono='ISO50 (ISO40)', utensili=40, carico='4000 kg/m²', tavola='1200 × 6300 max',
        gruppi=['corse', 'tavoladominus', 'testadominus', 'mandrino50', 'utensili50', 'cnc2'], sett=['stampi', 'energia', 'aerospazio', 'navale'], foto=['dominus-big', 'dominus-big-2']),
    'vf39': dict(
        nome='VF39', fam='vf', assi='', x=[840], y=280, z=350, naso='', rapidi='60', peso=5500,
        breve=('Morsa ribaltante per lastre, a proprio agio con ottone senza piombo e AISI 316L.', 'Tilting vice for plates, at ease with lead-free brass and AISI 316L.'),
        testo=[('VF39 nasce per la flessibilità che chiede la moda, dalla campionatura alla serie. Sul basamento si monta una tavola fissa oppure la morsa ribaltante, con dieci pistoni idraulici, cinque per lato, che bloccano la lastra con forza.', 'VF39 was created for the flexibility that fashion needs, from sampling to series production. The base takes a fixed table or the tilting vice, whose ten hydraulic pistons, five per side, clamp the plate firmly.'),
               ('Apertura e chiusura si programmano dal CNC. Il formato della lastra si regola da solo: lunghezza 300, 400, 500 o 600 mm, larghezza fino a 200, spessore fino a 20. La tavola fissa può lasciare il posto a una rotobasculante singola o doppia.', 'Opening and closing are programmed from the CNC. Plate size adjusts automatically: 300, 400, 500 or 600 mm long, up to 200 wide, up to 20 thick. The fixed table can be replaced by a single or double tilting-rotary table.')],
        appoggi=[dict(assi=[3], x=600, y=200, z=20, n=('morsa per lastre', 'plate vice'), lastra=True)],
        kw=3.6, nm=6, rpm=30000, cono='HSK E40', utensili=32, carico='', tavola='600 × 200 × 20',
        gruppi=['corse', 'lastra', 'precisione', 'mandrinovf39', 'utensilivf39'], sett=['moda'], foto=['vf39']),
    'vf81': dict(
        nome='VF81 Double', fam='vf', assi='', x=[810], y=400, z=252, naso='', rapidi='60', peso=7500,
        breve=('Due mandrini: prima e seconda fase in una sola volta.', 'Two spindles: first and second operation in one go.'),
        testo=[('VF81 Double lavora la prima e la seconda fase nello stesso ciclo grazie ai due elettromandrini da 30.000 giri. I tempi di lavoro si riducono del 50%.', 'VF81 Double machines the first and second operation in the same cycle thanks to two 30,000 rpm electrospindles. Working times are cut by 50%.'),
               ('La struttura è un monolite a doppio montante. I mandrini, raffreddati ad aria e olio, hanno il cannotto rastremato per lavorare con utensili corti vicino alla superficie. La morsa ribaltante ruota da 0 a 360 gradi e si apre e si chiude dal CNC.', 'The structure is a double-column monolith. The spindles, cooled by air and oil, have a tapered nose so short tools can work close to the surface. The tilting vice rotates from 0 to 360 degrees and opens and closes from the CNC.')],
        appoggi=[dict(assi=[3], x=600, y=200, z=20, n=('morsa per lastre', 'plate vice'), lastra=True)],
        kw=3.6, nm=6, rpm=30000, cono='2 × HSK E40', utensili=40, carico='', tavola='600 × 200 × 20',
        gruppi=['corse', 'lastra', 'precisione', 'mandrinovf81', 'utensilivf81'], sett=['moda'], foto=['vf81']),
}

# Gruppi di dati tecnici: (titolo it, titolo en), righe ((it, en), valore o (it, en))
T_ROT = ('Tavola rotobasculante', 'Tilting-rotary table')
GRUPPI = {
    'fissa8': (('Tavola fissa', 'Fixed table'), [(('Piano', 'Surface'), '800 × 800 mm'), (('Carico massimo', 'Maximum load'), '1000 kg/m²')]),
    'fissa12': (('Tavola fissa', 'Fixed table'), [(('Piano', 'Surface'), '1250 × 800 mm'), (('Carico massimo', 'Maximum load'), '1000 kg/m²')]),
    'rotobasculante6': (T_ROT, [(('Piatto', 'Plate'), '600 × 600 mm'), (('Peso massimo', 'Maximum weight'), '500 kg'), (('Asse C', 'C axis'), '0–360°, 25 rpm'), (('Asse B', 'B axis'), '±110°, 16,6 rpm')]),
    'rotobasculante8': (T_ROT, [(('Piatto', 'Plate'), 'Ø 800 mm'), (('Peso massimo, in piano', 'Maximum weight, horizontal'), '850 kg'), (('Asse C', 'C axis'), '0–360°, 100 rpm'), (('Asse B', 'B axis'), '±120°, 50 rpm'), (('Azionamento', 'Drive'), ('Due motori torque', 'Two torque motors'))]),
    'tavolakreos': (('Tavola', 'Table'), [(('Lunghezza', 'Length'), '2800 / 4100 mm'), (('Cave a T', 'T-slots'), ('7, interasse 120 mm', '7, 120 mm pitch')), (('Carico massimo', 'Maximum load'), '1500 kg/m²')]),
    'tavoladerby': (('Tavola', 'Table'), [(('Piano', 'Surface'), '1000 × 2200 / 3200 / 4200 mm'), (('Cave a T', 'T-slots'), '7'), (('Carico massimo', 'Maximum load'), '2500 kg/m²')]),
    'tavoladominus': (('Tavola', 'Table'), [(('Piano', 'Surface'), ('1200 mm, lunghezza fino a 6300 mm', '1200 mm, up to 6300 mm long')), (('Cave a T', 'T-slots'), ('9 da 18 H7, interasse 120 mm', '9 of 18 H7, 120 mm pitch')), (('Carico massimo', 'Maximum load'), '4000 kg/m²')]),
    'testakreos': (('Testa basculante, 4° asse', 'Tilting head, 4th axis'), [(('Inclinazione', 'Tilt'), '±120°'), (('Velocità', 'Speed'), '40 rpm'), (('Coppia di frenatura', 'Braking torque'), '4000 Nm (40 bar)'), (('Precisione con encoder', 'Accuracy with encoder'), '±5″')]),
    'testaderby': (('Testa basculante, 4° asse', 'Tilting head, 4th axis'), [(('Inclinazione', 'Tilt'), '±120°'), (('Velocità', 'Speed'), '90 rpm'), (('Coppia di frenatura', 'Braking torque'), '3200 Nm (50 bar)'), (('Precisione, ripetibilità', 'Accuracy, repeatability'), '±5″, ±2″'), (('Versione Hirth', 'Hirth version'), '2750 Nm (50 bar)')]),
    'testadominus': (('Testa basculante, 4° asse', 'Tilting head, 4th axis'), [(('Inclinazione', 'Tilt'), '±120°'), (('Azionamento', 'Drive'), ('Motore torque', 'Torque motor')), (('Coppia di frenatura', 'Braking torque'), '5000 Nm'), (('Risoluzione', 'Resolution'), '0,001°')]),
    'rotante800': (('Tavola rotante, 5° asse', 'Rotary table, 5th axis'), [(('Diametro', 'Diameter'), '800 mm'), (('Velocità', 'Speed'), '90 rpm'), (('Coppia di frenatura', 'Braking torque'), '4000 Nm (40 bar)'), (('Precisione, ripetibilità', 'Accuracy, repeatability'), '±5″, ±2″')]),
    'mandrino40': (('Mandrino meccanico coassiale', 'Coaxial mechanical spindle'), [(('Attacco', 'Taper'), 'ISO40 DIN 69871'), (('Potenza S1/S6', 'Power S1/S6'), ('10 / 17 kW (opzione 25)', '10 / 17 kW (25 optional)')), (('Coppia S1/S6', 'Torque S1/S6'), '63,7 / 108,6 Nm'), (('Velocità massima', 'Maximum speed'), '12.000 rpm')]),
    'mandrino63': (('Elettromandrino', 'Electrospindle'), [(('Attacco', 'Taper'), 'HSK63'), (('Potenza S1/S6', 'Power S1/S6'), '30 / 50 kW'), (('Coppia S1/S6', 'Torque S1/S6'), '130 / 217 Nm'), (('Velocità massima', 'Maximum speed'), '15.000 rpm')]),
    'mandrinoe40': (('Elettromandrino', 'Electrospindle'), [(('Attacco', 'Taper'), 'ISO40'), (('Potenza', 'Power'), '26 / 31 kW'), (('Coppia', 'Torque'), '131 / 159 Nm'), (('Velocità massima', 'Maximum speed'), '12.000 rpm')]),
    'mandrinoderby': (('Elettromandrino', 'Electrospindle'), [('ISO40', '31 kW, 159 Nm, 12.000 rpm'), ('ISO50', '47,5 kW, 195 Nm, 8.000 rpm')]),
    'mandrino50': (('Elettromandrino', 'Electrospindle'), [('ISO50', '38 kW, 180 Nm, 30–8.000 rpm'), (('ISO40, opzione', 'ISO40, option'), '35 kW, 135 Nm, 60–12.000 rpm')]),
    'mandrinovf39': (('Elettromandrino', 'Electrospindle'), [(('Attacco', 'Taper'), 'HSK E40'), (('Potenza S1/S6', 'Power S1/S6'), '3,6 / 4,3 kW'), (('Coppia S1/S6', 'Torque S1/S6'), '6 / 7,3 Nm'), (('Velocità massima', 'Maximum speed'), '30.000 rpm')]),
    'mandrinovf81': (('Due elettromandrini', 'Two electrospindles'), [(('Attacco', 'Taper'), 'HSK E40'), (('Potenza', 'Power'), '3,6 kW'), (('Coppia', 'Torque'), '6 Nm'), (('Velocità massima', 'Maximum speed'), '30.000 rpm')]),
    'utensili40': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), '40'), (('Diametro massimo', 'Maximum diameter'), ('75 mm (130 con posti vuoti a lato)', '75 mm (130 with empty pockets)')), (('Lunghezza, peso', 'Length, weight'), '300 mm, 8 kg'), (('Cambio utensile', 'Tool change'), '2,3 s')]),
    'utensili60': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), '60'), (('Diametro massimo', 'Maximum diameter'), ('75 mm (130 con posti vuoti a lato)', '75 mm (130 with empty pockets)')), (('Lunghezza, peso', 'Length, weight'), '300 mm, 8 kg'), (('Cambio utensile', 'Tool change'), '1,5 s')]),
    'utensili42': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), '42'), (('Diametro massimo', 'Maximum diameter'), ('75 mm (120 con posti vuoti a lato)', '75 mm (120 with empty pockets)')), (('Lunghezza, peso', 'Length, weight'), '300 mm, 7 kg')]),
    'utensiliderby': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), ('42 (opzione 60)', '42 (60 optional)'))]),
    'utensili50': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), '40 ISO50'), (('Diametro massimo', 'Maximum diameter'), ('125 mm (180 con posti vuoti a lato)', '125 mm (180 with empty pockets)')), (('Lunghezza, peso', 'Length, weight'), '400 mm, 20 kg'), (('Peso totale', 'Total weight'), '800 kg')]),
    'utensilivf39': (('Magazzino utensili', 'Tool magazine'), [(('Posizioni', 'Positions'), '32'), (('Diametro, lunghezza', 'Diameter, length'), '50 mm, 150 mm'), (('Peso', 'Weight'), '3 kg'), (('Cambio utensile', 'Tool change'), '2,3 s')]),
    'utensilivf81': (('Due magazzini utensili', 'Two tool magazines'), [(('Posizioni', 'Positions'), '20 + 20'), (('Diametro, lunghezza', 'Diameter, length'), '45 mm, 160 mm'), (('Peso', 'Weight'), '4 kg'), (('Cambio utensile', 'Tool change'), '1,9 s')]),
    'lastra': (('Pezzo e morsa', 'Part and vice'), [(('Lastra massima', 'Maximum plate'), '600 × 200 mm'), (('Spessore', 'Thickness'), '0,8–20 mm'), (('Bloccaggio', 'Clamping'), ('10 pistoni idraulici, 5 per lato', '10 hydraulic pistons, 5 per side'))]),
    'precisione': (('Precisione', 'Accuracy'), [(('Posizionamento, con encoder', 'Positioning, with encoder'), '0,025 mm'), (('Ripetibilità, con encoder', 'Repeatability, with encoder'), '0,015 mm'), (('Accelerazione', 'Acceleration'), '6 m/s²')]),
    'cncjazz': (('Controllo numerico', 'CNC'), [(('Standard', 'Standard'), 'Heidenhain TNC 640'), (('Disponibili', 'Available'), 'Siemens, Fanuc, Fagor')]),
    'cnc3': (('Controllo numerico', 'CNC'), [(('A scelta', 'Choice of'), CNC3)]),
    'cnc2': (('Controllo numerico', 'CNC'), [(('A scelta', 'Choice of'), 'Heidenhain TNC 640, Siemens 840D')]),
    'cncderby': (('Controllo numerico', 'CNC'), [(('A scelta', 'Choice of'), 'Heidenhain TNC 640, Siemens 840D, Fanuc 31B5')]),
    'allestimentoex9': (('Allestimento', 'Equipment'), [(('Asse X', 'X axis'), ('Doppio motore e cremagliera', 'Double motor with rack')), (('Porte', 'Doors'), ('Telescopiche, automatiche, con fotocellule', 'Telescopic, automatic, with photocells')), (('Controllo visivo', 'Visual control'), ('Telecamere interne e monitor', 'Internal cameras and monitor'))]),
}

SETTORI = {
    'aerospazio': (('Aerospazio', 'Aerospace'), 'turbina', ('Leghe leggere e acciai legati, superfici complesse, molte facce in un solo piazzamento. Servono cinque assi e corse adatte a pezzi lunghi.', 'Light alloys and alloy steels, complex surfaces, many faces in one set-up. You need five axes and travels to suit long parts.')),
    'energia': (('Energia', 'Energy'), 'pale', ('Pale, corpi macchina, flange. Pezzi pesanti che chiedono coppia, mandrini ISO50 e tavole capaci.', 'Blades, machine bodies, flanges. Heavy parts that call for torque, ISO50 spindles and strong tables.')),
    'navale': (('Navale', 'Marine'), 'cono', ('Eliche, alberi e componenti fuori misura, spesso in pochi esemplari. Le corse lunghe evitano di riposizionare il pezzo.', 'Propellers, shafts and oversize components, often in small numbers. Long travels avoid repositioning the part.')),
    'stampi': (('Stampi', 'Moulds'), 'fresa', ('Sgrossatura decisa e finitura fine sullo stesso piazzamento. Rigidità e altezza utile fanno la differenza.', 'Heavy roughing and fine finishing in the same set-up. Rigidity and usable height make the difference.')),
    'meccanica': (('Meccanica generale', 'General engineering'), 'chips', ('Lotti piccoli e medi, pezzi sempre diversi. Contano il cambio rapido, la tavola doppia e la possibilità di automatizzare.', 'Small and medium batches, parts that keep changing. Quick change-over, a double table and room for automation matter.')),
    'moda': (('Moda e accessori', 'Fashion and accessories'), 'ottone', ('Fibbie, chiusure, minuteria in ottone e acciaio partendo dalla lastra. Si passa dal campione alla serie sulla stessa macchina.', 'Buckles, clasps and small parts in brass and steel, starting from plate. You go from sample to series on the same machine.')),
}
