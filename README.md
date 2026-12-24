# Siti termoidraulica (Colle di Val d'Elsa, 25 km)

Un sito per azienda, ognuno nella sua cartella. Pronto per GitHub Pages: carica il contenuto di questa cartella nella radice del repository, attiva Pages (branch main, cartella /) e ogni sito sarà su
`https://<utente>.github.io/<repo>/<cartella>/`.

| Cartella | Azienda |
|---|---|
| eliowatt/ | ElioWatt Srl |
| brogi-italo/ | Brogi Italo |
| idraulica-pistolesi/ | Idraulica Pistolesi |
| gabbrielli-poggi/ | Termoidraulica Gabbrielli e Poggi |
| idraulica-boschi/ | Idraulica Boschi |
| rc-termoidraulica/ | RC Termoidraulica (Cappelletti) |
| delta-t/ | Delta T Srl |
| menu-termoidraulica/ | ME.NU. Termoidraulica |
| dueci/ | DUECI Termoidraulica |
| puntillo/ | Puntillo Termoidraulica |
| semprucci/ | Semprucci Nello & Figlio Srl |
| 2c-macchine/ | 2C Macchine Srl |
| silla/ (italiano), silla/en/ (inglese) | Silla Macchine Edili e Stradali Srl |
| triax/ | Triax Srl |
| gori/ | Gori Srl Sistemi Elettrici |
| cosmec/ | Cosmec Technology Srl |
| tm/ | T.M. Srl Tecnologie Meccaniche |
| ortimini/ | Ortimini Fonderia Srl |
| torneria-toscana/ | Torneria Toscana Srl |
| elettrotec/ | Elettro.Tec. Srl |
| granital-siena/ | Granital Siena Srl |
| arredomec/ | Arredomec Srl |
| manganelli-ascensori/ | Manganelli Ascensori Srl |
| galigani-filtri/ | Galigani Filtri Srl |
| officine-palazzoni/ | Officine Palazzoni Srl |
| maep/ | Maep Srl |
| colorificio-san-gimignano/ | Colorificio San Gimignano Srl |
| medea/ | Medea Srl |
| vetrotecnica-valpesana/ | Vetrotecnica Valpesana Srl |
| diemig/ | Diemig Tecnomeccanica Srl |
| interglass/ | Interglass Srl (61 pagine) |
| cometa/ | CoMETA S.p.A., gruppo FAAC (92 pagine) |
| agriserv/ (italiano), agriserv/en/ (inglese) | Agriserv Srl |
| isvea/ (italiano), isvea/en/ (inglese) | Isvea Srl |
| atis/ (italiano), atis/en/, atis/de/ | ATIS Srl (27 pagine) |
| crocetti/ (italiano), crocetti/en/ | Crocetti Edilcostruzioni (36 pagine) |
| italnoleggi/ | Italnoleggi Srl (494 pagine) |
| frameco/ (italiano), frameco/en/ | Frameco Srl (24 pagine) |
| pellenc-italia/ | Pellenc Italia Srl (48 pagine) |
| new-service/ | New Service Srl (19 pagine) |

`shared/` contiene video (Mixkit, solo clip con "Mixkit Stock Video Free License", valida per uso commerciale: la "Restricted License" è solo per uso personale, quindi va controllata la pagina di ogni clip) e foto stock (Unsplash) usati da più siti. Le foto in `<cartella>/img/` vengono dai siti attuali delle aziende.

## GVM, Lucas Moulding, Officine Italiana Compositi, Pettini e Simec
Home page per aziende tra 1 e 10 milioni di fatturato: `gvm/`, `lucas-moulding/`, `italiana-compositi/`, `pettini/`, `simec/`. Un generatore per sito in `_generatore/grandi/`, il movimento di ogni pagina in `<cartella>/sito.js`. `shared/js/tre.js` contiene gli attrezzi WebGL comuni.

