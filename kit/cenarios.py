"""Cenários 1080x1920 e objetos do canal. Mesmo traço do kit/pedrao.py. Pés dos personagens em y=1660."""
import random
from pedrao import INK, SW, METAL, METAL_S, AZUL_L, st, linha, forma, coxinha, chave, uid
W, H, CHAO = 1080, 1920, 1660

def grad(c1, c2, h=H):
    k = uid("g")
    return f'<linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient><rect width="{W}" height="{h}" fill="url(#{k})"/>'
def nuvem(x, y, s=1, c="#fff"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-120 30 Q-150 -20 -90 -30 Q-70 -80 -10 -60 Q40 -100 80 -44 Q150 -40 130 30 Z" fill="{c}" opacity=".92"/>'
def pedra(x, y, s=1, c="#8D8A94", d="#6B6874"):
    return f'<g transform="translate({x} {y}) scale({s})">' + forma("M-90 0 L-76 -58 L-24 -92 L44 -80 L88 -34 L96 0 Z", c, f'<path d="M20 -100 L40 10 H120 V-100 Z" fill="{d}"/>') + '</g>'
def palmeira(x, y, s=1, esp=1):
    folhas = "".join(f'<g transform="translate(66 -620) rotate({a})">' + forma("M0 0 Q90 -70 230 10 Q200 14 186 34 Q160 20 144 40 Q118 20 96 36 Q60 12 0 0 Z", "#3E9A54", '<path d="M0 0 Q110 -30 230 10 L230 60 L0 60 Z" fill="#2C7A41"/>') + '</g>' for a in (150, 200, 245, -65, -20, 30))
    return (f'<g transform="translate({x} {y}) scale({s*esp} {s})">' + forma("M-34 10 Q-30 -320 44 -620 L86 -610 Q40 -300 40 10 Z", "#A9713F", linha("".join(f"M-60 {-60-i*80} Q20 {-30-i*80} 110 {-60-i*80} " for i in range(8)), 8, "#80522B"))
            + folhas + "".join(f'<circle cx="{a}" cy="{b}" r="27" {st("#6E4527")}/>' for a, b in [(40, -584), (92, -578), (66, -556)]) + '</g>')

def ilha():
    r = random.Random(4)
    ondas = "".join(linha(f"M{x} {y} q22 -14 44 0 q22 14 44 0", 6, "#A9E4EE") for x, y in [(r.randint(-20, 1000), r.randint(1010, 1330)) for _ in range(16)])
    return (grad("#4FB4E6", "#CDEEF5") + '<circle cx="850" cy="330" r="150" fill="#FFF1B0" opacity=".5"/><circle cx="850" cy="330" r="100" fill="#FFE27A"/>'
            + nuvem(240, 430, 1.1) + nuvem(640, 640, .7) + f'<rect y="960" width="{W}" height="500" fill="#2A93B8"/><rect y="960" width="{W}" height="70" fill="#4DB3CF"/>' + ondas
            + f'<path d="M-20 1420 Q300 1310 620 1370 Q900 1410 1110 1340 V1960 H-20 Z" fill="#fff" opacity=".75"/>'
            + forma("M-20 1450 Q300 1340 620 1400 Q900 1440 1110 1370 V1960 H-20 Z", "#F0D08D", '<path d="M-20 1800 Q500 1690 1110 1790 V1960 H-20 Z" fill="#DDB56C"/>' + "".join(f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(1500,1880)}" rx="9" ry="4" fill="#C99E55"/>' for _ in range(34)))
            + palmeira(110, 1540, 1.2) + pedra(980, 1500, .9))

def floresta():
    r = random.Random(8)
    arv = lambda x, w, c: f'<path d="M{x-w} 1600 Q{x-w*.6} 900 {x-w*.7} -20 H{x+w*.7} Q{x+w*.6} 900 {x+w} 1600 Z" fill="{c}"/>'
    olhos = "".join(f'<g transform="translate({x} {y})"><path d="M-34 0 Q-20 -16 -6 0 Q-20 12 -34 0 Z M6 0 Q20 -16 34 0 Q20 12 6 0 Z" fill="#FFD84A"/><circle cx="-20" cy="-1" r="4"/><circle cx="20" cy="-1" r="4"/></g>' for x, y in [(330, 1120), (820, 980), (560, 1240)])
    estrelas = "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(150,800)}" r="{r.choice([3,4,5])}" fill="#DCE6FF"/>' for _ in range(40))
    return (grad("#16203F", "#3C5C6E") + estrelas + '<circle cx="770" cy="420" r="170" fill="#F6F0CF" opacity=".16"/><circle cx="770" cy="420" r="112" fill="#F6F0CF"/><circle cx="735" cy="390" r="20" fill="#DDD5AC"/><circle cx="806" cy="456" r="28" fill="#DDD5AC"/>'
            + "".join(arv(x, 46, "#22394A") for x in (180, 420, 660, 900)) + '<path d="M-20 1300 Q200 1180 420 1290 Q640 1190 860 1290 Q980 1220 1110 1280 V1700 H-20 Z" fill="#1C3038"/>' + olhos
            + "".join(arv(x, 90, "#142530") for x in (30, 1050)) + forma("M-20 1500 Q500 1430 1110 1500 V1960 H-20 Z", "#3B5A3C", '<path d="M-20 1810 Q500 1720 1110 1800 V1960 H-20 Z" fill="#2C4530"/>')
            + "".join(linha(f"M{x} {y} q-8 -26 -16 -34 M{x} {y} q0 -30 4 -42 M{x} {y} q10 -22 20 -28", 6, "#6B9A5A") for x, y in [(r.randint(20, 1060), r.randint(1560, 1880)) for _ in range(22)]))

def gelo():
    r = random.Random(2)
    pin = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})">' + forma("M-150 0 L0 -330 L150 0 Z", "#DDF0FA", '<path d="M0 -340 L40 -120 L10 0 H170 V-340 Z" fill="#A9CFE6"/>') + '</g>'
    return (grad("#7FB2D6", "#E6F4FB") + pin(180, 1330, 2.2) + pin(840, 1330, 2.7) + pin(500, 1340, 1.5)
            + forma("M-20 1340 Q400 1280 1110 1330 V1960 H-20 Z", "#F4FBFF", '<path d="M-20 1780 Q520 1690 1110 1780 V1960 H-20 Z" fill="#CFE5F2"/>' + linha("M120 1500 l90 40 l-30 50 M760 1560 l120 -30 l40 40 M380 1840 l100 20", 6, "#A9CFE6"))
            + "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(5,12)}" fill="#fff"/>' for _ in range(70)))

def oficina():
    ferr = "".join(chave(x, 640, .9, a) for x, a in [(560, 0), (660, 12), (760, -8)]) + f'<path d="M860 540 h70 v44 h-24 v150 h-24 v-150 h-22 Z" {st(METAL_S)}/>'
    pneu = lambda x, y: f'<circle cx="{x}" cy="{y}" r="112" {st("#34303C")}/><circle cx="{x}" cy="{y}" r="58" {st(METAL)}/><circle cx="{x}" cy="{y}" r="16" fill="{INK}"/>'
    return (f'<rect width="{W}" height="{H}" fill="#C9B08E"/><rect y="1180" width="{W}" height="370" fill="#9A5B3E"/>' + linha("M0 1180 H1080", 8)
            + f'<rect x="490" y="460" width="510" height="350" rx="14" {st("#8A6A48")}/>' + ferr
            + f'<g transform="rotate(-3 260 420)"><rect x="60" y="330" width="380" height="170" rx="16" {st("#F1E7D0")}/><text x="250" y="408" text-anchor="middle" font-family="Anton" font-size="66" fill="#C9403A">OFICINA</text><text x="250" y="478" text-anchor="middle" font-family="Anton" font-size="56" fill="{INK}">DO PEDRÃO</text></g>'
            + forma("M-20 1540 H1110 V1960 H-20 Z", "#8B8994", '<path d="M-20 1800 H1110 V1960 H-20 Z" fill="#74727E"/><path d="M700 1720 q90 -50 190 0 q70 40 -50 60 q-160 20 -140 -60 Z" fill="#3A3844"/>')
            + pneu(120, 1460) + pneu(150, 1240) + f'<rect x="700" y="1130" width="340" height="420" rx="12" {st("#C9403A")}/>' + "".join(f'<rect x="724" y="{y}" width="292" height="76" rx="8" {st("#DD5A50", 5)}/><rect x="830" y="{y+30}" width="80" height="16" rx="8" fill="{METAL}"/>' for y in (1154, 1250, 1346, 1442)))

def cozinha():
    az = "".join(f'<rect x="{x}" y="{y}" width="126" height="126" rx="8" fill="{"#E9E3D2" if (x//135+y//135)%2 else "#DCD3BC"}"/>' for x in range(0, 1080, 135) for y in range(135, 1350, 135))
    piso = "".join(f'<path d="M{x} 1540 L{x-(540-x)*.7} 1920 L{x+135-(540-x-135)*.7} 1920 L{x+135} 1540 Z" fill="{"#B9553F" if (x//135)%2 else "#EAD9BE"}"/>' for x in range(-540, 1620, 135))
    return (f'<rect width="{W}" height="{H}" fill="#CFC5AC"/>' + az + f'<rect x="60" y="330" width="400" height="330" {st("#1F2B4D")}/>' + linha("M260 330 V660 M60 495 H460", 9) + '<path d="M150 330 L110 420 L160 420 L120 520" fill="none" stroke="#FFE98A" stroke-width="9"/>'
            + piso + linha("M0 1540 H1080", 8) + f'<rect x="-20" y="1080" width="430" height="470" {st("#6E8F7A")}/><rect x="-20" y="1040" width="450" height="50" {st("#EDE6D6")}/>' + linha("M195 1100 V1540", 6) + f'<circle cx="168" cy="1300" r="11" fill="{INK}"/><circle cx="222" cy="1300" r="11" fill="{INK}"/>')

CENARIOS = {f.__name__: f for f in (ilha, floresta, gelo, oficina, cozinha)}

# objetos: (conteúdo, viewBox); a base fica na borda de baixo do viewBox
def geladeira(aberta=True):
    if not aberta:
        return forma("M-150 -640 H150 V-10 H-150 Z", "#EAF0F4", '<path d="M70 -650 H160 V0 H70 Z" fill="#C5D1DA"/>') + linha("M-150 -420 H150 M-110 -560 V-470 M-110 -380 V-230", 10), "-170 -660 340 660"
    comida = (coxinha(-80, -470, .8) + coxinha(10, -470, .8) + coxinha(92, -470, .8) + forma("M-120 -300 Q-70 -372 -10 -300 Z", "#B5532F") + f'<rect x="20" y="-370" width="100" height="70" rx="10" {st("#E8C24A")}/>'
              + f'<rect x="-120" y="-190" width="56" height="100" rx="12" {st("#C9403A")}/><rect x="-50" y="-170" width="80" height="80" rx="8" {st("#7FB86A")}/>' + forma("M50 -90 Q50 -170 86 -170 Q124 -170 124 -90 Z", "#E58A3A"))
    return (forma("M-150 -640 H150 V-10 H-150 Z", "#EAF0F4") + f'<rect x="-128" y="-612" width="256" height="574" fill="#FFF3C2" stroke="{INK}" stroke-width="5"/>' + linha("M-128 -424 H128 M-128 -296 H128 M-128 -86 H128", 8, METAL_S) + comida
            + forma("M150 -640 L300 -690 V40 L150 -10 Z", "#C5D1DA") + linha("M276 -460 V-300", 10)), "-170 -700 490 750"
def fogueira():
    return (forma("M-90 -40 Q-120 -150 -50 -210 Q-50 -160 -24 -150 Q-40 -260 40 -320 Q30 -240 76 -200 Q88 -220 84 -240 Q130 -140 90 -40 Z", "#F08A2E") + '<path d="M-44 -40 Q-66 -110 -10 -150 Q0 -190 20 -206 Q24 -150 50 -120 Q64 -80 44 -40 Z" fill="#FFD84A"/>'
            + f'<g transform="rotate(10)"><rect x="-130" y="-52" width="260" height="42" rx="20" {st("#7A4A2B")}/></g><g transform="rotate(-10)"><rect x="-130" y="-52" width="260" height="42" rx="20" {st("#8E5A36")}/></g>'), "-160 -330 320 340"
def barbatana():
    return forma("M-130 0 Q-60 -190 90 -230 Q50 -110 110 0 Z", "#5E7486", '<path d="M10 -240 L30 10 H140 V-240 Z" fill="#46596A"/>') + linha("M-190 -4 q30 -24 60 0 q30 24 60 0 q30 -24 60 0 q30 24 60 0 q30 -24 60 0 q30 24 60 0", 9, "#EAF9FC"), "-210 -250 420 270"
OBJETOS = {"geladeira": geladeira, "geladeira_fechada": lambda: geladeira(False), "fogueira": fogueira, "barbatana": barbatana,
           "coxinha": lambda: (coxinha(0, -64), "-60 -132 120 136"), "chave": lambda: (chave(0, -108), "-50 -232 100 234")}

def svg(ident):
    tipo, nome = ident.split(":")[:2]
    if tipo == "cenario": c, vb = CENARIOS[nome](), f"0 0 {W} {H}"
    else: c, vb = OBJETOS[nome]()
    _, _, w, h = vb.split()
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{c}</svg>'
