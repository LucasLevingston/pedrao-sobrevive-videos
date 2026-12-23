"""Pedrão, o protagonista do canal Pedrão Sobrevivência, desenhado por código (SVG).

Fonte única do visual: qualquer cena usa estas funções, nunca um desenho novo.
  python3 kit/pedrao.py frente:em_pe:feliz saida.svg
Identificadores:
  frente:<pose>:<expressao>[:dano]   perfil:<pose>:<expressao>[:dano]   costas:em_pe[::dano]   cabeca:<expressao>
"""
import math, random, sys

INK = "#1B1420"; SW = 7
PELE, PELE_S, PELE_L = "#E3A177", "#C67F58", "#F3BE98"
NARIZ = "#DC8A66"
PELO, PELO_L = "#3A2219", "#5B382A"
AZUL, AZUL_S, AZUL_L = "#3F6FA8", "#2D5383", "#5C8CC4"
CINZA = "#8E99A8"
BOTA, BOTA_S, SOLA = "#7A4A2B", "#5B341D", "#2B2430"
GRAXA = "#22304A"
METAL, METAL_S = "#C3CBD6", "#8C96A5"
VERM = "#C9403A"
COX, COX_L, COX_S = "#D98A33", "#F0B45C", "#B06A22"

_n = [0]
def uid(p="i"):
    _n[0] += 1; return f"{p}{_n[0]}"

def st(f, w=SW):
    return f'fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'

def linha(d, w=5, cor=INK, extra=""):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def forma(d, cor, dentro="", w=SW):
    """Forma com sombra/estampa recortada por dentro e contorno por cima."""
    k = uid("c")
    return (f'<clipPath id="{k}"><path d="{d}"/></clipPath><path d="{d}" fill="{cor}"/>'
            f'<g clip-path="url(#{k})">{dentro}</g>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

def pelos(x0, y0, x1, y1, n, seed=1, tam=15, incl=0, w=3.4):
    r = random.Random(seed); out = []
    for i in range(n):
        x = r.uniform(x0, x1); y = y0 + (y1 - y0) * (i + r.random()) / n
        a = math.radians(incl + r.uniform(-28, 28)); L = tam * r.uniform(.7, 1.2)
        ex, ey = x + L * math.sin(a), y + L * math.cos(a)
        out.append(f"M{x:.1f} {y:.1f} Q{x + L*.5*math.sin(a) + 3:.1f} {y + L*.5*math.cos(a):.1f} {ex:.1f} {ey:.1f}")
    return linha(" ".join(out), w, PELO)

# ------------------------------------------------------------------ objetos
def coxinha(x, y, s=1.0, rot=0, mordida=False):
    d = "M0 -62 C14 -40 52 -14 50 22 C48 52 24 60 0 60 C-24 60 -48 52 -50 22 C-52 -14 -14 -40 0 -62 Z"
    dentro = (f'<path d="M-60 30 Q0 70 60 10 L60 80 L-60 80 Z" fill="{COX_S}"/>'
              f'<path d="M-26 -4 Q-34 14 -28 32" stroke="{COX_L}" stroke-width="11" fill="none" stroke-linecap="round"/>'
              + "".join(f'<circle cx="{a}" cy="{b}" r="3" fill="{COX_S}"/>' for a, b in [(6, -20), (20, 6), (-4, 16), (14, 30), (-14, 40), (30, 24)]))
    m = ""
    if mordida:
        m = (f'<path d="M4 -70 L70 -70 L62 6 Q44 14 38 -2 Q22 2 20 -16 Q4 -16 6 -34 Z" fill="#FBE9CF" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M12 -78 L80 -78 L80 2 Q70 -4 62 -10 Q48 -8 44 -22 Q28 -22 28 -38 Q12 -42 12 -56 Z" fill="none"/>')
        d = "M0 -62 C2 -58 4 -54 7 -50 Q6 -32 22 -30 Q24 -12 40 -14 Q44 0 50 8 C54 44 30 60 0 60 C-24 60 -48 52 -50 22 C-52 -14 -14 -40 0 -62 Z"
        m = f'<path d="M7 -50 Q6 -32 22 -30 Q24 -12 40 -14 Q44 0 50 8" fill="none" stroke="#FBE9CF" stroke-width="13" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{forma(d, COX, dentro + m, 6)}</g>'

def chave(x, y, s=1.0, rot=0):
    d = ("M-13 -40 L-13 90 Q-13 104 0 104 Q13 104 13 90 L13 -40 Q40 -52 40 -84 Q40 -104 24 -116 L24 -84 L0 -70 L-24 -84 L-24 -116 "
         "Q-40 -104 -40 -84 Q-40 -52 -13 -40 Z")
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + forma(d, METAL, f'<path d="M3 -60 H50 V110 H3 Z" fill="{METAL_S}"/>', 6) + '</g>')

