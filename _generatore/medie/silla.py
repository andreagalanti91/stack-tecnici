"""Silla: betoniere, autobetoniere e dumper. Pagine in italiano e in inglese.
Direzione: grigio cemento e il rosso delle macchine. Le macchine poggiano tutte sullo stesso suolo.
Momento forte: nell'apertura il dumper alza davvero il cassone (foto della scheda tecnica divisa in strati)."""
from comune import *

CSS = """
:root{--bg:#e2e5e6;--ground:#c6cccf;--ink:#23292d;--soft:#4c565c;--red:#c4161f;--iron:#2f5272;--focus:#1c5fa8;--err:#a3120f;--gut:clamp(18px,3.6vw,60px);--max:1440px;--font:"Archivo",system-ui,sans-serif}
h1,h2,h3{font-stretch:118%;font-weight:700;letter-spacing:-.025em}
h2{font-size:clamp(32px,4.4vw,68px)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;background:var(--red);color:#fff;font-weight:600;text-decoration:none;border-radius:6px;transition:transform .16s cubic-bezier(.2,.8,.2,1),background-color .16s}
.btn:active{transform:scale(.97)}
@media (hover:hover) and (pointer:fine){.btn:hover{background:#a30f17}.nav nav a:hover,footer a:hover{color:var(--red)}footer a:hover{color:#fff}}
.nav{position:fixed;top:12px;left:var(--gut);right:var(--gut);z-index:50;display:flex;align-items:center;gap:28px;height:64px;padding:0 9px 0 20px;background:rgba(255,255,255,.84);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border-radius:12px}
.nav .logo{margin-right:auto}.nav .logo img{width:176px}
.nav nav{display:flex;gap:26px}.nav nav a,.nav .lang{text-decoration:none;font-weight:500}
.nav .btn{min-height:46px;padding:0 20px}
.lang{padding:10px 4px}
.burger{width:46px;height:46px;place-items:center}
#menu{background:var(--red);color:#fff;padding:110px var(--gut) 40px}
#menu a{display:block;font-stretch:118%;font-weight:700;font-size:32px;text-decoration:none;padding:10px 0}
.hero{position:relative;min-height:max(100svh,700px);overflow:hidden;background:linear-gradient(var(--bg) calc(100% - 15vh),var(--ground) calc(100% - 15vh))}
.hero .txt{position:relative;z-index:1;padding:clamp(110px,17vh,190px) 0 0 var(--gut);width:min(54vw,860px)}
h1{font-size:clamp(40px,min(5.2vw,9.4vh),96px);line-height:.98;letter-spacing:-.04em}
.hero .txt p{color:var(--soft);font-size:clamp(18px,1.4vw,21px);margin:24px 0 26px;max-width:38ch}
.lift{position:absolute;right:clamp(0px,3vw,70px);bottom:5vh;height:min(84vh,49vw);aspect-ratio:1377/1420}
.lift::before{content:"";position:absolute;left:12%;right:-4%;bottom:-2.5%;height:15%;background:radial-gradient(closest-side,rgba(30,38,42,.5),transparent);transform:rotate(-3deg)}
.lift img{position:absolute;inset:0;width:100%;height:100%}.lift [data-skip]{transform-origin:5.81% 55.42%}.lift [data-ram]{left:13.07%;top:50%;width:6.54%;height:13.73%;inset:auto auto auto auto;left:13.07%;top:50%;transform-origin:76.67% 96.41%}
.hero .cap{position:absolute;z-index:2;left:var(--gut);bottom:0;height:15vh;min-height:96px;display:flex;align-items:center;gap:22px}
.hero .cap p{line-height:1.35}.hero .cap b{display:block}
.ghost{min-height:48px;padding:0 20px;border:1px solid #6d797f;border-radius:6px;font-weight:600;transition:background-color .16s}
@media (hover:hover){.ghost:hover{background:rgba(255,255,255,.55)}}
.say{padding:clamp(90px,13vw,200px) 0}
.say p{font-stretch:112%;font-weight:600;font-size:clamp(27px,3.7vw,56px);line-height:1.18;letter-spacing:-.025em;max-width:23em}
.mix{padding:0 0 clamp(72px,8vw,130px)}
.mix h2{max-width:15em}
.mix .pick{display:grid;grid-template-columns:repeat(6,1fr);margin-top:clamp(28px,4vw,54px)}
.mix .pick button{text-align:left;padding:6px 0 16px;font-stretch:118%;font-weight:700;font-size:clamp(34px,5.6vw,92px);letter-spacing:-.045em;line-height:1;color:#69757c;border-bottom:6px solid #b3bcc0;transition:color .16s,border-color .16s}
.mix .pick button[aria-pressed=true]{color:var(--red);border-color:var(--red)}
.mix .pick small{font-size:.32em;letter-spacing:0;font-weight:600;margin-left:.25em}
.mix .show{position:relative;display:grid}
.mix [data-panel]{grid-area:1/1;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(24px,5vw,90px);align-items:end;opacity:0;visibility:hidden;transition:opacity .26s ease-out,visibility 0s .26s}
.mix [data-panel].on{opacity:1;visibility:visible;transition:opacity .26s ease-out}
.mix .im{height:clamp(320px,43vw,620px);display:flex;align-items:flex-end;justify-content:center;border-bottom:14px solid var(--ground)}
.mix .im img{width:var(--w);height:auto;max-height:104%;object-fit:contain;object-position:50% 100%;margin-bottom:-12px}
.mix h3{font-size:clamp(30px,3vw,46px)}.mix .t>p{color:var(--soft);margin:6px 0 20px}
.mix dl{margin:0 0 26px}.mix dl div{display:flex;justify-content:space-between;gap:20px;padding:11px 0;border-bottom:1px solid #b8c1c5}.mix dd{margin:0;font-weight:600;text-align:right}
.acts{display:flex;flex-wrap:wrap;gap:8px 24px;align-items:center}.pdf{font-weight:600;text-underline-offset:5px;padding:10px 0}
.mix .all{margin-top:clamp(30px,4vw,56px);color:var(--soft);max-width:70ch}
.range{background:#fff;padding:clamp(72px,8vw,130px) 0}
.range .top{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:20px 60px;align-items:end;margin-bottom:34px}
.range .top p{color:var(--soft);max-width:46ch}
.filters{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}
.filters button{min-height:48px;padding:0 20px;background:#eceff0;border-radius:6px;font-weight:600;transition:background-color .16s,color .16s}
.filters button[aria-pressed=true]{background:var(--red);color:#fff}
.count{color:var(--soft);margin-bottom:10px}
.list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(34px,4vw,64px) clamp(20px,3vw,48px)}
.list li{display:flex;flex-direction:column}
.list .im{height:clamp(190px,21vw,300px);display:flex;align-items:flex-end;justify-content:center;border-bottom:10px solid #dfe3e5;margin-bottom:18px}
.list img{max-height:100%;width:auto;object-fit:contain;margin-bottom:-6px}
.list h3{font-size:clamp(21px,1.7vw,26px)}
.list p{color:var(--soft);margin:4px 0 6px}
.list .sp{font-weight:600;color:var(--ink);margin-bottom:10px}.list .acts{margin-top:auto}.list .acts a{font-weight:600;text-underline-offset:5px;padding:8px 0}.list .acts a:first-child{color:var(--red)}
.range .opt{margin-top:clamp(44px,5vw,80px);background:#eceff0;padding:26px 30px;border-radius:10px;max-width:none}
.film{position:relative;color:#fff}.film .vid{height:min(86vh,820px)}
.film .vid::after{content:"";position:absolute;inset:0;background:rgba(18,22,25,.45)}.film .vid>button{z-index:3}
.film .cap{position:absolute;inset:auto 0 0;z-index:2;padding:0 96px clamp(30px,4vw,64px) var(--gut);pointer-events:none}.film h2{max-width:12.5em}
.world{padding:clamp(80px,10vw,160px) 0}
.world .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:clamp(30px,6vw,110px)}
.world .lead{color:var(--soft);margin-top:20px;max-width:40ch}
.world li{font-stretch:118%;font-weight:700;font-size:clamp(27px,3.9vw,60px);letter-spacing:-.035em;line-height:1.12;color:var(--red)}
.parts{background:var(--iron);color:#fff}
.parts .wrap{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);padding:clamp(70px,8vw,130px) 0;align-items:center}
.parts p{color:#d3e0ea;margin:20px 0 30px;max-width:46ch;font-size:19px}
.parts .btn{background:#fff;color:var(--iron)}
.parts .pl{background:#e9edf0;border-radius:14px;padding:30px;display:grid;place-items:center}.parts img{width:min(400px,100%)}
.story{padding:clamp(80px,10vw,150px) 0}
.story .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);align-items:center}
.story .ph{overflow:hidden;border-radius:14px}.story img{width:100%;aspect-ratio:3/2;object-fit:cover}
.story p{margin-top:18px;color:var(--soft);max-width:54ch}
.faq{background:#fff;padding:clamp(72px,9vw,140px) 0}
.faq .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(26px,5vw,90px)}
.faq h2{font-size:clamp(30px,3.4vw,50px)}
.faq details{background:#eceff0;border-radius:10px;margin-bottom:8px}.faq summary{padding:20px 24px}.faq h3{font-size:19px;font-stretch:108%;letter-spacing:-.01em;line-height:1.3}.faq details p{padding:0 24px 22px;color:var(--soft)}
.end{background:var(--red);color:#fff;padding:clamp(76px,9vw,140px) 0;--focus:#fff}
.end .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(36px,6vw,110px)}
.end .lead{margin:20px 0 30px;max-width:40ch;font-size:19px}.end address{font-style:normal;line-height:1.9}
.end form{background:#fff;color:var(--ink);padding:clamp(22px,3vw,40px);border-radius:14px;display:grid;gap:8px;--focus:#1c5fa8}
.end input,.end textarea{width:100%;border:1px solid #76838b;border-radius:6px;padding:13px;min-height:50px;background:#fff}.end [aria-invalid=true]{border-color:var(--err)}
footer{background:var(--ink);color:#c6cccf;padding:32px 0;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px 40px;justify-content:space-between}
@media (max-width:1140px){.nav nav{gap:18px}.nav .logo img{width:140px}}
@media (max-width:1100px){.nav .btn{display:none}}
@media (max-width:960px){.nav nav{display:none}.nav{gap:8px;height:58px}
.hero{min-height:0;background:var(--bg)}.hero .txt{width:auto;padding:104px var(--gut) 0}.lift{position:relative;right:auto;bottom:auto;height:auto;width:min(92%,560px);margin:-6px auto 0}
.hero .cap{position:relative;height:auto;left:0;padding:46px var(--gut) 24px;margin-top:-34px;background:var(--ground);z-index:0;justify-content:space-between}.lift{z-index:1}
.mix .pick{grid-template-columns:repeat(3,1fr);gap:14px 0}.mix .pick button{font-size:min(10.6vw,64px)}.mix [data-panel]{grid-template-columns:1fr;align-items:start}.mix .im{height:min(76vw,480px)}
.range .top,.world .wrap,.parts .wrap,.story .wrap,.faq .wrap,.end .wrap{grid-template-columns:1fr}.list{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.list{gap:34px 16px}.list .im{height:150px}.filters button{padding:0 14px}}
"""

