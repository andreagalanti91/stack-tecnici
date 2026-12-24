"""Pezzi comuni di Italnoleggi e Frameco: la pagina con lingua, immagine social e versione nell'altra lingua."""
from pezzi_interglass_cometa import *

LIVE = 'https://andreagalanti91.github.io/stack-tecnici/'


class SitoLingue(Sito):
    social = 'img/social.jpg'

    def pagina(self, percorso, titolo, descrizione, corpo, attiva='', ld=None, classe='', lingua='it', altra=None, prima=''):
        """altra: (lingua, percorso) della stessa pagina nell'altra lingua. prima: contenuto da mettere in <head>, come il precarico della foto."""
        su = '../' * percorso.count('/') or './'
        icona = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='10' fill='{self.tema}'/>{self.sigla}</svg>"
        dati = [dict({'@context': 'https://schema.org'}, **self.org)] if percorso in ('', 'en/') else []
        if '<nav class="briciole"' in corpo:
            voci = re.search(r'<nav class="briciole".*?</nav>', corpo, re.S).group(0)
            dati.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'name': html.unescape(n)} for i, n in enumerate(re.findall(r'<li[^>]*>(?:<a[^>]*>)?([^<]+)', voci))]})
        dati += [dict({'@context': 'https://schema.org'}, **x) for x in ld or []]
        lds = '\n'.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + '</script>' for x in dati)
        lingue = ''.join(f'\n<link rel="alternate" hreflang="{l}" href="{LIVE}{self.cartella}/{p}">' for l, p in ((lingua, percorso), altra)) if altra else ''
        salta = {'it': 'Vai al contenuto', 'en': 'Skip to content'}[lingua]
        self.lingua, self.altra = lingua, altra
        t = f"""<!doctype html>
<html lang="{lingua}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descrizione)}">
<meta property="og:title" content="{e(titolo)}">
<meta property="og:description" content="{e(descrizione)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{LIVE}{self.cartella}/{self.social}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ffffff">
<meta name="format-detection" content="telephone=no">{lingue}
<link rel="icon" href="data:image/svg+xml,{quote(icona)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{self.font}&display=swap">
<link rel="stylesheet" href="@/stile.css">
{prima}{lds}
<script src="@/../shared/js/moto.js"></script>
<script src="@/../shared/js/istituzionale.js" defer></script>
<script src="@/sito.js" defer></script>
</head>
<body class="{classe}" data-sito="{self.cartella}" data-radice="@/">
<a class="salta" href="#contenuto">{salta}</a>
{self.testata(attiva)}
<main id="contenuto">
{corpo}
</main>
{self.piede()}
</body>
</html>
"""
        t = apostrofi(t.replace('@/', su))
        d = os.path.join(self.out, percorso)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(t)
        self.pagine.append((percorso, titolo))


_campo = campo


def campo(nome, etichetta, *a, **k):
    """Come il campo comune, ma senza la scritta "facoltativo" sulle scelte a tendina, che hanno già un valore."""
    r = _campo(nome, etichetta, *a, **k)
    return r.replace(' <span class="fac">facoltativo</span>', '') if '<select' in r else r