# ------------------------------------------------------------------ rosto (centro 0,0 = meio do crânio)
EXPR = {
 #            olhos(ry) pupila lid  sobr(dy,ang) boca       extras
 "neutro":     dict(ry=27, pu=12, lid=.12, b=(0, 0),    boca="fechada"),
 "feliz":      dict(ry=27, pu=13, lid=0,   b=(-10, -6), boca="sorrisao", bochecha=1),
 "fome":       dict(ry=30, pu=17, lid=0,   b=(-14, -12), boca="baba", brilho=1, bochecha=1),
 "medo":       dict(ry=32, pu=7,  lid=0,   b=(-14, -22), boca="tremida", suor=1),
 "desespero":  dict(ry=36, pu=6,  lid=0,   b=(-20, -26), boca="grito", suor=1, lagrima=1),
 "surpresa":   dict(ry=36, pu=10, lid=0,   b=(-26, -4), boca="o"),
 "corajoso":   dict(ry=25, pu=12, lid=.3,  b=(8, 20),   boca="lado"),
 "bravo":      dict(ry=25, pu=11, lid=.25, b=(10, 26),  boca="dentes"),
 "culpado":    dict(ry=26, pu=11, lid=.15, b=(-6, -16), boca="amarelo", olhar=(11, 1), suor=1),
 "mastigando": dict(ry=26, pu=12, lid=.62, b=(-6, -4),  boca="cheia", bochecha=1),
 "cansado":    dict(ry=24, pu=11, lid=.55, b=(4, -14),  boca="lingua", suor=1),
 "chorando":   dict(ry=27, pu=12, lid=.35, b=(-4, -26), boca="beico", lagrima=2),
}

def _olho(cx, cy, e, lado):
    k = uid("o"); ry = e["ry"]; rx = 25; ox, oy = e.get("olhar", (0, 0))
    g = (f'<clipPath id="{k}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff"/><g clip-path="url(#{k})">'
         f'<circle cx="{cx - lado*4 + ox}" cy="{cy + 3 + oy}" r="{e["pu"]}" fill="{INK}"/>'
         f'<circle cx="{cx - lado*4 + ox + e["pu"]*.35}" cy="{cy + 3 + oy - e["pu"]*.4}" r="{e["pu"]*.34}" fill="#fff"/>')
    if e.get("brilho"): g += f'<circle cx="{cx - lado*4 - 6}" cy="{cy + 10}" r="4" fill="#fff"/>'
    if e["lid"]:
        ly = cy - ry + 2 * ry * e["lid"]
        g += f'<rect x="{cx-40}" y="{cy-ry-6}" width="80" height="{ly-cy+ry+6}" fill="{PELE_S}"/>' + linha(f"M{cx-40} {ly} H{cx+40}", 6)
    return g + f'</g><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="6"/>'

def _sobr(cx, cy, e, lado):
    dy, a = e["b"]
    d = "M-32 5 Q-26 -13 0 -14 Q26 -13 33 3 Q16 -1 0 2 Q-16 3 -32 5 Z"
    return f'<g transform="translate({cx} {cy - 47 + dy}) rotate({a * -lado}) scale({-lado} 1)"><path d="{d}" {st(PELO, 5)}/></g>'

