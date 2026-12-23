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
