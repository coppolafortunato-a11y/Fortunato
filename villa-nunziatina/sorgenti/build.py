import math, random, base64, pathlib

HERE = pathlib.Path(__file__).parent
TERR, OLIVA, CREMA, MARR, GRANO = "#A64E36", "#5C6B3A", "#F6EBDD", "#5A3A2A", "#B8873E"

LIGHT = dict(main=TERR, acc=OLIVA, txt=MARR, grain=GRANO, bg=CREMA)
DARK = dict(main="#E9B49C", acc="#C8C79A", txt=CREMA, grain="#E2C48F", bg=MARR)
def mono(c): return dict(main=c, acc=c, txt=c, grain=c, bg="none")

SERIF = "font-family:'Playfair Display',serif"
SCRIPT = "font-family:'Dancing Script',cursive;font-weight:600"
SANS = "font-family:'Lato',sans-serif"

def t(x, y, s, size, style, fill, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="{style};font-size:{size}px" fill="{fill}" {extra}>{s}</text>'

# ---------- icon primitives ----------
def wheat(cx, base, h, col, ang=0, sw=2.2):
    g = [f'<g transform="rotate({ang} {cx} {base})">',
         f'<path d="M{cx},{base} L{cx},{base-h}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>']
    n = 5
    for i in range(n):
        y = base - h*0.38 - i*(h*0.11)
        for side in (-1, 1):
            g.append(f'<ellipse cx="{cx+side*6.5}" cy="{y}" rx="4.2" ry="9" fill="{col}" '
                     f'transform="rotate({side*28} {cx+side*6.5} {y})"/>')
    g.append(f'<ellipse cx="{cx}" cy="{base-h*0.38-n*h*0.11+2}" rx="3.8" ry="9" fill="{col}"/>')
    g.append('</g>')
    return "".join(g)

def coil(x0, x1, y, r, turns, col, sw=3.6):
    pts = []
    N = 400
    T = turns*2*math.pi
    c = (x1-x0)/T
    for i in range(N+1):
        tt = T*i/N
        pts.append((x0 + c*tt + r*math.sin(tt)*0.9, y - r*math.cos(tt)))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'

def icon_A(p, cx=200, cy=118, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s}) translate(-200 -118)">'
    g += f'<path d="M118,104 C112,150 160,160 200,160" fill="none" stroke="{p["acc"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M282,104 C288,150 240,160 200,160" fill="none" stroke="{p["main"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M118,104 L111,92" stroke="{p["acc"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M282,104 L289,92" stroke="{p["main"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M128,118 L272,118" stroke="{p["txt"]}" stroke-width="3" stroke-linecap="round"/>'
    g += coil(150, 250, 118, 11, 6, p["grain"])
    return g + '</g>'

def icon_B(p, cx=200, cy=120, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s}) translate(-200 -120)">'
    g += f'<path d="M110,210 V120 A90,90 0 0 1 290,120 V210" fill="none" stroke="{p["main"]}" stroke-width="4"/>'
    g += f'<path d="M120,210 V122 A80,80 0 0 1 280,122 V210" fill="none" stroke="{p["main"]}" stroke-width="1.6"/>'
    g += f'<path d="M122,196 L148,162 L162,176 L190,134 L212,168 L226,154 L252,186 L278,170" fill="none" stroke="{p["acc"]}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>'
    g += wheat(200, 206, 120, p["grain"])
    g += f'<path d="M96,210 L304,210" stroke="{p["main"]}" stroke-width="4" stroke-linecap="round"/>'
    return g + '</g>'

def icon_C(p, cx=200, cy=110, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s}) translate(-200 -110)">'
    g += wheat(192, 150, 92, p["grain"], ang=-14)
    g += wheat(208, 150, 92, p["acc"], ang=14)
    g += f'<path d="M168,152 Q200,160 232,152" fill="none" stroke="{p["main"]}" stroke-width="3" stroke-linecap="round"/>'
    return g + '</g>'

def icon_D(p, cx=200, cy=112, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s}) translate(-200 -112)">'
    for dx in (-18, 0, 18):
        x = 200+dx
        g += f'<path d="M{x},94 C{x-8},84 {x+8},76 {x},66 C{x-8},56 {x+6},50 {x},42" fill="none" stroke="{p["acc"]}" stroke-width="3" stroke-linecap="round"/>'
    g += f'<path d="M156,112 C146,160 170,176 200,176 C230,176 254,160 244,112 Z" fill="{p["main"]}"/>'
    g += f'<path d="M156,124 C146,118 140,128 148,138" fill="none" stroke="{p["main"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M244,124 C254,118 260,128 252,138" fill="none" stroke="{p["main"]}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<rect x="148" y="102" width="104" height="12" rx="6" fill="{p["txt"]}"/>'
    g += f'<path d="M168,142 Q200,152 232,142" fill="none" stroke="{p["bg"] if p["bg"]!="none" else CREMA}" stroke-width="2" opacity=".55"/>'
    return g + '</g>'

ICONS = dict(A=icon_A, B=icon_B, C=icon_C, D=icon_D)