def _boca(tipo, x=0, y=84):
    """Boca no meio da barba. O bigode é desenhado depois, por cima."""
    esc = "#5A1622"
    def b(d, dentro="", cor=esc): return forma(d, cor, dentro, 6)
    lingua = lambda cy, r=26: f'<ellipse cx="0" cy="{cy}" rx="{r}" ry="16" fill="#E2646C"/>'
    m = {
     "fechada":  linha("M-26 4 Q0 12 26 4", 7),
     "sorrisao": b("M-52 -8 Q0 8 52 -8 Q46 46 0 48 Q-46 46 -52 -8 Z", '<path d="M-60 -20 H60 V8 Q0 18 -60 8 Z" fill="#fff"/>' + lingua(44)),
     "baba":     b("M-44 -4 Q0 8 44 -4 Q42 44 0 46 Q-42 44 -44 -4 Z", lingua(34, 30))
                 + f'<path d="M26 34 Q24 66 32 82 Q42 90 44 74 Q42 54 40 28 Z" fill="#BFE6FA" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',
     "tremida":  b("M-42 2 Q-28 -8 -14 2 Q0 12 14 2 Q28 -8 42 2 Q44 28 30 28 Q14 20 0 28 Q-14 36 -30 28 Q-44 28 -42 2 Z",
                   linha("M-24 -10 V40 M-8 -10 V40 M8 -10 V40 M24 -10 V40", 3, "#A9A3AD"), "#fff"),
     "grito":    b("M-48 -8 Q0 -22 48 -8 Q56 74 0 78 Q-56 74 -48 -8 Z", '<path d="M-50 -30 H50 V6 Q0 -4 -50 6 Z" fill="#fff"/>' + lingua(66, 32)),
     "o":        b("M0 -10 C26 -10 30 14 28 28 C26 48 12 54 0 54 C-12 54 -26 48 -28 28 C-30 14 -26 -10 0 -10 Z", lingua(50, 20)),
     "lado":     b("M-20 8 Q14 12 46 -10 Q42 24 14 26 Q-8 26 -20 8 Z", "", "#fff"),
     "dentes":   b("M-44 0 Q0 -10 44 0 Q48 30 36 32 Q0 24 -36 32 Q-48 30 -44 0 Z",
                   linha("M-22 -10 V40 M0 -10 V40 M22 -10 V40 M-50 14 H50", 3, "#A9A3AD"), "#fff"),
     "amarelo":  b("M-46 -4 Q0 4 46 -4 Q46 24 0 28 Q-46 24 -46 -4 Z",
                   linha("M-24 -10 V40 M-8 -10 V40 M8 -10 V40 M24 -10 V40", 3, "#A9A3AD"), "#fff"),
     "cheia":    linha("M-20 8 Q-8 0 2 8 Q12 16 24 6", 7)
                 + "".join(f'<circle cx="{a}" cy="{c}" r="5" fill="{COX_L}" stroke="{INK}" stroke-width="2.5"/>' for a, c in [(-34, 24), (30, 30), (8, 42)]),
     "lingua":   b("M-34 0 Q0 8 34 0 Q34 26 0 28 Q-34 26 -34 0 Z")
                 + f'<path d="M-4 14 Q-6 58 14 58 Q34 56 28 12 Z" {st("#E2646C", 5)}/>' + linha("M13 20 V40", 4, "#B9434E"),
     "beico":    b("M-34 24 Q0 -10 34 24 Q0 34 -34 24 Z") + linha("M-16 40 Q0 32 16 40", 5),
    }[tipo]
    return f'<g transform="translate({x} {y})">{m}</g>'

BARBA = ("M-132 -8 Q-120 24 -100 34 Q-66 50 0 46 Q66 50 100 34 Q120 24 132 -8 "
         "Q156 30 146 62 Q166 92 142 118 Q148 152 114 164 Q104 194 72 190 Q50 216 22 200 Q0 220 -22 200 "
         "Q-50 216 -72 190 Q-104 194 -114 164 Q-148 152 -142 118 Q-166 92 -146 62 Q-156 30 -132 -8 Z")