- Foto, testi e dati vengono dai siti attuali. Per Lucas Moulding le sezioni dei nove profili sono ricalcate dai disegni del loro catalogo e le finiture dalle foto dei campioni.
- Video Mixkit con licenza gratuita a uso commerciale: GVM 4069, 1280, 2186, 2716, 570; Lucas 5197, 772, 39690, 776, 39696; Compositi 39917, 65, 2230; Pettini 39690, 3463, 1960, 2252; Simec 43603, 2250, 4319.
- Da confermare con le aziende: i listini PDF di GVM (sono del 2010-2014), il minimo d'ordine e le finiture di Lucas Moulding, i partner di Officine Italiana Compositi, gli abbinamenti lavorazione/filtro di Pettini, i dati delle opere di Simec. Il filmato della diga in apertura di Simec è illustrativo e lo dice in pagina.

## LCM, Mugnaini Agricoltura, CMC, T.C.S. e Lombardini Ferruccio
Solo la home: `lcm-lamiere/`, `mugnaini-agricoltura/`, `cmc-verniciature/`, `tcs-officina/`, `lombardini-ferruccio/`. Un generatore per sito in `_generatore/medie/` (`lcm.py`, `mugnaini.py`, `cmc.py`, `tcs.py`, `lombardini.py`) e la scena 3D in `<cartella>/sito.js`. `shared/js/three-siti.min.js` è three.js 0.188 (licenza MIT) ridotto ai pezzi usati, `shared/js/scene3d.js` prepara luci, misure e animazioni di pagina.

- Foto, testi e dati vengono dai siti attuali delle aziende, con i testi riscritti.
- Video da Mixkit con licenza gratuita a uso commerciale: CMC 51810, 51823, 51801; LCM 3463, 2244, 2247; T.C.S. 2236, 2252, 2238, 2241; Lombardini 2233, 3463; Mugnaini 827, 2851, 3006, 4070, 4881. Il filmato YouTube di CMC è il loro e si carica solo se richiesto.
- Da confermare con le aziende: i prezzi di noleggio di Mugnaini (listino del 2019) e la garanzia di cinque anni sull'X7.618, i materiali e gli spessori di LCM, le misure delle macchine T.C.S.

## Agriserv e Isvea (siti completi)
Siti istituzionali con tutte le pagine: `agriserv/` (15 pagine) e `isvea/` (23 pagine), entrambi con una pagina in inglese. I generatori sono in `_generatore/completi/`: `telaio.py`, `base.css` e `base.js` sono comuni ai due siti, `agriserv.py` e `isvea.py` contengono le pagine, `isvea_dati.py` le analisi, le zone di ritiro e le notizie. Rigenerare: `python3 _generatore/completi/agriserv.py` e `python3 _generatore/completi/isvea.py`.

- Movimento minimo. I filmati partono da soli e ognuno ha il pulsante per fermarlo. Sui dispositivi troppo vecchi e con il risparmio dati resta l'immagine (`shared/js/moto.js`).
- I moduli preparano un messaggio nel programma di posta di chi scrive: per l'invio diretto serve un servizio a parte.
- Testi, dati e foto dei cantieri e del laboratorio vengono dai siti attuali. I dati dei cloni di vite vengono dalle schede Tos.Co.Vit dell'Università di Pisa.
- Filmati Pexels, licenza gratuita anche per uso commerciale. Agriserv: 27110506, 32844402, 35647500, 9101576, 4706797, 5739716, 8150144. Isvea: 4061837, 13098884, 7283374, 4121894, 8940765, 8852698, 5537825, 7686963, 3119659.
- Foto Pexels, stessa licenza. Agriserv: 33261307, 36511066, 31953687, 38802691. Isvea: 928250, 7283416, 12413454, 3500006, 27695817, 14918364, 34785886, 14515698.
- Da confermare con le aziende: per Agriserv il periodo a cui si riferiscono le 800.000 barbatelle; per Isvea il numero di accreditamento (0390 L sul certificato ACCREDIA, 00347 sul sito attuale), i calendari di ritiro e le informative privacy.