# ---------- full logos (viewBox 0 0 400 400) ----------
def logo_A(p):
    g = f'<ellipse cx="200" cy="205" rx="168" ry="188" fill="none" stroke="{p["main"]}" stroke-width="3"/>'
    g += f'<ellipse cx="200" cy="205" rx="158" ry="178" fill="none" stroke="{p["main"]}" stroke-width="1"/>'
    g += icon_A(p, 200, 112, 0.95)
    g += t(200, 212, "DI MANO", 44, SERIF+";font-weight:700;letter-spacing:3px", p["txt"])
    g += t(200, 258, "IN MANO", 44, SERIF+";font-weight:700;letter-spacing:3px", p["txt"])
    g += f'<path d="M150,278 L250,278" stroke="{p["main"]}" stroke-width="1.5"/>'
    g += t(200, 310, "Villa Nunziatina", 26, SERIF+";font-style:italic", p["txt"])
    g += t(200, 352, "da Tania", 34, SCRIPT, p["main"])
    return g

def logo_B(p):
    g = icon_B(p, 200, 105, 0.86)
    g += t(200, 238, "LA TRADIZIONE DI VILLA NUNZIATINA", 12.5, SANS+";font-weight:700;letter-spacing:2.6px", p["txt"])
    g += t(200, 326, "Tania", 88, SCRIPT, p["main"])
    g += t(200, 376, "CUCINA DI RADICI", 18, SERIF+";font-weight:700;letter-spacing:6px", p["acc"])
    return g

def logo_C(p):
    g = icon_C(p, 200, 96, 0.9)
    g += t(200, 196, "VILLA", 28, SERIF+";letter-spacing:14px", p["txt"])
    g += t(200, 250, "NUNZIATINA", 46, SERIF+";font-weight:700;letter-spacing:1px", p["main"])
    g += t(200, 304, "da Tania", 44, SCRIPT, p["acc"])
    g += f'<path d="M110,330 L290,330" stroke="{p["txt"]}" stroke-width="1"/>'
    g += t(200, 352, "CUCINA TIPICA CASERECCIA CALABRESE", 11.5, SANS+";letter-spacing:2.4px", p["txt"])
    return g

def logo_D(p):
    g = f'<circle cx="200" cy="200" r="182" fill="none" stroke="{p["main"]}" stroke-width="3"/>'
    g += f'<circle cx="200" cy="200" r="172" fill="none" stroke="{p["main"]}" stroke-width="1"/>'
    g += icon_D(p, 200, 96, 0.8)
    g += t(200, 205, "La cucina", 36, SERIF+";font-style:italic", p["txt"])
    g += t(200, 260, "di Tania", 56, SCRIPT, p["main"])
    g += f'<path d="M140,284 L260,284" stroke="{p["acc"]}" stroke-width="1.5"/>'
    g += t(200, 312, "VILLA NUNZIATINA", 16, SANS+";font-weight:700;letter-spacing:4px", p["txt"])
    g += t(200, 338, "Sapori e tradizioni di casa", 15, SERIF+";font-style:italic", p["acc"])
    return g

LOGOS = dict(A=logo_A, B=logo_B, C=logo_C, D=logo_D)

def svg_logo(k, p, bg=True):
    back = f'<rect width="400" height="400" fill="{p["bg"]}"/>' if bg and p["bg"] != "none" else ""
    return f'<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">{back}{LOGOS[k](p)}</svg>'

def svg_icon(k, p, bg=True):
    back = f'<rect width="400" height="240" fill="{p["bg"]}"/>' if bg and p["bg"] != "none" else ""
    return f'<svg viewBox="0 30 400 200" xmlns="http://www.w3.org/2000/svg">{back}{ICONS[k](p, 200, 130, 1.0)}</svg>'

def place_logo(k, p, cx, cy, size):
    s = size/400
    return f'<g transform="translate({cx-size/2} {cy-size/2}) scale({s})">{LOGOS[k](p)}</g>'

def place_icon(k, p, cx, cy, size):
    s = size/200
    return f'<g transform="translate({cx} {cy}) scale({s})">{ICONS[k](p, 0, 0, 1.0)}</g>'