def cabeca(expr="neutro", costas=False):
    e = EXPR[expr]
    cranio = "M-128 20 C-140 -100 -78 -154 0 -154 C78 -154 140 -100 128 20 C126 90 80 120 0 120 C-80 120 -126 90 -128 20 Z"
    orelha = lambda s: (f'<g transform="translate({s*134} 2) scale({s} 1)"><path d="M-10 -30 C22 -44 36 -18 28 6 C22 30 4 38 -10 28 Z" {st(PELE)}/>'
                        + linha("M2 -14 Q16 -18 14 0 Q12 10 4 12", 4, PELE_S) + pelos(6, -4, 16, 8, 3, 5, 10, 60, 2.6) + '</g>')
    g = [orelha(-1), orelha(1)]
    if costas:
        g.append(f'<path d="{BARBA}" {st(PELO)}/>')
        dentro = (f'<path d="M30 -170 Q110 -60 60 140 L170 140 L170 -170 Z" fill="{PELE_S}" opacity=".55"/>'
                  f'<ellipse cx="-52" cy="-98" rx="30" ry="17" fill="{PELE_L}" transform="rotate(-32 -52 -98)"/>')
        g.append(forma(cranio, PELE, dentro))
        g.append(linha("M-52 66 Q0 80 52 66 M-44 92 Q0 104 44 92", 5, PELE_S))
        g.append(pelos(-80, 84, 80, 112, 16, 9, 14))
        return "".join(g)
    dentro = (f'<path d="M64 -170 Q128 -60 84 60 L170 80 L170 -170 Z" fill="{PELE_S}" opacity=".6"/>'
              f'<ellipse cx="-54" cy="-104" rx="32" ry="17" fill="{PELE_L}" transform="rotate(-30 -54 -104)"/>'
              f'<circle cx="-14" cy="-128" r="8" fill="{PELE_L}"/>')
    if e.get("bochecha"):
        dentro += "".join(f'<ellipse cx="{s*86}" cy="34" rx="26" ry="16" fill="#E8705F" opacity=".5"/>' for s in (-1, 1))
    if expr in ("medo", "desespero"):
        dentro += f'<path d="M-150 -170 H150 V-92 Q0 -70 -150 -92 Z" fill="#8FA6C8" opacity=".45"/>'
    g.append(forma(cranio, PELE, dentro))
    if e["b"][0] < -8 or e["b"][1] > 15:
        g.append(linha("M-34 -98 Q0 -106 34 -98 M-24 -114 Q0 -120 24 -114", 4, PELE_S))
    mechas = linha("M-104 70 Q-112 104 -88 132 M-72 96 Q-74 140 -48 168 M104 70 Q112 104 88 132 M72 96 Q74 140 48 168 M-16 158 Q-10 180 -4 188 M20 154 Q18 174 12 184 M-124 44 Q-132 66 -126 84 M124 44 Q132 66 126 84", 5, PELO_L)
    g.append(forma(BARBA, PELO, mechas))
    if e["boca"] == "cheia":
        g.append("".join(f'<path d="M{s*48} 28 Q{s*78} -2 {s*112} 24 Q{s*122} 60 {s*84} 66 Q{s*48} 62 {s*48} 28 Z" {st(PELE, 6)}/>' for s in (-1, 1)))
    g.append(_boca(e["boca"]))
    for s in (-1, 1):
        g.append(_olho(s * 46, -18, e, s))
    for s in (-1, 1):
        g.append(_sobr(s * 48, -18, e, s))
    # bigode e nariz de batata
    sobe = -8 if e["boca"] in ("grito", "sorrisao", "o", "baba") else 0
    g.append(f'<g transform="translate(0 {sobe})"><path d="M0 48 Q-28 34 -56 50 Q-84 60 -96 44 Q-96 86 -58 88 Q-20 90 0 70 Q20 90 58 88 Q96 86 96 44 Q84 60 56 50 Q28 34 0 48 Z" {st(PELO, 6)}/>'
             + linha("M-66 72 Q-46 78 -28 68 M66 72 Q46 78 28 68", 4, PELO_L) + '</g>')
    g.append(forma("M0 -8 C20 -8 24 10 36 18 C48 34 34 54 16 50 Q0 58 -16 50 C-34 54 -48 34 -36 18 C-24 10 -20 -8 0 -8 Z", NARIZ,
                   f'<ellipse cx="-12" cy="16" rx="11" ry="7" fill="{PELE_L}"/>', 6))
    if e.get("suor"):
        for x, y, s in [(112, -86, 1), (-122, -58, .8)]:
            g.append(f'<path transform="translate({x} {y}) scale({s})" d="M0 -26 Q20 4 0 14 Q-20 4 0 -26 Z" fill="#9ED8F6" stroke="{INK}" stroke-width="4"/>')
    for i in range(e.get("lagrima", 0)):
        for s in (-1, 1):
            g.append(f'<path d="M{s*58} 14 Q{s*84} 30 {s*80} {54+i*26} Q{s*72} {66+i*26} {s*64} {52+i*26} Q{s*66} 32 {s*48} 18 Z" fill="#9ED8F6" stroke="{INK}" stroke-width="4"/>')
    return "".join(g)