## Animazioni
`shared/js/moto.js` decide per tutti i siti. Le animazioni partono da sole, anche con "riduci movimento" attivo sul dispositivo. Non c'è un pulsante per fermarle o riaccenderle. La pagina resta ferma se:
- il browser è vecchio, è attivo il risparmio dati, o computer e telefono hanno poca memoria e pochi processori;
- la pagina ha una scena 3D (`data-3d` sullo script) e manca WebGL2 o una vera scheda grafica;
- la pagina 3D, appena caricata, va sotto i 20 fotogrammi al secondo.

Nei CSS e negli script si continua a usare `prefers-reduced-motion`: `moto.js` cambia solo la risposta.

## Prima di mandarli online davvero
- Ogni pagina ha `noindex`: Google non la indicizza finché è una proposta. Toglilo quando il cliente firma e il sito va sul suo dominio.
- Il modulo contatti apre l'email del visitatore (mailto). Se vuoi che invii davvero, collega Formspree o simili.
- Stelle Google citate (aggiornate al 1/12/2026): Pistolesi 4,9 (110), Boschi 4,5, Puntillo 4,4 (13). Aggiornale prima della consegna.
- Testi da confermare col cliente: Delta T e Puntillo non avevano contenuti online, quindi i servizi sono descritti in modo generico; Brogi Italo aveva solo "riscaldamento, impianti, manutenzione, da oltre 50 anni".
- ME.NU.: il sito attuale cita l'assistenza "Tata, Fujitsu General e Remeha", ho lasciato "Tata" come scritto, verifica.

## Rigenerare
I siti sono generati da `_generatore/gen.py` con i file in `_generatore/sites/`. Modifica il file dell'azienda e lancia `python3 _generatore/gen.py .`

## Animazioni (solo ElioWatt per ora)
ElioWatt usa uno strato di animazioni opzionale: `motion=True` nel file del sito. Attiva `_generatore/motion.css`, `shared/js/motion.min.js` (Motion 14.14, motion.dev, solo `animate`/`scroll`/`inView`, circa 8 KB gzip) e `shared/js/fx.js`, che porta in JavaScript semplice alcuni componenti di KokonutUI (testo che cambia, evidenziatore, pulsanti con testo che scorre e calamita, linee animate, galleria con profondità e lightbox, indice delle sezioni). Con "riduci movimento" attivo restano solo dissolvenze. Per attivarlo su un altro sito aggiungi `motion=True` al suo file.

## Semprucci, 2C Macchine e Silla
Tre siti con impaginazione propria, generati da `_generatore/medie/<sito>.py` (i pezzi comuni sono in `comune.py`). Per rigenerarne uno: `python3 _generatore/medie/silla.py`.

- Movimento: GSAP 3.15.1 con ScrollTrigger e Lenis 1.3.32 in `shared/js/`, tutto il comportamento è in `shared/js/scena.js`. Senza JavaScript o con "riduci movimento" le pagine restano complete.
- Foto delle aziende: macchine e dati tecnici di Silla (sito e schede PDF ufficiali), macchine usate e sede di 2C Macchine, specchi, colonne, dosatore e lavabo di Semprucci. Il dumper di Silla che alza il cassone è una loro foto divisa in strati.
- Foto illustrative da Unsplash: la barra in apertura e i quattro metalli di Semprucci (la versione in ottone è una colorazione della stessa foto), il multistrato di 2C Macchine, il getto in cantiere di Silla. Video da Mixkit con licenza gratuita a uso commerciale: 2247, 771, 1457.
- Icone Solar di 480 Design (CC BY 4.0).
- Da confermare con le aziende prima della pubblicazione: i dati delle schede Silla (alcune sono del 2017) e la disponibilità delle macchine usate di 2C.

## Triax, Gori, Cosmec, T.M., Ortimini, Torneria Toscana ed Elettro.Tec.
Stesso sistema dei tre siti sopra: un generatore per sito in `_generatore/medie/` e il movimento specifico di ogni pagina in `<cartella>/sito.js`.

