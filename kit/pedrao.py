"""Pedrão, o protagonista do canal Pedrão Sobrevive, desenhado por código (SVG).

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

def costura(d, cor=None, w=3):
    """Pesponto da roupa."""
    return linha(d, w, cor or "#A9C8EC", 'stroke-dasharray="9 8" opacity=".85"')

def dobras(ds, w=4, op=.75):
    return linha(" ".join(ds), w, AZUL_S, f'opacity="{op}"')

def trama(x0, y0, x1, y1, seed, n=70, cor="#2D5383", op=.35):
    """Desgaste do tecido: tracinhos finos."""
    r = random.Random(seed)
    return linha(" ".join(f"M{(x:=r.uniform(x0,x1)):.0f} {(y:=r.uniform(y0,y1)):.0f} l{r.uniform(5,12):.0f} {r.uniform(-3,3):.0f}" for _ in range(n)), 2, cor, f'opacity="{op}"')

def poros(x0, y0, x1, y1, seed, n=26):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(1.2,2.4):.1f}" fill="{PELE_S}" opacity=".7"/>' for _ in range(n))

def fios(n, seed, x0, x1, y0, y1, tam, cor, w=2.6, op=.9):
    """Fios de barba que caem e abrem para os lados."""
    r = random.Random(seed); out = []
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); L = tam * r.uniform(.6, 1.2); k = x / 140
        out.append(f"M{x:.0f} {y:.0f} q{k*14 + r.uniform(-7,7):.0f} {L*.5:.0f} {k*8 + r.uniform(-6,6):.0f} {L:.0f}")
    return linha(" ".join(out), w, cor, f'opacity="{op}"')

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
              + "".join(f'<circle cx="{a}" cy="{b}" r="3" fill="{COX_S}"/>' for a, b in [(6, -20), (20, 6), (-4, 16), (14, 30), (-14, 40), (30, 24)])
              + (lambda q: linha(" ".join(f"M{q.uniform(-42,42):.0f} {q.uniform(-30,56):.0f} l{q.uniform(-6,6):.0f} {q.uniform(2,6):.0f}" for _ in range(46)), 3, "#A8621E", 'opacity=".75"') + linha(" ".join(f"M{q.uniform(-38,20):.0f} {q.uniform(-26,40):.0f} l{q.uniform(-5,5):.0f} {q.uniform(2,5):.0f}" for _ in range(30)), 3, "#F9CF86", 'opacity=".8"'))(random.Random(3)))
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
         f'<ellipse cx="{cx}" cy="{cy - ry}" rx="{rx+4}" ry="{ry*.55}" fill="#CFC6D6" opacity=".55"/>'
         + (linha(f"M{cx-24} {cy+8} l9 -2 l5 4 M{cx+24} {cy+10} l-9 -3 l-4 4 M{cx-20} {cy-14} l8 4 M{cx+20} {cy-12} l-8 3", 2, "#E0706A") if e["pu"] < 9 else "") +
         f'<circle cx="{cx - lado*4 + ox}" cy="{cy + 3 + oy}" r="{e["pu"]*1.34}" fill="#8A5A2C" stroke="{INK}" stroke-width="2.5"/>'
         f'<circle cx="{cx - lado*4 + ox}" cy="{cy + 3 + oy}" r="{e["pu"]*.86}" fill="{INK}"/>'
         f'<circle cx="{cx - lado*4 + ox + e["pu"]*.35}" cy="{cy + 3 + oy - e["pu"]*.4}" r="{e["pu"]*.34}" fill="#fff"/>')
    if e.get("brilho"): g += f'<circle cx="{cx - lado*4 - 6}" cy="{cy + 10}" r="4" fill="#fff"/>'
    if e["lid"]:
        ly = cy - ry + 2 * ry * e["lid"]
        g += f'<rect x="{cx-40}" y="{cy-ry-6}" width="80" height="{ly-cy+ry+6}" fill="{PELE_S}"/>' + linha(f"M{cx-40} {ly} H{cx+40}", 6)
    return g + f'</g><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="6"/>' + linha(f"M{cx-20} {cy+ry+9} Q{cx} {cy+ry+18} {cx+20} {cy+ry+9}", 3.5, PELE_S)

def _sobr(cx, cy, e, lado):
    dy, a = e["b"]
    d = "M-32 5 Q-26 -13 0 -14 Q26 -13 33 3 Q16 -1 0 2 Q-16 3 -32 5 Z"
    return f'<g transform="translate({cx} {cy - 47 + dy}) rotate({a * -lado}) scale({-lado} 1)"><path d="{d}" {st(PELO, 5)}/>' + linha("M-22 0 l6 -8 M-10 -3 l5 -8 M3 -4 l5 -7 M15 -3 l6 -6", 2.4, PELO_L) + '</g>'

def boca_fala(n):
    """Boca aberta de 0 a 1, para falar e mastigar."""
    h = 8 + 58 * n; w = 40 + 10 * n
    dentes = f'<path d="M-60 -20 H60 V{2 + 8*n:.1f} Q0 {8 + 10*n:.1f} -60 {2 + 8*n:.1f} Z" fill="#fff"/>' if n > .25 else ""
    return forma(f"M{-w:.1f} -4 Q0 {4 - 10*n:.1f} {w:.1f} -4 Q{w*.95:.1f} {h:.1f} 0 {h + 4:.1f} Q{-w*.95:.1f} {h:.1f} {-w:.1f} -4 Z", "#5A1622", dentes + f'<ellipse cx="0" cy="{h:.1f}" rx="28" ry="{6 + 12*n:.1f}" fill="#E2646C"/>', 6)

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

def _vivo(expr, an):
    """Expressão com os ajustes do quadro: piscada, olhar e sobrancelha."""
    e = dict(EXPR[expr]); an = an or {}
    e["lid"] = max(e["lid"], an.get("pisca", 0)); ox, oy = e.get("olhar", (0, 0)); ax, ay = an.get("olhar", (0, 0)); e["olhar"] = (ox + ax, oy + ay)
    e["b"] = (e["b"][0] + an.get("sobr", 0), e["b"][1]); return e

def cabeca(expr="neutro", costas=False, an=None):
    e = _vivo(expr, an); fala = (an or {}).get("boca")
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
    dentro += poros(-110, 10, -58, 40, 5, 16) + poros(58, 10, 110, 40, 6, 16) + poros(-90, -140, 90, -80, 7, 14)
    dentro += linha("M-112 -34 l14 6 M-116 -20 l16 2 M112 -34 l-14 6 M116 -20 l-16 2", 3, PELE_S)          # pés de galinha
    dentro += linha("M-10 -58 q-4 10 0 20 M10 -58 q4 10 0 20", 3, PELE_S)
    dentro += f'<path d="M76 -76 l20 14" stroke="{PELE_L}" stroke-width="6" stroke-linecap="round"/><path d="M80 -80 l-4 10 M88 -74 l-4 10 M96 -68 l-4 10" stroke="{PELE_L}" stroke-width="3"/>'   # cicatriz
    dentro += f'<path d="M-104 -52 q14 -10 24 0 q12 10 -2 16 q-20 6 -22 -16 Z" fill="{GRAXA}" opacity=".38"/>'  # graxa na testa
    dentro += f'<ellipse cx="0" cy="38" rx="112" ry="24" fill="{PELE_S}" opacity=".35"/>'
    if e.get("bochecha"):
        dentro += "".join(f'<ellipse cx="{s*86}" cy="34" rx="26" ry="16" fill="#E8705F" opacity=".5"/>' for s in (-1, 1))
    if expr in ("medo", "desespero"):
        dentro += f'<path d="M-150 -170 H150 V-92 Q0 -70 -150 -92 Z" fill="#8FA6C8" opacity=".45"/>'
    g.append(forma(cranio, PELE, dentro))
    if e["b"][0] < -8 or e["b"][1] > 15:
        g.append(linha("M-34 -98 Q0 -106 34 -98 M-24 -114 Q0 -120 24 -114", 4, PELE_S))
    mechas = linha("M-104 70 Q-112 104 -88 132 M-72 96 Q-74 140 -48 168 M104 70 Q112 104 88 132 M72 96 Q74 140 48 168 M-16 158 Q-10 180 -4 188 M20 154 Q18 174 12 184 M-124 44 Q-132 66 -126 84 M124 44 Q132 66 126 84", 5, PELO_L)
    fundo = f'<path d="M-150 120 Q0 250 150 120 L150 230 L-150 230 Z" fill="#2A1710"/>'
    g.append(forma(BARBA, PELO, fundo + fios(70, 11, -138, 138, 20, 170, 34, "#241209", 3) + fios(80, 12, -138, 138, 14, 170, 30, PELO_L, 2.6) + fios(24, 13, -130, 60, 30, 130, 26, "#87594080"[:7], 2.4, .8) + mechas))
    if e["boca"] == "cheia":
        g.append("".join(f'<path d="M{s*48} 28 Q{s*78} -2 {s*112} 24 Q{s*122} 60 {s*84} 66 Q{s*48} 62 {s*48} 28 Z" {st(PELE, 6)}/>' for s in (-1, 1)))
    if fala is not None: g.append(f'<g transform="translate(0 84)">{boca_fala(fala)}</g>')
    else: g.append(_boca(e["boca"], 0, 84 + (an or {}).get("mastiga", 0)))
    for s in (-1, 1):
        g.append(_olho(s * 46, -18, e, s))
    for s in (-1, 1):
        g.append(_sobr(s * 48, -18, e, s))
    # bigode e nariz de batata
    sobe = -10 * fala if fala is not None else (-8 if e["boca"] in ("grito", "sorrisao", "o", "baba") else 0) - (an or {}).get("mastiga", 0) * .4
    g.append(f'<g transform="translate(0 {sobe})"><path d="M0 48 Q-28 34 -56 50 Q-84 60 -96 44 Q-96 86 -58 88 Q-20 90 0 70 Q20 90 58 88 Q96 86 96 44 Q84 60 56 50 Q28 34 0 48 Z" {st(PELO, 6)}/>'
             + linha("M-66 72 Q-46 78 -28 68 M66 72 Q46 78 28 68 M-84 62 Q-66 66 -52 60 M84 62 Q66 66 52 60 M-50 60 Q-32 60 -14 54 M50 60 Q32 60 14 54 M-40 80 Q-26 78 -12 70 M40 80 Q26 78 12 70", 3, PELO_L) + '</g>')
    g.append(forma("M0 -8 C20 -8 24 10 36 18 C48 34 34 54 16 50 Q0 58 -16 50 C-34 54 -48 34 -36 18 C-24 10 -20 -8 0 -8 Z", NARIZ,
                   f'<path d="M-40 40 Q0 62 40 36 V64 H-40 Z" fill="#BF6B4A" opacity=".6"/><ellipse cx="-12" cy="16" rx="11" ry="7" fill="{PELE_L}"/>' + linha("M-20 44 q6 -6 12 0 M8 44 q6 -6 12 0", 4, "#8E4730") + "".join(f'<circle cx="{a}" cy="{b}" r="1.8" fill="#A85A3C"/>' for a, b in [(4, 10), (14, 22), (-4, 30), (22, 32), (-22, 32)]), 6))
    if e.get("suor"):
        for x, y, s in [(112, -86, 1), (-122, -58, .8)]:
            g.append(f'<path transform="translate({x} {y}) scale({s})" d="M0 -26 Q20 4 0 14 Q-20 4 0 -26 Z" fill="#9ED8F6" stroke="{INK}" stroke-width="4"/>')
    for i in range(e.get("lagrima", 0)):
        for s in (-1, 1):
            g.append(f'<path d="M{s*58} 14 Q{s*84} 30 {s*80} {54+i*26} Q{s*72} {66+i*26} {s*64} {52+i*26} Q{s*66} 32 {s*48} 18 Z" fill="#9ED8F6" stroke="{INK}" stroke-width="4"/>')
    return "".join(g)

def cabeca_perfil(expr="neutro", an=None):
    """Olhando para a direita."""
    e = _vivo(expr, an); fala = (an or {}).get("boca")
    cr = "M-118 30 C-140 -90 -80 -154 6 -154 C84 -154 116 -96 112 -40 C122 -20 118 40 96 90 Q0 130 -90 96 Q-112 70 -118 30 Z"
    g = []
    dentro = (f'<path d="M-170 -120 Q-70 -20 -60 130 L-170 130 Z" fill="{PELE_S}" opacity=".6"/>'
              f'<ellipse cx="22" cy="-116" rx="36" ry="16" fill="{PELE_L}" transform="rotate(14 22 -116)"/>' + poros(20, 0, 60, 26, 9, 12) + linha("M34 -30 l14 6 M30 -16 l16 2", 3, PELE_S) + pelos(-104, 30, -62, 70, 12, 9, 12))
    g.append(forma(cr, PELE, dentro))
    ba = ("M-46 -22 Q-34 20 0 34 Q50 46 100 40 Q134 44 146 66 Q152 100 128 118 Q136 150 104 164 Q92 196 58 188 Q34 212 8 194 Q-22 206 -40 178 "
          "Q-74 178 -78 144 Q-104 128 -88 100 Q-96 60 -72 40 Q-64 4 -46 -22 Z")
    g.append(forma(ba, PELO, fios(60, 15, -90, 140, 40, 180, 32, "#241209", 3) + fios(66, 16, -90, 140, 30, 180, 28, PELO_L, 2.6) + linha("M-50 60 Q-58 100 -30 134 M-6 92 Q-8 138 18 166 M44 118 Q46 150 66 168 M84 110 Q92 128 88 146", 5, PELO_L)))
    g.append(f'<path d="M-62 -30 C-34 -48 -14 -24 -22 2 C-28 28 -48 32 -60 20 Z" {st(PELE)}/>' + linha("M-48 -14 Q-34 -18 -36 0", 4, PELE_S))
    bt = {"grito": "grito", "baba": "baba", "sorrisao": "sorrisao", "o": "o", "tremida": "tremida", "amarelo": "amarelo", "dentes": "dentes", "lingua": "lingua"}.get(e["boca"], "fechada")
    g.append(f'<g transform="translate(86 88) scale(.72 .86)">{boca_fala(fala) if fala is not None else _boca(bt, 0, 0)}</g>')
    g.append(_olho(74, -20, dict(e, olhar=(12 + e["olhar"][0] * .4, e["olhar"][1])), -.2))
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
        return f'<path d="M-36 -8 Q-42 44 0 48 Q42 44 36 -8 Z" {st(PELE)}/>' + linha("M-16 22 V42 M2 24 V46 M20 22 V40", 5) + pelos(-24, 0, 22, 8, 9, 31, 9, 0, 2.4) + linha("M-26 20 q4 -5 8 0 M-6 20 q4 -5 8 0 M10 19 q4 -5 8 0", 3, PELE_S)
    if tipo == "aponta":
        return (f'<path d="M-34 -8 Q-40 38 -6 42 Q36 44 34 -8 Z" {st(PELE)}/><path d="M-26 26 L-24 82 Q-14 94 -4 82 L-2 30 Z" {st(PELE)}/>' + linha("M10 26 V40 M22 22 V36", 5))
    if tipo == "espalmada":
        return ("".join(f'<g transform="rotate({a})"><path d="M-10 20 L-9 {l} Q0 {l+12} 9 {l} L10 20 Z" {st(PELE, 6)}/></g>' for a, l in [(58, 50), (24, 66), (0, 70), (-24, 64)])
                + f'<path d="M-34 -8 Q-38 42 0 44 Q38 42 34 -8 Z" fill="{PELE}"/>' + linha("M-34 -8 Q-37 20 -26 32 M34 -8 Q37 22 24 34", 6) + linha("M-20 14 Q0 26 20 12 M-14 28 Q0 34 14 26", 3, PELE_S))
    return (f'<path d="M-34 -8 Q-38 36 -26 54 Q0 66 26 52 Q38 34 34 -8 Z" {st(PELE)}/>' + linha("M-10 36 V56 M8 36 V56", 5) + pelos(-20, 2, 22, 14, 10, 33, 10, 0, 2.4) + linha("M-22 32 q5 -5 9 0 M-5 33 q5 -5 9 0 M13 31 q4 -5 8 0", 3, PELE_S)
            + f'<path d="M-28 0 Q-52 10 -46 34 Q-34 42 -24 26" {st(PELE, 6)}/>')

def braco(abrir, dobrar, mao_="aberta", prop="", dano=False, seed=3, sobre=False):
    ante = forma(f"M-34 -10 L-31 {AB} Q0 {AB+14} 31 {AB} L36 -10 Q0 -34 -34 -10 Z", PELE,
                 f'<path d="M12 -40 V140 H60 V-40 Z" fill="{PELE_S}" opacity=".55"/>' + pelos(-26, 6, 24, AB - 12, 24, seed, 16))
    manga = forma(f"M-46 -10 Q-52 {BR*.6} -42 {BR-2} Q0 {BR+16} 42 {BR-2} Q54 {BR*.6} 46 -10 Q0 -50 -46 -10 Z", AZUL,
                  f'<path d="M16 -60 V150 H70 V-60 Z" fill="{AZUL_S}"/>' + trama(-44, -20, 44, 120, seed) + dobras(["M-40 82 Q-18 94 4 84", "M-34 64 Q-20 70 -8 64", "M36 40 Q20 52 8 48", "M-38 6 Q-24 18 -20 34"]) + costura("M-46 -2 Q0 22 46 -2") + (_rasgo(-22, 52) if dano else ""))
    punho = f'<path d="M-46 {BR-20} Q0 {BR-4} 46 {BR-20} L48 {BR+8} Q0 {BR+26} -48 {BR+8} Z" {st(AZUL_L)}/>' + costura(f"M-42 {BR-12} Q0 {BR+4} 42 {BR-12} M-42 {BR+3} Q0 {BR+19} 42 {BR+3}", AZUL, 2.6)
    baixo = f'<g transform="translate(0 {BR}) rotate({-dobrar})">{ante}<g transform="translate(0 {AB})">{prop}{mao(mao_)}</g></g>'
    ordem = manga + punho + baixo if sobre else baixo + manga + punho   # sobre: antebraço dobrado na frente da manga
    return f'<g transform="rotate({-abrir})">{ordem}</g>'

def _rasgo(x, y, s=1.0, seed=2):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -6 L-12 -14 L-4 -6 L14 -18 L22 -8 L46 -10 L34 4 L44 14 L20 12 L12 24 L0 12 L-20 18 L-16 6 Z" fill="{PELE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            + pelos(0, -2, 22, 14, 6, seed, 11, 0, 3) + '</g>')

def perna(abrir=0, dobrar=0, dano=False, coxa=46):
    """Perna curta e grossa. Com dano a barra vira bermuda rasgada e a canela peluda aparece."""
    canela = forma("M-36 -10 L-34 78 H34 L38 -10 Z", PELE, f'<path d="M12 -20 V90 H60 V-20 Z" fill="{PELE_S}" opacity=".55"/>' + pelos(-26, 0, 24, 58, 18, 7, 15))
    bota = (forma("M-44 40 Q0 28 44 40 L48 86 Q92 92 96 122 L-46 122 Z", BOTA, f'<path d="M-60 98 Q20 104 110 98 V130 H-60 Z" fill="{BOTA_S}"/>' + linha("M0 50 L36 60 M2 64 L40 72 M6 78 L46 84 M36 50 L2 62 M40 62 L6 76", 4, "#E9D9B4") + f'<path d="M58 92 Q90 92 98 122 H60 Q50 106 58 92 Z" fill="#94603A"/>' + linha("M-34 60 l14 6 M-36 82 l10 2 M66 108 l16 2 M-20 104 l14 4", 3, BOTA_S) + costura("M56 90 Q46 106 54 122", "#D9B48A", 2.6))
            + f'<path d="M-50 116 H100 Q104 136 92 138 H-46 Q-54 136 -50 116 Z" {st(SOLA)}/>' + linha("M-36 128 V136 M-18 128 V136 M0 128 V136 M18 128 V136 M36 128 V136 M54 128 V136 M72 128 V136", 4, "#5A5162"))
    if dano:
        baixo = canela + bota
        cima = forma("M-62 -40 L-54 34 L-40 22 L-28 42 L-10 24 L6 46 L22 26 L38 40 L52 22 L62 -40 Z", AZUL, f'<path d="M24 -40 V90 H80 V-40 Z" fill="{AZUL_S}"/>')
        return f'<g transform="rotate({-abrir})"><g transform="translate(0 {coxa}) rotate({-dobrar})">{baixo}</g>{cima}</g>'
    calca = forma("M-50 -20 L-48 44 Q0 58 50 44 L52 -20 Z", AZUL, f'<path d="M18 -40 V70 H80 V-40 Z" fill="{AZUL_S}"/>')
    cima = forma(f"M-62 -34 L-52 {coxa-2} Q0 {coxa+16} 54 {coxa-2} L62 -34 Z", AZUL, f'<path d="M24 -50 V70 H80 V-50 Z" fill="{AZUL_S}"/>')
    cima += costura(f"M-44 -20 L-38 {coxa}", None, 2.6) + dobras([f"M-34 {coxa-14} Q-10 {coxa-4} 12 {coxa-12}", f"M44 {coxa-22} Q28 {coxa-12} 14 {coxa-16}"])
    barra = f'<path d="M-52 32 Q0 48 54 32 L54 54 Q0 70 -52 54 Z" {st(AZUL_L)}/>'
    return f'<g transform="rotate({-abrir})"><g transform="translate(0 {coxa}) rotate({-dobrar})">{bota}{calca}{barra}</g>{cima}</g>'

# ------------------------------------------------------------------ tronco
CORPO = "M-150 -150 C-232 -110 -262 20 -256 120 C-250 226 -170 286 0 288 C170 286 250 226 256 120 C262 20 232 -110 150 -150 C100 -182 -100 -182 -150 -150 Z"

def _manchas():
    return "".join(f'<path d="{d}" fill="{GRAXA}" opacity=".55"/>' for d in
                   ["M-190 120 q30 -26 56 -4 q34 4 20 30 q-14 30 -44 16 q-44 2 -32 -42 Z", "M150 176 q24 -18 42 2 q18 18 -4 32 q-34 12 -44 -8 q-6 -16 6 -26 Z", "M-120 214 q16 -10 26 4 q2 16 -14 16 q-20 -4 -12 -20 Z"])

def tronco(dano=False, costas=False, coxinha_bolso=True):
    dentro = (f'<path d="M150 -220 C230 -60 210 170 20 300 L300 320 L300 -220 Z" fill="{AZUL_S}"/>'
              f'<path d="M-214 -40 Q-232 60 -204 140" fill="none" stroke="{AZUL_L}" stroke-width="18" stroke-linecap="round" opacity=".8"/>'
              + trama(-240, -140, 240, 280, 44, 190) + trama(-230, -120, 60, 200, 45, 70, "#7FA9DA", .4)
              + dobras(["M-246 96 Q-200 112 -176 100", "M-250 124 Q-214 136 -196 128", "M246 96 Q204 114 180 100", "M250 126 Q214 138 196 128", "M-160 270 Q-120 250 -104 262", "M160 270 Q120 250 104 262", "M-60 276 Q-30 262 -10 272"], 5))
    if costas:
        dentro += linha("M0 -190 V300", 5) + linha("M-250 150 Q0 220 250 150 M-250 178 Q0 248 250 178", 6)
        dentro += costura("M-14 -190 V300 M14 -190 V300 M-246 142 Q0 212 246 142 M-246 188 Q0 258 246 188") + dobras(["M-150 -120 Q-120 -40 -150 30", "M150 -120 Q120 -40 150 30", "M-90 120 Q-40 140 -14 124", "M90 120 Q40 140 14 124"], 5)
        dentro += _manchas()
        if dano: dentro += _rasgo(-110, 20, 1.5) + _rasgo(80, 90, 1.2, 4)
        letras = (f'<path d="M-118 -78 Q0 -58 118 -78 L122 -6 Q0 14 -122 -6 Z" {st("#F1E7D0", 6)}/>'
                  f'<text x="0" y="-18" text-anchor="middle" font-family="Anton" font-size="52" fill="{VERM}">PEDRÃO</text>')
        return forma(CORPO, AZUL, dentro) + letras
    # peito aberto e peludo + zíper
    dentro += _manchas()
    dentro += linha("M-252 168 Q0 236 252 168 M-250 194 Q0 262 250 194", 5) 
    dentro += f'<path d="M-24 208 h48 v30 h-48 Z" {st(METAL, 5)}/>' + f'<path d="M-10 216 h20 v14 h-20 Z" fill="{AZUL_S}" stroke="{INK}" stroke-width="4"/>'
    dentro += costura("M-250 158 Q0 226 250 158 M-248 204 Q0 272 248 204 M-16 60 V204 M16 60 V204")
    dentro += "".join(f'<path d="M{x} {y} v26" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M{x} {y} v26" stroke="{AZUL_L}" stroke-width="6" stroke-linecap="round"/>' for x, y in [(-150, 200), (-84, 215), (84, 215), (150, 200)])
    dentro += dobras(["M-6 110 Q-60 130 -110 116", "M-6 146 Q-46 160 -80 152", "M6 150 Q50 164 86 156", "M-196 -60 Q-170 -30 -176 6", "M196 -60 Q170 -30 176 -6"], 5)
    if dano: dentro += _rasgo(-176, 104, 1.5) + _rasgo(120, 158, 1.5, 4) + _rasgo(-74, 140, 1.1, 6)
    g = forma(CORPO, AZUL, dentro)
    g += forma("M-92 -168 L0 40 L92 -168 Q0 -186 -92 -168 Z", PELE, f'<path d="M20 -190 L0 60 L120 -190 Z" fill="{PELE_S}" opacity=".5"/>' + pelos(-56, -44, 56, -10, 34, 21, 18) + pelos(-26, -10, 26, 22, 20, 22, 16) + linha("M-40 -60 Q-20 -46 -4 -52 M40 -60 Q20 -46 4 -52", 4, PELE_S))
    g += linha("M0 40 V196", 7) + linha("M0 48 V190", 3, METAL, 'stroke-dasharray="3 7"') + f'<path d="M-9 36 h18 v24 h-18 Z" {st(METAL, 4)}/>'
    g += "".join(f'<path d="M{s*96} -172 L{s*4} 36 L{s*66} 6 L{s*150} -140 Z" {st(AZUL_L)}/>' + costura(f"M{s*108} -150 L{s*18} 18 L{s*60} -4 L{s*134} -134", AZUL, 3) for s in (-1, 1))
    # crachá (esquerda da tela) e bolso com coxinha (direita da tela)
    g += f'<g transform="rotate(-5 -142 44)"><rect x="-206" y="20" width="126" height="50" rx="10" {st("#F1E7D0", 5)}/><text x="-143" y="59" text-anchor="middle" font-family="Anton" font-size="36" fill="{VERM}">PEDRÃO</text>' + costura("M-198 28 H-88 V62 H-198 Z", VERM, 2.4) + f'<path d="M-100 60 q10 -10 18 0 q4 10 -8 10 q-12 0 -10 -10 Z" fill="{GRAXA}" opacity=".5"/></g>'
    bol = f'<path d="M92 34 H190 V108 Q141 132 92 108 Z" {st(AZUL_L, 6)}/>' + linha("M92 56 H190", 5) + costura("M100 48 H182 M100 66 V103 Q141 122 182 103 V66", AZUL, 2.6) + f'<circle cx="141" cy="57" r="6" fill="{METAL}" stroke="{INK}" stroke-width="3"/>'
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
 "sorvete":     dict(E=(34, -96, "aberta"), D=(58, 176, "punho"), prop="colher", frente=1),
 "com_medo":    dict(E=(78, 134, "espalmada"), D=(78, 134, "espalmada"), frente=1, pE=(-7, 0), pD=(-7, 0)),
 "chave":       dict(E=(34, -100, "punho"), D=(112, 50, "punho"), prop="chave"),
 "dando_ombros":dict(E=(48, 84, "espalmada"), D=(48, 84, "espalmada")),
 "panico":      dict(E=(118, 44, "espalmada"), D=(118, 44, "espalmada"), pE=(14, 0), pD=(14, 0)),
 "caindo":      dict(E=(128, 20, "espalmada"), D=(112, -30, "espalmada"), pE=(46, -30), pD=(38, 30), giro=-24),
}

PADRAO = dict(pE=(0, 0), pD=(0, 0), giro=0, cab=(0, 0, 0), corpo=(1, 1))
def frente(pose="em_pe", expr="neutro", dano=False, costas=False, an=None):
    """an: ajustes do quadro (ângulos, cabeça, corpo, boca, piscada). Sem an, sai a pose parada das folhas."""
    p = {**PADRAO, **P[pose], **(an or {})}; g = []; pe, pd = p["pE"], p["pD"]; rc, cx, cy = p["cab"]; sx, sy = p["corpo"]
    g.append(f'<g transform="translate(-92 268) scale(-1 1)">{perna(*pe, dano)}</g><g transform="translate(92 268)">{perna(*pd, dano)}</g>')
    prop = {"coxinha": coxinha(-2, 74, 1.15, 176, True), "chave": chave(0, 74, 1.05, 180),
            "colher": f'<rect x="-9" y="58" width="18" height="84" rx="9" fill="#C9D3DC" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="166" r="40" fill="#F59FB8" stroke="{INK}" stroke-width="6"/><path d="M-20 176 q10 16 30 8" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'}.get(p.get("prop"), "")
    bE = f'<g transform="translate(-196 -84) scale(-1 1)">{braco(*p["E"], "", dano, 3)}</g>'
    bD = f'<g transform="translate(196 -84)">{braco(*p["D"], prop, dano, 4, p.get("prop") in ("coxinha", "colher"))}</g>'
    cab = f'<g transform="translate({cx:.1f} {-300 + cy:.1f}) rotate({rc:.2f} 0 120)">{cabeca(expr, costas, an)}</g>'
    t = tronco(dano, costas)
    if costas: c = [bE, bD, t, cab]
    elif p.get("frente"): c = [t, cab, bE, bD]
    else: c = [t, bE, bD, cab]
    # o corpo estica e achata a partir do quadril; os pés ficam no chão
    return f'<g transform="rotate({p["giro"]:.2f} 0 {440 if abs(p["giro"]) < 20 else 0})">{g[0]}<g transform="translate({p.get("dx", 0):.1f} {250 + p.get("dy", 0):.1f}) scale({sx:.4f} {sy:.4f}) translate(0 -250)">{"".join(c)}</g></g>'

# ------------------------------------------------------------------ perfil (anda para a direita)
CORPO_P = "M-110 -150 C-172 -90 -176 40 -168 140 C-160 236 -110 286 0 288 C130 286 236 220 246 112 C252 10 186 -100 100 -152 C50 -182 -60 -182 -110 -150 Z"
PP = {
 #          braço perto/longe (ângulo a partir de baixo; + = frente), pernas perto/longe (coxa, joelho)
 "parado":   dict(bp=(8, 14), bl=(14, 14), pp=(0, 0), pl=(0, 0), giro=0, m="aberta"),
 "correndo": dict(bp=(-62, 100), bl=(72, 92), pp=(62, -40), pl=(-46, -58), giro=9, m="punho"),
 "fugindo":  dict(bp=(112, 10), bl=(128, 14), pp=(-52, -66), pl=(60, -30), giro=6, m="espalmada"),
 "andando":  dict(bp=(-26, 26), bl=(30, 30), pp=(24, -6), pl=(-24, -16), giro=2, m="aberta"),
}
def perfil(pose="parado", expr="neutro", dano=False, an=None):
    p = {**PADRAO, **PP[pose], **(an or {})}; rc, cx, cy = p["cab"]; sx, sy = p["corpo"]
    pern = lambda a, x: f'<g transform="translate({x} {268 if pose == "parado" else 256})">{perna(a[0], a[1], dano, 46 if pose == "parado" else 74)}</g>'
    br = lambda a, x: f'<g transform="translate({x} -76)">{braco(a[0], a[1], p["m"], "", dano)}</g>'
    dentro = (f'<path d="M-200 -200 Q-90 60 60 300 L-220 320 Z" fill="{AZUL_S}"/>' + linha("M-180 176 Q40 246 260 160 M-180 202 Q40 272 260 186", 5)
              + f'<path d="M-90 100 q30 -26 56 -4 q34 4 20 30 q-14 30 -44 16 q-44 2 -32 -42 Z" fill="{GRAXA}" opacity=".55"/>'
              + linha("M196 -20 Q226 60 204 160", 16, AZUL_L) + trama(-160, -140, 230, 270, 46, 170) + costura("M-178 166 Q40 236 258 150 M-180 212 Q40 282 262 196 M20 -160 Q60 60 10 190")
              + dobras(["M120 -80 Q90 -40 104 0", "M236 60 Q200 84 170 76", "M-150 60 Q-120 80 -96 70", "M160 210 Q120 226 90 216"], 5))
    if dano: dentro += _rasgo(90, 60, 1.6) + _rasgo(-100, 20, 1.2, 4)
    g = [br(p["bl"], 30), pern(p["pl"], 48), pern(p["pp"], -22), f'<g transform="translate(0 250) scale({sx:.4f} {sy:.4f}) translate(0 -250)">{forma(CORPO_P, AZUL, dentro)}</g>']
    g.append(f'<g transform="translate({36 + cx:.1f} {-300 + cy:.1f}) rotate({rc:.2f} 0 120)">{cabeca_perfil(expr, an)}</g>')
    g.append(br(p["bp"], -34))
    return f'<g transform="translate(0 {p.get("dy", 0):.1f}) rotate({p["giro"]:.2f})">{"".join(g)}</g>'

# ------------------------------------------------------------------ saída
VB = "-560 -520 1120 1000"        # corpo inteiro: pés em y=452
def desenho(ident, an=None):
    """Devolve (conteúdo, viewBox)."""
    _n[0] = 0
    q = ident.split(":") + ["", "", ""]
    dano = "dano" in q
    if q[0] == "frente": return frente(q[1] or "em_pe", q[2] or "neutro", dano, False, an), VB
    if q[0] == "costas": return frente("em_pe", "neutro", dano, True), VB
    if q[0] == "perfil": return perfil(q[1] or "parado", q[2] or "neutro", dano, an), VB
    if q[0] == "cabeca": return cabeca(q[1] or "neutro", False, an), "-210 -190 420 430"
    raise ValueError(f"desenho desconhecido: {ident}")

def svg(ident, an=None):
    c, vb = desenho(ident, an); _, _, w, h = vb.split()
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{c}</svg>'

if __name__ == "__main__":
    open(sys.argv[2], "w").write(svg(sys.argv[1]))