def cabeca_perfil(expr="neutro"):
    """Olhando para a direita."""
    e = EXPR[expr]
    cr = "M-118 30 C-140 -90 -80 -154 6 -154 C84 -154 116 -96 112 -40 C122 -20 118 40 96 90 Q0 130 -90 96 Q-112 70 -118 30 Z"
    g = []
    dentro = (f'<path d="M-170 -120 Q-70 -20 -60 130 L-170 130 Z" fill="{PELE_S}" opacity=".6"/>'
              f'<ellipse cx="22" cy="-116" rx="36" ry="16" fill="{PELE_L}" transform="rotate(14 22 -116)"/>')
    g.append(forma(cr, PELE, dentro))
    ba = ("M-46 -22 Q-34 20 0 34 Q50 46 100 40 Q134 44 146 66 Q152 100 128 118 Q136 150 104 164 Q92 196 58 188 Q34 212 8 194 Q-22 206 -40 178 "
          "Q-74 178 -78 144 Q-104 128 -88 100 Q-96 60 -72 40 Q-64 4 -46 -22 Z")
    g.append(forma(ba, PELO, linha("M-50 60 Q-58 100 -30 134 M-6 92 Q-8 138 18 166 M44 118 Q46 150 66 168 M84 110 Q92 128 88 146", 5, PELO_L)))
    g.append(f'<path d="M-62 -30 C-34 -48 -14 -24 -22 2 C-28 28 -48 32 -60 20 Z" {st(PELE)}/>' + linha("M-48 -14 Q-34 -18 -36 0", 4, PELE_S))
    bt = {"grito": "grito", "baba": "baba", "sorrisao": "sorrisao", "o": "o", "tremida": "tremida", "amarelo": "amarelo", "dentes": "dentes", "lingua": "lingua"}.get(e["boca"], "fechada")
    g.append(f'<g transform="translate(86 88) scale(.72 .86)">{_boca(bt, 0, 0)}</g>')
    g.append(_olho(74, -20, dict(e, olhar=(12, 0)), -.2))
    g.append(f'<g transform="translate(76 {-68 + e["b"][0]}) rotate({e["b"][1]*.9}) scale(-.95 1)"><path d="M-32 5 Q-26 -13 0 -14 Q26 -13 33 3 Q16 -1 0 2 Q-16 3 -32 5 Z" {st(PELO, 5)}/></g>')
    g.append(f'<path d="M126 44 Q92 34 60 52 Q36 62 24 46 Q26 84 62 86 Q104 86 134 66 Z" {st(PELO, 6)}/>')
    g.append(forma("M104 -12 C122 -12 128 4 146 12 C166 28 154 54 132 50 C112 52 98 42 100 24 Z", NARIZ, f'<ellipse cx="136" cy="18" rx="10" ry="6" fill="{PELE_L}"/>', 6))
    if e.get("suor"):
        for x, y in [(-60, -140), (-116, -84), (-150, -20)]:
            g.append(f'<path transform="translate({x} {y}) rotate(-60)" d="M0 -26 Q20 4 0 14 Q-20 4 0 -26 Z" fill="#9ED8F6" stroke="{INK}" stroke-width="4"/>')
    return "".join(g)

# ------------------------------------------------------------------ membros (lado direito da tela; o esquerdo é espelhado)
BR, AB = 128, 112
def mao(tipo="aberta"):
    if tipo == "punho":
        return f'<path d="M-36 -8 Q-42 44 0 48 Q42 44 36 -8 Z" {st(PELE)}/>' + linha("M-16 22 V42 M2 24 V46 M20 22 V40", 5)
    if tipo == "aponta":
        return (f'<path d="M-34 -8 Q-40 38 -6 42 Q36 44 34 -8 Z" {st(PELE)}/><path d="M-26 26 L-24 82 Q-14 94 -4 82 L-2 30 Z" {st(PELE)}/>' + linha("M10 26 V40 M22 22 V36", 5))
    if tipo == "espalmada":
        return ("".join(f'<g transform="rotate({a})"><path d="M-10 20 L-9 {l} Q0 {l+12} 9 {l} L10 20 Z" {st(PELE, 6)}/></g>' for a, l in [(58, 50), (24, 66), (0, 70), (-24, 64)])
                + f'<path d="M-34 -8 Q-38 42 0 44 Q38 42 34 -8 Z" fill="{PELE}"/>' + linha("M-34 -8 Q-37 20 -26 32 M34 -8 Q37 22 24 34", 6))
    return (f'<path d="M-34 -8 Q-38 36 -26 54 Q0 66 26 52 Q38 34 34 -8 Z" {st(PELE)}/>' + linha("M-10 36 V56 M8 36 V56", 5)
            + f'<path d="M-28 0 Q-52 10 -46 34 Q-34 42 -24 26" {st(PELE, 6)}/>')