def page(en):
    L = lambda it, eng: eng if en else it
    up = '../../' if en else '../'; img = '../img/' if en else 'img/'
    KIND = {'dumper': L('Dumper','Dumpers'), 'beto': L('Betoniere','Concrete mixers'), 'ferro': L('Lavorazione ferro','Rebar machines')}
    A = [
     # resa m3, modello, immagine, w, h, larghezza a video, tamburo, acqua, portata, potenza, velocità, peso, lunghezza
     ('1','DB 1200','db-1200',476,391,70,'1.200','170','2.450','36/51','22','2.450','4,23'),
     ('1,6','DB 2000','db-2000',1100,1023,70,'2.000','230','3.500','54,4','22','3.500','4,30'),
     ('2','DB 2500','db-2500',532,373,82,'2.500','280','4.800','54,4/60','22','3.750','4,50'),
     ('2,4','DB 3000','db-3000',812,645,86,'3.000','650','5.500','102','25','5.600','5,30'),
     ('3','DB 4000','db-4000',1465,1009,94,'4.000','650','6.500','102','25','6.000','5,30'),
     ('3,5','DB 4500','db-4500',812,645,90,'4.500','650','7.700','102','25','6.450','5,30'),
    ]
    N = (lambda x: x.replace('.','#').replace(',','.').replace('#',',')) if en else (lambda x: x)
    PDF = 'https://www.sillaitaly.it/prod-pdf/'
    P = [
     ('dumper','Dumper 800 2 RM','dumper-800',474,463,L('Due ruote motrici, anche nella versione 1000','Two-wheel drive, also available as 1000')),
     ('dumper','Dumper 1000 NT/SN','dumper-1000',900,879,L('Quattro ruote motrici, anche 800 e 3L','Four-wheel drive, also 800 and 3L')),
     ('dumper','Dumper 1200 SN HD','dumper-1200',1100,651,L('Quattro ruote motrici, anche NT/SN, 3L e SN/P','Four-wheel drive, also NT/SN, 3L and SN/P')),
     ('dumper','Truck 5000/7000','truck',434,290,L('Dumper da cantiere','Site dumper')),
     ('dumper','Sprayer','sprayer',419,332,L('Macchina con cisterna','Tank vehicle')),
     ('beto','BB 180 – 430','bb-350',575,511,L('A bicchiere, modello Italia o Francia, anche rinforzata o silenziata','Tilting drum, Italian or French type, also reinforced or silenced')),
     ('beto','PO 500','po-500',458,667,L('A bicchiere con caricamento idraulico','Tilting drum with hydraulic loading')),
     ('beto','BIR 330 – 1000 ID','bir-750',632,622,L('A inversione di marcia, anche BIR 750 LE e 1000 LE','Reversing drum, also BIR 750 LE and 1000 LE')),
     ('beto','BIR 1500','bir-1500',634,554,L('A inversione di marcia','Reversing drum')),
     ('ferro',L('Cesoie S26 – S55','Rebar cutters S26 – S55'),'cesoie',524,355,L('Sette modelli per tagliare il tondino','Seven models for cutting rebar')),
     ('ferro',L('Piegaferri PS32 – PS55','Rebar benders PS32 – PS55'),'piegaferri',727,640,L('Sei modelli per piegare il tondino','Six models for bending rebar')),
     ('ferro',L('Combinata PTC 32-30','Combined machine PTC 32-30'),'combinata',364,333,L('Taglia e piega con una sola macchina','Cuts and bends in one machine')),
    ]
    SP = {'dumper-800': ('Cassone 800/1.200 l, portata 1.500 kg, 14,3 HP', 'Skip 800/1,200 l, payload 1,500 kg, 14.3 HP', '05-Dumper-800-2Rm-2023'), 'dumper-1000': ('Cassone 1.000/1.200 l, portata 2.500 kg, 28,5 HP', 'Skip 1,000/1,200 l, payload 2,500 kg, 28.5 HP', '1000-1200-NT_SN-2024'), 'dumper-1200': ('Cassone 1.200/1.500 l, portata 3.000 kg, scarico a 1,5 m', 'Skip 1,200/1,500 l, payload 3,000 kg, discharge at 1.5 m', '1200-SN_HD-2024'), 'truck': ('Portata 5.000 o 7.000 kg, 60 o 101 HP', 'Payload 5,000 or 7,000 kg, 60 or 101 HP', 'Dumper-Truck-7000'), 'sprayer': ('Serbatoio 2.000 l, pompa 120 l/min a 50 atm', 'Tank 2,000 l, pump 120 l/min at 50 atm', 'Dumper-Sprayer'), 'bb-350': ('Vasca da 180 a 430 l, resa da 130 a 340 l', 'Drum 180 to 430 l, output 130 to 340 l', '08-BB-180-430-Italy-Type'), 'po-500': ('Vasca 500 l, resa 350 l per impasto', 'Drum 500 l, output 350 l per batch', '02-Betoniere-a-bicchiere-caricamento-idraulico-PO500'), 'bir-750': ('Vasca da 330 a 1.000 l, resa da 250 a 700 l', 'Drum 330 to 1,000 l, output 250 to 700 l', '04-Betoniera-Bir-ID'), 'bir-1500': ('Vasca 1.500 l, resa 1 m³ per impasto', 'Drum 1,500 l, output 1 m³ per batch', 'bir_1500'), 'cesoie': None, 'piegaferri': ('Motori da 4 a 7,5 HP, angoli da 20° a 220°', 'Motors from 4 to 7.5 HP, angles from 20° to 220°', 'pieg'), 'combinata': ('Piega fino a 32 mm, taglia fino a 30 mm', 'Bends up to 32 mm, cuts up to 30 mm', 'ferro')}
    CTA = L('Richiedete un’offerta','Request a quote')
    ask = L('Chiedete la scheda tecnica','Ask for the data sheet')
    con = L('contatti','contact')
    def acts(n, pdf, cls=''):
        q = h(L("Vorrei un’offerta per: ","I would like a quote for: ") + n)
        x = f'<a class="pdf" href="{PDF}{pdf}.pdf" target="_blank" rel="noopener" aria-label="{L("Scheda tecnica in PDF","Data sheet, PDF")}: {h(n)}">{L("Scheda tecnica (PDF)","Data sheet (PDF)")}</a>' if pdf else ''
        return f'<div class="acts"><a{cls} href="#{con}" data-oggetto="{q}." aria-label="{CTA}: {h(n)}">{CTA}</a>{x}</div>'
    cards = ''.join(f'<li data-cat="{c}"><div class="im"><img src="{img}{i}.webp" width="{w}" height="{hh}" alt="{h(n)}" loading="lazy"></div><h3>{h(n)}</h3><p>{k}</p>' + (f'<p class="sp">{SP[i][1 if en else 0]}</p>' if SP[i] else '') + acts(n, SP[i][2] if SP[i] else None) + '</li>' for c,n,i,w,hh,k in P)
    picks = ''.join(f'<button type="button" data-pick="{m[3:]}" aria-pressed="{"true" if k==4 else "false"}" aria-label="{N(r)} {L("metri cubi","cubic metres")}, {m}">{N(r)}<small>m³</small></button>' for k,(r,m,*_) in enumerate(A))
    rows = lambda d: ''.join(f'<div><dt>{t}</dt><dd>{v}</dd></div>' for t,v in d)
    mixers = ''.join(f'<div data-panel="{m[3:]}"{" class=on" if k==4 else ""}><div class="im"><img src="{img}{i}.webp" width="{w}" height="{hh}" style="--w:{v}%" alt="{L("Autobetoniera","Self-loading mixer")} Silla {m}" loading="lazy"></div><div class="t"><h3>{m}</h3><p>{L("Rende","Delivers")} {N(r)} m³ {L("di calcestruzzo per impasto.","of concrete per batch.")}</p><dl>' + rows([(L('Tamburo','Drum'),N(dr)+' l'),(L('Serbatoio acqua','Water tank'),N(aq)+' l'),(L('Portata massima','Max payload'),N(po)+' kg'),(L('Motore diesel','Diesel engine'),N(hp)+' HP'),(L('Velocità massima','Max speed'),vk+' km/h'),(L('Peso a vuoto','Unladen weight'),N(kg)+' kg'),(L('Lunghezza minima','Minimum length'),N(ln)+' m')]) + '</dl>' + acts(m,'Autobetoniera-DB-1200-2000-2500-3000-4000-4500',' class="btn"') + '</div></div>' for k,(r,m,i,w,hh,v,dr,aq,po,hp,vk,kg,ln) in enumerate(A))
    ids = [L('autobetoniere','mixers'),L('gamma','range'),L('estero','export'),L('ricambi','parts'),L('azienda','company')]
    nav = ''.join(f'<a href="#{i}">{t}</a>' for i,t in zip(ids,[L('Autobetoniere','Mixers'),L('Altre macchine','Other machines'),L('Nel mondo','Worldwide'),L('Ricambi','Spare parts'),L('Azienda','Company')]))
    lang = f'<a class="lang" href="{"../" if en else "en/"}" lang="{L("en","it")}" hreflang="{L("en","it")}">{L("English","Italiano")}</a>'
    FAQ = [
     (L('Come ordino un ricambio?','How do I order a spare part?'), L('Scriveteci su WhatsApp al 393 5965047 indicando il modello della macchina e il numero di matricola: servono entrambi per trovare il pezzo giusto.','Message us on WhatsApp at +39 393 5965047 with the machine model and the serial number. We need both to find the right part.')),
     (L('Vendete anche fuori dall’Italia?','Do you sell outside Italy?'), L('Sì. Esportiamo in 66 paesi e oltre il 90% del nostro fatturato viene dall’estero.','Yes. We export to 66 countries, and over 90% of our turnover comes from abroad.')),
     (L('Quali accessori posso avere sulle autobetoniere?','Which options are available on self-loading mixers?'), L('A seconda del modello: pala di carico, cabina chiusa, semicabina e bilancia per pesare gli inerti.','Depending on the model: loading shovel, closed cab, half cab and a scale for weighing aggregates.')),
     (L('Dove trovo i manuali d’uso?','Where can I find the manuals?'), L('Chiedeteceli indicando il modello: vi mandiamo manuale d’uso, manutenzione e catalogo ricambi.','Ask us and tell us the model. We will send you the user, maintenance and spare parts manuals.')),
    ]
    txt = None if not en else {'pause':'Pause video','play':'Play video','required':'Please fill in this field.','email':'Check the email address: something is missing.','sent':'Your request is ready in your email app. Press Send there. If nothing opens, write to '}
    alt = '<link rel="alternate" hreflang="it" href="{0}">\n<link rel="alternate" hreflang="en" href="{1}">\n'.format('../' if en else './','./' if en else 'en/')
    out = head(title=L('Silla, autobetoniere, dumper e betoniere costruiti a Poggibonsi','Silla, self-loading mixers, dumpers and concrete mixers made in Italy'),
      desc=L('Silla costruisce autobetoniere, dumper, betoniere e macchine per il ferro a Poggibonsi, Siena. Azienda fondata nel 1946, esporta in 66 paesi.','Silla builds self-loading mixers, dumpers, concrete mixers and rebar machines in Poggibonsi, Tuscany. Founded in 1946, exporting to 66 countries.'),
      theme='#c4161f', letter='S', fonts='family=Archivo:wdth,wght@100..125,400..700', css=CSS, faq=FAQ, lang=L('it','en'), up=up, text=txt, alt=alt, preload=f'<link rel="preload" as="image" href="{img}sn-telaio.webp">\n',
      ld={'@type':'Organization','name':'Silla Macchine Edili e Stradali Srl','foundingDate':'1946','telephone':'+39 0577 938051','email':'info@sillaitaly.com','vatID':'00047350525','address':{'@type':'PostalAddress','streetAddress':'Via San Gimignano 96','postalCode':'53036','addressLocality':'Poggibonsi','addressRegion':'SI','addressCountry':'IT'}})
    out += f"""<body>
<a class="skip" href="#main">{L('Vai al contenuto','Skip to content')}</a>
<header class="nav"><a class="logo" href="#main"><img src="{img}logo.png" width="640" height="139" alt="Silla, since 1946"></a><nav aria-label="{L('Principale','Main')}">{nav}</nav>{lang}<a class="btn" href="#{con}">{CTA}</a><button class="burger" data-menu aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico('menu')}</button></header>
<div id="menu">{nav}<a href="#{con}">{CTA}</a></div>
<main id="main">
<section class="hero" data-dumper><div class="txt"><h1 data-intro>{L('Macchine da cantiere costruite a Poggibonsi dal 1946','Construction machines built in Tuscany since 1946')}</h1><p>{L('Autobetoniere, dumper, betoniere e macchine per il ferro, esportati in 66 paesi.','Self-loading mixers, dumpers, concrete mixers and rebar machines, exported to 66 countries.')}</p><a class="btn" href="#{con}">{CTA}</a></div>
<div class="lift"><img src="{img}sn-telaio.webp" width="1377" height="1420" alt="{L('Dumper Silla 1200 SN/HD con il cassone alzato','Silla 1200 SN/HD dumper with its skip raised')}" fetchpriority="high"><img data-ram src="{img}sn-pistone.webp" width="90" height="195" alt=""><img data-skip src="{img}sn-cassone.webp" width="1377" height="1420" alt=""><img src="{img}sn-davanti.webp" width="1377" height="1420" alt=""></div>
<div class="cap"><p><b>Dumper 1200 SN/HD</b>{L('Scarica a 1,5 metri di altezza.','Discharges at a height of 1.5 metres.')}</p><button type="button" class="ghost" data-toggle hidden data-up="{L('Alza il cassone','Raise the skip')}" data-down="{L('Abbassa il cassone','Lower the skip')}">{L('Abbassa il cassone','Lower the skip')}</button></div></section>
<section class="say"><div class="wrap"><p data-bright>{L('Una macchina prepara il calcestruzzo, una lo porta dove serve, una taglia e piega il ferro. Noi le costruiamo tutte e tre.','One machine makes the concrete, one takes it where it is needed, one cuts and bends the steel. We build all three.')}</p></div></section>
<section class="mix" id="{ids[0]}"><div class="wrap" data-picker="click" data-start="4000"><h2 data-split>{L('Quanto calcestruzzo vi serve per impasto?','How much concrete do you need per batch?')}</h2><div class="pick" role="group" aria-label="{L('Resa per impasto','Output per batch')}">{picks}</div><div class="show" aria-live="polite">{mixers}</div>
<p class="all">{L('Tutte le autobetoniere si caricano da sole con la benna mordente, hanno quattro ruote motrici e telaio snodato. A pieno carico superano pendenze del 30%. Rese calcolate con calcestruzzo dosato a 350 kg/m³, consistenza S2.','All our mixers load themselves with a grab bucket and have four-wheel drive and an articulated frame. They climb 30% gradients at full load. Output figures refer to concrete dosed at 350 kg/m³, S2 consistency.')}</p></div></section>
<section class="range" id="{ids[1]}" data-filter-group><div class="wrap"><div class="top"><h2>{L('Dumper, betoniere e macchine per il ferro','Dumpers, concrete mixers and rebar machines')}</h2><p>{L('Per ogni macchina trovate i dati principali e la scheda tecnica da scaricare.','Each machine comes with its key figures and a data sheet to download.')}</p></div>
<div class="filters" role="group" aria-label="{L('Famiglie di macchine','Machine families')}"><button data-filter="*" aria-pressed="true">{L('Tutte','All')}</button>{''.join(f'<button data-filter="{k}" aria-pressed="false">{v}</button>' for k,v in KIND.items())}</div><p class="count" role="status" data-count data-one="{L('macchina','machine')}" data-many="{L('macchine','machines')}"></p><ul class="list">{cards}</ul>
<p class="opt">{L('Sulle autobetoniere si possono montare pala di carico, cabina chiusa, semicabina e bilancia, a seconda del modello.','Self-loading mixers can be fitted with a loading shovel, closed cab, half cab and scale, depending on the model.')}</p></div></section>
<section class="film">{video(('../' if en else '')+'video/cantiere-1457.mp4', img+'cantiere-1457.jpg')}<div class="cap"><h2 data-split>{L('Calcestruzzo, trasporto e ferro da un solo costruttore','Concrete, transport and steel from one manufacturer')}</h2></div></section>
<section class="world" id="{ids[2]}"><div class="wrap"><div><h2>{L('Lavoriamo in 66 paesi','At work in 66 countries')}</h2><p class="lead">{L('Oltre il 90% del nostro fatturato viene dall’estero. Per un’offerta ci bastano il modello e il paese di destinazione.','Over 90% of our turnover comes from abroad. For a quote, all we need is the model and the destination country.')}</p></div><ul>{''.join(f'<li>{x}</li>' for x in ([ 'Europe','Africa','Middle East','Central and South America','South-East Asia'] if en else ['Europa','Africa','Medio Oriente','Centro e Sud America','Sud-est asiatico']))}</ul></div></section>
<section class="parts" id="{ids[3]}"><div class="wrap"><div><h2 data-split>{L('Il ricambio si ordina con un messaggio','Order a spare part with a message')}</h2><p>{L('Mandateci su WhatsApp il modello della macchina e il numero di matricola.','Send us the machine model and serial number on WhatsApp.')}</p><a class="btn" href="https://wa.me/393935965047" target="_blank" rel="noopener">{L('Scrivete su WhatsApp','Message us on WhatsApp')}</a></div><div class="pl"><img src="{img}cesoie.webp" width="524" height="355" alt="{L('Cesoia Silla per tondino','Silla rebar cutter')}" loading="lazy"></div></div></section>
<section class="story" id="{ids[4]}"><div class="wrap"><div class="ph"><img src="{img}getto.jpg" width="1700" height="1133" alt="{L('Operai che gettano calcestruzzo in cantiere','Workers pouring concrete on site')}" loading="lazy"></div><div><h2>{L('Abbiamo cominciato con i letti in ferro','We started out making iron beds')}</h2><p>{L('Silla nasce nel 1946 come Società Italiana Lavorazione Letti e Affini: pochi operai, letti in ferro e poi cucine economiche. Negli anni Cinquanta arrivano le prime macchine per l’edilizia.','Silla was founded in 1946 as Società Italiana Lavorazione Letti e Affini, the Italian company for beds and related goods: a few workers making iron beds, then stoves. Construction machines came in the 1950s.')}</p><p>{L('Oggi produciamo macchine per preparare il calcestruzzo, per trasportarlo e per lavorare il tondino da cemento armato.','Today we build machines that make concrete, move it, and work the rebar that goes inside it.')}</p></div></div></section>
<section class="faq"><div class="wrap"><h2>{L('Domande frequenti','Common questions')}</h2><div>{faqs(FAQ)}</div></div></section>
<section class="end" id="{con}"><div class="wrap"><div><h2>{CTA}</h2><p class="lead">{L('Diteci quale macchina vi serve e in quale paese deve arrivare.','Tell us which machine you need and which country it is going to.')}</p><address>Silla Macchine Edili e Stradali Srl<br>Via San Gimignano 96, 53036 Poggibonsi (Siena){L('',', Italy')}<br><a href="tel:+390577938051">{L('','+39 ')}0577 938051</a><br><a href="mailto:info@sillaitaly.com">info@sillaitaly.com</a><br><a href="https://www.google.com/maps/search/?api=1&amp;query=Silla+Via+San+Gimignano+96+Poggibonsi" target="_blank" rel="noopener">{L('Apri la mappa','Open the map')}</a></address></div>
<form data-mail="info@sillaitaly.com" data-subject="{L('Richiesta di offerta dal sito','Quote request from the website')}">{field('nome',L('Nome e azienda','Name and company'),req=True,extra='autocomplete="name"')}{field('email','Email','email',True,'autocomplete="email"')}{field('paese',L('Paese','Country'),req=True,extra='autocomplete="country-name"')}{field('messaggio',L('Di quale macchina avete bisogno?','Which machine do you need?'),'area',True)}<button class="btn">{CTA}</button><p role="status"></p></form></div></section>
</main>
<footer><div class="wrap"><span>Silla Macchine Edili e Stradali Srl, {L('P.IVA','VAT')} 00047350525</span><span>{L('Le foto di cantiere sono illustrative.','Site photos are illustrative.')}</span></div></footer>
</body></html>"""
    return out
write('silla/index.html', page(False)); write('silla/en/index.html', page(True))