- Foto e dati vengono dai siti attuali delle aziende, con i testi riscritti.
- Foto illustrative da Unsplash: il tondino e l'armatura di Triax (`1745909247906-123b53b70e06`, `1768677903496-becc4be07258`). L'apertura di Ortimini è disegnata in WebGL a partire dalle foto dei loro tre getti (`img/pezzi.webp`) e dalle loro sagome (`img/forma.png`).
- Video da Mixkit con licenza gratuita a uso commerciale: Triax 4010, Gori 4319, Cosmec 39695, T.M. 2236, Ortimini 2861, Torneria Toscana 2238 e 2252, Elettro.Tec. 2244.
- Da confermare con le aziende: la norma ISO 9001 di Ortimini (sul loro sito c'è un'edizione vecchia), la partita IVA di Cosmec (non è sul sito attuale), i dati tecnici delle macchine Triax e Cosmec.

## Granital Siena, Arredomec, Manganelli, Galigani, Palazzoni, Maep, Colorificio San Gimignano, Medea, Vetrotecnica Valpesana e Diemig
Stesso sistema: un generatore per sito in `_generatore/medie/` e l'apertura interattiva in `<cartella>/sito.js`. Le parti WebGL in comune (matrici, compilazione, forme) sono in `shared/js/tre.js`.

- Ogni apertura è una scena 3D disegnata dal vivo. Senza WebGL2, senza JavaScript o con "riduci movimento" al suo posto ci sono una foto o una versione ferma, e il pulsante di contatto c'è sempre.
- Le foto vengono dai siti attuali delle aziende. Nel Colorificio la foto che il visitatore sceglie dal proprio dispositivo resta nel browser: non viene inviata.
- Video da Mixkit con licenza gratuita a uso commerciale: Granital 1709, Arredomec 2251, Manganelli 4208, Galigani 3891, Palazzoni 2234, Maep 2248, Colorificio 2296, Medea 2448, Vetrotecnica 2007, Diemig 2241.
- Da confermare con le aziende: misure e modelli delle macchine (Palazzoni, Diemig, Galigani), che vengono dai loro siti attuali.

## Roofy, Unibloc, L.G.M., Casa della Cornice ed Ecos
Solo la home, con lo stesso sistema: un generatore per sito in `_generatore/medie/` (`cornice.py` scrive `casa-della-cornice/`) e la scena 3D in `<cartella>/sito.js`. `_generatore/medie/fermo.py` contiene l'immagine che sostituisce la scena senza WebGL, senza JavaScript o su un dispositivo troppo vecchio.