def braco(abrir, dobrar, mao_="aberta", prop="", dano=False, seed=3, sobre=False):
    ante = forma(f"M-34 -10 L-31 {AB} Q0 {AB+14} 31 {AB} L36 -10 Q0 -34 -34 -10 Z", PELE,
                 f'<path d="M12 -40 V140 H60 V-40 Z" fill="{PELE_S}" opacity=".55"/>' + pelos(-26, 6, 24, AB - 12, 24, seed, 16))
    manga = forma(f"M-46 -10 Q-52 {BR*.6} -42 {BR-2} Q0 {BR+16} 42 {BR-2} Q54 {BR*.6} 46 -10 Q0 -50 -46 -10 Z", AZUL,
                  f'<path d="M16 -60 V150 H70 V-60 Z" fill="{AZUL_S}"/>' + (_rasgo(-22, 52) if dano else linha("M-30 70 Q-14 78 -6 70", 4, AZUL_S)))
    punho = f'<path d="M-46 {BR-20} Q0 {BR-4} 46 {BR-20} L48 {BR+8} Q0 {BR+26} -48 {BR+8} Z" {st(AZUL_L)}/>'
    baixo = f'<g transform="translate(0 {BR}) rotate({-dobrar})">{ante}<g transform="translate(0 {AB})">{prop}{mao(mao_)}</g></g>'
    ordem = manga + punho + baixo if sobre else baixo + manga + punho   # sobre: antebraço dobrado na frente da manga
    return f'<g transform="rotate({-abrir})">{ordem}</g>'

def _rasgo(x, y, s=1.0, seed=2):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -6 L-12 -14 L-4 -6 L14 -18 L22 -8 L46 -10 L34 4 L44 14 L20 12 L12 24 L0 12 L-20 18 L-16 6 Z" fill="{PELE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            + pelos(0, -2, 22, 14, 6, seed, 11, 0, 3) + '</g>')

def perna(abrir=0, dobrar=0, dano=False, coxa=46):
    """Perna curta e grossa. Com dano a barra vira bermuda rasgada e a canela peluda aparece."""
    canela = forma("M-36 -10 L-34 78 H34 L38 -10 Z", PELE, f'<path d="M12 -20 V90 H60 V-20 Z" fill="{PELE_S}" opacity=".55"/>' + pelos(-26, 0, 24, 58, 18, 7, 15))
    bota = (forma("M-44 40 Q0 28 44 40 L48 86 Q92 92 96 122 L-46 122 Z", BOTA, f'<path d="M-60 98 Q20 104 110 98 V130 H-60 Z" fill="{BOTA_S}"/>' + linha("M4 56 L36 62 M4 72 L38 78", 5, "#E9D9B4"))
            + f'<path d="M-50 116 H100 Q104 136 92 138 H-46 Q-54 136 -50 116 Z" {st(SOLA)}/>')
    if dano:
        baixo = canela + bota
        cima = forma("M-62 -40 L-54 34 L-40 22 L-28 42 L-10 24 L6 46 L22 26 L38 40 L52 22 L62 -40 Z", AZUL, f'<path d="M24 -40 V90 H80 V-40 Z" fill="{AZUL_S}"/>')
        return f'<g transform="rotate({-abrir})"><g transform="translate(0 {coxa}) rotate({-dobrar})">{baixo}</g>{cima}</g>'
    calca = forma("M-50 -20 L-48 44 Q0 58 50 44 L52 -20 Z", AZUL, f'<path d="M18 -40 V70 H80 V-40 Z" fill="{AZUL_S}"/>')
    cima = forma(f"M-62 -34 L-52 {coxa-2} Q0 {coxa+16} 54 {coxa-2} L62 -34 Z", AZUL, f'<path d="M24 -50 V70 H80 V-50 Z" fill="{AZUL_S}"/>')
    barra = f'<path d="M-52 32 Q0 48 54 32 L54 54 Q0 70 -52 54 Z" {st(AZUL_L)}/>'
    return f'<g transform="rotate({-abrir})"><g transform="translate(0 {coxa}) rotate({-dobrar})">{bota}{calca}{barra}</g>{cima}</g>'

# ------------------------------------------------------------------ tronco
CORPO = "M-150 -150 C-232 -110 -262 20 -256 120 C-250 226 -170 286 0 288 C170 286 250 226 256 120 C262 20 232 -110 150 -150 C100 -182 -100 -182 -150 -150 Z"

def _manchas():
    return "".join(f'<path d="{d}" fill="{GRAXA}" opacity=".55"/>' for d in
                   ["M-190 120 q30 -26 56 -4 q34 4 20 30 q-14 30 -44 16 q-44 2 -32 -42 Z", "M150 176 q24 -18 42 2 q18 18 -4 32 q-34 12 -44 -8 q-6 -16 6 -26 Z", "M-120 214 q16 -10 26 4 q2 16 -14 16 q-20 -4 -12 -20 Z"])

