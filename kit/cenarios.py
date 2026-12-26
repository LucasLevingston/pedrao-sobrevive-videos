"""Cenários 1080x1920 e objetos do canal. Mesmo traço do kit/pedrao.py. Pés dos personagens em y=1660."""
import math, random
from pedrao import INK, SW, METAL, METAL_S, AZUL_L, st, linha, forma, coxinha, chave, uid
W, H, CHAO = 1080, 1920, 1660

def grad(c1, c2, h=H):
    k = uid("g")
    return f'<linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient><rect width="{W}" height="{h}" fill="url(#{k})"/>'
def R(n): return random.Random(n)
def varios(n, seed, f):
    r = R(seed); return "".join(f(r) for _ in range(n))
def tracos(n, seed, x0, x1, y0, y1, cor, w=4, l=(20, 60), op=.6):
    r = R(seed); return linha(" ".join(f"M{r.uniform(x0,x1):.0f} {r.uniform(y0,y1):.0f} q{(k:=r.uniform(*l))/2:.0f} {r.uniform(-6,6):.0f} {k:.0f} 0" for _ in range(n)), w, cor, f'opacity="{op}"')
def bolas(n, seed, x0, x1, y0, y1, raio, cor, op=1):
    r = R(seed); return "".join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(*raio):.1f}" fill="{cor}" opacity="{op}"/>' for _ in range(n))
def halo(x, y, raio, cor, op=.5):
    k = uid("h"); return f'<radialGradient id="{k}"><stop offset="0" stop-color="{cor}" stop-opacity="{op}"/><stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient><circle cx="{x}" cy="{y}" r="{raio}" fill="url(#{k})"/>'

def nuvem(x, y, s=1, c="#fff", d="#C9E3F0"):
    f = "M-150 34 Q-190 -6 -130 -26 Q-130 -76 -70 -70 Q-40 -120 20 -92 Q80 -116 100 -58 Q160 -60 158 -14 Q190 20 150 34 Z"
    k = uid("n")
    return (f'<g transform="translate({x} {y}) scale({s})"><clipPath id="{k}"><path d="{f}"/></clipPath><path d="{f}" fill="{c}"/><g clip-path="url(#{k})"><path d="M-200 6 Q-120 -10 -80 8 Q-30 -16 20 6 Q80 -20 200 2 V60 H-200 Z" fill="{d}"/>'
            f'<path d="M-110 -40 Q-90 -64 -62 -52 M-10 -78 Q20 -92 46 -70" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g></g>')
def pedra(x, y, s=1, c="#8D8A94", d="#6B6874"):
    return f'<g transform="translate({x} {y}) scale({s})">' + forma("M-90 0 L-76 -58 L-24 -92 L44 -80 L88 -34 L96 0 Z", c, f'<path d="M20 -100 L40 10 H120 V-100 Z" fill="{d}"/><path d="M-70 -52 L-22 -84 L36 -74 L0 -56 Z" fill="#fff" opacity=".28"/>'
            + linha("M-50 -20 l22 -16 l10 18 M14 -40 l16 16 l-6 18 M56 -30 l12 12", 4, d) + bolas(14, int(x), -80, 80, -70, -6, (2, 4), d) + '<path d="M-96 4 Q-80 -22 -56 -8 Q-34 -26 -10 4 Z" fill="#6FA04E"/>') + '</g>'
def palmeira(x, y, s=1, esp=1):
    fol = "M0 0 Q90 -80 250 10 L214 14 L218 34 L184 22 L182 46 L150 26 L144 50 L114 26 L104 46 L78 22 L62 36 L44 12 Z"
    folhas = "".join(f'<g transform="translate(66 -620) rotate({a}) scale({e})">' + forma(fol, c, f'<path d="M0 0 Q110 -30 250 10 L250 70 L0 70 Z" fill="{d}"/>' + linha("M4 0 Q110 -48 240 8", 4, "#A5D86A") + linha("M50 -20 l14 26 M84 -28 l18 32 M118 -30 l22 34 M152 -24 l22 32 M186 -14 l18 24", 3, d) + linha("M30 -10 l10 18 M68 -26 l14 26 M102 -32 l18 30 M136 -30 l18 28 M170 -20 l16 24 M206 -6 l12 16", 2.4, "#7FD08A", 'opacity=".8"') + '<path d="M214 14 L250 10 L218 34 Z M150 26 L144 50 L160 30 Z" fill="#C9A24A" opacity=".7"/>') + '</g>'
                     for a, e, c, d in [(172, .95, "#2F8046", "#215F34"), (268, .8, "#2F8046", "#215F34"), (8, .95, "#2F8046", "#215F34"), (150, 1.05, "#46A85C", "#2C7A41"), (205, 1.05, "#46A85C", "#2C7A41"), (240, 1, "#54B868", "#2F8046"), (-60, 1, "#54B868", "#2F8046"), (-22, 1.08, "#46A85C", "#2C7A41"), (34, 1, "#46A85C", "#2C7A41")])
    tronco = (linha("".join(f"M-60 {-50-i*52} Q24 {-22-i*52} 120 {-54-i*52} " for i in range(12)), 7, "#7A4C28") + '<path d="M40 20 Q46 -320 80 -620 L130 -620 V20 Z" fill="#6A4020" opacity=".5"/>'
              + linha("".join(f"M{-10+(i*37)%50} {-30-i*24} l{4+i%5} 12 " for i in range(24)), 3, "#D49A60"))
    tronco += "".join(f'<path d="M{x} {y} q10 16 24 2 q-2 -14 -12 -18 q-10 2 -12 16 Z" fill="{c}" opacity=".55"/>' for q in [R(91)] for x, y, c in [(q.uniform(-34, 70), q.uniform(-600, 0), q.choice(["#C98F58", "#8A5A32", "#D9A871"])) for _ in range(70)])
    tronco += '<path d="M-60 20 Q-40 -120 -8 -60 Q6 -140 24 -50 Q46 -90 60 20 Z" fill="#5E8F48" opacity=".75"/>' + bolas(30, 92, -36, 44, -80, 0, (3, 7), "#86B862", .9)
    coco = lambda a, b: forma(f"M{a-27} {b} a27 27 0 1 0 54 0 a27 27 0 1 0 -54 0 Z", "#6E4527", f'<circle cx="{a+12}" cy="{b+12}" r="24" fill="#4E2E18"/>' + linha(f"M{a-14} {b-12} l8 -4 M{a-16} {b} l8 -2 M{a-6} {b-18} l8 0", 3, "#A9713F"))
    return (f'<g transform="translate({x} {y}) scale({s*esp} {s})"><ellipse cx="40" cy="8" rx="130" ry="18" fill="#000" opacity=".16"/>' + forma("M-34 10 Q-30 -320 44 -620 L86 -610 Q40 -300 40 10 Z", "#A9713F", tronco)
            + folhas + coco(40, -584) + coco(92, -578) + coco(66, -556) + capim(-20, 14, 1.3) + capim(40, 18, 1) + '</g>')
