"""Catalogo Interglass, dalle schede del sito attuale (estratto della gamma)."""
import re, unicodedata

COLORI = {  # nome, tinta della barra, descrizione
    'bianco': ('Bianco', '#DCE9E6', 'Vetro incolore. Mostra il prodotto così com\'è: distillati, renane, acqua.'),
    'mezzobianco': ('Mezzo bianco', '#CBDCC9', 'Quasi incolore, con una lieve nota verde. È la tinta più frequente a catalogo ed è quella dei fiaschi.'),
    'fogliaoro': ('Foglia oro', '#A99A3C', 'Giallo dorato, caldo. Scelto per bordolesi e borgognotte.'),
    'olive': ('Olive', '#7C7A2C', 'Verde oliva chiaro, disponibile sulla Bordolese Evolution.'),
    'verde': ('Verde', '#2F8F4E', 'Verde brillante, classico per acqua, spumante, birra e olio.'),
    'verdeuvag': ('Verde uvag', '#59691F', 'Verde scuro con filtro ai raggi ultravioletti: è fra le più usate per vino e spumante.'),
    'verdeantico': ('Verde antico', '#3E3D16', 'Verde bruno molto profondo, quasi nero in controluce.'),
    'fogliamorta': ('Foglia morta', '#6B5320', 'Bruno dorato, il colore delle foglie d\'autunno. Lo trovi spesso nei formati grandi.'),
    'rossobruno': ('Rosso bruno', '#8A4413', 'L\'ambra della birra. È presente anche su bordolesi e borgognotte.'),
}

# indice foto, nome, famiglia, cl, altezza mm, peso g, colori
R = """0|Aceto Balsamico|Aceto|50|268|330|mezzobianco,verdeuvag
1|Aceto GV|Aceto|100|276|375|bianco,mezzobianco
2|Acqua Var|Acqua|50|256|285|mezzobianco,verde
3|Borgognotta Alta|Borgognotte|75|310|550|fogliaoro,mezzobianco,rossobruno,verdeuvag
4|Bordolese Antica|Bordolesi|75|301|600|mezzobianco,rossobruno,verdeuvag
5|Spumante Asti|Spumanti|75|294|700|verde,verdeuvag
6|Birra Med|Birra|66|256|320|verde,verdeuvag
7|Birra Standard|Birra|33|159|135|rossobruno
8|Birra Standard|Birra|66|222|260|rossobruno,verde
9|Birra Vicky|Birra|33|0|220|rossobruno,verde
10|Bordolese Ecovà|Bordolesi|75|293|360|mezzobianco,verdeantico
11|Renana Bregance|Renane|70|370|537|bianco
12|Bordolese Castello|Bordolesi|75|319|500|mezzobianco,verdeuvag
13|Olio Cesena|Olio|25|219|235|mezzobianco,verdeuvag
14|Bordolese Classica|Bordolesi|150|346|675|mezzobianco,verdeuvag
15|Spumante Collio|Spumanti|75|293|720|verdeuvag
16|Bordolese Conica|Bordolesi|50|290|500|verdeantico
17|Bordolese Deco|Bordolesi|75|301|500|fogliaoro,mezzobianco,rossobruno,verdeuvag
18|Dorica|Olio|50|278|400|verdeantico
19|Bordolese Eltie|Bordolesi|75|326|600|mezzobianco,verdeuvag
20|Bordolese Euro G|Bordolesi|75|317|550|mezzobianco,verdeuvag
21|Bordolese Europea|Bordolesi|75|316|600|fogliaoro,mezzobianco,verdeuvag
22|Bordolese Evolution|Bordolesi|75|301|440|olive
23|Spumante Extral|Spumanti|75|294|550|verdeuvag
24|Fiasco impagliato|Fiaschi|50|218|350|mezzobianco
25|Fiasco impagliato|Fiaschi|75|240|400|mezzobianco
26|Fiasco impagliato|Fiaschi|100|255|430|mezzobianco
27|Fiasco impagliato|Fiaschi|150|284|550|mezzobianco
28|Fiasco impagliato|Fiaschi|200|317|720|mezzobianco
29|Spumante Flute|Spumanti|75|310|800|verdeuvag
30|Bordolese Francese|Bordolesi|500|468|2950|fogliamorta,verdeantico
31|Bordolese Francese|Bordolesi|300|373|1750|verdeantico
32|Bordolese Doppiolitro Frascati|Bordolesi|200|350|710|mezzobianco
33|Futura Barbara|Distillati|50|353|600|bianco
34|Futura Barbara|Distillati|70|350|600|bianco,verdeantico
35|Bordolese Golia|Bordolesi|150|343|900|fogliamorta,verdeantico
36|Bordolese Golia|Bordolesi|75|314|750|bianco,fogliamorta,verdeantico
37|Bordolese Interglass|Bordolesi|100|327|525|bianco
38|Iris|Distillati|50|353|750|bianco,fogliamorta
39|Iris|Distillati|70|350|750|bianco,fogliamorta
40|Bordolese Italiana|Bordolesi|500|532|2950|fogliamorta,verdeantico
41|Bordolese Italiana|Bordolesi|300|455|1750|bianco,fogliamorta,verdeantico
42|Marasca|Olio|50|262|350|bianco,fogliamorta,mezzobianco,verde,verdeantico
43|Marasca|Olio|25|195|225|bianco,mezzobianco,verde,verdeantico
44|Marasca|Olio|75|0|500|bianco,fogliamorta,mezzobianco,verde,verdeantico,verdeuvag
45|Marasca|Olio|100|300|605|fogliamorta,mezzobianco,verdeantico
46|Spumante Mirage|Spumanti|75|303|725|verdeuvag
47|Spumante Mirage Light|Spumanti|75|300|625|verdeuvag"""
# altezze da confermare: Birra Vicky non la riporta, Marasca 75 cl ha un refuso ("2768 mm")

USI = {
    'vino': ('Vino', ('Bordolesi', 'Borgognotte', 'Renane', 'Fiaschi')),
    'olio-aceto': ('Olio e aceto', ('Olio', 'Aceto')),
    'spumante': ('Spumante', ('Spumanti',)),
    'birra': ('Birra', ('Birra',)),
    'distillati': ('Distillati', ('Distillati',)),
    'acqua': ('Acqua e alimentare', ('Acqua',)),
}


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def cl(n):
    return f'{n // 100} litri' if n >= 200 else ('1 litro' if n == 100 else ('1,5 litri' if n == 150 else f'{n} cl'))


FORMATI = []
for riga in R.split('\n'):
    i, nome, fam, c, h, p, col = riga.split('|')
    FORMATI.append(dict(i=int(i), nome=nome, slug=slug(nome), fam=fam, cl=int(c), h=int(h), g=int(p), col=col.split(','),
                        uso=next(u for u, (_, ff) in USI.items() if fam in ff)))
MODELLI = {}
for f in FORMATI:
    MODELLI.setdefault(f['slug'], []).append(f)
for m in MODELLI.values():
    m.sort(key=lambda f: f['cl'])
