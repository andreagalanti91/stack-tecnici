"""Isvea: matrici, analisi, zone di ritiro e notizie, dai testi pubblicati sul sito attuale."""
# (slug, nome, colore, livello nella cuvetta)
MATRICI = [
 ('vino-uva-cantina', 'Vino, uva e cantina', '#7a1f33', 74), ('tappi-bottiglie', 'Tappi e bottiglie', '#c08a55', 66),
 ('prodotti-enologici', 'Prodotti enologici', '#e0cd9a', 70), ('altre-bevande', 'Altre bevande', '#d98b1f', 78),
 ('olio', 'Olio di oliva', '#a39a1c', 64), ('alimenti', 'Prodotti alimentari', '#c4552f', 72),
 ('tamponi', 'Tamponi igienici', '#86afc0', 60), ('acqua', 'Acqua', '#5fa8d3', 80), ('suolo', 'Suolo', '#74492c', 68), ('su-misura', 'Analisi su misura', '#0c6e50', 76)]
ACC = 'Prova accreditata ACCREDIA'
# slug: [(parte, gruppo, [(analisi, sinonimi di ricerca, nota)])]
A = {
'vino-uva-cantina': [
 ('Vino', 'Analisi di processo', [('Controlli preventivi e durante le fermentazioni','fermentazione arresto',''),('Solforosa','so2 anidride solforosa libera totale',''),('Acidità e acidi organici','ph malico tartarico lattico citrico volatile',''),('Estratto','estratto secco',''),('Colore, antociani e polifenoli','',''),]),
 ('Vino', 'Profilo fenolico e cromatico', [('Caratteristiche cromatiche, IF280, CIELab','colore',''),('Indici fenolici, profilo antociani e tannini, indici di Glories','polifenoli',''),('Flavani, antociani e flavonoli in HPLC','polifenoli',''),('Glutatione, resveratrolo, proantocianidine e acidi idrossicinnamici','ossidazione antiossidanti',''),]),
 ('Vino', 'Composti volatili e aromi', [('Anidride carbonica e ossigeno','co2 o2',''),('Tioli, terpeni, norisoprenoidi e precursori','aromi profumi',''),('Pirazine, rotundone, sotolone','aromi pepe ossidazione',''),('Composti solforati di fermentazione, alcoli superiori, esteri, lattoni, aldeidi','aromi riduzione odore uova',''),('Fenoli volatili e altri difetti olfattivi','brettanomyces brett odore stalla cavallo',''),('TCA e altri aloanisoli, ottenolo, MIB','sentore tappo muffa sughero tricloroanisolo',''),]),
 ('Vino', 'Anioni e cationi', [('Solfati, cloruri, fosfati, nitrati','sali',''),('Potassio, calcio, magnesio, sodio, litio','cationi metalli',''),]),
 ('Vino', 'Contaminanti', [('Metalli pesanti nel vino','haccp piombo rame',''),('Metanolo','haccp',''),('Fitofarmaci nel vino','pesticidi residui haccp',''),('Ocratossina','micotossine haccp',''),('Ammine biogene','istamina haccp',''),('PFAS, 17 molecole','pfoa pfos perfluoro',''),('Contaminanti accidentali: glicoli, ftalati, stirene, antibiotici','haccp plastica',''),]),
 ('Vino', 'Vino biologico', [('Fitofarmaci, solforosa, acido sorbico, derivati cianici, acido D-malico, CMC','bio biologica pesticidi',''),]),
 ('Vino', 'Prove enologiche e saggi', [('Stabilità proteica, tartarica, metallica e del colore','torbido velatura intorbidamento cristalli bentonite',''),('Dosaggi di ausiliari stabilizzanti','bentonite chiarifica',''),('Identificazione della natura dei sedimenti','deposito fondo bottiglia cristalli torbido',''),]),
 ('Vino', 'Microbiologia enologica', [('Lieviti di interesse enologico','microbiologia',''),('Batteri lattici e acetici','spunto aceto malolattica',''),('Brettanomyces su terreno selettivo','brett odore stalla lieviti',''),('Brettanomyces in biologia molecolare (PCR)','brett odore stalla dna',''),('Stabilità microbiologica di mosti e vini','rifermentazione',''),('Controlli microbiologici su vini imbottigliati','rifermentazione bottiglia',''),('Esami microscopici e vitalità dei lieviti','fermentazione',''),('Dominanza dei ceppi inoculati, lieviti e batteri','',''),('Saggi di ripristino della fermentazione alcolica e malolattica','fermentazione bloccata lenta arresto',''),('Selezione aziendale di ceppi di lievito','lieviti indigeni',''),]),
 ('Vino', 'Analisi sensoriale', [('Panel test per i difetti','assaggio degustazione odore',''),('Test discriminanti','assaggio degustazione',''),('Controlli organolettici','assaggio degustazione',''),]),
 ('Vino', 'Certificazioni e derivati', [('Certificati per l\'esportazione del vino','export estero extra ue dogana',''),('Certificati per commercializzazione e concorsi','',''),('Esami di idoneità per le Denominazioni di Origine','docg doc dop igt',''),('Analisi e certificazione degli aceti','aceto',''),('Analisi delle fecce','sottoprodotti',''),]),
 ('Vigna e uva', 'Diagnostica fogliare', [('Macroelementi e microelementi della foglia','foglie concimazione carenza',''),]),
 ('Vigna e uva', 'Controlli fitosanitari', [('Mal d\'esca, legno nero, virosi','malattie vite',''),('Controlli microbiologici sulle uve','muffe',''),('Test laccasi','botrite muffa',''),]),
 ('Vigna e uva', 'Qualità enologica dell\'uva', [('Maturità tecnologica','zuccheri acidità vendemmia maturazione',''),('Maturità fenolica','polifenoli vendemmia maturazione',''),('Maturità aromatica','aromi vendemmia maturazione',''),('Cationi dell\'uva: potassio, magnesio, calcio','',''),]),
 ('Vigna e uva', 'Contaminanti nell\'uva', [('Metalli pesanti nell\'uva','rame',''),('Fitofarmaci nell\'uva','pesticidi residui',''),]),
 ('Cantina', 'Piani di controllo', [('Controllo igienico e microbiologico di superfici e contenitori','tamponi botti vasche barrique',''),('Contaminazioni ambientali da aloanisoli','tca sentore tappo muffa aria',''),('TCA e aloanisoli su materiali e superfici adsorbenti','sentore tappo filtri',''),('Natura dei depositi su supporti filtranti','filtro intasamento sedimenti',''),('Ossigeno disciolto','imbottigliamento ossidazione',''),]),
],
'tappi-bottiglie': [
 ('', 'Tappi e chiusure', [('Valutazione della difettosità, analisi sensoriale dei tappi','sughero odore',ACC),('TCA e precursori','sentore tappo sughero muffa tricloroanisolo',''),('Controllo microbiologico dei tappi','sughero',''),('Cessioni: sostanze ossidanti, cloruri, tiosolfati, tannini','sughero',''),('Migrazione globale','moca contatto alimenti',''),('Proprietà fisiche: dimensioni, massa volumica, capillarità, ritorno elastico, forza di estrazione','sughero',''),('Permeabilità all\'ossigeno (OTR)','ossidazione',''),]),
 ('', 'Bottiglie', [('Conicità dei colli e volumi di riempimento','vetro',''),('Controllo igienico delle bottiglie','vetro',''),]),
 ('', 'Quando c\'è un problema', [('Controlli strutturati per colature e deviazioni sensoriali','perde colatura tappo reclamo perizia',''),]),
],
'prodotti-enologici': [
 ('', 'Controlli di qualità', [('Controllo qualità di lieviti e batteri','starter',''),('Identificazione e titolo di prodotti enologici e ausiliari','codex oiv',''),('Controllo chimico e microbiologico di prodotti enologici e ausiliari','codex oiv tannini',''),]),
 ('', 'Proprietà tecniche', [('Composizione azotata, aminoacidi, glutatione','nutrienti',''),]),
],
'altre-bevande': [('', 'Bevande', [('Distillati e bevande spiritose','grappa liquori alcolici',''),('Bevande alcoliche','cocktail',''),('Birre','birra malto',''),('Bevande analcoliche e succhi','succo frutta',''),])],
'olio': [
 ('', 'Certificazioni ufficiali', [('Certificati per l\'esportazione dell\'olio','export estero',''),('Certificati per la commercializzazione dell\'olio','',''),('Analisi chimico-fisica per DOP e IGP','extravergine disciplinare',''),]),
 ('', 'Analisi chimiche', [('Qualità e conformità dell\'olio','acidità perossidi extravergine',''),('Controlli tecnici su olive e sanse','resa frantoio',''),]),
 ('', 'Contaminanti', [('Fitofarmaci nell\'olio','pesticidi residui biologico',''),('Metalli pesanti nell\'olio','',''),('Filth test','impurità insetti',''),('Controlli microbiologici dell\'olio','',''),]),
],
'alimenti': [
 ('', 'Microbiologia', [('Carica microbica, lieviti e muffe, coliformi, enterobatteri','igiene haccp',''),('Listeria e Salmonella','patogeni haccp',''),('Escherichia coli, stafilococchi, Bacillus cereus','patogeni haccp',''),('Clostridium perfringens e anaerobi solfito riduttori','patogeni haccp',''),]),
 ('', 'Composizione', [('Composizione chimica e chimico-fisica','',''),('Indicazioni nutrizionali','etichetta calorie tabella nutrizionale',''),]),
 ('', 'Contaminanti', [('Metalli pesanti negli alimenti','piombo cadmio',''),('Micotossine','aflatossine',''),('Fitofarmaci negli alimenti','pesticidi residui',''),]),
],
'tamponi': [('', 'Superfici e ambienti di lavoro', [('Carica microbica delle superfici','igiene haccp pulizia',''),('Lieviti e muffe, coliformi, enterobatteri sulle superfici','igiene haccp',''),('Staphylococcus aureus, Escherichia coli, Bacillus cereus sulle superfici','igiene haccp',''),('Listeria e Salmonella sulle superfici','igiene haccp patogeni',''),('Tamponi su attrezzature di cantina','igiene vasche botti','')])],
'acqua': [
 ('', 'Consumo e processo', [('Acque potabili','potabilità pozzo rubinetto',''),('Acque di processo','cantina lavaggi',''),('Legionella (acque e sedimenti)','docce impianti hotel agriturismo',ACC),]),
 ('', 'Balneazione, irrigazione, scarichi', [('Acque di balneazione naturali e artificiali','piscina mare lago',''),('Acque irrigue','irrigazione pozzo',''),('Acque di infiltrazione','',''),('Acque reflue','scarico depuratore',''),]),
],
'suolo': [
 ('', 'Analisi chimico-fisiche', [('Tessitura','sabbia limo argilla nuovo vigneto impianto',''),('Fertilità di base','concimazione azoto sostanza organica nuovo vigneto impianto',''),('Elementi scambiabili','potassio calcio magnesio concimazione nuovo vigneto',''),('Microelementi','ferro boro zinco concimazione nuovo vigneto',''),]),
 ('', 'Analisi nematologiche', [('Ricerca dei nematodi','virosi reimpianto nuovo vigneto',''),]),
],
'su-misura': [('', 'Quando la prova non è in elenco', [('Messa a punto di un\'analisi specifica','ricerca metodo dedicato',''),('Supporto peritale su tappi e prodotti enologici','perizia reclamo contestazione',''),('Studi e prove per singole aziende','ricerca sviluppo','')])],
}
# slug: (media, titolo, introduzione, testo accreditamento, approfondimento)
PAG = {
'vino-uva-cantina': (('video','i-calice','Calice di vino rosso contro luce'), 'Vino, uva e cantina', 'Il cuore del laboratorio. Seguiamo il vino dalla maturazione dell\'uva alla bottiglia pronta per partire, con analisti che conoscono la materia prima oltre allo strumento.', 'Laboratorio accreditato ACCREDIA per numerose prove su vini, mosti e uve. Autorizzato dal Ministero al rilascio dei certificati ufficiali.', 'Per le analisi di routine il referto è pronto entro 24 ore, anche in vendemmia, quando i campioni arrivano tutti insieme.'),
'tappi-bottiglie': (('img','tappi','Tappi di sughero'), 'Tappi e bottiglie', 'Controlliamo la conformità di chiusure di ogni tipo, bottiglie e bag-in-box. Al sughero dedichiamo la gamma di prove più ampia.', 'La valutazione della difettosità dei tappi è accreditata secondo la UNI CEI EN ISO/IEC 17025.', 'Per l\'esperienza maturata in questo campo, ci viene chiesto spesso anche un supporto peritale.'),
'prodotti-enologici': (('img','lab-9385','Strumento di laboratorio con moduli in linea'), 'Prodotti enologici e ausiliari', 'Verifichiamo i prodotti a uso enologico di ogni tipologia, per la conformità al Codex enologico internazionale o per scopi tecnici.', '', 'Anche su lieviti, tannini e ausiliari è frequente la richiesta di supporto peritale.'),
'altre-bevande': (('video','i-calici','Bicchieri con bevande di colori diversi'), 'Altre bevande alcoliche e analcoliche', 'Distillati, birre, succhi e bevande analcoliche: analisi di supporto alla produzione, al controllo e alla certificazione.', 'L\'accreditamento ACCREDIA comprende prove su bevande spiritose, birre e aceti.', 'Sono disponibili in generale tutti i parametri tecnici e di legge richiesti di solito.'),
'olio': (('video','i-olio','Ampolla di olio di oliva'), 'Olio di oliva', 'Analisi per la qualità, la conformità e la certificazione, anche per le denominazioni DOP e IGP e per l\'olivicoltura biologica.', 'Laboratorio accreditato per la maggior parte delle analisi richieste dai disciplinari DOP e IGP e autorizzato dal Ministero al rilascio dei certificati ufficiali nel settore oleico.', 'Per il biologico controlliamo i residui di fitofarmaci secondo i limiti di legge.'),
'alimenti': (('video','i-cibo','Pasta, uova, pane e olio su un tavolo'), 'Prodotti alimentari', 'Analisi microbiologiche e chimiche per il controllo di qualità e la certificazione degli alimenti.', 'Laboratorio accreditato ACCREDIA per questa matrice e iscritto al registro della Regione Toscana per l\'autocontrollo HACCP, n. 007.', ''),
'tamponi': (('video','i-piastra','Piastra di coltura con colonie'), 'Tamponi igienici', 'Controllo microbiologico delle superfici e degli ambienti di lavoro.', 'Laboratorio accreditato ACCREDIA per questa matrice.', 'Abbiamo messo a punto controlli mirati anche per i prodotti enologici e per le attrezzature di cantina.'),
'acqua': (('img','acqua','Acqua versata in un bicchiere'), 'Acqua', 'Potabile, di processo, di piscina, irrigua o di scarico: verifichiamo i requisiti chimici, chimico-fisici e microbiologici.', 'Laboratorio accreditato ACCREDIA per molte prove su queste matrici, compresa la ricerca di Legionella.', ''),
'suolo': (('img','terra','Superficie di terreno argilloso'), 'Suolo', 'Le caratteristiche fisiche e chimiche del terreno agricolo, per progettare un nuovo impianto o un piano di concimazione rispettoso dell\'ambiente.', 'Laboratorio accreditato ACCREDIA per questa matrice, con le metodiche raccomandate dalla Società Italiana della Scienza del Suolo.', 'La valutazione della fertilità biologica del terreno è in fase di sviluppo.'),
'su-misura': (('video','i-provetta','Provetta tenuta da una mano con guanto'), 'Analisi su misura', 'Affrontiamo problemi ed esigenze che escono dalle analisi standard, anche su matrici o processi che qui non trovi.', '', 'Ti risponde direttamente il reparto che si occupa delle analisi su misura.'),
}
_r = dict
ZONE = [
 ('Chianti Classico', _r(g='Lu Me Ve', t='Lunedì, mercoledì e venerdì'), _r(g='*', s=1)),
 ('Chianti Empolese', _r(g='Me', t='Mercoledì', p='Entro le 13:00 del giorno stesso', o=36), _r(g='Me', t='Mercoledì', p='Entro le 13:00 del giorno stesso', o=36)),
 ('Chianti Rufina', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Montalcino', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Montecucco', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Bolgheri e Suvereto', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Maremma, nord di Grosseto', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Maremma, sud di Grosseto', _r(g='Lu Me', t='Lunedì e mercoledì', p='Entro le 13:00 del giorno stesso', o=36), _r(g='*', s=1)),
 ('Setteponti e Valdarno superiore', _r(g='Ma Gi', t='Martedì e giovedì'), _r(g='*', s=1)),
 ('Resto d\'Italia, escluse Calabria e isole', _r(g='*', f=1, o=36), _r(g='*', f=1, o=36)),
 ('Calabria e isole', _r(g='*', f=1, o=48), _r(g='*', f=1, o=48)),
]
W = 'https://www.isvea.it/wp-content/uploads/'
NEWS = [ # id, data iso, data, titolo, sommario, paragrafi, link
 ('epr','2026-12-18','18 dicembre 2026','Stabilità ossidativa di olio e vino con la spettroscopia EPR','Un metodo rapido, già usato per la birra, applicato all\'olio extravergine e al vino bianco.',['L\'articolo propone di estendere la spettroscopia di risonanza paramagnetica elettronica, già protocollo ufficiale per la birra, allo studio della stabilità ossidativa di olio extravergine e vino bianco.','Durante un invecchiamento accelerato a temperatura controllata il metodo segue la formazione dei radicali liberi e misura la capacità antiossidante del campione. È una base per prevedere la durata dei prodotti.'],[('Leggi l\'articolo (PDF)',W+'2026/12/Stab.ossidativaoliovinospettroscopiaEPR.pdf')]),
 ('corso-difetti','2026-03-20','20 marzo 2026','Corso sul riconoscimento sensoriale dei difetti dei vini','Organizzato con Enosofare nella sede di Poggibonsi, dopo l\'ampliamento degli spazi.',['Completato l\'ampliamento della sede, è ripartita la stagione dei corsi. Quello sui difetti dei vini, in collaborazione con Enosofare, era in programma per giovedì 7 maggio 2026.'],[]),
 ('wissatech','2025-11-21','21 novembre 2025','WiSSaTech: vini bianchi con meno solforosa','Due anni di lavoro con le Università di Torino e della Tuscia su tannini, derivati del lievito e ozono.',['Il progetto PRIN PNRR 2022, avviato nel novembre 2023, ha valutato strategie sostenibili e sicure per ridurre l\'uso di anidride solforosa in vinificazione.','L\'incontro conclusivo era fissato ad Alba per il 5 dicembre 2025, all\'Ampelion dell\'Università di Torino.'],[('Il programma (PDF)',W+'2025/11/Progetto-WiSSaTech.pdf')]),
 ('corso-uve','2025-08-08','8 agosto 2025','Corso sull\'analisi sensoriale delle uve','Il metodo ICV: 19 descrittori per giudicare la maturità assaggiando gli acini.',['La metodica messa a punto dall\'ICV, usata da oltre 25 anni, valuta con una sola analisi le caratteristiche meccaniche degli acini, l\'equilibrio acido, il potenziale aromatico e i polifenoli.','Il corso, con Giuliano Boni di Enosofare, era in programma a Poggibonsi per il 28 agosto 2025.'],[]),
 ('nero-avola','2025-01-22','22 gennaio 2025','Con l\'Università di Milano per il Nero d\'Avola','Un progetto per preservare la tipicità del vitigno siciliano davanti al cambiamento climatico.',['Il progetto valorizza il vitigno autoctono siciliano più diffuso e ne preserva la tipicità, davanti al cambiamento climatico e all\'evoluzione dei mercati.'],[('Assovini Sicilia','https://www.assovinisicilia.it/innonda-il-progetto-di-assovini-sicilia-sulla-diversita-sostenibilita-e-riduzione-dellalcol-nel-nero-davola/')]),
 ('foglie-olivo','2024-08-28','28 agosto 2024','Le foglie di olivo raccontano da dove vengono','I composti fenolici distinguono cultivar e zona di Leccino, Moraiolo e Frantoio.',['Lo studio ha analizzato le foglie delle tre principali cultivar toscane raccolte nelle province di Siena e Grosseto.','Le concentrazioni di composti fenolici, misurate in spettrometria di massa ad alta risoluzione, possono indicare la cultivar e l\'origine geografica, anche con meno di 50 km tra un sito e l\'altro.'],[('Leggi lo studio (PDF)',W+'2024/08/B-et-al.-2024-molecules-29-03617.pdf')]),
 ('pfas','2024-03-27','27 marzo 2024','PFAS nel vino: 17 molecole in una sola analisi','La ricerca di questi contaminanti persistenti è disponibile per tutti i clienti.',['Le PFAS sono composti fluorurati usati in moltissimi prodotti e persistono a lungo nell\'ambiente, soprattutto nelle acque sotterranee.','Nel vino determiniamo 17 molecole a soglie di poche decine di nanogrammi per litro, comprese le quattro su cui l\'EFSA ha fissato nel 2020 la dose settimanale tollerabile.'],[]),
]
DOC = [('Tecnica HS-SPME-GC-qTOF per le caratteristiche olfattive del vino','aromi'),('Ridurre il rischio nell\'uso dei tappi in sughero',''),('Selezione di ceppi di lievito indigeni e tipicità',''),('Biologia molecolare applicata all\'enologia','')]