def tronco(dano=False, costas=False, coxinha_bolso=True):
    dentro = (f'<path d="M150 -220 C230 -60 210 170 20 300 L300 320 L300 -220 Z" fill="{AZUL_S}"/>'
              f'<path d="M-214 -40 Q-232 60 -204 140" fill="none" stroke="{AZUL_L}" stroke-width="18" stroke-linecap="round" opacity=".8"/>')
    if costas:
        dentro += linha("M0 -190 V300", 5) + linha("M-250 150 Q0 220 250 150 M-250 178 Q0 248 250 178", 6)
        dentro += _manchas()
        if dano: dentro += _rasgo(-110, 20, 1.5) + _rasgo(80, 90, 1.2, 4)
        letras = (f'<path d="M-118 -78 Q0 -58 118 -78 L122 -6 Q0 14 -122 -6 Z" {st("#F1E7D0", 6)}/>'
                  f'<text x="0" y="-18" text-anchor="middle" font-family="Anton" font-size="52" fill="{VERM}">PEDRÃO</text>')
        return forma(CORPO, AZUL, dentro) + letras
    # peito aberto e peludo + zíper
    dentro += _manchas()
    dentro += linha("M-252 168 Q0 236 252 168 M-250 194 Q0 262 250 194", 5) 
    dentro += f'<path d="M-24 208 h48 v30 h-48 Z" {st(METAL, 5)}/>' + f'<path d="M-10 216 h20 v14 h-20 Z" fill="{AZUL_S}" stroke="{INK}" stroke-width="4"/>'
    if dano: dentro += _rasgo(-176, 104, 1.5) + _rasgo(120, 158, 1.5, 4) + _rasgo(-74, 140, 1.1, 6)
    g = forma(CORPO, AZUL, dentro)
    g += forma("M-92 -168 L0 40 L92 -168 Q0 -186 -92 -168 Z", PELE, f'<path d="M20 -190 L0 60 L120 -190 Z" fill="{PELE_S}" opacity=".5"/>' + pelos(-52, -30, 52, -8, 14, 21, 18) + pelos(-24, -8, 24, 18, 12, 22, 16))
    g += linha("M0 40 V196", 7) + linha("M0 48 V190", 3, METAL, 'stroke-dasharray="3 7"') + f'<path d="M-9 36 h18 v24 h-18 Z" {st(METAL, 4)}/>'
    g += "".join(f'<path d="M{s*96} -172 L{s*4} 36 L{s*66} 6 L{s*150} -140 Z" {st(AZUL_L)}/>' for s in (-1, 1))
    # crachá (esquerda da tela) e bolso com coxinha (direita da tela)
    g += f'<g transform="rotate(-5 -142 44)"><rect x="-206" y="20" width="126" height="50" rx="10" {st("#F1E7D0", 5)}/><text x="-143" y="59" text-anchor="middle" font-family="Anton" font-size="36" fill="{VERM}">PEDRÃO</text></g>'
    bol = f'<path d="M92 34 H190 V108 Q141 132 92 108 Z" {st(AZUL_L, 6)}/>' + linha("M92 56 H190", 5)
    g += (coxinha(120, 18, .62, -10) if coxinha_bolso else "") + chave(166, 40, .5, 14) + bol
    return g

# ------------------------------------------------------------------ poses de frente
# (abrir, dobrar, mão) para E (esquerda da tela) e D (direita); pernas (abrir, dobrar)
P = {
 "em_pe":       dict(E=(24, -14, "aberta"), D=(24, -14, "aberta")),
 "acenando":    dict(E=(24, -14, "aberta"), D=(128, 34, "espalmada")),
 "apontando":   dict(E=(34, -100, "punho"), D=(84, 4, "aponta")),
 "comemorando": dict(E=(146, 12, "punho"), D=(146, 12, "punho"), pE=(8, 0), pD=(8, 0)),
 "barriga":     dict(E=(38, -92, "aberta"), D=(38, -92, "aberta"), frente=1),
 "comendo":     dict(E=(34, -96, "aberta"), D=(58, 176, "punho"), prop="coxinha", frente=1),
 "com_medo":    dict(E=(78, 134, "espalmada"), D=(78, 134, "espalmada"), frente=1, pE=(-7, 0), pD=(-7, 0)),
 "chave":       dict(E=(34, -100, "punho"), D=(112, 50, "punho"), prop="chave"),
 "dando_ombros":dict(E=(48, 84, "espalmada"), D=(48, 84, "espalmada")),
 "panico":      dict(E=(118, 44, "espalmada"), D=(118, 44, "espalmada"), pE=(14, 0), pD=(14, 0)),
 "caindo":      dict(E=(128, 20, "espalmada"), D=(112, -30, "espalmada"), pE=(46, -30), pD=(38, 30), giro=-24),
}

