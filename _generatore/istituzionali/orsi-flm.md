# Orsi Cornici e F.L.M Tech: fonti e dati da confermare

Due siti completi a più pagine, in italiano e inglese: `orsi-cornici/` (22 pagine) e `flm-tech/` (40 pagine).

```
python3 orsi.py            # pagine, stile.css, sito.js, cornice.js
node disegni.cjs           # solo se cambiano sezioni o finiture: ridisegna le immagini delle cornici
python3 flm.py
```

- `base.py`: indirizzi, immagini, video, testa della pagina. `comune.css` e `comune.js`: menu, video, moduli. Servono solo a questi due siti.
- I testi sono coppie `t(italiano, inglese)` dentro `orsi.py` e `flm.py`; i dati delle macchine sono in `macchine.py`, le sezioni delle aste in `profili.py`.
- `stile.css` e `sito.js` nelle cartelle dei siti sono generati: si modificano qui.
- I video partono da soli; restano fermi solo dove `shared/js/moto.js` trova un browser o un dispositivo troppo vecchio.
- Le immagini `p-*`, `f-*` e `esempi` hanno anche la versione `-m` da 640 px (900 per `esempi`): dopo `disegni.cjs` vanno rifatte. Con dei nomi (`node disegni.cjs ulivo`) ridisegna solo quelle finiture e ne scrive anche la versione `-m`.

## Da confermare con le aziende

Orsi Cornici
- Il sito attuale è vuoto: testi scritti da zero, dati da registri pubblici (fondazione 1998, sede, telefono, partita IVA).
- Email, marchio, catalogo, codici e misure reali: mancano. Le otto sezioni e le dodici finiture sono famiglie generiche.
- I piallacci di ulivo, mogano e pioppo vengono dalla recensione di un ex dipendente su Indeed: da confermare se si fanno ancora.
- Porti di Livorno, La Spezia e Genova da dati doganali; capitale sociale di 46.800 € da ufficiocamerale.it.
- Frameco S.r.l. (cartella `frameco/`) è un'altra società. Finché il legame non è confermato, qui non si usa materiale suo.
- Stati Uniti e Canada vengono da dati doganali pubblici.
- Senza email il modulo prepara un testo da copiare o leggere al telefono.

F.L.M Tech
- Dati tecnici da flmtech.it, uguali a quelli di fagima.com per le stesse macchine.
- Derby 300/400/600: il sito attuale indica corse X di 2000/3000/4000 mm, da controllare.
- Derby EX9 non ha una foto propria: si usa quella della Derby.
- "Dal 1973", ISO 9001 e il progetto Additive 4.0 sono di Fagima S.p.A. e qui non compaiono.
- Le opzioni della gamma Jazz vengono da una brochure del 2020.
- Le foto delle macchine sono larghe al massimo 1200 px: servono gli originali.

## Foto e video di repertorio (Pexels, licenza gratuita)

- Orsi, video: 7986423, 7986431, 35110856, 7830311, 5972658, 7829492.
- Orsi, foto: 10322820, 12961119, 8066151, 14471016, 5978671, 5978739, 24862696, 24862697, 36106116, 11369621, 8792986, 13130038, 952590, 12278568, 12278569, 5644711, 30891353, 35653734, 7244319, 16614532, 26616631.
- F.L.M, video: 8926577, 36591394, 31751327, 4941355, 9033891.
- F.L.M, foto: 10406128, 8865189, 8956313, 46973, 28752153, 33917387, 25285744, 7565159, 8865187.
