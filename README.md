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

`shared/` contiene video (Mixkit, solo clip con "Mixkit Stock Video Free License", valida per uso commerciale: la "Restricted License" è solo per uso personale, quindi va controllata la pagina di ogni clip) e foto stock (Unsplash) usati da più siti. Le foto in `<cartella>/img/` vengono dai siti attuali delle aziende.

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
