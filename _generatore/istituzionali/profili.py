"""Sezioni delle aste usate nel sito Orsi Cornici e Frameco: geometrie di base, non codici di catalogo.

Ogni sezione è una funzione altezza z(x) in millimetri, da x=0 (bordo esterno) a x=larghezza (luce interna).
Da qui nascono i disegni della pagina Profili e la cornice disegnata nel compositore.
"""
from math import cos, pi, sin, sqrt

BATTUTA = (7, 10)  # larghezza e altezza della battuta


def arco(x, a, b):
    """0→1→0 a semicerchio tra a e b."""
    u = (x - a) / (b - a)
    return sqrt(max(0, 1 - (2 * u - 1) ** 2)) if 0 <= u <= 1 else 0


def liscio(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


def smussa(z, x, w, r):
    """Spigoli appena arrotondati."""
    for d in (x, w - x):
        if d < r:
            z -= r - sqrt(max(0, r * r - (r - d) ** 2))
    return z


def piatto(x): return smussa(20, x, 26, 1.4)
def bisello(x): return smussa(32 if x < 7 else 32 - 18 * (x - 7) / 33, x, 40, 1)
def gola(x):
    if x < 6: return 31 + 2.5 * arco(x, 0, 6)
    if x > 41: return 13 + 3 * arco(x, 41, 46)
    u = (x - 6) / 35
    return 31 - 18 * sin(u * pi / 2) ** .8 if u < 1 else 13
def toro(x): return 11 + 15 * arco(x, -.6, 32.6)
def rovescio(x):
    if x > 40: return 34 + 1.5 * arco(x, 40, 46)
    return 9 + 25 * sin(x / 40 * pi / 2)
def cassetta(x):
    z = 17
    if x < 13: z = 20 + 9 * arco(x, 0, 9) if x < 9 else 20 - 3 * liscio((x - 9) / 4)
    if x > 48: z = 17 + 3 * liscio((x - 48) / 3) + 4.5 * arco(x, 51, 60)
    return z
def gradini(x):
    z = 33
    for a in (12, 23, 34): z -= 6.2 * liscio((x - a) / .9)
    return smussa(z, x, 44, .8)
def classica(x):
    if x < 7: return 25 + 4 * sin(x / 7 * pi / 2)
    if x < 24: return 29 + 9 * arco(x, 7, 24)
    if x < 27: return 29
    if x < 56:
        u = (x - 27) / 29
        return 29 - 13 * (u - sin(2 * pi * u) / (2 * pi) * .75)
    if x < 60: return 16
    return 14 + 5 * arco(x, 60, 68)


#        chiave      funzione   larg  nome                         altezza esterna usata nei disegni
PROFILI = {
    'piatto': (piatto, 26, ('Piatto', 'Flat')),
    'bisello': (bisello, 40, ('Bisello', 'Bevel')),
    'gola': (gola, 46, ('Gola', 'Scoop')),
    'toro': (toro, 32, ('Toro', 'Half round')),
    'rovescio': (rovescio, 46, ('Rovescio', 'Reverse')),
    'gradini': (gradini, 44, ('Gradini', 'Stepped')),
    'cassetta': (cassetta, 60, ('Cassetta', 'Cassetta')),
    'classica': (classica, 68, ('Classica', 'Ogee')),
}

# finitura: colore (c), colore che riaffiora se spazzolata (s), lucentezza 0-1, vena del legno 0-1, ondulazione della vena (o, di base 5), metallo, colore del fregio (solo parti piane)
FINITURE = {
    'rovere': dict(nome=('Rovere naturale', 'Natural oak'), c='#c69c6d', s='#8a6238', l=.12, v=1),
    'noce': dict(nome=('Tinto noce', 'Walnut stain'), c='#6d452c', s='#a06a42', l=.2, v=.9),
    'ulivo': dict(nome=('Piallaccio di ulivo', 'Olive veneer'), c='#ae8850', s='#6b4c25', l=.22, v=1.9, o=26),
    'mogano': dict(nome=('Piallaccio di mogano', 'Mahogany veneer'), c='#70392a', s='#4c1c10', l=.3, v=.8),
    'pioppo': dict(nome=('Piallaccio di pioppo', 'Poplar veneer'), c='#dcc9a6', s='#a98a5c', l=.12, v=.55),
    'nero': dict(nome=('Laccato nero', 'Black lacquer'), c='#1d1e1f', s='#80766a', l=.75, v=0),
    'gesso': dict(nome=('Laccato gesso', 'Gesso white'), c='#efece4', s='#a98f63', l=.08, v=.05),
    'verde': dict(nome=('Laccato verde', 'Green lacquer'), c='#23483c', s='#b9ab7c', l=.3, v=0),
    'salvia': dict(nome=('Laccato salvia', 'Sage lacquer'), c='#7f8f79', s='#d9d3c0', l=.2, v=.05),
    'blu': dict(nome=('Blu notte', 'Midnight blue'), c='#22324a', s='#9aa7b5', l=.3, v=0),
    'cenere': dict(nome=('Grigio cenere', 'Ash grey'), c='#9b9992', s='#5e5a53', l=.12, v=.25),
    'bolo': dict(nome=('Bolo rosso', 'Red bole'), c='#8e2f23', s='#d0a870', l=.15, v=.15),
    'oro': dict(nome=('Foglia oro', 'Gold leaf'), c='#c99a3c', s='#7a2f20', l=.9, v=0, m=1),
    'argento': dict(nome=('Foglia argento', 'Silver leaf'), c='#b9bab6', s='#5f5850', l=.9, v=0, m=1),
    'verdeoro': dict(nome=('Verde e oro', 'Green and gold'), c='#c99a3c', s='#7a2f20', l=.9, v=0, m=1, f='#1b3a30'),
}


EFFETTI = {'liscia': ('Liscia', 'Smooth'), 'spazzolata': ('Spazzolata', 'Brushed'), 'lucida': ('Lucida', 'Glossy'), 'vena': ('Vena a vista', 'Visible grain')}
FILI = {'no': ('Senza filo', 'No sight edge'), 'oro': ('Filo oro', 'Gold edge'), 'argento': ('Filo argento', 'Silver edge'), 'nero': ('Filo nero', 'Black edge')}


def punti(k, n=None):
    f, w, _ = PROFILI[k]
    n = n or w * 3
    return [round(f(w * i / n), 2) for i in range(n + 1)]


def sezione(k, scala=1):
    """Tracciato SVG della sezione: esterno a sinistra, luce a destra, y verso il basso con il piano a 0."""
    f, w, _ = PROFILI[k]
    z = punti(k)
    n = len(z) - 1
    bw, bh = BATTUTA
    p = [(0, 0)] + [(w * i / n, -z[i]) for i in range(n + 1)] + [(w, -bh), (w - bw, -bh), (w - bw, 0)]
    return 'M' + 'L'.join(f'{x * scala:.2f} {y * scala:.2f}' for x, y in p) + 'Z'


def altezza(k):
    return max(punti(k))