def capim(x, y, s=1, c="#4F9A4A", d="#2F6F38"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 Q-34 -30 -50 -44 Q-20 -36 -16 -8 Q-16 -44 -26 -66 Q4 -44 0 -8 Q10 -40 28 -58 Q22 -26 16 -4 Q28 -26 46 -34 Q36 -12 30 0 Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-12 -4 Q-14 -34 -20 -50 M4 -4 Q12 -28 20 -42" stroke="{d}" stroke-width="3" fill="none"/></g>'
def concha(x, y, s=1, rot=0, c="#F3B7A4"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + forma("M0 22 L-10 14 Q-36 0 -26 -20 Q0 -40 26 -20 Q36 0 10 14 Z", c, linha("M0 18 V-30 M-4 16 L-18 -22 M4 16 L18 -22", 4, "#C97C68"), 4) + '</g>'
def estrela(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + forma("M0 -36 Q8 -12 34 -12 Q16 4 22 30 Q0 16 -22 30 Q-16 4 -34 -12 Q-8 -12 0 -36 Z", "#E8674A", '<g fill="#F7B08F"><circle r="4"/><circle cy="-18" r="3"/><circle cx="16" cy="-6" r="3"/><circle cx="-16" cy="-6" r="3"/><circle cx="10" cy="14" r="3"/><circle cx="-10" cy="14" r="3"/></g>', 4) + '</g>'
def caranguejo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + linha("M-34 6 l-24 14 M-30 14 l-18 22 M34 6 l24 14 M30 14 l18 22 M-32 -8 l-22 -20 M32 -8 l22 -20", 8) + forma("M-40 0 Q-30 -30 0 -30 Q30 -30 40 0 Q24 24 0 24 Q-24 24 -40 0 Z", "#D9482F", '<path d="M-40 8 Q0 26 40 8 V30 H-40 Z" fill="#A83220"/>' + bolas(8, 3, -26, 26, -22, 0, (2, 3), "#F59A7A"), 5)
            + "".join(f'<path d="M{q*54} -28 q{q*-14} -30 {q*14} -32 l{q*-2} 14 l{q*16} -6 q{q*4} 26 {q*-28} 24 Z" fill="#D9482F" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{q*12} -28 V-42" stroke="{INK}" stroke-width="5"/><circle cx="{q*12}" cy="-46" r="8" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="{q*12}" cy="-46" r="3"/>' for q in (-1, 1)) + '</g>')
def gaivota(x, y, s=1): return linha(f"M{x-34*s} {y-10*s} Q{x-16*s} {y-26*s} {x} {y} Q{x+16*s} {y-26*s} {x+34*s} {y-10*s}", 6 * s + 1)
def cristas(y0, y1, n, seed, claro, escuro):
    """Faixas de onda que crescem conforme chegam perto."""
    r = R(seed); g = ""
    for i in range(n):
        q = i / max(n - 1, 1); y = y0 + (y1 - y0) * q ** 1.3; l = 60 + 90 * q; am = 6 + 14 * q; x = -160 - r.uniform(0, l); d = f"M{x:.0f} {y:.0f} "
        while x < W + 160 + l: d += f"q{l/2:.0f} {-am:.0f} {l:.0f} 0 "; x += l
        g += f'<path d="{d} V{y1+300:.0f} H-200 Z" fill="{escuro}" opacity=".16"/>' + linha(d, 3 + 3 * q, claro, f'opacity="{.35+.35*q:.2f}" stroke-dasharray="{l*1.5:.0f} {l*.8:.0f} {l*.6:.0f} {l:.0f}"')
    return g
def ceu_noite(seed, ate, livre=lambda x, y: True):
    r = R(seed); g = halo(300, 300, 620, "#5A5FB0", .35)
    g += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}" fill="#E8EEFF" opacity=".9"/>' for x, y, q in [(r.uniform(0, W), r.uniform(0, ate), r.uniform(1.5, 4)) for _ in range(90)] if livre(x, y))
    g += "".join(f'<path transform="translate({x} {y}) scale({q:.2f})" d="M0 -20 Q2 -2 20 0 Q2 2 0 20 Q-2 2 -20 0 Q-2 -2 0 -20 Z" fill="#fff"/>' for x, y, q in [(r.randint(40, 1040), r.randint(60, ate - 100), r.uniform(.6, 1.3)) for _ in range(9)] if livre(x, y))
    return g + linha("M150 520 L330 430", 5, "#fff", 'opacity=".7"') + linha("M130 530 L210 490", 9, "#fff", 'opacity=".25"')
def lua(x, y, raio):
    return (halo(x, y, raio * 3.2, "#F6F0CF", .5) + forma(f"M{x-raio} {y} a{raio} {raio} 0 1 0 {2*raio} 0 a{raio} {raio} 0 1 0 {-2*raio} 0 Z", "#F6F0CF", f'<circle cx="{x+raio*.5}" cy="{y+raio*.35}" r="{raio*1.05}" fill="#E2D9AE" opacity=".55"/>'
            + "".join(f'<circle cx="{x+a*raio}" cy="{y+b*raio}" r="{c*raio}" fill="#D3C894"/><path d="M{x+(a-c)*raio} {y+b*raio} a{c*raio} {c*raio} 0 0 1 {2*c*raio} 0" fill="none" stroke="#B9AD78" stroke-width="4"/>' for a, b, c in [(-.35, -.3, .18), (.3, .35, .24), (.35, -.4, .1), (-.4, .4, .13), (0, .05, .08), (-.05, -.65, .09)]), 5))

def ilha():
    raio = "".join(f'<path d="M850 330 L{850+1500*math.cos(a):.0f} {330+1500*math.sin(a):.0f} L{850+1500*math.cos(a+.09):.0f} {330+1500*math.sin(a+.09):.0f} Z" fill="#fff" opacity=".10"/>' for a in [i * .42 for i in range(15)])
    areia = ('<path d="M-20 1450 Q300 1340 620 1400 Q900 1440 1110 1370 V1440 Q900 1500 620 1462 Q300 1410 -20 1520 Z" fill="#CFA562"/><path d="M-20 1800 Q500 1690 1110 1790 V1960 H-20 Z" fill="#DDB56C"/>'
             + bolas(260, 21, 0, W, 1480, 1910, (1.5, 3.5), "#B98D48", .75) + bolas(120, 22, 0, W, 1480, 1910, (1.5, 3), "#FFF0C2", .9) + tracos(34, 23, 0, 1020, 1500, 1890, "#C99E55", 5, (40, 120), .7)
             + "".join(f'<ellipse cx="{230+i*52}" cy="{1846-(i%2)*30-i*6}" rx="17" ry="9" fill="#BE9450" transform="rotate(-12 {230+i*52} {1846-(i%2)*30-i*6})"/>' for i in range(8)))
    ilhota = lambda x, s: f'<g transform="translate({x} 962) scale({s})">' + forma("M-190 0 Q-150 -50 -90 -52 Q-40 -110 30 -84 Q100 -90 190 0 Z", "#5E9E7E", '<path d="M10 -120 Q60 -40 40 10 H200 V-120 Z" fill="#447D66"/>' + bolas(26, 9, -150, 150, -80, -4, (6, 13), "#7DBB92", .7), 5) + '</g>'
    return (grad("#2F9BDB", "#D5F1F3") + halo(850, 330, 520, "#FFF6C8", .9) + raio + '<circle cx="850" cy="330" r="104" fill="#FFE27A"/><circle cx="836" cy="316" r="78" fill="#FFF0AE"/>'
            + nuvem(230, 420, 1.15) + nuvem(660, 640, .72) + nuvem(60, 760, .6) + nuvem(980, 800, .55) + gaivota(480, 330, 1.1) + gaivota(580, 390, .7) + gaivota(400, 560, .6)
            + vulcao(560, 966, .62) + ilhota(960, .6)
            + f'<rect y="960" width="{W}" height="520" fill="#1F86AE"/><rect y="960" width="{W}" height="46" fill="#59C0D6"/><rect y="1006" width="{W}" height="70" fill="#359FC2"/>' + cristas(990, 1350, 9, 31, "#D8F6FA", "#0F5C80")
            + "".join(f'<rect x="{850-w/2}" y="{y}" width="{w}" height="7" rx="3" fill="#FFF6C8" opacity=".8"/>' for w, y in [(210, 974), (150, 994), (230, 1016), (110, 1040), (170, 1066), (90, 1096)])
            + '<path d="M-20 1404 Q300 1294 620 1354 Q900 1394 1110 1324 V1960 H-20 Z" fill="#8FDCE6" opacity=".8"/><path d="M-20 1424 Q80 1370 160 1396 Q260 1340 380 1366 Q500 1348 620 1378 Q740 1380 840 1400 Q980 1376 1110 1346 V1960 H-20 Z" fill="#fff"/>' + bolas(46, 24, 0, W, 1392, 1430, (4, 10), "#fff", .85)
            + forma("M-20 1450 Q300 1340 620 1400 Q900 1440 1110 1370 V1960 H-20 Z", "#F0D08D", areia)
            + pedra(985, 1500, .95) + pedra(880, 1492, .42, "#A09DA8") + capim(905, 1512, .9) + palmeira(110, 1540, 1.2)
            + f'<g transform="translate(640 1500) rotate(-7)">' + forma("M-120 0 Q-126 -30 -96 -30 L110 -24 Q132 -22 130 0 Q126 16 100 14 L-100 20 Q-120 18 -120 0 Z", "#B88A5A", linha("M-90 -16 H70 M-70 0 H100 M-96 10 H20", 4, "#8A6238") + '<circle cx="112" cy="-6" r="11" fill="#D9B07E" stroke="#8A6238" stroke-width="4"/>', 5) + '</g>'
            + papagaio(262, 800, .8)
            + concha(300, 1770, 1, -14) + concha(720, 1842, .8, 20, "#F1DDB8") + estrela(930, 1740, 1.05, 14) + caranguejo(150, 1720, .95))
def ilha_noite():
    """A mesma ilha sob a lua."""
    return (ilha() + f'<rect width="{W}" height="{H}" fill="#111845" opacity=".72"/>' + f'<g opacity=".95">{ceu_noite(6, 860, lambda x, y: x > 500 or y < 490)}</g>' + lua(850, 330, 108)
            + "".join(f'<rect x="{850-w/2}" y="{y}" width="{w}" height="8" rx="4" fill="#F6F0CF" opacity=".7"/>' for w, y in [(180, 980), (120, 1006), (200, 1032), (90, 1062), (150, 1096)]) + palmeira_sombra())
def palmeira_sombra(): return f'<path d="M150 1560 Q420 1600 700 1590" fill="none" stroke="#0C1233" stroke-width="34" opacity=".25" stroke-linecap="round"/>'
def mar_noite():
    return (grad("#0E1535", "#44669A") + ceu_noite(5, 980) + nuvem(200, 700, 1.1, "#3C5388", "#2C4072") + nuvem(700, 860, .9, "#48629A", "#33497F") + nuvem(1040, 640, .7, "#3C5388", "#2C4072") + lua(850, 330, 108)
            + '<path d="M-20 1084 Q60 1040 150 1058 Q230 1010 330 1060 Q400 1050 460 1084 Z" fill="#182A4C"/>'
            + f'<rect y="1080" width="{W}" height="840" fill="#174A70"/><rect y="1080" width="{W}" height="26" fill="#4C8DB4"/><rect y="1106" width="{W}" height="54" fill="#276690"/>' + cristas(1110, 1860, 13, 32, "#A9D6EC", "#0A2C4A")
            + "".join(f'<rect x="{850-w/2+o}" y="{y}" width="{w}" height="9" rx="4" fill="#F6F0CF" opacity=".75"/>' for w, y, o in [(190, 1094, 0), (130, 1116, 10), (220, 1140, -8), (100, 1168, 14), (170, 1198, -10), (80, 1232, 6), (140, 1270, -4), (60, 1310, 8)]) + bolas(40, 33, 0, W, 1130, 1860, (2, 5), "#DDF1FA", .6))

def floresta():
    r = R(8)
    def arv(x, w, c, d, casca=False):
        t = f"M{x-w*1.5} 1610 Q{x-w*.7} 1500 {x-w*.6} 900 L{x-w*.7} -20 H{x+w*.7} L{x+w*.6} 900 Q{x+w*.7} 1500 {x+w*1.5} 1610 Z"
        g = f'<path d="M{x+w*.15} -20 H{x+w*2} V1620 H{x+w*.4} Z" fill="{d}"/>'
        if casca: g += tracos(0, 1, 0, 1, 0, 1, d) + linha(" ".join(f"M{r.uniform(x-w,x+w):.0f} {r.uniform(0,1550):.0f} q{r.uniform(-8,8):.0f} 40 0 {r.uniform(60,130):.0f}" for _ in range(46)), 5, "#0D1A24") + f'<ellipse cx="{x}" cy="1080" rx="{w*.32}" ry="{w*.5}" fill="#0A141C"/>' + f'<path d="M{x-w} 1420 q40 -30 70 0 q36 -24 60 10 q30 60 -20 200 H{x-w*2} Z" fill="#3E6B45" opacity=".8"/>'
        return forma(t, c, g) if casca else f'<path d="{t}" fill="{c}"/>'
    olhos = "".join(f'<g transform="translate({x} {y}) scale({e})">' + halo(0, 0, 70, "#FFD84A", .3) + '<path d="M-34 0 Q-20 -16 -6 0 Q-20 12 -34 0 Z M6 0 Q20 -16 34 0 Q20 12 6 0 Z" fill="#FFD84A"/><ellipse cx="-20" cy="-1" rx="3" ry="7"/><ellipse cx="20" cy="-1" rx="3" ry="7"/></g>' for x, y, e in [(330, 1180, 1), (800, 1010, .8), (560, 1262, 1.2), (690, 1240, .6)])
    galho = lambda x, y, q: linha(f"M{x} {y} q{q*90} -20 {q*170} -80 M{x+q*90} {y-26} q{q*30} -40 {q*30} -90", 16, "#142530") + "".join(f'<ellipse cx="{x+q*a}" cy="{y+b}" rx="34" ry="16" fill="#24523C" transform="rotate({q*c} {x+q*a} {y+b})"/>' for a, b, c in [(170, -84, -30), (140, -60, 20), (120, -120, -60), (92, -30, 10), (190, -110, -50)])
    cog = lambda x, y, e: f'<g transform="translate({x} {y}) scale({e})">' + forma("M-14 0 Q-10 -30 -12 -44 H12 Q10 -30 14 0 Z", "#EADFC8", "", 5) + forma("M-46 -40 Q-40 -88 0 -90 Q40 -88 46 -40 Q0 -28 -46 -40 Z", "#C9403A", '<g fill="#F7E9D2"><circle cx="-20" cy="-60" r="8"/><circle cx="10" cy="-72" r="7"/><circle cx="26" cy="-52" r="6"/></g>', 5) + '</g>'
    return (grad("#101838", "#41697A") + ceu_noite(9, 760) + lua(770, 420, 116)
            + "".join(arv(x, 40, "#2C4A5C", "#2C4A5C") for x in (120, 300, 520, 700, 930)) + f'<rect y="900" width="{W}" height="500" fill="#7FA8B0" opacity=".12"/>' + "".join(arv(x, 54, "#1E3646", "#172B38") for x in (210, 430, 640, 860))
            + '<path d="M-20 1300 Q100 1170 240 1250 Q330 1160 460 1260 Q600 1150 740 1250 Q860 1170 980 1240 Q1040 1210 1110 1250 V1700 H-20 Z" fill="#17303A"/>' + bolas(60, 12, 0, W, 1240, 1480, (10, 26), "#1F3F46", .8) + olhos
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="26" fill="#A9C8CC" opacity=".14"/>' for x, y, w in [(300, 1400, 380), (800, 1440, 420), (540, 1330, 300)])
            + arv(20, 92, "#1D3440", "#132430", True) + arv(1062, 92, "#1D3440", "#132430", True) + galho(90, 760, 1) + galho(1000, 640, -1) + galho(1000, 1010, -1)
            + forma("M-20 1500 Q500 1430 1110 1500 V1960 H-20 Z", "#3B5A3C", '<path d="M-20 1810 Q500 1720 1110 1800 V1960 H-20 Z" fill="#2C4530"/><path d="M420 1450 Q520 1640 300 1960 H820 Q640 1640 640 1450 Z" fill="#5A4A36" opacity=".75"/>' + bolas(70, 14, 330, 760, 1520, 1900, (4, 12), "#7A6648", .7) + tracos(80, 15, 0, 1040, 1520, 1900, "#56814F", 5, (14, 40), .7))
            + varios(26, 16, lambda q: capim(q.choice([q.randint(20, 330), q.randint(740, 1060)]), q.randint(1530, 1890), q.uniform(.6, 1.1), "#5E9452", "#355F38")) + cog(180, 1620, 1) + cog(240, 1640, .6) + cog(900, 1700, 1.1) + pedra(820, 1560, .5, "#5F6E74", "#47555C")
            + varios(16, 18, lambda q: (lambda x, y: halo(x, y, 26, "#E8FF8A", .8) + f'<circle cx="{x}" cy="{y}" r="4" fill="#F7FFC4"/>')(q.randint(60, 1020), q.randint(1000, 1700))))

def gelo():
    def mont(x, y, s, sd): return f'<g transform="translate({x} {y}) scale({s})">' + forma("M-160 0 L-96 -150 L-70 -140 L0 -330 L34 -256 L58 -268 L160 0 Z", "#8FB6D2", '<path d="M0 -340 L34 -200 L6 -120 L40 0 H180 V-340 Z" fill="#6D97B8"/><path d="M0 -340 L-60 -160 L-34 -186 L-16 -150 L4 -200 L22 -150 L40 -190 L62 -160 L80 -230 Z" fill="#F6FCFF"/><path d="M0 -340 L22 -150 L40 -190 L62 -160 L90 -240 Z" fill="#CFE5F2"/>' + linha("M-90 -100 l-20 60 M-50 -110 l-8 70 M70 -100 l16 60 M30 -80 l6 50", 4, "#7FA6C4"), 4) + '</g>'
    iglu = f'<g transform="translate(860 1520)">' + forma("M-170 0 Q-170 -170 0 -170 Q170 -170 170 0 Z", "#EAF6FC", '<path d="M40 -180 Q110 -60 90 10 H190 V-180 Z" fill="#BFDCEC"/>' + linha("M-170 -52 H170 M-150 -104 H150 M-90 -146 H90 M-110 0 V-52 M-20 -52 V-104 M60 0 V-52 M110 -52 V-104 M-90 -52 V-104 M0 -104 V-146 M-50 -146 V-170", 4, "#93BBD2")) + forma("M-120 0 Q-120 -92 -56 -92 Q8 -92 8 0 Z", "#DCEFF8", '<path d="M-98 0 Q-98 -70 -56 -70 Q-14 -70 -14 0 Z" fill="#27415C"/>') + '</g>'
    ping = f'<g transform="translate(190 1560)">' + forma("M-46 0 Q-60 -130 0 -140 Q60 -130 46 0 Z", "#2A3148", '<path d="M-30 0 Q-38 -92 0 -96 Q38 -92 30 0 Z" fill="#fff"/>', 5) + f'<circle cx="-14" cy="-108" r="9" fill="#fff"/><circle cx="14" cy="-108" r="9" fill="#fff"/><circle cx="-12" cy="-107" r="4"/><circle cx="12" cy="-107" r="4"/><path d="M-10 -98 L0 -84 L10 -98 Z" fill="#F0A030" stroke="{INK}" stroke-width="3"/><path d="M-34 4 h28 M6 4 h28" stroke="#F0A030" stroke-width="10" stroke-linecap="round"/></g>'
    return (grad("#5C9CC8", "#EDF8FC") + "".join(f'<path d="M-40 {y} Q300 {y-160} 620 {y-40} T1140 {y-120} V{y-60} Q900 {y+20} 620 {y+30} T-40 {y+70} Z" fill="{c}" opacity=".3"/>' for y, c in [(420, "#8CF0C0"), (560, "#9FD8FF")]) + nuvem(300, 330, 1.1, "#F4FAFD", "#C6DDEA") + nuvem(860, 480, .8, "#F4FAFD", "#C6DDEA")
            + mont(160, 1350, 2.3, 1) + mont(880, 1350, 2.8, 2) + mont(520, 1360, 1.6, 3)
            + forma("M-20 1340 Q400 1280 1110 1330 V1960 H-20 Z", "#F4FBFF", '<path d="M-20 1780 Q520 1690 1110 1780 V1960 H-20 Z" fill="#CFE5F2"/><path d="M-20 1420 Q260 1370 520 1430 T1110 1410 V1460 Q800 1480 520 1470 T-20 1470 Z" fill="#DCEDF6"/><ellipse cx="520" cy="1740" rx="330" ry="66" fill="#A9D8EE"/><ellipse cx="500" cy="1728" rx="280" ry="46" fill="#C9EAF7"/>' + linha("M360 1730 l70 20 l40 -26 l80 34 M470 1724 l-20 -30 M640 1760 l60 -20 M430 1750 l-10 34", 5, "#7FB6D2") + tracos(60, 34, 0, 1020, 1400, 1890, "#B4D3E4", 5, (30, 90), .7))
            + iglu + ping + pedra(1010, 1660, .5, "#B6D4E4", "#8FB4CA") + bolas(130, 35, 0, W, 0, H, (3, 11), "#fff", .9))

def oficina():
    ferr = "".join(chave(x, 640, .9, a) for x, a in [(560, 0), (650, 10)]) + forma("M716 540 h70 v44 h-24 v150 h-24 v-150 h-22 Z", "#A46A3C", f'<rect x="700" y="530" width="100" height="56" fill="{METAL_S}"/>', 5) + f'<path d="M850 560 l30 0 l0 60 l-8 0 l0 110 l-14 0 l0 -110 l-8 0 Z" {st("#E3B23C", 5)}/><rect x="920" y="560" width="18" height="120" {st(METAL, 4)}/><rect x="908" y="670" width="42" height="70" rx="10" {st("#C9403A", 5)}/>'
    def pneu(x, y): return (f'<circle cx="{x}" cy="{y}" r="112" {st("#34303C")}/><circle cx="{x}" cy="{y}" r="104" fill="none" stroke="#524C5E" stroke-width="14" stroke-dasharray="16 11"/><circle cx="{x}" cy="{y}" r="80" fill="none" stroke="#211D28" stroke-width="5"/><circle cx="{x}" cy="{y}" r="58" {st(METAL)}/><circle cx="{x}" cy="{y}" r="44" fill="none" stroke="{METAL_S}" stroke-width="5"/>'
            + "".join(f'<circle cx="{x+30*math.cos(a):.0f}" cy="{y+30*math.sin(a):.0f}" r="6" fill="{INK}"/>' for a in [i * 1.2566 for i in range(5)]) + f'<circle cx="{x}" cy="{y}" r="13" fill="{INK}"/>')
    tij = linha(" ".join(f"M0 {y} H1080" for y in range(1230, 1540, 50)) + " " + " ".join(f"M{x+(50 if (y//50)%2 else 0)} {y} V{y+50}" for y in range(1180, 1540, 50) for x in range(0, 1100, 100)), 4, "#7C4530")
    pr = f'<rect x="60" y="640" width="370" height="26" {st("#8A6A48")}/>' + "".join(f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" rx="8" {st(c, 5)}/><rect x="{x+6}" y="{640-h*.65}" width="{w-12}" height="{h*.35}" fill="#F1E7D0"/>' for x, w, h, c in [(80, 54, 90, "#4F8A5B"), (144, 44, 70, "#D98A33"), (198, 60, 104, "#3F6FA8"), (270, 50, 76, "#C9403A"), (334, 70, 60, "#8E99A8")])
    luz = f'<path d="M540 0 V150" stroke="{INK}" stroke-width="7"/>' + halo(540, 230, 420, "#FFE9A8", .7) + forma("M450 220 Q460 150 540 146 Q620 150 630 220 Z", "#4F8A5B") + '<ellipse cx="540" cy="224" rx="44" ry="18" fill="#FFF6D0"/>'
    cal = f'<g transform="rotate(2 250 900)"><rect x="170" y="760" width="170" height="230" {st("#fff", 5)}/><rect x="170" y="760" width="170" height="56" fill="#C9403A" stroke="{INK}" stroke-width="5"/>' + "".join(f'<rect x="{186+i%5*29}" y="{834+i//5*36}" width="20" height="22" fill="{"#C9403A" if i in (7, 13) else "#D9D3C4"}"/>' for i in range(20)) + '</g>'
    return (grad("#D8BF9A", "#B79A74") + bolas(50, 41, 0, W, 100, 1150, (6, 26), "#A98A62", .22) + linha("M900 200 l-30 60 l24 40 l-20 50 M120 1040 l40 30 l-10 40", 5, "#A08058") + f'<rect y="1180" width="{W}" height="370" fill="#9A5B3E"/>' + bolas(30, 42, 0, W, 1190, 1530, (14, 34), "#B26C4B", .5) + tij + linha("M0 1180 H1080", 8)
            + luz + f'<rect x="490" y="460" width="510" height="350" rx="14" {st("#8A6A48")}/>' + bolas(0, 1, 0, 1, 0, 1, (1, 2), "#000") + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#6A4E32"/>' for x in range(520, 990, 38) for y in range(490, 800, 38)) + ferr + cal + pr
            + f'<g transform="rotate(-3 260 420)"><rect x="60" y="330" width="380" height="170" rx="16" {st("#F1E7D0")}/><rect x="74" y="344" width="352" height="142" rx="10" fill="none" stroke="#C9403A" stroke-width="5"/><text x="250" y="408" text-anchor="middle" font-family="Anton" font-size="62" fill="#C9403A">OFICINA</text><text x="250" y="474" text-anchor="middle" font-family="Anton" font-size="52" fill="{INK}">DO PEDRÃO</text>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{METAL}" stroke="{INK}" stroke-width="3"/>' for x in (84, 416) for y in (354, 476)) + '</g>'
            + forma("M-20 1540 H1110 V1960 H-20 Z", "#8B8994", '<path d="M-20 1800 H1110 V1960 H-20 Z" fill="#74727E"/>' + linha("M0 1660 H1080 M0 1800 H1080 M300 1540 L180 1960 M760 1540 L880 1960", 5, "#6A6874") + '<path d="M700 1720 q90 -50 190 0 q70 40 -50 60 q-160 20 -140 -60 Z" fill="#2F2D38"/><path d="M740 1720 q50 -24 100 0" stroke="#7F7BA0" stroke-width="8" fill="none"/>' + bolas(80, 43, 0, W, 1560, 1900, (2, 6), "#605E6A", .7) + tracos(30, 44, 0, 1000, 1560, 1900, "#A3A1AC", 4, (20, 70), .6))
            + pneu(120, 1460) + pneu(150, 1240) + f'<rect x="700" y="1130" width="340" height="420" rx="12" {st("#C9403A")}/><path d="M960 1134 h70 q8 0 8 8 v400 h-78 Z" fill="#A5302C"/>' + "".join(f'<rect x="724" y="{y}" width="292" height="76" rx="8" {st("#DD5A50", 5)}/><path d="M736 {y+12} h150" stroke="#F08A80" stroke-width="6" stroke-linecap="round"/><rect x="820" y="{y+30}" width="100" height="16" rx="8" {st(METAL, 4)}/>' for y in (1154, 1250, 1346, 1442))
            + chave(800, 1108, .5, 78) + coxinha(930, 1096, .62) + f'<g transform="translate(430 1540)">' + forma("M-60 0 L-70 -110 H70 L60 0 Z", "#3F6FA8", '<path d="M20 -120 H90 V10 H10 Z" fill="#2D5383"/><rect x="-80" y="-80" width="170" height="40" fill="#E3B23C"/>') + f'<text x="0" y="-50" text-anchor="middle" font-family="Anton" font-size="28" fill="{INK}">ÓLEO</text></g>')

def cozinha():
    az = "".join(f'<rect x="{x}" y="{y}" width="126" height="126" rx="8" fill="{"#E9E3D2" if (x//135+y//135)%2 else "#DCD3BC"}"/><path d="M{x+14} {y+16} h40" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>' + (f'<g transform="translate({x+63} {y+63})" fill="#8FB0A0">' + "".join(f'<ellipse cy="-20" rx="9" ry="18" transform="rotate({k*60})"/>' for k in range(6)) + '<circle r="8" fill="#D98A33"/></g>' if (x // 135 * 3 + y // 135 * 5) % 7 == 0 else "") for x in range(0, 1080, 135) for y in range(135, 1450, 135))
    piso = "".join(forma(f"M{540+(x-540)*e0:.0f} {y0} L{540+(x+135-540)*e0:.0f} {y0} L{540+(x+135-540)*e1:.0f} {y1} L{540+(x-540)*e1:.0f} {y1} Z", "#B9553F" if (x // 135 + k) % 2 else "#EAD9BE", "", 2) for k, (y0, y1, e0, e1) in enumerate([(1540, 1610, 1, 1.18), (1610, 1710, 1.18, 1.44), (1710, 1925, 1.44, 2)]) for x in range(0, 1080, 135))
    jan = f'<rect x="60" y="330" width="400" height="330" fill="#1F2B4D"/>' + bolas(30, 51, 70, 450, 340, 560, (2, 4), "#DCE6FF") + '<path d="M60 600 L110 560 L150 590 L190 520 L240 580 L300 540 L350 600 L400 560 L460 600 V660 H60 Z" fill="#131C38"/><path d="M150 330 L110 420 L160 420 L120 520" fill="none" stroke="#FFE98A" stroke-width="9"/>' + linha(" ".join(f"M{80+i*24} {350+(i*53)%240} l-10 34" for i in range(15)), 4, "#9FC4E8", 'opacity=".7"') + f'<rect x="60" y="330" width="400" height="330" fill="none" stroke="{INK}" stroke-width="7"/><path d="M60 330 V660 H460 V330 Z M260 330 V660 M60 495 H460" fill="none" stroke="#F4EDDC" stroke-width="16"/><path d="M52 322 H468 V668 H52 Z M260 338 V652 M76 495 H444" fill="none" stroke="{INK}" stroke-width="4"/>'
    cort = "".join(forma(f"M{260+q*230} 300 H{260+q*120} Q{260+q*130} 460 {260+q*222} 520 Z", "#C9403A", linha(f"M{260+q*200} 300 Q{260+q*196} 420 {260+q*214} 500 M{260+q*160} 300 Q{260+q*160} 400 {260+q*190} 480", 5, "#9C2C28") + bolas(16, 52, 0, 500, 300, 520, (5, 8), "#F6D9B8")) for q in (-1, 1)) + f'<rect x="14" y="286" width="492" height="18" rx="9" {st("#8A6A48", 5)}/>'
    arm = f'<rect x="560" y="330" width="440" height="300" {st("#6E8F7A")}/>' + "".join(f'<rect x="{x}" y="350" width="190" height="260" rx="8" fill="#80A48D" stroke="{INK}" stroke-width="5"/><rect x="{x+22}" y="374" width="146" height="212" rx="6" fill="none" stroke="#587763" stroke-width="6"/>' for x in (580, 790)) + f'<circle cx="752" cy="490" r="10" {st("#E3B23C", 4)}/><circle cx="808" cy="490" r="10" {st("#E3B23C", 4)}/>'
    pan = lambda x, c, e: f'<g transform="translate({x} 750) scale({e})"><path d="M0 -70 V0" stroke="{INK}" stroke-width="12"/><circle cy="54" r="58" {st(c)}/><circle cy="54" r="42" fill="none" stroke="#fff" stroke-width="5" opacity=".3"/></g>'
    balc = (f'<rect x="-20" y="1080" width="560" height="470" {st("#6E8F7A")}/><rect x="-20" y="1040" width="580" height="50" {st("#EDE6D6")}/>' + tracos(20, 53, 0, 500, 1050, 1080, "#C9BEA6", 4, (20, 50)) + "".join(f'<rect x="{x}" y="1110" width="240" height="410" rx="8" fill="#80A48D" stroke="{INK}" stroke-width="5"/><rect x="{x+24}" y="1136" width="192" height="358" rx="6" fill="none" stroke="#587763" stroke-width="6"/>' for x in (10, 274)) + f'<circle cx="226" cy="1300" r="11" {st("#E3B23C", 4)}/><circle cx="298" cy="1300" r="11" {st("#E3B23C", 4)}/>'
            + f'<g transform="translate(130 1040)">' + forma("M-70 0 L-76 -90 H76 L70 0 Z", METAL, f'<path d="M20 -100 H90 V10 H20 Z" fill="{METAL_S}"/>') + f'<rect x="-86" y="-108" width="172" height="20" rx="10" {st(METAL)}/><circle cy="-120" r="12" {st("#2B2430", 4)}/>' + linha("M-30 -146 q-14 -24 0 -44 q14 -22 0 -44 M24 -146 q-14 -24 0 -44 q14 -22 0 -44", 7, "#fff", 'opacity=".75"') + '</g>'
            + "".join(coxinha(x, 1000, .62) for x in (320, 378, 436)) + f'<ellipse cx="378" cy="1040" rx="110" ry="12" {st("#fff", 5)}/>')
    return (f'<rect width="{W}" height="{H}" fill="#CFC5AC"/>' + az + f'<rect y="1450" width="{W}" height="94" fill="#8A6A48"/>' + linha("M0 1450 H1080 M0 1480 H1080", 5) + jan + cort + arm + f'<rect x="580" y="668" width="400" height="16" rx="8" {st(METAL_S, 5)}/>' + pan(650, "#4A4654", 1) + pan(790, "#C9403A", .85) + pan(910, "#B87A3C", .75) + piso + linha("M0 1540 H1080", 8) + balc)

def geladeira_vazia(): return _aberta("".join(f'<circle cx="{a}" cy="{b}" r="6" fill="#D98A33" stroke="{INK}" stroke-width="3"/>' for a, b in [(-70, -434), (-30, -432), (60, -434), (10, -306)]) + linha("M-90 -440 q10 -14 24 0 M40 -306 q14 -16 30 0", 4, "#B98D48") + linha("M-128 -612 L-90 -574 M-128 -590 L-104 -566 M-128 -612 Q-90 -606 -80 -574", 3, "#A9A3AD") + f'<g transform="translate(70 -92)"><path d="M-30 0 L-26 -14 L26 -14 L30 0 Z" {st(METAL, 4)}/></g>')
def _aberta(comida):
    ima = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="13" {st(c, 4)}/>'
    return (forma("M-150 -640 H150 V-10 H-150 Z", "#EAF0F4", '<path d="M-150 -640 H-134 V0 H-150 Z" fill="#fff"/><path d="M-150 -70 q30 -8 26 30 h-30 Z M140 -640 q-30 20 10 60 Z" fill="#C98A54" opacity=".6"/>') + f'<rect x="-128" y="-612" width="256" height="574" fill="#FFF3C2" stroke="{INK}" stroke-width="5"/><path d="M-126 -610 H126 V-560 Q0 -520 -126 -560 Z" fill="#fff" opacity=".75"/><rect x="-40" y="-608" width="80" height="16" rx="8" fill="#FFE27A" stroke="{INK}" stroke-width="3"/>'
            + "".join(f'<rect x="-128" y="{y}" width="256" height="14" fill="#BFE0EA" stroke="{INK}" stroke-width="3"/>' for y in (-430, -302, -92)) + f'<rect x="-118" y="-84" width="236" height="42" rx="6" fill="#CFE8EE" stroke="{INK}" stroke-width="4"/><path d="M-20 -64 h40" stroke="{METAL_S}" stroke-width="8" stroke-linecap="round"/>' + comida
            + "".join(f'<path d="M-126 {y} H126" stroke="#fff" stroke-width="4" opacity=".9"/><path d="M{x} {y+12} v10 M{x+30} {y+12} v16 M{x+64} {y+12} v8" stroke="#D9F1F7" stroke-width="6" stroke-linecap="round"/>' for x, y in [(-110, -428), (20, -300), (-60, -90)]) + bolas(26, 93, -120, 120, -600, -560, (2, 5), "#fff", .9)
            + bolas(24, 94, -146, -132, -120, -14, (2, 5), "#A9663A", .9) + bolas(16, 95, 132, 148, -636, -560, (2, 5), "#A9663A", .9) + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{METAL_S}" stroke="{INK}" stroke-width="2.5"/>' for x in (-139, 139) for y in (-626, -330, -26))
            + linha("M-106 -596 L-70 -560 M-90 -600 L-60 -570", 5, "#fff", 'opacity=".9"') + f'<rect x="136" y="-600" width="22" height="34" rx="4" {st(METAL, 4)}/><rect x="136" y="-84" width="22" height="34" rx="4" {st(METAL, 4)}/>'
            + forma("M150 -640 L300 -690 V40 L150 -10 Z", "#C5D1DA", '<path d="M172 -600 L280 -634 V-20 L172 -46 Z" fill="#DCE6EC"/>' + "".join(f'<path d="M172 {y} L280 {y+(-8 if y < -300 else 10)} v26 L172 {y+22} Z" fill="#9FB2C0" stroke="{INK}" stroke-width="4"/>' for y in (-440, -280, -120))) + linha("M292 -470 V-300", 10)
            + f'<rect x="188" y="-502" width="26" height="60" rx="6" {st("#4F8A5B", 4)}/><rect x="224" y="-496" width="34" height="52" rx="6" {st("#C9403A", 4)}/><rect x="190" y="-346" width="22" height="64" rx="8" {st("#E8C24A", 4)}/><rect x="222" y="-336" width="22" height="54" rx="8" {st("#8A4A2B", 4)}/><rect x="188" y="-486" width="26" height="22" fill="#F1E7D0"/><rect x="224" y="-480" width="34" height="18" fill="#F1E7D0"/><rect x="190" y="-324" width="22" height="18" fill="#C9403A"/>' + linha("M184 -590 L184 -62 M270 -622 L270 -36", 3, "#9FB2C0") + linha("M196 -574 L214 -540 M210 -580 L236 -532", 6, "#fff", 'opacity=".8"') + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#F6EAD2" stroke="{INK}" stroke-width="3"/><circle cx="{x-3}" cy="{y-3}" r="3" fill="#fff"/>' for x, y in [(196, -152), (222, -150), (248, -148)])), "-170 -700 490 750"
# objetos: (conteúdo, viewBox); a base fica na borda de baixo do viewBox
def geladeira(aberta=True):
    if not aberta:
        return (forma("M-150 -640 H150 V-10 H-150 Z", "#EAF0F4", '<path d="M70 -650 H160 V0 H70 Z" fill="#C5D1DA"/><path d="M-138 -626 V-30" stroke="#fff" stroke-width="10"/><path d="M-150 -60 q40 -8 30 60 h-30 Z M150 -430 q-30 6 0 50 Z" fill="#C98A54" opacity=".6"/>') + linha("M-150 -420 H150 M-110 -560 V-470 M-110 -380 V-230", 10)
                + f'<g transform="rotate(5 20 -520)"><rect x="-30" y="-570" width="100" height="90" {st("#FFF3C2", 4)}/>' + linha("M-14 -546 h66 M-14 -526 h50 M-14 -506 h60", 4, "#8E99A8") + f'<circle cx="20" cy="-570" r="10" {st("#C9403A", 4)}/></g>' + coxinha(40, -330, .5, 12)), "-170 -660 340 660"
    peixe = f'<g transform="translate(-64 -330)">' + forma("M-52 14 Q-20 -30 30 0 L54 -20 V30 L30 14 Q-20 40 -52 14 Z", "#7FA9C4", linha("M-10 -8 q8 12 0 24 M8 -6 q8 10 0 20", 3, "#4F7C98") + '<circle cx="-34" cy="8" r="4"/>', 4) + '</g>'
    queijo = forma("M10 -304 L20 -356 L118 -372 V-304 Z", "#F0C43C", '<path d="M10 -304 H120 V-336 H14 Z" fill="#D9A52A"/><circle cx="50" cy="-346" r="8" fill="#C08E1E"/><circle cx="88" cy="-324" r="10" fill="#B07F18"/><circle cx="92" cy="-352" r="6" fill="#C08E1E"/>', 4)
    frango = forma("M-116 -94 Q-120 -160 -70 -164 Q-20 -166 -16 -128 Q-14 -96 -40 -94 Z", "#C9772F", '<path d="M-120 -110 H-10 V-90 H-120 Z" fill="#9C5520"/><path d="M-96 -146 q14 -12 30 -8" stroke="#F0B45C" stroke-width="7" fill="none" stroke-linecap="round"/>', 4) + linha("M-18 -120 l20 -14 M0 -140 l6 6 M-2 -130 l8 0", 6, "#F6EAD2")
    alface = forma("M20 -94 Q0 -130 26 -146 Q36 -176 64 -164 Q96 -172 100 -140 Q124 -124 108 -94 Z", "#7FB86A", linha("M62 -96 V-150 M62 -120 l-22 -16 M62 -110 l24 -20", 4, "#C6E8A6"), 4)
    leite = f'<rect x="-120" y="-222" width="1" height="1" fill="none"/><path d="M-122 -304 V-300" stroke="none"/>' + f'<g transform="translate(96 -196)"><path d="M-20 0 V-74 L-10 -92 H10 L20 -74 V0 Z" {st("#fff", 4)}/><rect x="-18" y="-56" width="36" height="30" fill="#3F6FA8"/></g>'
    c, vb = _aberta(coxinha(-86, -484, .74) + coxinha(-4, -484, .74) + coxinha(80, -484, .74) + peixe + queijo + "".join(f'<circle cx="{x}" cy="-202" r="22" {st(k, 4)}/><path d="M{x-10} -212 q6 -8 14 -6" stroke="#fff" stroke-width="4" fill="none"/>' for x, k in [(-98, "#C9403A"), (-52, "#C9403A"), (-6, "#E58A3A")]) + f'<rect x="-128" y="-180" width="256" height="12" fill="#BFE0EA" stroke="{INK}" stroke-width="3"/>' + f'<g transform="translate(0 16)">{leite}</g>' + frango + alface)
    return c, vb
def fogueira():
    return (halo(0, -150, 190, "#FFC04A", .6) + "".join(f'<ellipse cx="{x}" cy="-8" rx="26" ry="17" {st("#8D8A94", 5)}/><path d="M{x-12} -14 h14" stroke="#C3C0CB" stroke-width="5" stroke-linecap="round"/>' for x in (-130, -84, -36, 14, 64, 114))
            + forma("M-90 -40 Q-120 -150 -50 -210 Q-50 -160 -24 -150 Q-40 -260 40 -320 Q30 -240 76 -200 Q88 -220 84 -240 Q130 -140 90 -40 Z", "#E8582A", '<path d="M-70 -30 Q-94 -120 -40 -176 Q-36 -140 -14 -136 Q-20 -220 28 -262 Q26 -200 62 -166 Q92 -100 68 -30 Z" fill="#F59A2E"/>') + '<path d="M-44 -40 Q-66 -110 -10 -150 Q0 -190 20 -206 Q24 -150 50 -120 Q64 -80 44 -40 Z" fill="#FFD84A"/><path d="M-20 -40 Q-30 -84 4 -120 Q30 -84 22 -40 Z" fill="#FFF6C8"/>' + bolas(12, 61, -110, 110, -310, -180, (3, 6), "#FFB03A")
            + "".join(f'<g transform="rotate({a})">' + forma("M-130 -52 H130 Q140 -30 130 -10 H-130 Q-142 -30 -130 -52 Z", c, linha("M-110 -38 H20 M-60 -24 H100 M40 -40 H110", 4, "#4E2E18")) + f'<ellipse cx="{b}" cy="-31" rx="12" ry="20" {st("#D9B07E", 5)}/><ellipse cx="{b}" cy="-31" rx="5" ry="9" fill="none" stroke="#8A6238" stroke-width="3"/>' + "".join(f'<path d="M{x} -48 q12 14 0 34" fill="none" stroke="#3A2015" stroke-width="3"/>' for x in range(-100, 110, 28)) + '<path d="M-40 -50 q30 12 70 0" stroke="#FF8A2E" stroke-width="6" fill="none" stroke-linecap="round"/></g>' for a, c, b in [(10, "#7A4A2B", 126), (-10, "#8E5A36", -126)])), "-190 -340 380 356"
def barbatana():
    return (forma("M-130 0 Q-60 -190 90 -230 Q50 -110 110 0 Z", "#5E7486", '<path d="M10 -240 L30 10 H140 V-240 Z" fill="#46596A"/><path d="M-100 -20 Q-40 -170 70 -212" fill="none" stroke="#8FA6B8" stroke-width="10" stroke-linecap="round"/>' + linha("M-60 -70 l26 10 M-54 -52 l24 8 M-20 -110 q20 8 14 30", 5, "#34444F") + tracos(26, 62, -90, 60, -180, -10, "#46596A", 4, (6, 16))) + f'<path d="M56 -132 l22 6 l-14 18 l18 10" fill="#2A93B8" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            + '<ellipse cx="0" cy="4" rx="170" ry="18" fill="#DDF1FA" opacity=".55"/>' + linha("M-190 -4 q30 -24 60 0 q30 24 60 0 q30 -24 60 0 q30 24 60 0 q30 -24 60 0 q30 24 60 0", 9, "#EAF9FC") + bolas(22, 63, -170, 170, -26, 14, (4, 9), "#fff", .9)), "-210 -250 420 270"
def geladeira_barco():
    """Geladeira deitada, vista de lado: vai NA FRENTE do Pedrão e esconde as pernas."""
    return (forma("M-430 -190 H420 L396 -6 H-406 Z", "#EAF0F4", '<path d="M-440 -80 H430 V10 H-440 Z" fill="#C5D1DA"/><path d="M-440 -26 H430 V10 H-440 Z" fill="#9FB2C0"/><path d="M-400 -190 q-10 70 30 80 q20 60 40 -10 q30 -20 10 -70 Z M300 -10 q10 -60 60 -50 q40 -30 40 50 Z" fill="#C98A54" opacity=".55"/>' + linha("M-400 -166 H100", 8, "#fff") + linha("M-330 -60 l30 10 M-300 -44 l40 -6 M200 -50 l40 8", 4, "#8396A4") + bolas(30, 64, -420, 410, -40, -8, (3, 7), "#DDF1FA", .9))
            + f'<rect x="-446" y="-214" width="884" height="38" rx="14" {st("#F7FAFC")}/>' + linha("M-420 -200 H300", 5, "#fff") + linha("M-430 -188 H424", 4, "#B8C6D0") + linha("M120 -170 V-14", 7) + linha("M-60 -120 H70 M170 -120 H280", 12) + "".join(f'<circle cx="{x}" cy="-30" r="6" fill="{METAL_S}" stroke="{INK}" stroke-width="3"/>' for x in (-380, -200, -20, 100, 150, 360))
            + f'<g transform="rotate(-4 -240 -120)"><rect x="-350" y="-156" width="200" height="62" rx="8" {st("#F1E7D0", 5)}/><text x="-250" y="-108" text-anchor="middle" font-family="Anton" font-size="44" fill="#C9403A">S.S. FOME</text></g>' + f'<circle cx="340" cy="-120" r="16" {st("#C9403A", 4)}/>' + coxinha(226, -76, .4, 12)), "-470 -230 940 240"
def onda():
    """Água para a frente da cena. Largura maior que a tela para balançar."""
    topo = "M-900 0 " + "q50 -44 100 0 q50 44 100 0 " * 9; faixa = lambda y, dx: f"M{-1000+dx} {y} " + "q50 -44 100 0 q50 44 100 0 " * 11
    return (forma(topo + "V900 H-900 Z", "#17456A", f'<path d="{topo} V60 H-900 Z" fill="#2B6C97"/><path d="M-900 200 H900 V900 H-900 Z" fill="#103654"/>' + linha(faixa(30, 0), 14, "#5CA4CC") + linha(faixa(84, -60), 8, "#3F82AC") + linha(faixa(140, 30), 7, "#326F98") + linha(faixa(210, -20), 6, "#245C84") + bolas(84, 65, -880, 880, 20, 260, (3, 8), "#CFEAF6", .6) + tracos(40, 66, -880, 840, 40, 500, "#5CA4CC", 5, (30, 90), .5)) + linha(topo, 13, "#EAF7FC") + bolas(84, 67, -880, 880, -24, 18, (5, 12), "#fff", .9)), "-840 -40 1680 900"
def navio():
    return (halo(-100, -70, 110, "#FFE98A", .7) + forma("M-120 -44 H120 L92 0 H-96 Z", "#2B2F4A", '<path d="M-130 -18 H130 V10 H-130 Z" fill="#C9403A"/>' + linha("M-104 -30 H104", 4, "#F1E7D0")) + f'<rect x="-60" y="-82" width="110" height="40" {st("#F1E7D0")}/><rect x="4" y="-112" width="30" height="32" {st("#C9403A")}/><path d="M4 -100 h30" stroke="#fff" stroke-width="7"/>' + "".join(f'<circle cx="{x}" cy="-62" r="8" fill="#FFD84A" stroke="{INK}" stroke-width="3"/>' for x in (-40, -10, 20))
            + linha("M-78 -44 V-112 M-78 -108 L-20 -84 M70 -44 V-70 M90 -44 V-64 M60 -70 H104", 4) + '<circle cx="-100" cy="-70" r="13" fill="#FFF3B8"/><path d="M18 -116 q-10 -10 4 -10" stroke="#C3CBD6" stroke-width="7" fill="none" stroke-linecap="round"/>'), "-210 -180 340 186"

# ---- objetos de cena para cenários ricos (centro na base: 0,0)
def _g(x, y, s, c, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{c}</g>'
def tabua(w, h, c="#A9713F", d="#7A4C28", seed=1): return forma(f"M0 0 L{w} {-3} L{w+4} {h} L-4 {h+2} Z", c, tracos(int(w / 9), seed, 0, w - 20, 4, h - 4, d, 3, (14, 50), .9) + f'<circle cx="12" cy="{h/2}" r="4" fill="{INK}"/><circle cx="{w-12}" cy="{h/2}" r="4" fill="{INK}"/>', 5)
def caixote(x, y, s=1, rotulo="COMIDA"):
    t = "".join(f'<g transform="translate(-90 {-150+k*37})">{tabua(180, 36, "#B98550" if k % 2 else "#A9713F", seed=k+3)}</g>' for k in range(4))
    return _g(x, y, s, t + "".join(f'<g transform="translate({a} -154) rotate(90)">{tabua(156, 26, "#8A5E34", seed=9)}</g>' for a in (-64, 92)) + f'<text x="0" y="-62" text-anchor="middle" font-family="Anton" font-size="40" fill="#F6EAD2" stroke="#3A2015" stroke-width="8" paint-order="stroke" stroke-linejoin="round">{rotulo}</text>')
def barril(x, y, s=1, rot=0):
    return _g(x, y, s, forma("M-58 0 Q-84 -80 -58 -160 H58 Q84 -80 58 0 Z", "#9A6236", linha("M-30 -160 Q-44 -80 -30 0 M0 -160 V0 M30 -160 Q44 -80 30 0", 4, "#6A4020") + '<path d="M22 -170 H90 V10 H20 Q46 -80 22 -170 Z" fill="#6A4020" opacity=".45"/>' + "".join(f'<path d="M-90 {y0} Q0 {y0+16} 90 {y0} V{y0+20} Q0 {y0+36} -90 {y0+20} Z" fill="{METAL_S}" stroke="{INK}" stroke-width="4"/>' for y0 in (-140, -92, -44))) + f'<ellipse cx="0" cy="-160" rx="58" ry="12" {st("#B98550", 5)}/>', rot)
def bau(x, y, s=1):
    moedas = varios(26, 71, lambda q: f'<circle cx="{q.randint(-84,84)}" cy="{q.randint(-118,-88)}" r="13" fill="#FFD640" stroke="{INK}" stroke-width="4"/>')
    return _g(x, y, s, forma("M-104 -110 Q-112 -210 0 -214 Q112 -210 104 -110 Z", "#7A4A2B", '<path d="M-90 -112 Q-90 -190 0 -192 Q90 -190 90 -112 Z" fill="#3A2015"/>') + coxinha(-40, -136, .7, -14) + coxinha(20, -146, .8, 8) + moedas + coxinha(62, -120, .6, 24)
              + forma("M-104 -92 H104 L98 0 H-98 Z", "#A9713F", linha("M-100 -62 H100 M-100 -30 H100", 4, "#7A4C28") + '<path d="M40 -100 H120 V10 H40 Z" fill="#6A4020" opacity=".4"/>') + "".join(f'<rect x="{a}" y="-96" width="20" height="98" {st("#E3B23C", 5)}/>' for a in (-84, 64)) + f'<rect x="-20" y="-100" width="40" height="44" rx="6" {st("#E3B23C", 5)}/><path d="M0 -84 v14" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#FFF0AE" stroke="{INK}" stroke-width="2.5"/>' for x in (-74, 74) for y in (-84, -58, -32, -10)) + tracos(34, 96, -94, 60, -88, -6, "#C98F58", 3, (14, 40), .9)
              + linha("M-104 -4 H98 M-100 -92 H100", 5, "#E3B23C") + "".join(f'<path d="M{x} -170 q16 -14 30 0" fill="none" stroke="#E3B23C" stroke-width="5"/>' for x in (-92, 62)) + '<path d="M-60 -20 q14 -24 30 0 q14 24 30 0 q14 -24 30 0" fill="none" stroke="#E3B23C" stroke-width="4" opacity=".8"/>'
              + "".join(f'<path transform="translate({x} {y}) scale({e})" d="M0 -20 Q2 -2 20 0 Q2 2 0 20 Q-2 2 -20 0 Q-2 -2 0 -20 Z" fill="#fff"/>' for x, y, e in [(-70, -128, 1), (50, -170, .8), (84, -100, 1.1), (0, -196, .6)]))
def placa_madeira(x, y, s, linhas, rot=-3):
    h = 62 * len(linhas) + 24
    return _g(x, y, s, f'<rect x="-14" y="{-h-40}" width="28" height="{h+48}" {st("#7A4A2B")}/>' + _g(0, 0, 1, f'<g transform="translate(-165 {-h-70})">{tabua(330, h, "#C08A54", "#8A5E34", 5)}</g>' + "".join(f'<text x="0" y="{-h-70+60+k*62}" text-anchor="middle" font-family="Anton" font-size="54" fill="#4E2E18">{l}</text>' for k, l in enumerate(linhas)), rot) + capim(-24, 4, .8) + capim(26, 6, .6))
def abrigo(x, y, s=1):
    folha = lambda a, b, r, c: f'<path transform="translate({a} {b}) rotate({r})" d="M0 0 Q30 -26 130 0 Q100 8 92 18 Q76 8 66 20 Q48 8 38 18 Q20 10 0 0 Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    q = R(72); teto = "".join(folha(-210 + (k % 9) * 46 + q.uniform(-10, 10), -300 + (k // 9) * 48 + abs((k % 9) - 4) * 20, 62 + ((k % 9) - 4) * -9 + q.uniform(-8, 8), q.choice(["#46A85C", "#3E9A54", "#2F8046", "#6FA04E"])) for k in range(27))
    rede = forma("M-140 -110 Q0 -20 140 -110 Q60 0 0 0 Q-60 0 -140 -110 Z", "#E8674A", linha("M-120 -92 Q0 10 120 -92 M-100 -66 Q0 26 100 -66", 9, "#F6D9B8"), 5)
    return _g(x, y, s, "".join(f'<g transform="translate({a} 0) rotate({r})"><rect x="-11" y="-320" width="22" height="326" {st("#8A5E34")}/><path d="M-14 -250 q14 10 28 0 M-14 -240 q14 10 28 0" stroke="#E9D9B4" stroke-width="5" fill="none"/></g>' for a, r in [(-180, 7), (180, -7)]) + rede + teto + f'<g transform="translate(-236 -338)">{tabua(20, 1)}</g>')
def costura_vela(): return linha("M-90 -520 Q30 -506 116 -404 M-80 -540 V-300", 3, "#A9966A", 'stroke-dasharray="10 8"')
def destroco(x, y, s=1):
    """Proa de navio encalhada, com vela rasgada."""
    casco = forma("M-300 0 Q-330 -120 -380 -210 Q-160 -170 150 -190 L176 -150 L150 -120 L190 -90 L160 -50 L200 0 Z", "#8A5E34", "".join(linha(f"M-400 {-170+k*36} Q-150 {-140+k*36} 220 {-160+k*36}", 5, "#5A3A1E") for k in range(5)) + '<path d="M-400 -40 Q-100 -10 220 -40 V20 H-400 Z" fill="#5A3A1E" opacity=".6"/>' + tracos(40, 73, -340, 160, -190, -10, "#B98550", 3, (20, 60), .8) + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#3A2412"/>' for x in range(-330, 180, 62) for y in (-150, -114, -78, -42)) + linha("M-250 -190 V-140 M-130 -140 V-104 M10 -180 V-140 M-290 -104 V-68 M-60 -104 V-68 M90 -104 V-68 M-190 -68 V-32 M40 -66 V-30", 4, "#5A3A1E")
                  + '<path d="M60 -110 L96 -124 L120 -96 L140 -84 L112 -62 L92 -40 L70 -62 L44 -74 Z" fill="#20140C" stroke="#5A3A1E" stroke-width="5"/>' + '<path d="M-400 -14 Q-300 -56 -220 -22 Q-140 -50 -60 -18 Q30 -46 210 -10 V20 H-400 Z" fill="#5E8F48" opacity=".85"/>' + bolas(60, 97, -320, 180, -40, -4, (3, 8), "#8FC06A", .9) + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#D9D3C4" stroke="#7A7468" stroke-width="3"/><circle cx="{x}" cy="{y}" r="3" fill="#5A5548"/>' for x, y in [(-280, -52), (-262, -44), (-268, -64), (-20, -48), (-4, -56), (150, -30)]))
    vela = forma("M-90 -560 Q60 -540 130 -400 L96 -390 L112 -340 L70 -350 L60 -300 L20 -330 L-90 -290 Z", "#F1E7D0", linha("M-90 -470 Q20 -460 90 -430 M-90 -390 Q0 -380 60 -360", 4, "#CDBE9A") + '<path d="M-20 -470 h60 v44 h-60 Z" fill="#C9403A"/>' + linha("M-26 -478 l10 10 M36 -478 l8 -8 M-26 -420 l8 8", 4, "#4E2E18") + tracos(40, 98, -90, 110, -540, -310, "#D9CBA6", 3, (14, 40), .9) + costura_vela())
    return _g(x, y, s, f'<path d="M-104 -160 L-96 -620 L-78 -620 L-74 -160 Z" {st("#7A4A2B")}/>' + linha("M-90 -600 L-330 -200 M-84 -600 L140 -190", 4, "#CDBE9A") + linha("M-86 -600 L-330 -200 M-84 -600 L140 -190", 2) + vela + casco + "".join(f'<circle cx="{a}" cy="-112" r="24" {st("#E3B23C", 5)}/><circle cx="{a}" cy="-112" r="15" fill="#1D2A3A" stroke="{INK}" stroke-width="4"/>' for a in (-220, -120, -20)) + linha("M-330 -190 q-30 60 -10 120 q10 40 -20 60", 9, "#CDBE9A") + capim(-290, 6, 1) + capim(150, 8, 1.1) + '<ellipse cx="-60" cy="6" rx="300" ry="16" fill="#000" opacity=".16"/>', -5)
def vulcao(x, y, s=1, fumaca=True):
    fum = "".join(nuvem(a, b, e, "#8A8494", "#6A6474") for a, b, e in [(10, -360, .5), (50, -430, .7), (120, -520, .95), (240, -590, 1.2)])
    return _g(x, y, s, (fum if fumaca else "") + forma("M-330 0 Q-150 -90 -70 -300 L-40 -288 L-10 -304 L30 -290 L66 -300 Q150 -90 330 0 Z", "#7C6A66", '<path d="M20 -310 Q60 -120 40 10 H340 V-310 Z" fill="#5C4C4C"/><path d="M-70 -304 L66 -304 Q74 -260 50 -250 Q48 -180 26 -170 Q20 -220 4 -226 Q-4 -120 -26 -90 Q-34 -180 -40 -236 Q-64 -240 -70 -304 Z" fill="#E8582A"/><path d="M-50 -300 H48 Q44 -268 20 -262 Q-20 -250 -44 -270 Z" fill="#FFB03A"/><path d="M-340 10 Q-260 -70 -170 -40 Q-100 -90 -20 -50 Q80 -100 160 -46 Q260 -70 340 10 Z" fill="#3E8A5E"/>' + bolas(60, 74, -300, 300, -46, 0, (8, 18), "#5DAA76", .8) + linha("M-110 -140 l-20 50 M110 -160 l24 60 M-140 -80 l-20 30 M90 -90 l10 40", 5, "#4A3C3C") + (lambda q: linha(" ".join(f"M{(x:=q.uniform(-230,200)):.0f} {-(300-abs(x)*1.0)*q.uniform(.25,.85):.0f} l{x/22+q.uniform(-4,4):.0f} {q.uniform(14,34):.0f}" for _ in range(70)), 3.5, "#A08E88", 'opacity=".6"') + linha(" ".join(f"M{(x:=q.uniform(-200,230)):.0f} {-(300-abs(x)*1.0)*q.uniform(.25,.85):.0f} l{x/22+q.uniform(-4,4):.0f} {q.uniform(14,34):.0f}" for _ in range(60)), 3.5, "#453838", 'opacity=".7"'))(R(99)) + linha("M-56 -280 Q-48 -250 -34 -236 M10 -262 Q14 -230 24 -200 M-30 -200 Q-26 -160 -22 -120 M36 -290 Q44 -272 42 -258", 6, "#FFB03A"), 6) + bolas(9, 75, -60, 70, -400, -310, (4, 9), "#FFB03A"))
def varal(x, y, s=1):
    roupa = forma("M-60 0 H-20 L0 24 L20 0 H60 L92 60 L62 74 L52 52 V170 L60 250 H14 L0 180 L-14 250 H-60 L-52 170 V52 L-62 74 L-92 60 Z", "#3F6FA8", '<path d="M14 -4 H100 V260 H20 Z" fill="#2D5383"/>' + linha("M0 26 V170 M-52 150 H52", 4, "#A9C8EC") + '<rect x="-46" y="70" width="36" height="16" fill="#F1E7D0"/>', 5)
    return _g(x, y, s, "".join(f'<rect x="{a}" y="-330" width="18" height="336" {st("#8A5E34", 5)}/>' for a in (-220, 202)) + linha("M-212 -314 Q0 -270 212 -314", 5) + _g(-60, -286, .92, roupa) + _g(110, -298, 1, forma("M-36 0 H36 L30 60 Q0 44 -30 60 Z", "#F1E7D0", '<g fill="#C9403A"><circle cx="-14" cy="22" r="7"/><circle cx="14" cy="24" r="7"/><circle cx="0" cy="8" r="6"/></g>', 5)) + "".join(f'<rect x="{a}" y="{b}" width="9" height="24" {st("#E3B23C", 3)}/>' for a, b in [(-108, -304), (-22, -298), (82, -308), (132, -312)]))
def caixa_ferramentas(x, y, s=1):
    return _g(x, y, s, chave(-40, -96, .7, -24) + chave(30, -100, .7, 16) + forma("M-6 -90 h14 v-70 h22 v-22 h-58 v22 h22 Z", "#A46A3C", '<rect x="-40" y="-184" width="80" height="26" fill="#8C96A5"/>', 5) + forma("M-100 -80 H100 L94 0 H-94 Z", "#C9403A", '<path d="M40 -90 H110 V10 H40 Z" fill="#9C2C28"/><path d="M-90 -68 H30" stroke="#F08A80" stroke-width="7"/>') + f'<rect x="-104" y="-94" width="208" height="20" rx="6" {st("#DD5A50")}/><rect x="-18" y="-66" width="36" height="24" rx="5" {st(METAL, 4)}/>')
def papagaio(x, y, s=1):
    return _g(x, y, s, forma("M-20 0 Q-50 -70 -10 -112 Q40 -128 46 -80 Q44 -20 20 0 L4 70 L-14 66 Z", "#D9482F", '<path d="M-40 -60 Q-10 -70 4 -20 Q0 20 -10 70 H-60 Z" fill="#3F6FA8"/><path d="M-30 -66 Q-4 -68 0 -40 Q-20 -46 -34 -40 Z" fill="#FFD640"/>', 5) + f'<circle cx="24" cy="-88" r="13" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="27" cy="-88" r="5"/><path d="M42 -96 Q72 -92 60 -62 Q50 -74 42 -74 Z" fill="#F0A030" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
def garrafa(x, y, s=1, rot=60):
    return _g(x, y, s, forma("M-24 0 V-70 Q-24 -92 -10 -98 V-122 H10 V-98 Q24 -92 24 -70 V0 Z", "#8FD0B8", '<rect x="-13" y="-66" width="26" height="58" fill="#F6EAD2"/><path d="M-8 -54 h16 M-8 -42 h16 M-8 -30 h10" stroke="#8A6238" stroke-width="3"/><path d="M-18 -70 V-14" stroke="#fff" stroke-width="5"/>', 5) + f'<rect x="-11" y="-138" width="22" height="20" {st("#A9713F", 4)}/>', rot)
def osso(x, y, s=1, rot=0): return _g(x, y, s, f'<path d="M-40 -8 Q-60 -24 -54 -4 Q-70 6 -50 12 Q-46 24 -36 8 H36 Q46 24 50 12 Q70 6 54 -4 Q60 -24 40 -8 Z" {st("#F6EFDC", 5)}/>', rot)
def bandeja_restos(x, y, s=1):
    return _g(x, y, s, f'<ellipse cx="0" cy="0" rx="104" ry="20" fill="#000" opacity=".15"/>' + osso(-50, -10, .8, 20) + osso(46, -6, .7, -24) + coxinha(0, -30, .6, 160, True) + f'<rect x="-96" y="-54" width="40" height="52" rx="6" {st("#8C96A5", 5)}/><rect x="-96" y="-42" width="40" height="24" fill="#C9403A"/><path d="M-96 -54 q20 -26 44 -14" {st(METAL, 4)}/>' + varios(12, 77, lambda q: f'<circle cx="{q.randint(-90,90)}" cy="{q.randint(-6,14)}" r="4" fill="#D98A33" stroke="{INK}" stroke-width="2"/>'))
def folhagem(x, y, s=1, rot=0, esc=False):
    """Folhas grandes para emoldurar o primeiro plano."""
    c, d = ("#1F5A34", "#164526") if esc else ("#2F8046", "#215F34")
    fo = "M0 0 Q40 -120 190 -170 L176 -138 L220 -142 L196 -106 L236 -98 L200 -72 L226 -52 L180 -40 Q90 -10 0 0 Z"
    return _g(x, y, s, "".join(f'<g transform="rotate({a}) scale({e})">' + forma(fo, c if k % 2 else d, linha("M6 -4 Q90 -70 200 -120", 7, "#5DB46C") + linha("M60 -50 L96 -124 M100 -78 L150 -142 M80 -56 L150 -42 M130 -92 L200 -72", 4, "#143D22")) + '</g>' for k, (a, e) in enumerate([(-78, 1), (-40, 1.15), (2, 1.05), (36, .9), (-60, 1.25), (-14, 1.2)])), rot)
def sos(x, y, s=1):
    r = R(78); g = ""
    for pts in ("M-150 -30 Q-190 -44 -196 -20 Q-190 0 -166 0 Q-146 4 -150 24 Q-164 40 -200 28", "M0 -36 Q-40 -30 -38 0 Q-34 34 0 34 Q36 32 38 0 Q38 -30 0 -36", "M190 -30 Q150 -44 144 -20 Q150 0 174 0 Q194 4 190 24 Q176 40 140 28"):
        g += f'<path d="{pts}" fill="none" stroke="{INK}" stroke-width="28" stroke-dasharray="1 25" stroke-linecap="round"/><path d="{pts}" fill="none" stroke="#A09DA8" stroke-width="19" stroke-dasharray="1 25" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s} {s*.62})">{g}</g>'

CENARIOS = {f.__name__: f for f in (ilha, ilha_noite, mar_noite, floresta, gelo, oficina, cozinha)}

OBJETOS = {"geladeira_vazia": geladeira_vazia, "geladeira_barco": geladeira_barco, "onda": onda, "navio": navio, "geladeira": geladeira, "geladeira_fechada": lambda: geladeira(False), "fogueira": fogueira, "barbatana": barbatana,
           "coxinha": lambda: (coxinha(0, -64), "-60 -132 120 136"), "chave": lambda: (chave(0, -108), "-50 -232 100 234")}

# ================================================================== cenários em camadas (animados)
# Cada camada: (nome, desenho, movimento(t, h) -> dict(dx, dy, rot, alfa), pivô, largura_extra). h = hora: 0 dia, 1 noite.
sen = lambda t, hz, f=0: math.sin(2 * math.pi * (hz * t + f))
NADA = lambda t, h: {}
def _raios(): return "".join(f'<path d="M850 330 L{850+1700*math.cos(a):.0f} {330+1700*math.sin(a):.0f} L{850+1700*math.cos(a+.09):.0f} {330+1700*math.sin(a+.09):.0f} Z" fill="#fff" opacity=".12"/>' for a in [i * .4189 for i in range(15)])
def _brilho_mar(c, y0): return "".join(f'<rect x="{850-w/2+o}" y="{y0+k*22}" width="{w}" height="8" rx="4" fill="{c}" opacity=".8"/>' for k, (w, o) in enumerate([(190, 0), (130, 10), (220, -8), (100, 14), (170, -10), (80, 6)]))
def _noite(y): return [("noite", f'<rect x="-100" width="1280" height="{H}" fill="#0E1535"/>' + ceu_noite(5, y), lambda t, h: dict(alfa=h), None),
                       ("estrelas", bolas(26, 77, 0, W, 40, y - 60, (3, 6), "#fff"), lambda t, h: dict(alfa=h * (.5 + .5 * sen(t, .9))), None),
                       ("lua", lua(850, 330, 108), lambda t, h: dict(dy=(1 - h) * 760, alfa=min(1, h * 3)), None)]
def _mar(y, cor, escuro, claro, fundo):
    return [("mar", f'<rect x="-100" y="{y}" width="1280" height="960" fill="{cor}"/><rect x="-100" y="{y}" width="1280" height="34" fill="{claro}"/>', NADA, None),
            ("ondas_a", cristas(y + 20, y + fundo, 6, 31, "#D8F6FA", escuro), lambda t, h: dict(dx=60 * sen(t, .22), dy=7 * sen(t, .45)), None),
            ("ondas_b", cristas(y + 50, y + fundo, 5, 39, "#BFE9F2", escuro), lambda t, h: dict(dx=-70 * sen(t, .19, .2), dy=8 * sen(t, .4, .3)), None)]
def camadas_ilha():
    ondas = lambda y: f'<path d="M-120 {y+20} Q80 {y-34} 160 {y-8} Q260 {y-64} 380 {y-38} Q500 {y-56} 620 {y-26} Q740 {y-24} 840 {y-4} Q980 {y-28} 1200 {y-58} V1960 H-120 Z" fill="#fff"/>'
    areia = ('<path d="M-120 1450 Q300 1340 620 1400 Q900 1440 1210 1350 V1440 Q900 1500 620 1462 Q300 1410 -120 1520 Z" fill="#CFA562"/><path d="M-120 1800 Q500 1690 1210 1790 V1960 H-120 Z" fill="#DDB56C"/>'
             + bolas(260, 21, -80, 1160, 1480, 1910, (1.5, 3.5), "#B98D48", .75) + bolas(120, 22, -80, 1160, 1480, 1910, (1.5, 3), "#FFF0C2", .9) + tracos(40, 23, -80, 1120, 1500, 1890, "#C99E55", 5, (40, 120), .7))
    return ([("ceu", grad("#2F9BDB", "#D5F1F3").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"'), NADA, None),
             ("tarde", grad("#7A3E8E", "#FFB35C").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"'), lambda t, h: dict(alfa=max(0, 1 - abs(h - .45) / .4)), None),
             ("raios", _raios(), lambda t, h: dict(rot=t * 5, alfa=1 - min(1, h * 2)), (850, 330)),
             ("sol", halo(850, 330, 420, "#FFF6C8", .9) + '<circle cx="850" cy="330" r="104" fill="#FFE27A"/><circle cx="836" cy="316" r="78" fill="#FFF0AE"/>', lambda t, h: dict(dy=h * 900, alfa=1 if h < .9 else 0), None)]
            + _noite(900) +
            [("nuvens_a", nuvem(230, 420, 1.15) + nuvem(980, 800, .55), lambda t, h: dict(dx=(t * 26) % 1300 - 160, alfa=1 - .75 * h), None),
             ("nuvens_b", nuvem(660, 640, .72) + nuvem(-40, 760, .6), lambda t, h: dict(dx=(t * 14) % 900 - 60, alfa=1 - .75 * h), None),
             ("gaivotas", gaivota(480, 330, 1.1) + gaivota(580, 390, .7) + gaivota(400, 560, .6), lambda t, h: dict(dx=t * 48 % 1400 - 400, dy=22 * sen(t, .8), alfa=1 - h), None),
             ("fumaca_a", nuvem(566, 740, .32, "#8A8494", "#6A6474"), lambda t, h: dict(dx=30 * (t * .5 % 1), dy=-150 * (t * .5 % 1), alfa=math.sin(math.pi * (t * .5 % 1))), None),
             ("fumaca_b", nuvem(590, 720, .44, "#8A8494", "#6A6474"), lambda t, h: dict(dx=60 * ((t * .5 + .5) % 1), dy=-190 * ((t * .5 + .5) % 1), alfa=math.sin(math.pi * ((t * .5 + .5) % 1))), None),
             ("vulcao", vulcao(560, 966, .62, False), lambda t, h: dict(dx=2 * sen(t, 6)), None)]
            + _mar(960, "#1F86AE", "#0F5C80", "#59C0D6", 390)
            + [("brilho", _brilho_mar("#FFF6C8", 974), lambda t, h: dict(dx=14 * sen(t, .9), alfa=.55 + .45 * sen(t, 1.3)), None),
               ("espuma_a", ondas(1404).replace('"#fff"', '"#8FDCE6"'), lambda t, h: dict(dy=16 * sen(t, .33) - 8), None),
               ("espuma_b", ondas(1432) + bolas(46, 24, -60, 1140, 1392, 1430, (4, 10), "#fff", .85), lambda t, h: dict(dy=13 * sen(t, .33, .12), dx=12 * sen(t, .2)), None),
               ("areia", forma("M-120 1450 Q300 1340 620 1400 Q900 1440 1210 1350 V1960 H-120 Z", "#F0D08D", areia) + pedra(985, 1500, .95) + pedra(880, 1492, .42, "#A09DA8") + concha(300, 1770, 1, -14) + concha(720, 1842, .8, 20, "#F1DDB8") + estrela(930, 1740, 1.05, 14), NADA, None),
               ("palmeira", palmeira(110, 1540, 1.2) + papagaio(262, 800, .8), lambda t, h: dict(rot=1.5 * sen(t, .35) + .5 * sen(t, .9)), (110, 1540)),
               ("caranguejo", caranguejo(150, 1780, .95), lambda t, h: dict(dx=150 * sen(t, .16) + 6 * sen(t, 4), dy=-abs(9 * sen(t, 4)), rot=5 * sen(t, 4)), (150, 1780)),
               ("escuro", f'<rect x="-100" y="900" width="1280" height="1020" fill="#111845"/>', lambda t, h: dict(alfa=.62 * h), None)])
def camadas_mar():
    return ([("ceu", grad("#0E1535", "#44669A").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"'), NADA, None)] + _noite(980)[1:] +
            [("estrelas_fixas", ceu_noite(5, 980), NADA, None),
             ("nuvens_a", nuvem(200, 700, 1.1, "#3C5388", "#2C4072") + nuvem(1040, 640, .7, "#3C5388", "#2C4072"), lambda t, h: dict(dx=(t * 30) % 1400 - 200), None),
             ("nuvens_b", nuvem(700, 860, .9, "#48629A", "#33497F"), lambda t, h: dict(dx=(t * -18) % 1300 - 700), None),
             ("terra", '<path d="M-120 1084 Q60 1040 150 1058 Q230 1010 330 1060 Q400 1050 460 1084 Z" fill="#182A4C"/>', NADA, None)]
            + _mar(1080, "#174A70", "#0A2C4A", "#4C8DB4", 760) + [("brilho", _brilho_mar("#F6F0CF", 1094), lambda t, h: dict(dx=16 * sen(t, .8), alfa=.55 + .45 * sen(t, 1.2)), None)])
def camadas_fundo_mar():
    r = R(55); alga = lambda x, e: "".join(f'<path transform="translate({x+k*26} 1900) scale({e})" d="M0 0 Q-50 -120 0 -240 Q50 -360 0 -500 Q10 -350 34 -240 Q-6 -120 30 0 Z" fill="{c}" stroke="{INK}" stroke-width="6"/>' for k, c in enumerate(["#1E6B52", "#2A8463", "#1A5B47"]))
    feixe = "".join(f'<path d="M{x} -20 L{x+90} -20 L{x+260} 1500 L{x-60} 1500 Z" fill="#DDF6FF" opacity=".10"/>' for x in (60, 330, 620, 860))
    peixe = lambda x, y, e, c: f'<g transform="translate({x} {y}) scale({e})">' + forma("M-60 0 Q-20 -44 40 -10 L76 -34 V34 L40 10 Q-20 44 -60 0 Z", c, linha("M-10 -18 q12 18 0 36 M12 -14 q12 14 0 28", 4, "#fff") + f'<circle cx="-36" cy="-4" r="6" fill="{INK}"/>', 5) + '</g>'
    return [("agua", grad("#2B7FA8", "#07223E").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"'), NADA, None),
            ("luz", feixe, lambda t, h: dict(dx=60 * sen(t, .15), alfa=.7 + .3 * sen(t, .4)), None),
            ("morros", '<path d="M-120 1700 Q100 1480 300 1640 Q480 1420 720 1620 Q900 1500 1200 1660 V1960 H-120 Z" fill="#0C3352"/>', NADA, None),
            ("cardume_a", peixe(300, 900, .7, "#E58A3A") + peixe(420, 960, .55, "#E58A3A") + peixe(390, 850, .5, "#E3B23C"), lambda t, h: dict(dx=1100 - (t * 210) % 1900, dy=26 * sen(t, .7)), None),
            ("areia", forma("M-120 1800 Q300 1720 620 1780 Q900 1820 1210 1750 V1960 H-120 Z", "#8E8A6A", bolas(120, 56, -80, 1160, 1800, 1910, (2, 5), "#6E6A50")) + bau(860, 1850, .8) + pedra(260, 1850, .8, "#5F6E74", "#47555C"), NADA, None),
            ("alga_a", alga(60, 1), lambda t, h: dict(rot=5 * sen(t, .3)), (90, 1900)), ("alga_b", alga(960, .8), lambda t, h: dict(rot=-6 * sen(t, .27, .2)), (990, 1900)),
            ("bolhas_a", "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(6,20)}" fill="#fff" fill-opacity=".12" stroke="#CFEAF6" stroke-width="4"/>' for _ in range(22)), lambda t, h: dict(dy=-(t * 260) % 1920 - 1920, dx=14 * sen(t, .6)), None),
            ("bolhas_b", "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(6,20)}" fill="#fff" fill-opacity=".12" stroke="#CFEAF6" stroke-width="4"/>' for _ in range(22)), lambda t, h: dict(dy=-(t * 260) % 1920, dx=14 * sen(t, .6)), None)]
def camadas_dentro_geladeira():
    """Câmera dentro da geladeira, olhando para fora: a comida fica na frente."""
    il = camadas_ilha(); nomes = {"ceu", "raios", "sol", "nuvens_a", "nuvens_b", "mar", "ondas_a", "ondas_b", "espuma_b", "areia"}
    return [c for c in il if c[0] in nomes]
def moldura_geladeira(cheia=True):
    pr = lambda y: f'<rect x="-20" y="{y}" width="1120" height="34" fill="#BFE0EA" stroke="{INK}" stroke-width="8"/><path d="M0 {y+10} H1080" stroke="#fff" stroke-width="5"/>'
    c = (f'<path d="M-100 -100 H1180 V2020 H-100 Z M96 120 V1800 H984 V120 Z" fill="#FFF3C2" fill-rule="evenodd"/><path d="M96 120 H984 V1800 H96 Z" fill="none" stroke="{INK}" stroke-width="12"/><path d="M-100 -100 L96 120 V1800 L-100 2020 Z" fill="#E9D79A"/><path d="M1180 -100 L984 120 V1800 L1180 2020 Z" fill="#E9D79A"/>'
         + linha("M-100 -100 L96 120 M1180 -100 L984 120 M-100 2020 L96 1800 M1180 2020 L984 1800", 10) + f'<rect x="380" y="30" width="320" height="56" rx="26" fill="#FFE27A" stroke="{INK}" stroke-width="9"/>' + "".join(f'<path d="M{x} 124 v{l}" stroke="#D9F1F7" stroke-width="14" stroke-linecap="round"/>' for x, l in [(150, 40), (210, 70), (820, 60), (900, 36)]) + pr(1560))
    if cheia: c += coxinha(150, 1470, 1.7, -4) + coxinha(330, 1476, 1.6, 5) + coxinha(910, 1470, 1.7, 4) + f'<g transform="translate(740 1560) scale(1.9)"><path d="M-20 0 V-74 L-10 -92 H10 L20 -74 V0 Z" {st("#fff", 4)}/><rect x="-18" y="-56" width="36" height="30" fill="#3F6FA8"/></g>' + coxinha(180, 1790, 1.5, 6) + "".join(f'<circle cx="{x}" cy="1816" r="62" {st(k)}/><path d="M{x-28} 1790 q14 -22 36 -18" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, k in [(470, "#C9403A"), (600, "#C9403A"), (730, "#E58A3A")]) + coxinha(900, 1800, 1.4, -8)
    else: c += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#D98A33" stroke="{INK}" stroke-width="4"/>' for x, y in [(200, 1550), (260, 1554), (540, 1550), (860, 1552), (420, 1860), (700, 1870)]) + f'<path d="M96 120 L240 260 M96 200 L190 290 M96 120 Q230 150 260 280 M96 170 Q180 190 200 300" stroke="#A9A3AD" stroke-width="5" fill="none"/>'
    return c

def pao(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + forma("M-70 0 Q-92 -20 -78 -46 Q-40 -84 0 -80 Q44 -84 80 -46 Q94 -18 70 0 Z", "#D98F3E", '<path d="M10 -90 Q70 -50 60 10 H110 V-100 Z" fill="#B56F28"/>') + linha("M-46 -52 q16 8 18 30 M-8 -66 q16 10 16 34 M32 -58 q14 8 14 28", 8, "#F6CC80") + '</g>'
def zumbi(x, y, s=1, roupa="#6D5A86", avental=False):
    """Zumbi bobo, de desenho: verde, olheiras e um olho maior que o outro."""
    return (f'<g transform="translate({x} {y}) scale({s})">' + forma("M-86 0 Q-104 -190 -60 -240 L60 -240 Q104 -190 86 0 Z", roupa, linha("M-60 -40 l20 -16 l8 22 M30 -90 l24 14", 5, INK))
            + (forma("M-52 -210 H52 L68 0 H-68 Z", "#F4F1EA", linha("M-34 -96 H34 M-20 -210 q20 30 40 0", 6, INK)) if avental else "")
            + forma("M-70 -218 L-160 -250 L-170 -214 L-74 -176 Z", "#8FBF6A") + forma("M70 -218 L162 -262 L176 -226 L76 -176 Z", "#8FBF6A")
            + forma("M-78 -330 Q-78 -420 0 -420 Q82 -420 78 -330 Q76 -240 0 -234 Q-76 -240 -78 -330 Z", "#9CCB72", '<path d="M24 -430 Q90 -360 40 -230 H100 V-430 Z" fill="#7FAE5A"/>')
            + linha("M-40 -418 q-6 -26 -24 -30 M0 -420 q4 -30 22 -34 M30 -414 q18 -22 36 -18", 7, INK)
            + f'<circle cx="-30" cy="-344" r="26" {st("#F4F1C8", 6)}/><circle cx="34" cy="-340" r="17" {st("#F4F1C8", 6)}/><circle cx="-26" cy="-340" r="7" fill="{INK}"/><circle cx="32" cy="-338" r="5" fill="{INK}"/>'
            + forma("M-44 -286 Q0 -262 46 -290 Q30 -240 -4 -246 Q-36 -250 -44 -286 Z", "#3B2334") + '<path d="M-22 -276 l8 16 l10 -14 M14 -272 l8 14 l10 -18" fill="#F4F1C8"/>'
            + (forma("M-70 -404 Q-110 -470 -46 -474 Q-34 -520 4 -500 Q50 -522 56 -474 Q112 -466 70 -404 Z", "#FFFFFF") if avental else "") + '</g>')

def camadas_padaria():
    parede = (f'<rect x="-100" width="1280" height="{H}" fill="#E8C99A"/>' + "".join(f'<rect x="{x}" y="0" width="60" height="1560" fill="#E0BB86"/>' for x in range(-100, 1200, 150)))
    rua = '<rect x="150" y="300" width="780" height="620" fill="#2A2350"/>' + bolas(30, 61, 160, 920, 310, 560, (2, 4), "#DCE6FF") + lua(780, 420, 56) + '<path d="M150 760 V640 h120 V560 h130 V690 h150 V600 h110 V720 h130 V650 h140 V920 H150 Z" fill="#191532"/>'
    moldura = (forma("M130 280 H950 V300 H150 V920 H930 V300 H950 V940 H130 Z", "#8A4F2C") + linha("M540 300 V920 M150 600 H930", 22, "#8A4F2C")
               + forma("M-100 940 H1180 V1000 H-100 Z", "#A9673A") + "".join(f'<path d="M{x} 210 q54 90 108 0 Z" fill="{"#C9403A" if (x // 108) % 2 else "#F4EBD8"}" stroke="{INK}" stroke-width="6"/>' for x in range(-108, 1188, 108)))
    prat = lambda x, y: forma(f"M{x} {y} H{x+290} V{y+22} H{x} Z", "#8A4F2C") + "".join(pao(x + 55 + k * 90, y, .55) for k in range(3))
    balcao = (forma("M-100 1330 H1180 V1960 H-100 Z", "#9C5B33", "".join(linha(f"M{x} 1350 V1960", 5, "#7A4224") for x in range(-40, 1180, 160))) + forma("M-100 1300 H1180 V1352 H-100 Z", "#E9D9B8"))
    forno = (forma("M760 1000 H1110 V1300 H760 Z", METAL, f'<path d="M1030 990 H1130 V1320 H1030 Z" fill="{METAL_S}"/>') + forma("M800 1070 H1030 V1240 H800 Z", "#3B1C14") + linha("M810 1040 H1020", 14, INK))
    balcao += (forma("M-100 1580 H1180 V1960 H-100 Z", "#D9B98C") + "".join(f'<path d="M{x + (k % 2) * 100} {1584 + k * 76} h100 v76 h-100 Z" fill="#B9553F"/>' for k in range(5) for x in range(-100, 1180, 200)) + linha("M-100 1580 H1180", 10, INK)
               + forma("M400 1400 H780 V1500 H400 Z", "#F4EBD8", linha("M430 1430 H750 M460 1466 H720", 9, "#C9403A")) + bolas(60, 63, -80, 1160, 1600, 1900, (2, 4), "#FFF4DC", .8))
    cesta = forma("M40 1300 L70 1200 H330 L360 1300 Z", "#B9813F", linha("M90 1220 l30 80 M150 1215 l30 85 M220 1215 l30 85 M290 1220 l20 80", 5, "#8A5A24")) + "".join(pao(x, y, .8) for x, y in [(130, 1210), (260, 1205), (195, 1180)])
    return ([("parede", parede, NADA, None), ("rua", rua, NADA, None),
             ("zumbi_a", zumbi(0, 930, .95), lambda t, h: dict(dx=(t * 62) % 1000 + 20, dy=-abs(14 * sen(t, 1.1)), rot=4 * sen(t, .55)), (0, 930)),
             ("zumbi_b", zumbi(1080, 950, 1.15, "#4E7A80"), lambda t, h: dict(dx=-((t * 44) % 960), dy=-abs(12 * sen(t, .9, .4)), rot=-4 * sen(t, .45)), (1080, 950)),
             ("moldura", moldura + prat(-60, 1120) + prat(330, 1120), NADA, None),
             ("lampada", linha("M540 -40 V190", 8, INK) + halo(540, 250, 300, "#FFE9A8", .75) + forma("M470 230 Q540 150 610 230 Z", "#3E6E5A") + '<circle cx="540" cy="246" r="30" fill="#FFF3B8"/>', lambda t, h: dict(rot=6 * sen(t, .4)), (540, -40)),
             ("forno", forno, lambda t, h: dict(dx=2.5 * sen(t, 7)), None),
             ("brasa", halo(915, 1155, 190, "#FF8A3C", .95) + forma("M820 1220 Q850 1130 880 1190 Q900 1100 940 1180 Q970 1130 1010 1220 Z", "#FFA23C"), lambda t, h: dict(alfa=.7 + .3 * sen(t, 2.3)), None),
             ("vapor_a", nuvem(890, 960, .3, "#F4F1EA", "#D8D2C6"), lambda t, h: dict(dx=40 * (t * .4 % 1), dy=-260 * (t * .4 % 1), alfa=.8 * math.sin(math.pi * (t * .4 % 1))), None),
             ("vapor_b", nuvem(940, 960, .24, "#F4F1EA", "#D8D2C6"), lambda t, h: dict(dx=-50 * ((t * .4 + .5) % 1), dy=-280 * ((t * .4 + .5) % 1), alfa=.8 * math.sin(math.pi * ((t * .4 + .5) % 1))), None),
             ("balcao", balcao + cesta, NADA, None),
             ("alerta", '<rect x="-100" width="1280" height="1920" fill="#C9201F"/>', lambda t, h: dict(alfa=.28 * h * max(0, sen(t, 1.6))), None)])

CAMADAS = {"padaria": camadas_padaria, "ilha": camadas_ilha, "mar_noite": camadas_mar, "fundo_mar": camadas_fundo_mar, "dentro_geladeira": camadas_dentro_geladeira}

def tubarao():
    """Olhando para a direita, boca aberta."""
    corpo = "M-330 -60 Q-200 -200 60 -190 Q230 -180 330 -110 L250 -70 L330 -10 Q200 60 20 50 Q-190 40 -330 -60 Z"
    return (forma("M-300 -70 L-440 -190 Q-400 -70 -430 50 Z", "#5E7486", '<path d="M-460 -60 H-280 V70 H-460 Z" fill="#46596A"/>') + forma("M-60 -170 Q-20 -300 90 -330 Q60 -240 90 -180 Z", "#5E7486", '<path d="M30 -340 H110 V-160 H50 Z" fill="#46596A"/>')
            + forma(corpo, "#6E879A", '<path d="M-340 -40 Q-100 0 60 -10 Q200 -20 340 -60 V80 H-340 Z" fill="#E6EDF0"/><path d="M-260 -110 Q-80 -186 100 -174" fill="none" stroke="#9CB4C4" stroke-width="12" stroke-linecap="round"/>' + tracos(40, 101, -240, 180, -170, -60, "#55697A", 4, (10, 26)) + linha("M110 -110 q-16 40 0 84 M86 -108 q-16 40 0 80 M62 -106 q-16 38 0 76", 6, "#46596A"))
            + f'<path d="M330 -110 L170 -70 L330 -10 Q290 10 250 20 L150 -66 L270 -140 Z" fill="#7A1F2B" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' + "".join(f'<path d="M{x} {y} l12 {q*26} l14 {-q*20} Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' for x, y, q in [(214, -106, 1), (244, -118, 1), (274, -124, 1), (300, -120, 1), (210, -30, -1), (240, -12, -1), (268, 0, -1)])
            + f'<circle cx="196" cy="-140" r="19" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="202" cy="-138" r="8"/>' + linha("M172 -166 L218 -154", 9) + forma("M-20 20 Q-60 100 -130 120 Q-90 50 -100 20 Z", "#5E7486", "")), "-470 -350 830 490"
OBJETOS.update({"tubarao": tubarao, "moldura_cheia": lambda: (moldura_geladeira(), "0 0 1080 1920"), "moldura_vazia": lambda: (moldura_geladeira(False), "0 0 1080 1920")})
OBJETOS.update({"pao": lambda: (pao(0, -4), "-100 -100 200 100"), "zumbi": lambda: (zumbi(0, -4), "-190 -470 390 470"), "zumbi_padeiro": lambda: (zumbi(0, -4, 1, avental=True), "-190 -540 390 540"), "zumbi_b": lambda: (zumbi(0, -4, 1, "#4E7A80"), "-190 -470 390 470")})
for _n in ("padaria", "fundo_mar", "dentro_geladeira"): CENARIOS[_n] = lambda n=_n: "".join(c[1] for c in CAMADAS[n]())

def svg(ident):
    tipo, nome = ident.split(":")[:2]
    if tipo == "cenario": c, vb = CENARIOS[nome](), f"0 0 {W} {H}"
    else: c, vb = OBJETOS[nome]()
    _, _, w, h = vb.split()
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{c}</svg>'

# ================================================================== pré-história
def samambaia(x, y, s=1, c="#2F8046", d="#215F34"):
    g = ""
    for a, e in [(-75, .8), (-42, 1), (-10, 1.1), (24, 1), (58, .85)]:
        fo = "".join(f'<ellipse cx="{sx*22}" cy="{-k*30-30}" rx="{26-k*2.4:.0f}" ry="11" fill="{c}" stroke="{INK}" stroke-width="3" transform="rotate({sx*-28} {sx*22} {-k*30-30})"/>' for k in range(8) for sx in (-1, 1))
        g += f'<g transform="rotate({a}) scale({e})">' + linha("M0 0 V-270", 9, d) + fo + '</g>'
    return _g(x, y, s, g)
def pterodactilo(x, y, s=1):
    return _g(x, y, s, forma("M-120 -30 Q-60 -60 -20 -8 L0 -24 L20 -8 Q60 -60 120 -30 Q70 -24 56 6 Q38 -8 22 16 L0 8 L-22 16 Q-38 -8 -56 6 Q-70 -24 -120 -30 Z", "#8A5E7A", "", 5) + forma("M-8 -18 L14 -52 L56 -44 L18 -34 L8 -10 Z", "#8A5E7A", "", 4) + '<circle cx="14" cy="-40" r="3"/>')
def ovo(x=0, y=0, s=1, racha=False):
    casca = "M0 0 Q-120 0 -112 -112 Q-96 -270 0 -274 Q96 -270 112 -112 Q120 0 0 0 Z"
    r = linha("M-104 -150 L-60 -122 L-28 -164 L6 -124 L42 -168 L70 -130 L108 -152", 8) if racha else ""
    return _g(x, y, s, forma(casca, "#F4E7C8", '<path d="M30 -290 Q130 -130 50 20 H160 V-290 Z" fill="#D9C49A"/>' + "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{c*1.2:.0f}" fill="#7FA36A"/>' for a, b, c in [(-52, -200, 18), (40, -92, 24), (-70, -84, 13), (30, -222, 11), (78, -160, 10), (-14, -48, 15)]) + '<path d="M-78 -170 Q-66 -228 -26 -250" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>') + r)
def frigideira(x=0, y=0, s=1, omelete=True):
    om = ""
    if omelete:
        om = forma("M-170 -66 Q-190 -122 -100 -128 Q-60 -166 10 -138 Q90 -166 130 -122 Q200 -112 166 -66 Z", "#FFD23F", '<path d="M-180 -90 Q0 -60 180 -96 V-50 H-180 Z" fill="#E8A92A"/>' + bolas(14, 4, -130, 130, -126, -82, (6, 12), "#C9C0E0") + bolas(16, 5, -140, 140, -130, -80, (4, 7), "#4F9A4A") + '<path d="M-110 -112 q30 -20 70 -10" stroke="#FFF3B0" stroke-width="10" fill="none" stroke-linecap="round"/>', 5)
    return _g(x, y, s, om + forma("M-200 -70 H200 Q180 0 120 0 H-120 Q-180 0 -200 -70 Z", "#3B3844", '<path d="M40 -80 H220 V10 H40 Q130 -20 130 -80 Z" fill="#25222D"/>' + linha("M-170 -52 Q-150 -18 -104 -14", 8, "#7D788C")) + f'<rect x="-212" y="-82" width="424" height="20" rx="10" {st("#55515F", 5)}/><rect x="200" y="-86" width="170" height="28" rx="14" {st("#8A5E34", 5)}/>')
def cebola(x=0, y=0, s=1):
    return _g(x, y, s, forma("M0 0 Q-74 -4 -70 -56 Q-60 -108 -8 -118 L0 -150 L10 -118 Q62 -108 70 -56 Q74 -4 0 0 Z", "#B05C93", linha("M-4 -116 Q-52 -70 -30 -4 M0 -116 V-2 M6 -116 Q52 -70 30 -4", 5, "#E0A5C8") + '<path d="M-48 -62 q6 -26 26 -36" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>', 5) + linha("M-18 0 l-8 14 M0 0 v16 M18 0 l8 14", 4, "#E8DCC0"))
def dino(x=0, y=0, s=1, bravo=True):
    """A mãe do ovo, olhando para a esquerda."""
    v, e, c = "#5E9A52", "#3F7240", "#C9DC8A"
    rabo = forma("M150 -330 Q360 -330 470 -520 Q430 -230 180 -170 Z", v, '<path d="M150 -220 Q340 -240 470 -520 L480 -160 H150 Z" fill="#3F7240"/>')
    perna = lambda dx, cor: forma(f"M{dx} -300 Q{dx+130} -310 {dx+120} -190 L{dx+80} -100 L{dx+100} -20 H{dx-10} L{dx+2} -44 L{dx+34} -48 L{dx+22} -110 Q{dx-40} -200 {dx} -300 Z", cor, "") + "".join(f'<path d="M{dx-10+k*34} -20 l-16 22 l30 -6 Z" fill="#F6EFDC" stroke="{INK}" stroke-width="4"/>' for k in range(3))
    corpo = forma("M-190 -450 Q-120 -560 40 -470 Q200 -420 210 -270 Q190 -140 40 -150 Q-110 -160 -150 -290 Z", v, f'<path d="M-200 -350 Q-80 -150 120 -170 Q0 -100 -180 -200 Z" fill="{c}"/>' + bolas(22, 8, -60, 180, -440, -260, (9, 22), e) + linha("M-150 -290 q50 20 70 60 M-130 -250 q40 14 56 46", 5, "#8FAE5A"))
    cabeca = forma("M-150 -440 Q-190 -560 -170 -640 Q-150 -720 -60 -716 Q10 -708 6 -640 Q0 -590 -40 -580 L-20 -470 Q-70 -400 -150 -440 Z", v, f'<path d="M-200 -520 Q-100 -470 -60 -410 L-200 -400 Z" fill="{c}"/>')
    foc = forma("M-140 -690 Q-260 -700 -350 -640 Q-372 -608 -340 -594 L-150 -590 Z", v, bolas(6, 9, -330, -170, -670, -620, (5, 10), e) + '<ellipse cx="-336" cy="-630" rx="9" ry="6"/>')
    boca = forma("M-340 -594 L-150 -590 L-110 -540 Q-200 -500 -300 -522 Z", "#8A2F3A", '<ellipse cx="-200" cy="-526" rx="60" ry="18" fill="#D9606A"/>')
    dentes = "".join(f'<path d="M{a} -592 l13 26 l13 -26 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' for a in range(-332, -160, 30)) + "".join(f'<path d="M{a} -521 l11 -22 l11 22 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' for a in range(-290, -170, 32))
    olho = f'<circle cx="-112" cy="-646" r="30" {st("#FFF3B0", 5)}/><ellipse cx="-118" cy="-642" rx="8" ry="15" fill="{INK}"/>' + (linha("M-156 -700 L-82 -668", 15) if bravo else "")
    crista = "".join(forma(f"M{a} {b} l26 -46 l20 52 Z", "#E8913A", "", 5) for a, b in [(-60, -710), (-20, -660), (-6, -540), (52, -470), (112, -436), (164, -380)])
    braco = linha("M-120 -360 q-60 20 -66 70", 30) + linha("M-120 -360 q-60 20 -66 70", 18, v) + linha("M-186 -290 l-20 16 M-186 -290 l2 26", 7)
    return _g(x, y, s, rabo + perna(70, e) + crista + corpo + cabeca + boca + foc + dentes + olho + perna(-90, v) + braco)

def camadas_prehistoria():
    q = R(31)
    serra = '<path d="M-120 1180 Q60 940 220 1090 Q380 900 560 1100 Q760 920 920 1080 Q1060 960 1210 1100 V1500 H-120 Z" fill="#5C8F86"/>'
    mata = '<path d="M-120 1330 ' + "".join(f"q{37} {-q.randint(50,130)} {74} 0 " for _ in range(18)) + 'V1600 H-120 Z" fill="#2F6B4C"/>' + bolas(70, 32, -80, 1160, 1320, 1480, (12, 30), "#3E8259", .8)
    chao = forma("M-120 1470 Q400 1400 1210 1480 V1960 H-120 Z", "#A9804E", '<path d="M-120 1800 Q500 1700 1210 1800 V1960 H-120 Z" fill="#8A6438"/>' + bolas(150, 33, -80, 1160, 1490, 1900, (3, 9), "#7E5A32", .6) + tracos(50, 34, -80, 1100, 1500, 1890, "#C9A26A", 5, (20, 70), .8)
                 + varios(30, 35, lambda r: capim(r.choice([r.randint(-20, 260), r.randint(820, 1100)]), r.randint(1500, 1890), r.uniform(.6, 1.2))))
    return [("ceu", grad("#F29A5A", "#FFE3A8").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"'), NADA, None),
            ("sol", halo(260, 420, 420, "#FFF6C8", .9) + '<circle cx="260" cy="420" r="112" fill="#FFE27A"/>', NADA, None),
            ("nuvens", nuvem(230, 640, .9, "#FFF0D8", "#F6CFA0") + nuvem(900, 380, 1.1, "#FFF0D8", "#F6CFA0"), lambda t, h: dict(dx=(t * 22) % 1400 - 300), None),
            ("ptero", pterodactilo(300, 560, 1.1) + pterodactilo(520, 700, .7), lambda t, h: dict(dx=t * 70 % 1600 - 500, dy=28 * sen(t, .7)), None),
            ("serra", serra, NADA, None),
            ("vulcao", vulcao(760, 1140, .9, False), NADA, None),
            ("fumaca", nuvem(770, 800, .55, "#8A7A80", "#6A5A66"), lambda t, h: dict(dx=60 * ((t * .35) % 1), dy=-190 * ((t * .35) % 1), alfa=math.sin(math.pi * ((t * .35) % 1))), None),
            ("mata", mata, NADA, None),
            ("palmas", palmeira(70, 1500, .85) + palmeira(1010, 1480, .72), lambda t, h: dict(rot=1.2 * sen(t, .4)), (540, 1500)),
            ("chao", chao + pedra(930, 1540, .9, "#8E7C74", "#6B5A56") + pedra(120, 1520, .6, "#8E7C74", "#6B5A56") + osso(820, 1800, 1.2, 18) + osso(260, 1850, .9, -30), NADA, None),
            ("samambaia_e", samambaia(40, 1640, 1.15), lambda t, h: dict(rot=3 * sen(t, .5)), (40, 1640)),
            ("samambaia_d", samambaia(1050, 1620, 1.0, "#46A85C", "#2C7A41"), lambda t, h: dict(rot=3 * sen(t, .5, .4)), (1050, 1620))]
CAMADAS["prehistoria"] = camadas_prehistoria
CENARIOS["prehistoria"] = lambda: "".join(c[1] for c in camadas_prehistoria())
OBJETOS.update({"ovo": lambda: (ovo(0, -5), "-130 -285 260 290"), "ovo_rachado": lambda: (ovo(0, -5, 1, True), "-130 -285 260 290"), "frigideira": lambda: (frigideira(0, -5), "-380 -180 760 190"),
                "frigideira_vazia": lambda: (frigideira(0, -5, 1, False), "-380 -180 760 190"), "cebola": lambda: (cebola(0, -16), "-80 -175 160 180"), "dino": lambda: (dino(0, -6), "-500 -780 1000 790")})

# ------------------------------------------------------------------ casa assombrada (episódio 4)
def fantasma(x=0, y=0, s=1, faca=False):
    """Fantasma cozinheiro: lençol, chapéu de chef e colher de pau; com 'faca', sorriso maldoso."""
    corpo = forma("M-190 0 Q-214 -250 -150 -390 Q-90 -500 0 -500 Q96 -500 152 -390 Q214 -250 190 0 Q150 -52 110 -8 Q70 -60 30 -12 Q-10 -62 -52 -12 Q-92 -60 -130 -8 Q-160 -48 -190 0 Z", "#EAF6F4",
                  '<path d="M60 -520 Q190 -360 130 40 H240 V-520 Z" fill="#C2DEDD"/>' + linha("M-120 -250 q-20 90 -8 170 M-30 -190 q10 80 -6 140", 7, "#C2DEDD"))
    olhos = "".join(f'<ellipse cx="{a}" cy="-350" rx="30" ry="42" fill="{INK}"/><circle cx="{a-8}" cy="-366" r="10" fill="#fff"/>' for a in (-56, 56))
    if faca: olhos += linha("M-100 -420 L-24 -386 M100 -420 L24 -386", 16, INK)
    boca = (forma("M-92 -276 Q0 -190 92 -282 Q60 -160 -8 -168 Q-70 -176 -92 -276 Z", "#3B2334") + '<path d="M-60 -250 l14 28 l18 -20 l16 26 l18 -24 l18 20 l18 -30" fill="#fff"/>') if faca else forma("M-52 -278 Q0 -256 52 -278 Q40 -214 0 -212 Q-40 -214 -52 -278 Z", "#3B2334", '<ellipse cx="0" cy="-214" rx="28" ry="16" fill="#E8708A"/>')
    chapeu = forma("M-84 -484 V-548 Q-160 -556 -134 -624 Q-110 -676 -52 -652 Q-30 -720 34 -690 Q90 -712 114 -652 Q170 -648 146 -590 Q136 -556 86 -550 V-484 Z", "#FFFFFF", linha("M-40 -548 v-40 M0 -548 v-54 M40 -548 v-40", 6, "#C9CDD6") + '<path d="M-90 -512 H90 V-482 H-90 Z" fill="#DDE2EA"/>')
    if faca: mao = forma("M208 -250 L236 -440 Q300 -400 280 -250 Z", METAL, '<path d="M250 -430 Q286 -380 268 -260" stroke="#fff" stroke-width="10" fill="none"/>') + f'<rect x="200" y="-258" width="86" height="34" rx="10" {st("#6B4324")}/>'
    else: mao = f'<path d="M206 -200 L270 -410" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><path d="M206 -200 L270 -410" stroke="#B9813F" stroke-width="20" stroke-linecap="round"/><ellipse cx="276" cy="-430" rx="34" ry="48" transform="rotate(18 276 -430)" {st("#B9813F")}/>'
    bracos = forma("M-160 -290 Q-264 -270 -272 -196 Q-220 -170 -150 -200 Z", "#EAF6F4") + mao + forma("M150 -290 Q236 -270 244 -212 Q206 -168 150 -196 Z", "#EAF6F4")
    return f'<g transform="translate({x} {y}) scale({s})">' + halo(0, -300, 340, "#BFFFF0", .35) + corpo + bracos + olhos + boca + chapeu + '</g>'

def panelao(x=0, y=0, s=1):
    fogo = "".join(forma(f"M{a-30} 0 Q{a-40} -44 {a} -84 Q{a+38} -40 {a+28} 0 Z", "#FF8A3C", f'<path d="M{a-12} 0 Q{a-14} -24 {a+2} -44 Q{a+18} -22 {a+12} 0 Z" fill="#FFE27A"/>', 5) for a in (-110, -38, 38, 110))
    caldo = f'<ellipse cx="0" cy="-330" rx="186" ry="38" {st("#4A2A1C")}/>' + bolas(16, 81, -140, 140, -348, -316, (8, 18), "#6E3F28") + bolas(7, 82, -130, 130, -346, -318, (9, 14), "#C9503A")
    pote = forma("M-190 -330 Q-226 -60 -90 -52 H90 Q226 -60 190 -330 Q0 -270 -190 -330 Z", "#4A4654", '<path d="M70 -340 Q200 -200 60 -40 H260 V-340 Z" fill="#332F3D"/><path d="M-150 -270 Q-170 -170 -116 -100" stroke="#fff" stroke-width="14" fill="none" opacity=".3" stroke-linecap="round"/>')
    alcas = "".join(f'<circle cx="{a}" cy="-270" r="30" fill="none" stroke="{INK}" stroke-width="18"/>' for a in (-208, 208))
    vapor = linha("M-90 -380 q-30 -40 0 -80 q30 -40 0 -80 M20 -390 q-30 -44 0 -88 q30 -44 0 -80 M112 -380 q-24 -36 0 -70 q26 -36 0 -64", 14, "#F4F1EA", 'opacity=".6"')
    return f'<g transform="translate({x} {y}) scale({s})">' + alcas + caldo + pote + fogo + vapor + '</g>'

def pudim(x=0, y=0, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-8" rx="176" ry="30" {st("#FFFFFF")}/>' + forma("M-130 -16 L-96 -150 Q0 -186 96 -150 L130 -16 Q0 24 -130 -16 Z", "#F2B64A", '<path d="M50 -190 L140 20 H170 V-190 Z" fill="#D9922E"/>')
            + forma("M-96 -150 Q0 -190 96 -150 L104 -118 Q84 -92 70 -120 Q56 -74 34 -116 Q10 -96 -8 -120 Q-30 -70 -52 -118 Q-76 -96 -104 -118 Z", "#8A3E1C") + f'<ellipse cx="0" cy="-152" rx="34" ry="10" fill="#5A2610"/></g>')

def porta(x=0, y=0, s=1, aberta=True):
    batente = forma("M-230 0 V-740 H230 V0 H190 V-700 H-190 V0 Z", "#5A3A22")
    if aberta:
        dentro = f'<rect x="-190" y="-700" width="380" height="700" fill="#1C2A55"/>' + lua(70, -560, 60) + bolas(22, 83, -180, 180, -690, -360, (3, 6), "#fff") + '<path d="M-190 -170 Q-60 -250 40 -180 Q120 -230 190 -190 V0 H-190 Z" fill="#12301F"/>'
        folha = forma("M-190 -700 L-300 -660 V46 L-190 0 Z", "#8A5A32", linha("M-270 -600 V-380 M-270 -310 V-60", 8, "#5A3A22"))
        return f'<g transform="translate({x} {y}) scale({s})">' + dentro + batente + folha + '</g>'
    folha = f'<rect x="-190" y="-700" width="380" height="700" {st("#8A5A32")}/>' + "".join(f'<rect x="{a}" y="{b}" width="132" height="270" rx="10" fill="#7A4A28" stroke="{INK}" stroke-width="6"/>' for a in (-154, 22) for b in (-660, -340)) + f'<circle cx="140" cy="-360" r="24" {st("#E3B23C")}/>'
    return f'<g transform="translate({x} {y}) scale({s})">' + folha + batente + '</g>'

def janelinha():
    """Parede com uma janela pequena: fica na frente do Pedrão, para ele ficar entalado."""
    buraco = "M340 800 H740 V1240 H340 Z"
    tij = "".join(f'<rect x="{x + (y // 90 % 2) * 90 - 90}" y="{y}" width="172" height="80" rx="8" fill="#6E3F55" stroke="{INK}" stroke-width="5"/>' for y in range(0, 1920, 90) for x in range(0, 1270, 180))
    cid = uid() if callable(uid) else "janela"
    return (f'<defs><clipPath id="{cid}"><path clip-rule="evenodd" d="M-100 0 H1180 V1920 H-100 Z {buraco}"/></clipPath></defs><g clip-path="url(#{cid})"><rect x="-100" width="1280" height="1920" fill="#4A2A3C"/>{tij}</g>'
            + forma("M310 770 H770 V1270 H310 Z M340 800 V1240 H740 V800 Z", "#8A5A32").replace('<path ', '<path fill-rule="evenodd" ', 1) + forma("M280 1240 H800 V1292 H280 Z", "#A9713F"))

def camadas_casa_assombrada():
    q = R(91)
    parede = f'<rect x="-100" width="1280" height="{H}" fill="#4B3868"/>' + "".join(f'<rect x="{x}" y="0" width="54" height="1500" fill="#43325E"/>' for x in range(-100, 1200, 130)) + linha("M150 80 l30 90 l-24 70 l40 100 M920 900 l-30 70 l26 60", 6, "#2C2140")
    jan = (f'<rect x="90" y="330" width="380" height="420" fill="#141E44"/>' + lua(350, 440, 70) + bolas(24, 92, 100, 460, 340, 700, (2, 4), "#fff") + '<path d="M90 690 Q200 620 300 690 Q380 640 470 690 V750 H90 Z" fill="#0D2418"/>'
           + forma("M70 310 H490 V770 H70 Z M90 330 V750 H470 V330 Z", "#6B4A34").replace('<path ', '<path fill-rule="evenodd" ', 1) + linha("M280 330 V750 M90 540 H470", 16, "#6B4A34"))
    cort = forma("M60 290 H200 Q190 520 100 640 Q80 700 96 790 L66 760 L40 800 Z", "#7E2E45") + forma("M500 290 H360 Q370 520 460 640 Q480 700 464 790 L494 760 L520 800 Z", "#7E2E45") + f'<rect x="30" y="276" width="500" height="22" rx="11" {st("#5A3A22", 5)}/>'
    teia = "".join(linha(f"M1180 0 L{a} {b}", 4, "#C9C4DA", 'opacity=".7"') for a, b in [(760, 0), (820, 190), (960, 330), (1080, 420)]) + "".join(linha(f"M{1080-r} 0 Q{1100-r*.72} {r*.62} 1080 {r}", 3, "#C9C4DA", 'opacity=".7"') for r in (90, 180, 280))
    aranha = linha("M900 -60 V300", 3, "#C9C4DA") + f'<circle cx="900" cy="322" r="26" fill="{INK}"/><circle cx="891" cy="316" r="6" fill="#fff"/><circle cx="910" cy="316" r="6" fill="#fff"/>' + linha("M878 312 l-30 -18 M878 326 l-34 4 M880 338 l-26 22 M922 312 l30 -18 M922 326 l34 4 M920 338 l26 22", 6)
    arm = forma("M590 420 H1010 V700 H590 Z", "#3F5A52") + "".join(f'<rect x="{a}" y="444" width="180" height="232" rx="8" fill="#4F6E64" stroke="{INK}" stroke-width="5"/>' for a in (608, 812)) + f'<circle cx="772" cy="560" r="11" {st("#E3B23C", 4)}/><circle cx="828" cy="560" r="11" {st("#E3B23C", 4)}/>' + linha("M600 716 H1000", 14, "#8C96A5")
    pan = lambda a, c, e: f'<g transform="translate({a} 722) scale({e})"><path d="M0 0 V76" stroke="{INK}" stroke-width="14"/><circle cy="126" r="58" {st(c)}/><circle cy="126" r="40" fill="none" stroke="#fff" stroke-width="5" opacity=".3"/></g>'
    vela = lambda a, b: f'<rect x="{a-18}" y="{b}" width="36" height="90" rx="6" {st("#F1E7D0", 5)}/>'
    chama = lambda a, b: halo(a, b - 30, 190, "#FFB85C", .55) + forma(f"M{a-16} {b-8} Q{a-22} {b-40} {a} {b-72} Q{a+22} {b-38} {a+16} {b-8} Q{a} {b+4} {a-16} {b-8} Z", "#FFC23C", "", 4)
    balc = forma("M-100 1130 H470 V1180 H-100 Z", "#8C96A5") + forma("M-100 1180 H450 V1500 H-100 Z", "#3F5A52", "".join(f'<rect x="{a}" y="1210" width="200" height="270" rx="8" fill="#4F6E64" stroke="{INK}" stroke-width="5"/>' for a in (-60, 190))) + vela(70, 1040) + vela(400, 1056)
    piso = (forma("M-100 1500 H1180 V1960 H-100 Z", "#7A5234", "".join(linha(f"M-100 {y} H1180", 6, "#4F3220") for y in range(1580, 1920, 80)) + "".join(linha(f"M{q.randint(-60,1100)} {y} v80", 5, "#4F3220") for y in range(1500, 1920, 80) for _ in range(3)) + tracos(50, 93, -80, 1100, 1510, 1900, "#96693F", 4, (30, 90), .8))
            + osso(880, 1830, 1.1, -18))
    olhos = "".join(f'<ellipse cx="{a}" cy="{b}" rx="13" ry="18" fill="#FFF27A"/><ellipse cx="{a+40}" cy="{b}" rx="13" ry="18" fill="#FFF27A"/>' for a, b in [(520, 360), (990, 1010), (30, 940)])
    return [("parede", parede, NADA, None), ("janela", jan, NADA, None),
            ("relampago", '<path d="M180 340 L140 470 L200 470 L150 620" fill="none" stroke="#FFF7C2" stroke-width="12"/><rect x="90" y="330" width="380" height="420" fill="#DCE6FF" opacity=".45"/>', lambda t, h: dict(alfa=1 if (t % 4.3) < .12 or .22 < (t % 4.3) < .3 else 0), None),
            ("cortina", cort, lambda t, h: dict(dx=7 * sen(t, .45)), None), ("armario", arm, NADA, None),
            ("pan_a", pan(660, "#4A4654", 1), lambda t, h: dict(rot=9 * sen(t, .6)), (660, 722)), ("pan_b", pan(800, "#A8453C", .85), lambda t, h: dict(rot=11 * sen(t, .7, .3)), (800, 722)), ("pan_c", pan(940, "#9A6A36", .75), lambda t, h: dict(rot=13 * sen(t, .8, .6)), (940, 722)),
            ("teia", teia, NADA, None), ("aranha", aranha, lambda t, h: dict(dy=80 * sen(t, .22)), None),
            ("olhos", olhos, lambda t, h: dict(alfa=1 if (t % 3.1) > .3 else 0), None),
            ("piso", piso, NADA, None), ("balcao", balc, NADA, None),
            ("chamas", chama(70, 1036) + chama(400, 1052), lambda t, h: dict(alfa=.82 + .18 * sen(t, 3.1) * sen(t, 1.7)), None),
            ("nevoa", "".join(f'<ellipse cx="{a}" cy="{b}" rx="330" ry="52" fill="#CFE8E4" opacity=".16"/>' for a, b in [(120, 1780), (600, 1850), (1040, 1760)]), lambda t, h: dict(dx=80 * sen(t, .13)), None),
            ("perigo", '<rect x="-100" width="1280" height="1920" fill="#7A0F2A"/>', lambda t, h: dict(alfa=.32 * h), None)]
CAMADAS["casa_assombrada"] = camadas_casa_assombrada
CENARIOS["casa_assombrada"] = lambda: "".join(c[1] for c in camadas_casa_assombrada())
OBJETOS.update({"fantasma": lambda: (fantasma(0, -6), "-340 -720 680 730"), "fantasma_faca": lambda: (fantasma(0, -6, 1, True), "-340 -720 680 730"), "panelao": lambda: (panelao(0, -5), "-260 -600 520 610"),
                "pudim": lambda: (pudim(0, -8), "-190 -200 380 224"), "porta_aberta": lambda: (porta(0, -52), "-310 -800 620 810"), "porta_fechada": lambda: (porta(0, -6, 1, False), "-240 -760 480 770"),
                "janelinha": lambda: (janelinha(), "0 0 1080 1920")})

# ------------------------------------------------------------------ Antártida (episódio 5)
def pinguim(x=0, y=0, s=1, casaco=False):
    pes = "".join(f'<ellipse cx="{a}" cy="-6" rx="52" ry="18" {st("#F0A030", 5)}/>' for a in (-56, 56))
    corpo = forma("M-130 -10 Q-176 -250 -96 -370 Q-52 -436 0 -436 Q60 -436 100 -370 Q176 -250 130 -10 Q0 26 -130 -10 Z", "#2A3148", '<path d="M50 -460 Q170 -260 90 30 H200 V-460 Z" fill="#1C2236"/>') + forma("M-86 -16 Q-126 -210 -52 -268 Q0 -240 52 -268 Q126 -210 86 -16 Q0 4 -86 -16 Z", "#FFFFFF")
    asas = forma("M-124 -280 Q-230 -190 -196 -96 Q-150 -120 -118 -190 Z", "#2A3148") + forma("M124 -280 Q240 -250 252 -340 Q196 -344 112 -312 Z", "#2A3148")
    cara = "".join(f'<circle cx="{a}" cy="-348" r="30" {st("#fff", 5)}/><circle cx="{a+4}" cy="-344" r="13" fill="{INK}"/><circle cx="{a}" cy="-350" r="5" fill="#fff"/>' for a in (-40, 40)) + forma("M-34 -312 Q0 -330 34 -312 L0 -268 Z", "#F0A030", "", 5)
    gorro = forma("M-84 -398 Q-60 -486 0 -488 Q62 -486 84 -398 Z", "#D63E38") + f'<rect x="-92" y="-408" width="184" height="30" rx="14" {st("#fff", 5)}/><circle cy="-496" r="24" {st("#fff", 5)}/>'
    veste = (forma("M-140 -40 Q-160 -230 -90 -270 L-20 -240 L0 -200 L20 -240 L90 -270 Q160 -230 140 -40 Z", "#E8822A", linha("M0 -200 V-40 M-130 -130 H130", 7, "#A9561A")) + forma("M-96 -282 Q0 -214 96 -282 Q70 -236 0 -226 Q-70 -236 -96 -282 Z", "#F4EBD8")) if casaco else ""
    return f'<g transform="translate({x} {y}) scale({s})">' + pes + corpo + veste + asas + cara + gorro + '</g>'

def pote_sorvete(x=0, y=0, s=1):
    bola = lambda a, b, r, c: f'<circle cx="{a}" cy="{b}" r="{r}" {st(c)}/><path d="M{a-r*.55} {b-r*.25} q{r*.25} {-r*.45} {r*.7} {-r*.5}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">' + bola(-70, -250, 70, "#F59FB8") + bola(70, -250, 70, "#F6E3A6") + bola(0, -300, 82, "#8A5A3A") + f'<circle cx="6" cy="-392" r="22" {st("#D63E38", 5)}/>'
            + forma("M-160 -240 H160 L126 0 H-126 Z", "#6FB8E0", "".join(f'<path d="M{a} -260 L{a*.8+10} 20 H{a*.8+44} L{a+40} -260 Z" fill="#FFFFFF"/>' for a in (-130, -40, 50)) + '<path d="M70 -260 H190 V20 H50 Z" fill="#000" opacity=".12"/>') + f'<rect x="-172" y="-256" width="344" height="34" rx="16" {st("#FFFFFF")}/></g>')

def casaco(x=0, y=0, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + forma("M-90 -330 Q0 -370 90 -330 L190 -200 L134 -160 L100 -200 V0 H-100 V-200 L-134 -160 L-190 -200 Z", "#E8822A", '<path d="M30 -370 H210 V20 H60 Z" fill="#C4661C"/>' + linha("M0 -300 V0 M-100 -90 H-30 M30 -90 H100", 7, "#A9561A"))
            + forma("M-96 -334 Q0 -260 96 -334 Q70 -380 0 -384 Q-70 -380 -96 -334 Z", "#F4EBD8") + '</g>')

def barraca_sorvete(x=0, y=0, s=1):
    teto = "".join(forma(f"M{a} -520 h80 v70 q-40 46 -80 0 Z", "#D63E38" if k % 2 else "#FFFFFF", "", 5) for k, a in enumerate(range(-240, 240, 80)))
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<rect x="{a}" y="-470" width="20" height="470" {st("#8A5E34", 5)}/>' for a in (-224, 204)) + forma("M-230 -200 H230 V0 H-230 Z", "#6FB8E0", linha("M-230 -140 H230", 8, "#fff"))
            + f'<rect x="-250" y="-224" width="500" height="36" rx="10" {st("#F4EBD8")}/>' + teto + f'<rect x="-190" y="-150" width="380" height="100" rx="14" {st("#FFFFFF")}/><text x="0" y="-78" font-family="Anton, Impact, sans-serif" font-size="66" text-anchor="middle" fill="#D63E38">SORVETE GRÁTIS</text></g>')

def rachadura(x=0, y=0, s=1):
    q = R(12); pts = [(math.cos(a) * 380 * q.uniform(.93, 1.07), -120 + math.sin(a) * 105 * q.uniform(.93, 1.07)) for a in [i * math.pi / 18 for i in range(36)]]
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
    ramos = " ".join(f"M{a:.0f} {b:.0f} l{a*.16+q.uniform(-20,20):.0f} {(b+120)*.3+q.uniform(-10,10):.0f}" for a, b in pts[::4])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="none" stroke="#1F6C96" stroke-width="30" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#0C3352" stroke-width="12" stroke-linejoin="round"/>' + linha(ramos, 8, "#1F6C96") + '</g>'

def camadas_gelo():
    q = R(46)
    ceu = grad("#3D7FB4", "#E4F5FB").replace(f'<rect width="{W}"', '<rect x="-100" width="1280"')
    aurora = lambda y, c: f'<path d="M-160 {y} Q300 {y-170} 620 {y-30} T1240 {y-130} V{y-55} Q900 {y+30} 620 {y+40} T-160 {y+80} Z" fill="{c}" opacity=".35"/>'
    def mont(x, y, s): return (f'<g transform="translate({x} {y}) scale({s})">' + forma("M-160 0 L-96 -150 L-70 -140 L0 -330 L34 -256 L58 -268 L160 0 Z", "#8FB6D2", '<path d="M0 -340 L34 -200 L6 -120 L40 0 H180 V-340 Z" fill="#6D97B8"/><path d="M0 -340 L-60 -160 L-34 -186 L-16 -150 L4 -200 L22 -150 L40 -190 L62 -160 L80 -230 Z" fill="#F6FCFF"/>', 4) + '</g>')
    mar = f'<rect x="-100" y="1220" width="1280" height="180" fill="#2C7DA6"/>'
    chao = forma("M-120 1360 Q400 1300 1210 1350 V1960 H-120 Z", "#F4FBFF", '<path d="M-120 1800 Q520 1700 1210 1800 V1960 H-120 Z" fill="#CFE5F2"/>' + bolas(90, 47, -80, 1160, 1400, 1900, (3, 8), "#CFE5F2") + tracos(60, 48, -80, 1120, 1410, 1890, "#B4D3E4", 5, (30, 90), .7))
    neve = lambda s: bolas(75, s, -120, 1200, 0, H, (3, 11), "#fff", .9) + bolas(75, s, -120, 1200, -H, 0, (3, 11), "#fff", .9)
    return [("ceu", ceu, NADA, None),
            ("aurora_a", aurora(440, "#8CF0C0"), lambda t, h: dict(dx=50 * sen(t, .12), dy=12 * sen(t, .2)), None),
            ("aurora_b", aurora(590, "#C9A8FF"), lambda t, h: dict(dx=-60 * sen(t, .1, .3), dy=14 * sen(t, .17)), None),
            ("nuvens", nuvem(260, 320, 1.0, "#F4FAFD", "#C6DDEA") + nuvem(900, 700, .75, "#F4FAFD", "#C6DDEA"), lambda t, h: dict(dx=(t * 30) % 1500 - 400), None),
            ("montes", mont(150, 1240, 2.2) + mont(900, 1240, 2.7) + mont(520, 1250, 1.5), NADA, None),
            ("mar", mar, NADA, None),
            ("ondas", cristas(1246, 1330, 6, 49, "#D8F6FA", "#1B5F84"), lambda t, h: dict(dx=60 * sen(t, .22), dy=6 * sen(t, .45)), None),
            ("chao", chao + pedra(1020, 1640, .55, "#B6D4E4", "#8FB4CA") + pedra(70, 1500, .5, "#B6D4E4", "#8FB4CA"), NADA, None),
            ("bando", pinguim(110, 1420, .34) + pinguim(190, 1446, .26) + pinguim(975, 1410, .3), lambda t, h: dict(dy=-abs(10 * sen(t, .9))), None),
            ("neve_a", neve(50), lambda t, h: dict(dy=(t * 190) % H, dx=34 * sen(t, .3)), None),
            ("neve_b", neve(51), lambda t, h: dict(dy=(t * 320) % H, dx=-44 * sen(t, .4)), None),
            ("frio", '<rect x="-100" width="1280" height="1920" fill="#0E2A52"/>', lambda t, h: dict(alfa=.42 * h), None)]
CAMADAS["gelo"] = camadas_gelo
CENARIOS["gelo"] = lambda: "".join(c[1] for c in camadas_gelo())
OBJETOS.update({"pinguim": lambda: (pinguim(0, -16), "-260 -540 520 550"), "pinguim_casaco": lambda: (pinguim(0, -16, 1, True), "-260 -540 520 550"), "sorvete": lambda: (pote_sorvete(0, -8), "-185 -430 370 440"),
                "casaco": lambda: (casaco(0, -8), "-200 -400 400 410"), "barraca": lambda: (barraca_sorvete(0, -6), "-260 -540 520 550"), "rachadura": lambda: (rachadura(0, -20), "-470 -300 940 340")})

# ---- ilha, parte 2
def comentario():
    return (f'<rect x="-470" y="-330" width="940" height="320" rx="36" {st("#FFFFFF", 9)}/><circle cx="-366" cy="-226" r="62" {st("#7A4CC2", 6)}/>'
            '<text x="-366" y="-202" text-anchor="middle" font-family="Anton" font-size="68" fill="#fff">L</text>'
            '<text x="-276" y="-240" font-family="Anton" font-size="44" fill="#606060">@LorenzoFernandes-t3k · há 2 horas</text>'
            '<text x="-276" y="-160" font-family="Anton" font-size="48" fill="#111111">Na parte 2 ele prende 2 tubarões</text>'
            '<text x="-276" y="-86" font-family="Anton" font-size="48" fill="#111111">e o resgate chega eu sou o primeiro</text>'
            f'<path d="M-270 -48 h14 l14 -30 q22 0 16 26 h22 q14 6 4 18 q8 10 -4 18 q2 14 -16 12 h-36 Z" {st("#fff", 5)}/>'), "-480 -340 960 340"
def coleiras():
    d = "M0 -250 Q-150 -40 -340 -20 M0 -250 Q150 -40 340 -20"
    aneis = "".join(f'<ellipse cx="{x}" cy="-20" rx="20" ry="36" fill="none" stroke="#2E2A36" stroke-width="14"/>' for x in (-340, 340))
    return linha(d, 18, "#2E2A36") + linha(d, 5, "#B9B4C4") + aneis, "-370 -270 740 290"
def corda():
    d = "M0 -600 Q26 -300 0 -20"
    return linha(d, 26, "#6B4A24") + linha(d, 14, "#D9B36A") + linha(d, 14, "#8A6330", 'stroke-dasharray="4 22"') + f'<circle cx="0" cy="-22" r="24" {st("#D9B36A", 6)}/>', "-60 -610 120 620"
def corda_rompendo():
    a, b = "M0 -600 Q20 -450 4 -340", "M-2 -280 Q-14 -150 0 -20"
    corpo = "".join(linha(d, 26, "#6B4A24") + linha(d, 14, "#D9B36A") for d in (a, b))
    fios = linha("M4 -340 l-30 34 M4 -340 l4 44 M4 -340 l32 28 M-2 -280 l-30 -28 M-2 -280 l6 -40 M-2 -280 l30 -30", 7, "#D9B36A")
    return corpo + linha("M2 -340 Q14 -316 -2 -280", 5, "#D9B36A") + fios + linha("M-60 -340 l-26 -12 M62 -300 l28 -8 M-58 -270 l-24 14", 8, "#FFD84A"), "-100 -610 200 620"
def _branco(svg):
    """Roupa do Pedrão recolorida para o dólmã: mesmas sombras, dobras e pespontos."""
    import pedrao as P
    for de, para in ((P.AZUL_S, "#C9C6D6"), (P.AZUL_L, "#FFFFFF"), (P.AZUL, "#EEEBE6"), ("#A9C8EC", "#A7A2B6")): svg = svg.replace(de, para)
    return svg
def cozinheiro():
    """Mesmo acabamento do Pedrão (sombra, textura, olhos, mãos), mas outra pessoa: cabelo preto, bigode fino, sem barba."""
    import pedrao as P
    PELE, S, L, CAB = "#C98A5E", "#A96D47", "#E2AC80", "#241A1E"
    corpo = "M-128 -330 C-186 -300 -206 -170 -196 0 L196 0 C206 -170 186 -300 128 -330 C80 -362 -80 -362 -128 -330 Z"
    dentro = (f'<path d="M120 -390 C190 -240 170 -80 60 40 L260 40 V-390 Z" fill="#C9C6D6"/><path d="M-170 -250 Q-188 -130 -168 -20" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
              + P.trama(-190, -330, 190, -10, 71, 110, "#A7A2B6", .45) + linha("M-190 -150 Q-150 -136 -122 -148 M190 -150 Q150 -136 122 -148 M-60 -250 Q-30 -238 -6 -246 M30 -130 Q70 -118 96 -130", 5, "#B4AFC2"))
    jaqueta = forma(corpo, "#EEEBE6", dentro) + linha("M-40 -340 L74 -270 L74 -110", 6) + P.costura("M-56 -332 L58 -262 L58 -116", "#A7A2B6")
    botoes = "".join(f'<circle cx="{x}" cy="{y}" r="13" {st("#3B3446", 5)}/><circle cx="{x-4}" cy="{y-4}" r="3.5" fill="#8D86A0"/>' for x in (-58, 46) for y in (-240, -185, -130))
    avental = (forma("M-176 -108 Q0 -84 176 -108 L190 0 H-190 Z", "#B8413C", '<path d="M70 -130 L220 -130 V20 H110 Z" fill="#8E2E2C"/>' + P.trama(-180, -100, 180, -5, 72, 60, "#8E2E2C", .6)
                     + f'<circle cx="-96" cy="-48" r="17" fill="#22304A" opacity=".3"/><circle cx="-70" cy="-30" r="8" fill="#22304A" opacity=".3"/>') + linha("M-180 -108 Q0 -84 180 -108", 20, "#7E2624") + linha("M-180 -118 Q0 -94 180 -118 M-184 -98 Q0 -74 184 -98", 5))
    lenco = forma("M-74 -346 Q0 -318 74 -346 L42 -300 Q14 -292 8 -306 L-20 -262 L-24 -308 Q-52 -308 -74 -346 Z", "#C9403A", '<path d="M10 -360 H90 V-280 H10 Z" fill="#9E2F2C"/>') + f'<circle cx="-4" cy="-314" r="15" {st("#C9403A", 5)}/>'
    cranio = "M-112 6 C-120 -90 -70 -126 0 -126 C70 -126 120 -90 112 6 C108 86 62 128 0 128 C-62 128 -108 86 -112 6 Z"
    orelha = lambda k: f'<g transform="translate({k*116} 6) scale({k} 1)"><path d="M-10 -28 C24 -40 34 -12 24 10 C16 30 0 36 -12 26 Z" {st(PELE)}/>' + linha("M2 -12 Q14 -14 12 2 Q10 10 2 12", 4, S) + '</g>'
    rosto = (f'<path d="M58 -140 Q116 -40 70 70 L150 90 V-140 Z" fill="{S}" opacity=".6"/><ellipse cx="-50" cy="-66" rx="28" ry="14" fill="{L}" transform="rotate(-28 -50 -66)"/>'
             + P.poros(-96, 30, -50, 60, 81, 14) + P.poros(50, 30, 96, 60, 82, 14) + "".join(f'<ellipse cx="{k*72}" cy="36" rx="22" ry="13" fill="#E0705F" opacity=".42"/>' for k in (-1, 1))
             + f'<path d="M-90 70 Q0 150 90 70 Q70 132 0 134 Q-70 132 -90 70 Z" fill="#6D5560" opacity=".28"/>' + linha("M-14 110 Q0 104 14 110", 4, S))
    costeleta = "".join(forma(f"M{k*114} -62 Q{k*86} -50 {k*94} 22 Q{k*108} 30 {k*112} 8 Z", CAB, "", 5) for k in (-1, 1))
    e = dict(P.EXPR["feliz"])
    olhos = "".join(P._olho(k * 42, -16, e, k).replace(P.PELE_S, S) for k in (-1, 1))
    sobr = "".join(f'<g transform="translate({k*44} -68) rotate({-k*6}) scale({-k} 1)"><path d="M-30 6 Q-22 -10 2 -11 Q24 -9 31 4 Q14 -1 0 1 Q-16 2 -30 6 Z" {st(CAB, 5)}/></g>' for k in (-1, 1))
    boca = f'<g transform="translate(0 78) scale(.82)">{P._boca("sorrisao", 0, 0)}</g>'
    bigode = (f'<path d="M0 60 Q-22 46 -48 62 Q-78 76 -92 46 Q-104 42 -102 58 Q-90 96 -50 84 Q-20 80 0 70 Q20 80 50 84 Q90 96 102 58 Q104 42 92 46 Q78 76 48 62 Q22 46 0 60 Z" {st(CAB, 5)}/>'
              + linha("M-70 76 Q-48 72 -30 68 M70 76 Q48 72 30 68", 3, "#5A4650"))
    nariz = forma("M-8 -10 C4 -12 10 8 22 22 C40 34 30 54 10 50 Q0 58 -10 50 C-30 54 -40 34 -22 22 C-14 10 -18 -8 -8 -10 Z", "#B8734C",
                  f'<path d="M-40 40 Q0 62 40 36 V64 H-40 Z" fill="#8F5236" opacity=".6"/><ellipse cx="-8" cy="20" rx="9" ry="6" fill="{L}"/>', 6)
    touca = (forma("M-104 -108 Q-200 -140 -168 -218 Q-140 -278 -78 -250 Q-62 -332 14 -318 Q84 -330 96 -258 Q168 -276 176 -204 Q188 -138 104 -108 Z", "#F6F4F0",
                   '<path d="M70 -330 H210 V-100 H90 Q150 -190 70 -330 Z" fill="#CFCBDA"/>' + linha("M-96 -130 Q-120 -190 -92 -232 M-30 -132 Q-44 -220 -20 -282 M40 -132 Q58 -214 38 -286 M96 -132 Q130 -176 126 -230", 6, "#BDB8CC"))
             + forma("M-108 -130 Q0 -154 108 -130 L112 -82 Q0 -108 -112 -82 Z", "#F6F4F0", '<path d="M50 -170 H130 V-60 H50 Z" fill="#CFCBDA"/>' + linha("M-72 -134 V-92 M-36 -144 V-100 M0 -147 V-103 M36 -144 V-100 M72 -134 V-92", 4, "#BDB8CC")))
    cabeca = f'<g transform="translate(0 -444)">{orelha(-1)}{orelha(1)}{forma(cranio, PELE, rosto)}{costeleta}{boca}{olhos}{sobr}{bigode}{nariz}{touca}</g>'
    pescoco = forma("M-52 -368 L-50 -316 Q0 -296 50 -316 L52 -368 Z", PELE, f'<path d="M-60 -380 H60 V-336 Q0 -314 -60 -336 Z" fill="{S}"/>')
    pele = lambda g: g.replace(P.PELE_S, S).replace(P.PELE_L, L).replace(P.PELE, PELE)
    esq = f'<g transform="translate(-138 -272) scale(-1 1)">{pele(_branco(P.braco(42, 98, "espalmada", "", seed=11, sobre=True)))}</g>'
    dir_ = f'<g transform="translate(138 -272)">{pele(_branco(P.braco(22, -12, "aberta", "", seed=12)))}</g>'
    bandeja = (f'<ellipse cx="-318" cy="-318" rx="150" ry="30" {st(METAL_S)}/><ellipse cx="-318" cy="-328" rx="150" ry="28" {st(METAL)}/>' + linha("M-440 -332 Q-380 -350 -300 -351", 7, "#fff")
               + "".join(coxinha(x, y, .66, r) for x, y, r in [(-398, -368, -8), (-318, -362, 0), (-238, -368, 9), (-358, -436, -4), (-278, -436, 5), (-318, -502, 0)])
               + "".join(linha(f"M{x} {y} q-16 -18 0 -34 q16 -16 0 -34", 7, "#fff", 'opacity=".75"') for x, y in [(-390, -520), (-250, -528)]))
    return dir_ + jaqueta + botoes + avental + pescoco + lenco + cabeca + esq + bandeja, "-480 -780 760 780"
def amurada():
    """Borda do navio: fica na frente do cozinheiro."""
    boia = (f'<circle cx="260" cy="-106" r="78" {st("#F6F4F0")}/>' + "".join(f'<path d="M260 -106 L{260+78*math.cos(math.radians(a-22)):.0f} {-106+78*math.sin(math.radians(a-22)):.0f} A78 78 0 0 1 {260+78*math.cos(math.radians(a+22)):.0f} {-106+78*math.sin(math.radians(a+22)):.0f} Z" {st("#C9403A", 5)}/>' for a in (45, 135, 225, 315))
            + f'<circle cx="260" cy="-106" r="38" {st("#2B2F4A")}/>')
    casco = forma("M-590 -190 H600 Q610 0 470 160 H-460 Q-560 40 -590 -190 Z", "#2B2F4A", '<path d="M-660 -40 H660 V30 H-660 Z" fill="#C9403A"/>' + tracos(60, 73, -620, 600, -180, 190, "#3E4466", 5, (20, 60)) + linha("M-640 -120 H640 M-640 90 H640", 5, "#1B1E30")
                  + "".join(f'<circle cx="{x}" cy="-150" r="7" fill="{METAL_S}" stroke="{INK}" stroke-width="3"/>' for x in range(-560, 580, 110)) + "".join(f'<circle cx="{x}" cy="86" r="34" {st(METAL, 6)}/><circle cx="{x}" cy="86" r="20" fill="#FFD84A" stroke="{INK}" stroke-width="4"/>' for x in (-360, -200, -40, 120, 280)))
    corrimao = f'<rect x="-610" y="-214" width="1230" height="40" rx="14" {st("#A9713F")}/>' + tracos(40, 74, -630, 600, -206, -184, "#7A4C28", 3, (16, 44), .9) + linha("M-620 -204 H560", 5, "#D9A56A")
    espuma = linha("M-520 164 " + "q33 -26 66 0 q33 26 66 0 " * 8, 14, "#EAF7FC") + bolas(40, 75, -520, 540, 150, 188, (5, 12), "#fff", .9)
    return casco + corrimao + boia + espuma, "-640 -230 1280 430"
OBJETOS.update({"comentario": comentario, "coleiras": coleiras, "corda": corda, "corda_rompendo": corda_rompendo, "cozinheiro": cozinheiro, "amurada": amurada})