- Foto e dati di Roofy, Unibloc e L.G.M. vengono dai loro siti attuali, con i testi riscritti. Le foto di Casa della Cornice erano troppo piccole: quelle d'ambiente sono di Pexels (16641359, 11643074, 16746357, 5137775). Il sito di Ecos è "in costruzione": testi da fonti pubbliche, foto di Pexels (3806781, 6546299, 2967770).
- Video da Mixkit con licenza gratuita a uso commerciale: Roofy 2716, L.G.M. 4149 e 2861, Casa della Cornice 39690, 772, 39689, 39694. Video da Pexels: Roofy 3196563, Unibloc 15920905 e 5526255, Ecos 3192259, 3195440, 5598972.
- Da confermare con le aziende: la resistenza al vento di Roofy (275 km/h nelle domande frequenti, 280 nella scheda), la superficie coperta di L.G.M. (il loro sito dà due valori, la pagina usa solo i 20.000 m² totali), i dati di Ecos (superficie e capacità dell'impianto, autorizzazioni), presi da documenti pubblici.

## 2B Ortofrutta e C.A.V. Autotrasporti
Siti istituzionali completi, con una cartella per pagina: `2b-ortofrutta/` (9 pagine) e `cav-autotrasporti/` (10 pagine). I generatori sono `duebi.py` e `cav.py` in `_generatore/istituzionali/`, con la parte comune in `pezzi_2b_cav.py` e le sagome delle regioni in `regioni.json`. Per rigenerare: `python3 _generatore/istituzionali/duebi.py` e `python3 _generatore/istituzionali/cav.py`. Foto e video si mettono a mano in `img/` e `video/`: accanto a ogni file grande la versione `-m` serve ai telefoni.

- Foto e dati vengono dai siti attuali (www.2bsrl.org, 2bsrl.com, www.cavtrasporti.it), con i testi riscritti. Le foto dei prodotti 2B sono immagini d'archivio già presenti sul loro sito: prima della consegna l'azienda deve confermare di averne la licenza.
- Video da Pexels, licenza gratuita anche a uso commerciale. Non mostrano le due aziende. 2B: 10179855, 8675102, 8633311, 36730014, 28511337, 7655575, 4252301. C.A.V.: 12785235, 6685042, 35881634, 7614403, 7205517, 7183495.
- Mappa d'Italia: forme delle regioni da @svg-maps/italy, licenza CC BY 4.0, citata nella pagina privacy.
- I moduli preparano un'email nel programma di posta del visitatore e offrono il testo da copiare: non inviano niente. Nella richiesta di 2B prodotti e quantità restano nel browser di chi scrive.
- `BASE_WEB` in `pezzi_2b_cav.py` è l'indirizzo dell'immagine che appare quando si condivide un link: va cambiato quando il sito passa sul dominio del cliente.
- Da confermare con 2B: alcuni mesi del catalogo (verza a maggio, carducci a giugno e luglio), gli orari, le certificazioni (il sito attuale dice "prodotti certificati" senza indicarne nessuna).
- Da confermare con C.A.V.: 60 mezzi e 50 associati sono i numeri del loro sito, La Nazione nel 2022 parlava di 40 mezzi pesanti e 55 persone. La foto del bilico è piccola e va rifatta. I nomi e i cellulari degli autotrasportatori di zona, pubblici sul sito attuale, qui non sono riportati.

## Interglass e CoMETA
Siti istituzionali completi, con una cartella per pagina: `interglass/` (61 pagine) e `cometa/` (92 pagine). I generatori sono `interglass.py` e `cometa.py` in `_generatore/istituzionali/`, con i dati in `interglass_dati.py` e `cometa_dati.py` e i pezzi comuni in `pezzi_interglass_cometa.py`. Per rigenerare: `python3 _generatore/istituzionali/interglass.py` e `python3 _generatore/istituzionali/cometa.py`. Menu, video e moduli stanno in `shared/js/istituzionale.js`, le funzioni proprie in `<cartella>/sito.js`.

- Interglass: catalogo con filtri e confronto in scala, 35 schede modello, configuratore del fiasco impagliato, lista campioni, calcolo del peso del vetro. Foto, misure e pesi vengono da itglass.it. Le foto del catalogo sono piccole: servono gli originali.
- CoMETA: 35 schede prodotto con pianta in scala disegnata sulle misure pubblicate, colori con foto reali, confronto tra modelli, scelta guidata, ricerca interna (`cometa/indice.json`, rigenerato con il sito), guida alle classi di sicurezza, 7 realizzazioni. Foto e dati vengono da cometaspa.com. Le foto di Riad non sono state usate perché mostrano la sede di un ministero.
- Video, licenza gratuita anche a uso commerciale. Non mostrano le due aziende. Interglass: Pexels 26925477, 27110508, 38806067, 14527415, Mixkit 52407, 51562. CoMETA: Pexels 38779100, 7140928, 40849292, 5354706, 31011799, Mixkit 4642.
- I moduli preparano un'email nel programma di posta del visitatore: non inviano e non salvano niente.
- Da confermare con Interglass: il secondo numero 0577 979497 (non usato), l'altezza della Marasca da 75 cl (sul sito attuale c'è "2768mm"), l'altezza della birra Vicky, le altezze dei 50 cl Futura e Iris, colori della paglia e tipi di corda del configuratore.
- Da confermare con CoMETA: il numero dell'assistenza (il sito attuale riporta sia 055 8070332 sia 895 898 9550, qui c'è il primo), la portata del CoS112 (due valori diversi, non riportata), le posizioni aperte, le informative privacy e 231 ufficiali. La decisione può dipendere dal gruppo FAAC.