def frente(pose="em_pe", expr="neutro", dano=False, costas=False):
    p = P[pose]; g = []
    pe, pd = p.get("pE", (0, 0)), p.get("pD", (0, 0))
    g.append(f'<g transform="translate(-92 268) scale(-1 1)">{perna(*pe, dano)}</g><g transform="translate(92 268)">{perna(*pd, dano)}</g>')
    prop = {"coxinha": coxinha(-2, 74, 1.15, 176, True), "chave": chave(0, 74, 1.05, 180)}.get(p.get("prop"), "")
    bE = f'<g transform="translate(-196 -84) scale(-1 1)">{braco(*p["E"], "", dano, 3)}</g>'
    bD = f'<g transform="translate(196 -84)">{braco(*p["D"], prop, dano, 4, pose == "comendo")}</g>'
    t = tronco(dano, costas)
    cab = f'<g transform="translate(0 -300)">{cabeca(expr, costas)}</g>'
    if costas: g += [bE, bD, t, cab]
    elif p.get("frente"): g += [t, cab, bE, bD]
    else: g += [t, bE, bD, cab]
    return f'<g transform="rotate({p.get("giro", 0)})">{"".join(g)}</g>'

# ------------------------------------------------------------------ perfil (anda para a direita)
CORPO_P = "M-110 -150 C-172 -90 -176 40 -168 140 C-160 236 -110 286 0 288 C130 286 236 220 246 112 C252 10 186 -100 100 -152 C50 -182 -60 -182 -110 -150 Z"
PP = {
 #          braço perto/longe (ângulo a partir de baixo; + = frente), pernas perto/longe (coxa, joelho)
 "parado":   dict(bp=(8, 14), bl=(14, 14), pp=(0, 0), pl=(0, 0), giro=0, m="aberta"),
 "correndo": dict(bp=(-62, 100), bl=(72, 92), pp=(62, -40), pl=(-46, -58), giro=9, m="punho"),
 "fugindo":  dict(bp=(112, 10), bl=(128, 14), pp=(-52, -66), pl=(60, -30), giro=6, m="espalmada"),
 "andando":  dict(bp=(-26, 26), bl=(30, 30), pp=(24, -6), pl=(-24, -16), giro=2, m="aberta"),
}
def perfil(pose="parado", expr="neutro", dano=False):
    p = PP[pose]
    pern = lambda a, x: f'<g transform="translate({x} {268 if pose == "parado" else 256})">{perna(a[0], a[1], dano, 46 if pose == "parado" else 74)}</g>'
    br = lambda a, x: f'<g transform="translate({x} -76)">{braco(a[0], a[1], p["m"], "", dano)}</g>'
    dentro = (f'<path d="M-200 -200 Q-90 60 60 300 L-220 320 Z" fill="{AZUL_S}"/>' + linha("M-180 176 Q40 246 260 160 M-180 202 Q40 272 260 186", 5)
              + f'<path d="M-90 100 q30 -26 56 -4 q34 4 20 30 q-14 30 -44 16 q-44 2 -32 -42 Z" fill="{GRAXA}" opacity=".55"/>'
              + linha("M196 -20 Q226 60 204 160", 16, AZUL_L))
    if dano: dentro += _rasgo(90, 60, 1.6) + _rasgo(-100, 20, 1.2, 4)
    g = [br(p["bl"], 30), pern(p["pl"], 48), pern(p["pp"], -22), forma(CORPO_P, AZUL, dentro)]
    g.append(f'<g transform="translate(36 -300)">{cabeca_perfil(expr)}</g>')
    g.append(br(p["bp"], -34))
    return f'<g transform="rotate({p["giro"]})">{"".join(g)}</g>'

# ------------------------------------------------------------------ saída
VB = "-560 -520 1120 1000"        # corpo inteiro: pés em y=452
def desenho(ident):
    """Devolve (conteúdo, viewBox)."""
    _n[0] = 0
    q = ident.split(":") + ["", "", ""]
    dano = "dano" in q
    if q[0] == "frente": return frente(q[1] or "em_pe", q[2] or "neutro", dano), VB
    if q[0] == "costas": return frente("em_pe", "neutro", dano, True), VB
    if q[0] == "perfil": return perfil(q[1] or "parado", q[2] or "neutro", dano), VB
    if q[0] == "cabeca": return cabeca(q[1] or "neutro"), "-210 -190 420 430"
    raise ValueError(f"desenho desconhecido: {ident}")

def svg(ident):
    c, vb = desenho(ident); _, _, w, h = vb.split()
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{c}</svg>'

if __name__ == "__main__":
    open(sys.argv[2], "w").write(svg(sys.argv[1]))