# ---------- mockups ----------
def mock_sign(k):
    rnd = random.Random(7)
    g = ['<svg viewBox="-150 0 1200 430" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">',
         '<rect x="-150" width="1200" height="430" fill="#D8C4AA"/>']
    y = 0
    while y < 430:
        x = -150-rnd.randint(0, 60); h = rnd.randint(34, 52)
        while x < 1050:
            w = rnd.randint(60, 130)
            c = rnd.choice(["#CDB596", "#D3BD9F", "#C6AC8B", "#DCCAB2", "#C9B190"])
            g.append(f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" rx="9" fill="{c}"/>')
            x += w
        y += h
    g.append('<rect x="-150" y="392" width="1200" height="38" fill="#8C7660"/>')
    # main board
    g.append('<rect x="214" y="58" width="452" height="300" rx="6" fill="#3E2A1F"/>')
    g.append(f'<rect x="224" y="68" width="432" height="280" rx="3" fill="{MARR}"/>')
    g.append(place_logo(k, DARK, 440, 208, 262))
    for lx in (300, 580):
        g.append(f'<path d="M{lx},20 L{lx},40 L{lx+20},50" stroke="#2C2C2C" stroke-width="4" fill="none"/>')
        g.append(f'<path d="M{lx+8},46 L{lx+34},46 L{lx+28},56 L{lx+14},56 Z" fill="#2C2C2C"/>')
    # flag sign
    g.append('<path d="M900,96 L760,96" stroke="#2C2C2C" stroke-width="6"/>')
    g.append('<path d="M900,128 L840,96" stroke="#2C2C2C" stroke-width="4"/>')
    g.append('<path d="M780,96 L780,120 M820,96 L820,120" stroke="#2C2C2C" stroke-width="3"/>')
    g.append(f'<circle cx="800" cy="190" r="72" fill="{CREMA}" stroke="{TERR}" stroke-width="6"/>')
    g.append(place_icon(k, LIGHT, 800, 196, 96 if k != "B" else 88))
    g.append('</svg>')
    return "".join(g)

def mock_cap(k):
    return ('<svg viewBox="0 0 300 260" xmlns="http://www.w3.org/2000/svg">'
            '<ellipse cx="150" cy="232" rx="118" ry="12" fill="#000" opacity=".08"/>'
            f'<path d="M48,178 C44,84 256,84 252,178 Z" fill="{OLIVA}"/>'
            '<path d="M150,90 L150,178 M98,104 C112,130 118,160 116,178 M202,104 C188,130 182,160 184,178" stroke="#000" stroke-opacity=".18" stroke-width="1.6" fill="none"/>'
            '<circle cx="150" cy="90" r="6" fill="#4A5730"/>'
            '<path d="M40,178 Q150,166 260,178 Q290,184 286,198 Q240,224 150,222 Q70,222 40,200 Q30,188 40,178 Z" fill="#4A5730"/>'
            + place_icon(k, dict(main=CREMA, acc="#E2C48F", txt=CREMA, grain="#E2C48F", bg=OLIVA), 150, 138, 84 if k != "B" else 70) +
            '</svg>')

def mock_apron(k):
    return ('<svg viewBox="0 0 300 360" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M108,58 C108,10 192,10 192,58" fill="none" stroke="{MARR}" stroke-width="7"/>'
            f'<path d="M100,56 L200,56 L210,132 Q252,140 256,168 L246,342 L54,342 L44,168 Q48,140 90,132 Z" fill="{TERR}"/>'
            f'<path d="M44,168 L4,178 M256,168 L296,178" stroke="{MARR}" stroke-width="6" stroke-linecap="round"/>'
            '<rect x="96" y="242" width="108" height="66" rx="4" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="2" stroke-dasharray="5 4"/>'
            + place_logo(k, mono(CREMA), 150, 126, 108) +
            '</svg>')

def mock_menu(k):
    dishes = ["Maccaruni al ferretto", "Polpette della nonna", "Fagiolata fundacana", "Salumi e formaggi d’Aspromonte"]
    g = ['<svg viewBox="0 0 300 360" xmlns="http://www.w3.org/2000/svg">',
         '<rect x="58" y="22" width="196" height="326" rx="3" fill="#000" opacity=".10"/>',
         f'<rect x="50" y="14" width="196" height="326" rx="3" fill="{CREMA}" stroke="#D9C9B4"/>',
         f'<rect x="60" y="24" width="176" height="306" fill="none" stroke="{TERR}" stroke-width="1"/>',
         place_logo(k, LIGHT, 148, 92, 118),
         t(148, 176, "PRIMI DI CASA", 9, SANS+";font-weight:700;letter-spacing:2.5px", OLIVA)]
    for i, d in enumerate(dishes):
        y = 202 + i*30
        g.append(t(148, y, d, 11, SERIF, MARR))
        g.append(f'<path d="M118,{y+9} L178,{y+9}" stroke="#D9C9B4" stroke-dasharray="2 3"/>')
    g.append('</svg>')
    return "".join(g)

def mock_social(k):
    return ('<svg viewBox="0 0 300 360" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="70" y="16" width="160" height="328" rx="22" fill="#2B2B2B"/>'
            '<rect x="78" y="30" width="144" height="300" rx="14" fill="#fff"/>'
            f'<circle cx="114" cy="74" r="26" fill="{CREMA}" stroke="{TERR}" stroke-width="2"/>'
            + place_icon(k, LIGHT, 114, 78, 34 if k != "B" else 30) +
            t(188, 72, "villanunziatina", 9, SANS+";font-weight:700", "#222") +
            t(188, 86, "Trattoria · Aspromonte", 7.5, SANS, "#777") +
            ''.join(f'<rect x="{82+(i%3)*47}" y="{112+(i//3)*47}" width="44" height="44" fill="{c}"/>' for i, c in enumerate([TERR, CREMA, OLIVA, CREMA, MARR, "#E2C48F", OLIVA, TERR, CREMA, "#E2C48F", MARR, CREMA]))
            +
            '</svg>')

def mock_bag(k):
    return ('<svg viewBox="0 0 300 360" xmlns="http://www.w3.org/2000/svg">'
            '<path d="M112,96 C112,40 188,40 188,96" fill="none" stroke="#8E6B48" stroke-width="7"/>'
            '<path d="M60,94 L240,94 L252,340 L48,340 Z" fill="#C8A27A"/>'
            '<path d="M60,94 L240,94 L242,112 L58,112 Z" fill="#B48D64"/>'
            + place_logo(k, mono(MARR), 150, 220, 150) +
            '</svg>')

# ---------- content ----------
DIRS = {
 "A": dict(name="Di Mano in Mano", tag="La nostra prima proposta",
   hier=["DI MANO IN MANO", "Villa Nunziatina", "da Tania"],
   why=["In quattro parole racconta ciò che sta succedendo: la cucina passa dalle mani di Nunziatina a quelle di Tania.",
        "Ha un doppio senso: richiama il gesto delle mani che arrotolano la pasta sul ferretto, la vostra specialità.",
        "È facile da ricordare e da pronunciare, e funziona anche come frase sui social e nella pubblicità."],
   sym="Due mani a coppa in due colori, terracotta e oliva come le due generazioni, che sostengono il maccarone avvolto sul ferretto.",
   care="È un nome nuovo: per i primi anni «Villa Nunziatina» deve restare ben visibile su insegna, Google e social, perché i clienti storici vi cercano così."),
 "B": dict(name="Tania, Cucina di Radici", tag="La proposta già apprezzata",
   hier=["LA TRADIZIONE DI VILLA NUNZIATINA", "Tania", "CUCINA DI RADICI"],
   why=["Tania diventa la firma del locale; le «radici» sono Nunziatina, la famiglia e l’Aspromonte.",
        "La frase in alto garantisce la continuità: chi conosce Villa Nunziatina capisce subito che è lo stesso posto.",
        "Il corsivo grande dà calore e personalità, come una firma scritta a mano."],
   sym="Un arco che ricorda la porta di casa; dentro, il profilo delle montagne e una spiga di grano.",
   care="Il nome «Tania» va disegnato a mano dal grafico per renderlo unico. La riga «La tradizione di Villa Nunziatina» è piccola: sull’insegna va ingrandita."),
 "C": dict(name="Villa Nunziatina da Tania", tag="La proposta più prudente",
   hier=["VILLA NUNZIATINA", "da Tania", "Cucina tipica casereccia calabrese"],
   why=["Nessun rischio: chi conosce il locale lo ritrova, chi lo cerca su Google lo trova.",
        "Aggiunge soltanto la firma di Tania, il segno più semplice del passaggio di testimone.",
        "È la soluzione giusta se volete cambiare il meno possibile."],
   sym="Due spighe affiancate, in due colori: due generazioni dalla stessa terra.",
   care="Racconta poco la novità: per far sapere che ora in cucina c’è Tania servirà una campagna di lancio."),
 "D": dict(name="La cucina di Tania", tag="La proposta più personale",
   hier=["LA CUCINA DI TANIA", "Villa Nunziatina", "Sapori e tradizioni di casa"],
   why=["Mette Tania al centro con un tono diretto e familiare.",
        "La parola «cucina» evoca subito casa, pentole sul fuoco e piatti fatti con calma.",
        "Ha un’immagine semplice e calda, facile da usare su divise e confezioni."],
   sym="La pignata di terracotta con il vapore: cotture lente, cucina di casa.",
   care="Sposta il peso su Tania e rende «Villa Nunziatina» secondario: c’è il rischio di perdere chi cerca il nome storico."),
}

GROUPS = [
 ("Tania al centro", "Puntano sulla persona: calde e dirette, ma da sole non dicono che il locale è lo stesso.",
  ["A casa di Tania", "A tavola con Tania", "Nelle mani di Tania", "Le Mani di Tania", "La trattoria di Tania", "Con amore, Tania", "Tania ai fornelli", "Il Focolare di Tania", "Tania d’Aspromonte"]),
 ("Passaggio generazionale", "Raccontano la storia della famiglia; alcune sono lunghe per un’insegna.",
  ["Casa Nunziatina da Tania", "Da Nunziatina a Tania", "Nunziatina & Tania – Cucina di Generazione", "L’Eredità di Tania", "L’Anima di Nunziatina", "Tania, Sapori Tramandati"]),
 ("Radici e memoria", "Evocano territorio e ricordi; più adatte come frase di accompagnamento che come nome.",
  ["Radici di Tania", "Tania, Terra e Tradizione", "Tania – Custode di Sapori", "La Tavola delle Radici", "Il Sapore dei Ricordi", "La Casa delle Tradizioni"]),
 ("Mani, farina e grano", "Parlano di lavoro artigianale; alcune sono generiche e potrebbero essere già usate da altri.",
  ["Mani di Calabria", "Grano e Memoria", "Di Farina e Famiglia", "Farina, Ferretto e Famiglia"]),
]

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode((HERE/path).read_bytes()).decode()

# ---------- pages ----------
pages = []
def page(inner, cls="", foot=True):
    pages.append((inner, cls, foot))

# 1 cover
cover_logos = "".join(f'<div class="cl">{svg_logo(k, LIGHT)}</div>' for k in "ABCD")
page(f'''
<div class="cover">
  <div class="cover-l">
    <div class="eyebrow">Proposte di identità visiva · Dicembre 2026</div>
    <h1>Villa Nunziatina</h1>
    <p class="lead">Nome, marchio e comunicazione per raccontare il passaggio della cucina da Nunziatina a Tania, senza perdere la storia del locale.</p>
    <div class="by"><span>A cura di</span><img src="{b64('idea-marketing-logo.webp','image/webp')}" alt="Idea Marketing"></div>
  </div>
  <div class="cover-r">{cover_logos}</div>
</div>''', "c-page", foot=False)

# 2 starting point
page('''
<div class="eyebrow">Il punto di partenza</div>
<h2>Cambiano le mani, non i sapori</h2>
<div class="cols2">
  <div>
    <p class="big">Da oltre trent’anni Villa Nunziatina, a Sant’Alessio in Aspromonte, è la cucina di casa per famiglie, amici e visitatori. Oggi Nunziatina affida i fornelli alla nuora Tania, che porta avanti le stesse ricette.</p>
    <p>Il nuovo marchio deve far sapere che c’è una nuova cuoca, ma soprattutto rassicurare chi vi conosce: la tradizione continua. Per questo tutte le proposte tengono il nome <b>Villa Nunziatina</b> ben riconoscibile.</p>
    <p class="note">Le specialità da valorizzare: maccaruni al ferretto fatti a mano, polpette della nonna, fagiolata fundacana, prodotti del territorio e laboratori di pasta fatta a mano con Tania e Nunziatina.</p>
  </div>
  <div class="pillars">
    <div class="pill"><span>1</span><div><b>Continuità</b><p>Il nome storico resta. Nessuna rottura con il passato.</p></div></div>
    <div class="pill"><span>2</span><div><b>Tania protagonista</b><p>La nuova cuoca è visibile e ci mette la firma.</p></div></div>
    <div class="pill"><span>3</span><div><b>Casa e territorio</b><p>Trattoria informale, Aspromonte, lavoro fatto a mano.</p></div></div>
    <div class="avoid"><b>Cosa non vogliamo sembrare</b><p>Un ristorante gourmet, una villa per ricevimenti, un agriturismo qualsiasi, un marchio di lusso.</p></div>
  </div>
</div>''')

# 3 overview
cards = ""
for k, d in DIRS.items():
    cards += f'<div class="ov"><div class="ovl">{svg_logo(k, LIGHT)}</div><div class="ovk">{k}</div><b>{d["name"]}</b><p>{d["tag"]}</p></div>'
def dots(n): return '<span class="dots">' + '●'*n + '<i>' + '●'*(3-n) + '</i></span>'
ROWS = [("Il nome storico resta riconoscibile", [2,2,3,1]), ("Tania è protagonista", [2,3,1,3]), ("Comunica la novità", [3,3,1,2]), ("Semplice da ricamare e stampare", [2,2,3,3])]
CMP = '<table class="cmp"><tr><th></th>' + ''.join(f'<th>{k}</th>' for k in "ABCD") + '</tr>' + ''.join('<tr><td>'+r+'</td>'+''.join(f'<td>{dots(v)}</td>' for v in vals)+'</tr>' for r, vals in ROWS) + '</table>'
page(f'''
<div class="eyebrow">Le quattro direzioni</div>
<h2>Quattro strade, una stessa storia</h2>
<div class="ovgrid">{cards}</div>
{CMP}
<div class="reco"><b>La nostra raccomandazione.</b> Le direzioni <b>A</b> e <b>B</b> tengono insieme le due cose che contano: il nome storico e la novità di Tania. La <b>C</b> è l’alternativa prudente; la <b>D</b> è la più personale. Potete anche combinare elementi di più direzioni.</div>
''')

# 4-11 direction + applications
for k, d in DIRS.items():
    hier = "".join(f'<li>{h}</li>' for h in d["hier"])
    why = "".join(f'<li>{w}</li>' for w in d["why"])
    page(f'''
<div class="dir">
  <div class="dir-l">
    <div class="main-logo">{svg_logo(k, LIGHT)}</div>
    <div class="variants">
      <div><div class="vbox">{svg_logo(k, DARK)}</div><span>Su fondo scuro</span></div>
      <div><div class="vbox mono">{svg_logo(k, mono(MARR), bg=False)}</div><span>Monocromatico</span></div>
      <div><div class="vbox icon">{svg_icon(k, LIGHT)}</div><span>Simbolo da solo</span></div>
    </div>
  </div>
  <div class="dir-r">
    <div class="eyebrow">Direzione {k} · {d["tag"]}</div>
    <h2>{d["name"]}</h2>
    <div class="label">Come si legge</div>
    <ol class="hier">{hier}</ol>
    <div class="label">Perché funziona</div>
    <ul class="why">{why}</ul>
    <div class="label">Il simbolo</div>
    <p>{d["sym"]}</p>
    <div class="care"><b>Da tenere presente.</b> {d["care"]}</div>
  </div>
</div>''')
    page(f'''
<div class="eyebrow">Direzione {k} · Applicazioni</div>
<h2>{d["name"]} nella vita del locale</h2>
<div class="mgrid">
  <figure class="m-sign">{mock_sign(k)}<figcaption>Insegna principale e insegna a bandiera, leggibili da lontano.</figcaption></figure>
  <figure>{mock_bag(k)}<figcaption>Busta per l’asporto, stampa a un colore su kraft.</figcaption></figure>
  <figure>{mock_cap(k)}<figcaption>Cappellino: solo il simbolo, ricamato.</figcaption></figure>
  <figure>{mock_apron(k)}<figcaption>Grembiule: marchio a un colore.</figcaption></figure>
  <figure>{mock_menu(k)}<figcaption>Menù e tovagliette.</figcaption></figure>
  <figure>{mock_social(k)}<figcaption>Profilo social: il simbolo nel cerchio.</figcaption></figure>
</div>''')

# naming page
gh = ""
for title, note, names in GROUPS:
    chips = "".join(f'<span class="chip">{n}</span>' for n in names)
    gh += f'<div class="grp"><b>{title}</b><p>{note}</p><div class="chips">{chips}</div></div>'
page(f'''
<div class="eyebrow">Altre proposte di nome</div>
<h2>Venticinque alternative valutate</h2>
<p class="sub">Le abbiamo raggruppate per tema. Nessuna ci sembra più forte delle quattro direzioni principali, ma potete indicarci quelle che vi piacciono: possiamo svilupparle allo stesso modo.</p>
<div class="grps">{gh}</div>
<p class="foot-note">Prima della scelta finale verificheremo per ogni nome marchi registrati, dominio internet e profili social disponibili.</p>
''')

# payoff page
page('''
<div class="eyebrow">Frasi e campagna di lancio</div>
<h2>Cosa diciamo, e quando</h2>
<div class="cols2">
  <div>
    <div class="label">La frase che accompagna sempre il marchio</div>
    <div class="quote">«Dove la Calabria sa di casa»</div>
    <p>Unisce le due idee del locale, il territorio e la casa. È breve, si legge bene su insegna, menù e social, e resterà valida negli anni.</p>
    <div class="label">Alternative</div>
    <ul class="why"><li>«I sapori di casa»</li><li>«Cucina di casa, anima calabrese»</li><li>«Tradizione di famiglia in Aspromonte»</li><li>«Radici, famiglia e tradizione»</li><li>«Dove la tradizione continua»</li></ul>
  </div>
  <div>
    <div class="label">Lo slogan per il rilancio (solo i primi mesi)</div>
    <div class="quote">«Cambiano le mani, non i sapori»</div>
    <p>Dice in una frase la novità e rassicura i clienti storici. Lo useremmo per manifesti, post e inaugurazione, separato dalla frase permanente.</p>
    <div class="label">Alternative</div>
    <ul class="why"><li>«Una nuova mano, la stessa tradizione»</li><li>«Da Nunziatina a Tania, la tradizione continua»</li><li>«Le ricette di ieri, le mani di oggi»</li><li>«Dalla nostra famiglia alla vostra tavola»</li></ul>
    <div class="care"><b>Foto vere, non di repertorio.</b> Proponiamo un servizio fotografico di Nunziatina e Tania che preparano insieme i maccaruni al ferretto: è l’immagine più forte della campagna.</div>
  </div>
</div>''')

# palette page
sw = "".join(f'<div class="sw"><div style="background:{c}"></div><b>{n}</b><span>{c}</span><p>{u}</p></div>' for n, c, u in [
    ("Terracotta", TERR, "Colore principale: forno, coccio, calore"),
    ("Oliva", OLIVA, "Secondario: campagna e Aspromonte"),
    ("Crema", CREMA, "Fondi chiari, carta, tovaglie"),
    ("Marrone", MARR, "Testi e versioni scure"),
    ("Grano", GRANO, "Dettagli: farina, pasta, spighe")])
page(f'''
<div class="eyebrow">Colori e caratteri</div>
<h2>Calda, semplice, di casa</h2>
<div class="swatches">{sw}</div>
<div class="type">
  <div><div class="label">Titoli</div><div style="{SERIF};font-size:34px;font-weight:700;color:{MARR}">Villa Nunziatina</div><p>Un carattere classico e caldo, leggibile anche da lontano.</p></div>
  <div><div class="label">Firma</div><div style="{SCRIPT};font-size:46px;color:{TERR};line-height:1">Tania</div><p>Un corsivo da firma; nella versione finale sarà disegnato a mano.</p></div>
  <div><div class="label">Testi</div><div style="{SANS};font-size:20px;color:{MARR}">Maccaruni al ferretto · Polpette della nonna</div><p>Un carattere semplice e moderno per menù e social.</p></div>
</div>
<p class="foot-note">Evitiamo oro, nero lucido e colori freddi: comunicano lusso o distanza, non casa.</p>''')

# next steps
page(f'''
<div class="eyebrow">Prossimi passi</div>
<h2>Cosa vi chiediamo ora</h2>
<div class="cols2">
  <div>
    <ol class="steps">
      <li><b>Scegliete una o due direzioni.</b> Va bene anche mescolare: un nome da una, un simbolo da un’altra.</li>
      <li><b>Verifica del nome.</b> Controlliamo marchi registrati, dominio e social.</li>
      <li><b>Disegno definitivo.</b> Il grafico rifinisce il marchio scelto e lo prova sui supporti reali.</li>
      <li><b>Servizio fotografico e campagna di lancio.</b></li>
      <li><b>Produzione.</b> Insegna, divise, menù, confezioni per l’asporto.</li>
    </ol>
  </div>
  <div>
    <div class="label">Cosa ci serve da voi</div>
    <ul class="check"><li>Il logo attuale e alcune foto del locale</li><li>L’anno di apertura</li><li>La provenienza del grano dei maccheroni, se volete citarla</li><li>Le misure della facciata e dell’insegna</li><li>Il colore preferito per le divise</li><li>I piatti del menù</li><li>Budget e data di riapertura</li></ul>
    <div class="choice"><div class="label">La vostra scelta</div>
      <div class="opts"><span>☐ A</span><span>☐ B</span><span>☐ C</span><span>☐ D</span><span>☐ Altro: ____________</span></div>
    </div>
  </div>
</div>
<div class="contact"><img src="{b64('idea-marketing-logo.webp','image/webp')}" alt=""><div><b>Idea Marketing di Coppola Fortunato</b><br>Via Campoli 34, 89134 Reggio Calabria · Tel. e WhatsApp 320 611 6711 · coppola.fortunato@gmail.com</div></div>
<p class="foot-note">I marchi in queste pagine sono bozze di lavoro per scegliere la direzione: non sono ancora i file definitivi.</p>''')

CSS = f'''
@page {{ size: 297mm 210mm; margin: 0 }}
* {{ box-sizing: border-box }}
body {{ margin:0; {SANS}; color:{MARR}; -webkit-print-color-adjust:exact; print-color-adjust:exact }}
.page {{ width:297mm; height:210mm; padding:15mm 18mm 16mm; position:relative; overflow:hidden; background:#FBF6EF; page-break-after:always }}
.page:last-child {{ page-break-after:auto }}
.foot {{ position:absolute; left:18mm; right:18mm; bottom:7mm; display:flex; justify-content:space-between; font-size:8.5px; letter-spacing:1.5px; text-transform:uppercase; color:#9A8572; border-top:1px solid #E6D8C6; padding-top:2.5mm }}
.eyebrow {{ font-size:10px; letter-spacing:2.5px; text-transform:uppercase; color:{TERR}; font-weight:700; margin-bottom:2mm }}
h1 {{ {SERIF}; font-size:58px; margin:2mm 0 5mm; color:{MARR}; line-height:1 }}
h2 {{ {SERIF}; font-size:30px; margin:0 0 6mm; color:{MARR}; font-weight:700 }}
p {{ font-size:12.5px; line-height:1.55; margin:0 0 3mm }}
.big {{ {SERIF}; font-size:18px; line-height:1.45 }}
.note {{ background:#F1E6D6; padding:3.5mm 4.5mm; border-radius:2mm; font-size:11.5px }}
.label {{ font-size:9.5px; letter-spacing:2px; text-transform:uppercase; color:{OLIVA}; font-weight:700; margin:4mm 0 1.5mm }}
.cols2 {{ display:grid; grid-template-columns:1.1fr 1fr; gap:14mm }}
.c-page {{ padding:0; background:{CREMA} }}
.cover {{ display:grid; grid-template-columns:1fr 1fr; height:100% }}
.cover-l {{ padding:26mm 14mm 18mm 20mm; display:flex; flex-direction:column }}
.cover-l .lead {{ {SERIF}; font-size:18px; line-height:1.45; max-width:115mm }}
.by {{ margin-top:auto; display:flex; align-items:center; gap:5mm; font-size:10px; letter-spacing:2px; text-transform:uppercase; color:#8A7562 }}
.by img {{ height:13mm }}
.cover-r {{ background:{MARR}; display:grid; grid-template-columns:1fr 1fr; gap:6mm; padding:16mm; align-content:center }}
.cl svg {{ width:100%; height:100%; border-radius:2mm; display:block }}
.pillars {{ display:flex; flex-direction:column; gap:3.5mm }}
.pill {{ display:flex; gap:4mm; align-items:flex-start; background:#fff; border:1px solid #EADDCB; border-radius:2mm; padding:3.5mm 4mm }}
.pill span {{ {SERIF}; font-size:26px; color:{TERR}; line-height:1; width:8mm }}
.pill b {{ font-size:13px }} .pill p {{ margin:1mm 0 0; font-size:11.5px }}
.avoid {{ border-left:3px solid {TERR}; padding:1mm 0 1mm 4mm }} .avoid p {{ font-size:11.5px; margin:1mm 0 0 }}
.ovgrid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:6mm }}
.ov {{ position:relative }} .ovl svg {{ width:100%; display:block; border:1px solid #EADDCB; border-radius:2mm }}
.ovk {{ position:absolute; top:2mm; left:3mm; {SERIF}; font-weight:700; font-size:20px; color:{TERR} }}
.ov b {{ display:block; {SERIF}; font-size:15px; margin-top:3mm }} .ov p {{ font-size:11px; color:#8A7562; margin:1mm 0 0 }}
.cmp {{ width:100%; border-collapse:collapse; margin-top:6mm; font-size:12px }} .cmp th {{ {SERIF}; color:{TERR}; font-size:15px; padding:1.5mm; width:16% }} .cmp th:first-child {{ width:36% }} .cmp td {{ border-top:1px solid #EADDCB; padding:2mm 1.5mm; text-align:center }} .cmp td:first-child {{ text-align:left }} .dots {{ color:{TERR}; letter-spacing:2px; font-size:13px }} .dots i {{ color:#E3D3BF; font-style:normal }}
.reco {{ margin-top:5mm; background:#F1E6D6; border-radius:2mm; padding:4mm 5mm; font-size:12.5px; line-height:1.5 }}
.dir {{ display:grid; grid-template-columns:112mm 1fr; gap:12mm; height:100% }}
.main-logo svg {{ width:112mm; height:112mm; display:block; border:1px solid #EADDCB; border-radius:2mm }}
.variants {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; margin-top:4mm }}
.variants svg {{ width:100%; display:block; border-radius:1.5mm }}
.vbox {{ aspect-ratio:1; overflow:hidden; border-radius:1.5mm }}
.vbox.mono {{ background:#fff; border:1px solid #EADDCB }}
.vbox.icon {{ display:flex; align-items:center; background:{CREMA}; border:1px solid #EADDCB }}
.variants span {{ display:block; font-size:9px; color:#8A7562; margin-top:1.2mm; text-align:center }}
.hier {{ margin:0; padding-left:5mm; font-size:12.5px; line-height:1.6 }}
.hier li::marker {{ color:{TERR}; font-weight:700 }}
.why {{ margin:0; padding-left:4.5mm; font-size:12.5px; line-height:1.5 }} .why li {{ margin-bottom:1.5mm }}
.why li::marker {{ color:{TERR} }}
.care {{ margin-top:4mm; background:#F1E6D6; border-left:3px solid {TERR}; padding:3mm 4mm; font-size:11.5px; line-height:1.5 }}
.mgrid {{ display:grid; grid-template-columns:repeat(4,1fr); grid-template-rows:auto auto; gap:4mm 6mm }}
.mgrid figure {{ margin:0; background:#fff; border:1px solid #EADDCB; border-radius:2mm; padding:2mm; display:flex; flex-direction:column }}
.mgrid figure svg {{ width:100%; height:58mm; display:block }}
.mgrid .m-sign {{ grid-column:span 3 }}
.mgrid .m-sign svg {{ height:62mm }}
.mgrid figure:nth-child(n+3) svg {{ height:56mm }}
.mgrid figure:nth-child(n+3) {{ grid-column:span 1 }}
.mgrid {{ grid-template-columns:1fr 1fr 1fr 1fr }}
figcaption {{ font-size:9.5px; color:#8A7562; margin-top:1.5mm; text-align:center }}
.sub {{ max-width:200mm; margin-top:-3mm }}
.grps {{ display:grid; grid-template-columns:1fr 1fr; gap:9mm 10mm; margin-top:6mm }}
.grp b {{ {SERIF}; font-size:18px }} .grp p {{ font-size:12px; color:#8A7562; margin:1mm 0 2mm }}
.chips {{ display:flex; flex-wrap:wrap; gap:1.8mm }}
.chip {{ background:#fff; border:1px solid #E3D3BF; border-radius:10mm; padding:1.6mm 3.6mm; font-size:12.5px; {SERIF} }}
.foot-note {{ position:absolute; bottom:15mm; left:18mm; right:18mm; font-size:10.5px; color:#8A7562; font-style:italic }}
.quote {{ {SERIF}; font-style:italic; font-size:24px; color:{TERR}; margin:1mm 0 3mm }}
.swatches {{ display:grid; grid-template-columns:repeat(5,1fr); gap:5mm }}
.sw div {{ height:30mm; border-radius:2mm; border:1px solid #E3D3BF }}
.sw b {{ display:block; margin-top:2mm; font-size:13px }} .sw span {{ font-size:10.5px; color:#8A7562 }} .sw p {{ font-size:10.5px; margin-top:1mm }}
.type {{ display:grid; grid-template-columns:1fr 0.8fr 1.2fr; gap:8mm; margin-top:7mm }}
.type p {{ font-size:11px; color:#8A7562; margin-top:2mm }}
.steps {{ padding-left:5mm; font-size:13px; line-height:1.5 }} .steps li {{ margin-bottom:3mm }} .steps li::marker {{ color:{TERR}; font-weight:700 }}
.check {{ padding-left:4.5mm; font-size:12px; line-height:1.6; margin:0 }} .check li::marker {{ color:{OLIVA} }}
.choice {{ margin-top:5mm; border:1.5px dashed {TERR}; border-radius:2mm; padding:1mm 4mm 4mm }}
.contact {{ position:absolute; left:18mm; right:18mm; bottom:26mm; display:flex; gap:6mm; align-items:center; font-size:11px; line-height:1.6; border-top:1px solid #E6D8C6; padding-top:5mm }} .contact img {{ height:11mm }}
.opts {{ display:flex; gap:6mm; font-size:14px; {SERIF} }}
'''

html = ['<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Villa Nunziatina – Proposte</title>',
        '<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600&family=Lato:wght@400;700&family=Playfair+Display:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">',
        f'<style>{CSS}</style></head><body>']
n = len(pages)
for i, (inner, cls, foot) in enumerate(pages, 1):
    f = f'<div class="foot"><span>Villa Nunziatina · Proposte di identità visiva</span><span>Idea Marketing · {i}/{n}</span></div>' if foot else ""
    html.append(f'<section class="page {cls}">{inner}{f}</section>')
html.append('</body></html>')
(HERE/"proposte.html").write_text("".join(html), encoding="utf-8")
print("pages", n)