## Orsi Cornici e F.L.M Tech
Siti istituzionali completi in italiano e inglese: `orsi-cornici/` (11 pagine per lingua) e `flm-tech/` (20 pagine per lingua). I generatori sono `orsi.py` e `flm.py` in `_generatore/istituzionali/`. Comandi, fonti, codici di foto e video e dati da confermare con le aziende sono in `_generatore/istituzionali/orsi-flm.md`.

## ATIS e Crocetti
Siti istituzionali completi: `atis/` (27 pagine) e `crocetti/` (36 pagine). I generatori sono `atis.py` e `crocetti.py` in `_generatore/completi/`, sopra gli stessi `telaio.py`, `base.css` e `base.js` di Agriserv e Isvea. Il registro dei lavori Crocetti sta in `crocetti_dati.py`. Fonti, codici dei filmati e dati da confermare con le aziende: `_generatore/completi/atis-crocetti.md`.

## Italnoleggi e Frameco
Siti istituzionali completi, con una cartella per pagina. I generatori sono in `_generatore/istituzionali/`: `italnoleggi.py` (pagine di servizio in `italnoleggi_pagine.py`, testi e regole in `italnoleggi_dati.py`, 442 macchine in `italnoleggi_macchine.json`) e `frameco.py` (italiano e inglese). I pezzi comuni sono in `pezzi_italnoleggi_frameco.py`, sopra a quelli di Interglass e CoMETA. Per rigenerare: `python3 _generatore/istituzionali/italnoleggi.py` e `python3 _generatore/istituzionali/frameco.py`.

- Italnoleggi: ricerca e filtri sul catalogo, percorsi per tipo di lavoro, scheda con la posizione della macchina nella sua gamma, confronto, lista cantiere (una richiesta per più macchine), guida al patentino. `italnoleggi/indice.json` alimenta suggerimenti e confronto e viene rigenerato con il sito. Dati, testi e foto delle macchine vengono da italnoleggi.com.
- Frameco: linea di lavorazione animata, scheda finitura (l'asta è disegnata nel browser), calcolo dei metri con il taglio sulle barre, richiesta campioni. Foto dello stabilimento e quattro filmati vengono da frameco.it.
- `shared/js/istituzionale.js` ora ha anche i testi in inglese, usati quando la pagina ha `lang="en"`.
- Video Pexels, licenza gratuita anche a uso commerciale. Italnoleggi: 5407524, 12007917, 6565442, 4334561, 18393428, 4291727, 7564883, 5637834, 8078745. Frameco: 4067800, 7493832, 13691891. Scartati per marchi concorrenti visibili: 6079421, 13438918, 12935502.
- Da confermare con Italnoleggi: ruoli per marchio (concessionario o distributore), macchine a noleggio oltre alle 29 indicate, peso di 37 modelli, durata dei corsi (Accordo Stato-Regioni del 17 aprile 2025), dealer.
- Da confermare con Frameco: la partita IVA (sul sito attuale c'è 06470100483, che non supera il controllo; nei registri risulta 06470200483, usata qui), il periodo a cui si riferiscono i 100.000 metri, le finiture di esempio, l'ordine delle fasi. Le foto originali sono piccole (800 px): servono quelle grandi.

## Pellenc Italia e New Service
Siti istituzionali completi: `pellenc-italia/` (48 pagine) e `new-service/` (19 pagine). I generatori sono `pellenc.py` e `newservice.py` in `_generatore/completi/`, sopra gli stessi `telaio.py`, `base.css` e `base.js`. Fonti, codici dei filmati e dati da confermare con le aziende: `_generatore/completi/pellenc-newservice.md`.
