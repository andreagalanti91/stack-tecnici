"""Disegno del versante in sezione: terreno smosso, dreni, muri, filari, lago. Numeri = servizi."""
import random, math
def versante(u):
    random.seed(7)
    # profilo del terreno: (x, y) da monte a valle, con due terrazze sostenute da muri
    P = [(0,150),(190,150),(250,196),(470,226),(470,290),(790,312),(790,378),(1040,402),(1120,440),(1200,486),(1330,486),(1400,440)]
    def y(x):
        for (a,b),(c,d) in zip(P,P[1:]):
            if a <= x <= c and c > a: return b+(d-b)*(x-a)/(c-a)
        return 440
    o = []
    linea = ' '.join(f'{a},{b}' for a,b in P)
    o.append(f'<path d="M0 640V150L{linea.replace(" "," L")}V640Z" fill="#8d6a49"/>')
    # sassi nella roccia
    for _ in range(95):
        x = random.uniform(10,1390); yy = random.uniform(y(x)+95, 632); r = random.uniform(7,24)
        p = ' '.join(f'{x+math.cos(k*math.tau/9)*r*random.uniform(1.1,1.5):.0f},{yy+math.sin(k*math.tau/9)*r*random.uniform(.6,.85):.0f}' for k in range(9))
        o.append(f'<polygon points="{p}" fill="{(cc := random.choice(["#a2805d","#7d5c3e","#b39371"]))}" stroke="{cc}" stroke-width="6" stroke-linejoin="round"/>')
    # terreno smosso dallo scasso, sotto le terrazze
    for a,b in ((250,470),(470,790),(790,1040)):
        ya, yb = y(a+1), y(b-1)
        o.append(f'<path d="M{a} {ya:.0f}L{b} {yb:.0f}V{yb+84:.0f}L{a} {ya+84:.0f}Z" fill="#c39a6a"/>')
        for k in range(int((b-a)/26)):
            x = a+14+k*26; t = ya+(yb-ya)*(x-a)/(b-a)
            o.append(f'<path d="M{x} {t+20:.0f}q9 26 -4 52" stroke="#a87f50" stroke-width="3" fill="none"/>')
    # cotico d'erba
    for (a,b),(c,d) in zip(P,P[1:]):
        if c > a and not (1200 <= a < 1330): o.append(f'<path d="M{a} {b}L{c} {d}" stroke="{"#d9d2c4" if a==0 else "#5f8a4e"}" stroke-width="{10 if a==0 else 7}"/>')
    # lago
    o.append('<path d="M1130 446H1392L1330 490H1200Z" fill="#6fa3b5"/><path d="M1130 446H1392" stroke="#d6e8ec" stroke-width="3"/>')
    # muri a secco e dreno con ghiaia
    for x,a,b in ((470,226,290),(790,312,378)):
        r = 0
        for yy in range(int(a)-2, int(b)+20, 14):
            sc = 0 if r % 2 else -6; r += 1
            for k in range(2): o.append(f'<rect x="{x-20+k*19+sc}" y="{yy}" width="18" height="12.5" rx="3" fill="{random.choice(["#e6dcc5","#d8cbb0","#efe7d4"])}"/>')
        for _ in range(30): o.append(f'<circle cx="{x-44+random.uniform(-17,17):.0f}" cy="{b+34+random.uniform(-17,17):.0f}" r="{random.uniform(3,5.5):.1f}" fill="#e9e1cf"/>')
        o.append(f'<circle cx="{x-44}" cy="{b+34}" r="9" fill="#1b3527" stroke="#fff" stroke-width="3"/>')
    o.append('<path d="M435 326C560 420 640 420 755 414S1020 520 1186 474" fill="none" stroke="#fff" stroke-width="3.5" stroke-dasharray="3 11" stroke-linecap="round"/>')
    # irrigazione dal lago ai filari
    o.append('<path d="M1160 452C1110 420 1060 392 1020 384L812 366V300L500 279V222L300 194" fill="none" stroke="#2f7f9b" stroke-width="4" stroke-linejoin="round"/>')
    # filari
    def filare(a, b, giovane=False):
        n = round((b-a)/46); passo = (b-a)/n; cima = []
        for k in range(n+1):
            x = a+k*passo; t = y(x); alt = 74
            o.append(f'<path d="M{x:.0f} {t:.0f}V{t-alt:.0f}" stroke="#6b4b30" stroke-width="5"/>'); cima.append((x,t))
        for dy in (26,46,68): o.append('<path d="M'+' L'.join(f'{x:.0f} {t-dy:.0f}' for x,t in cima)+'" stroke="#9aa39b" stroke-width="1.6" fill="none"/>')
        for k in range(n*2):
            x = a+passo*(k+.5)/2; t = y(x)
            o.append(f'<path d="M{x:.0f} {t:.0f}q3 -12 0 -{16 if giovane else 28}" stroke="#4a3423" stroke-width="{3 if giovane else 5}" fill="none"/>')
            for _ in range(3 if giovane else 9):
                r = random.uniform(5,7) if giovane else random.uniform(8,13)
                o.append(f'<ellipse cx="{x+random.uniform(-10,10)*(.5 if giovane else 1.2):.0f}" cy="{t-(18 if giovane else 46)+random.uniform(-9,9)*(.6 if giovane else 1.9):.0f}" rx="{r:.0f}" ry="{r*.8:.0f}" fill="{random.choice(["#4f8a3f","#6aa352","#3d7434","#7db565"])}"/>')
    filare(275,440); filare(505,760); filare(825,1015,True)
    # strada, recinzione e cipressi a monte
    for x in (14,62,110,158): o.append(f'<path d="M{x} 146V104" stroke="#6b4b30" stroke-width="5"/>')
    o.append('<path d="M0 116H176M0 130H176" stroke="#6b4b30" stroke-width="4"/>')
    for x,hh in ((206,120),(232,96)): o.append(f'<path d="M{x} {y(x)+4:.0f}c-17 -28 -13 -{hh*.62:.0f} 0 -{hh}c13 {hh*.38:.0f} 17 {hh-28:.0f} 0 {hh}z" fill="#2c5638"/>')
    seg = [(1,452,300+66,'terreno/','Sistemazioni e bonifica'),(2,620,372,'scasso/','Preparazione del terreno'),(3,920,330,'vivaio/','Vivaio'),(4,632,200,'impianti/','Impianti'),(5,1262,424,'acqua/','Laghi e irrigazione'),(6,92,72,'opere/','Strade, recinzioni e opere')]
    m = ''.join(f'<a href="{u(p)}" data-n="{n}" aria-label="{n}. {t}"><circle cx="{x}" cy="{yy}" r="22" fill="#12241a" stroke="#fff" stroke-width="3"/><text x="{x}" y="{yy+7}" text-anchor="middle" font-size="21" font-weight="700" fill="#fff">{n}</text></a>' for n,x,yy,p,t in seg)
    return f'<svg viewBox="0 40 1400 600" role="group" aria-label="Versante in sezione con i lavori di Agriserv">{"".join(o)}{m}</svg>'
