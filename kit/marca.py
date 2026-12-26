"""Identidade do canal em marca/. Uso: python3 kit/marca.py"""
import math, os, random, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from pedrao import INK, desenho, coxinha, linha, forma
import cenarios as C
OUT = os.path.join(os.path.dirname(AQUI), "marca"); os.makedirs(OUT, exist_ok=True)
LAR, LAR_E, AMA, VERM = "#F28C28", "#E27316", "#FFD640", "#D63E38"

def salvar(nome, w, h, corpo, pw, ph=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{corpo}</svg>'
    subprocess.run(["rsvg-convert", "-w", str(pw), "-h", str(ph or round(pw * h / w)), "-o", os.path.join(OUT, nome)], input=s.encode(), check=True)
def raios(cx, cy, r, n=18, a=LAR, b=LAR_E):
    p = "".join(f'<path d="M{cx} {cy} L{cx+r*math.cos(t):.0f} {cy+r*math.sin(t):.0f} L{cx+r*math.cos(t+math.pi/n):.0f} {cy+r*math.sin(t+math.pi/n):.0f} Z" fill="{b}"/>' for t in (i * 2 * math.pi / n for i in range(n)))
    return f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="{a}"/>{p}'
def fig(ident, x, y, s, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{desenho(ident)[0]}</g>'
def txt(s, x, y, t, cor, b=22, anc="middle"):
    k = f'x="{x}" y="{y}" text-anchor="{anc}" font-family="Anton" font-size="{t}"'
    return f'<text {k} fill="{INK}" stroke="{INK}" stroke-width="{b}" stroke-linejoin="round">{s}</text><text {k} fill="{cor}">{s}</text>'
def nome(x, y, s=1):
    """Letreiro: 1000 x 420, centro em x, y."""
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-2)">' + txt("PEDRÃO", 0, 0, 250, AMA, 34)
            + f'<rect x="-440" y="40" width="880" height="176" rx="20" fill="{VERM}" stroke="{INK}" stroke-width="14"/>' + f'<text x="0" y="194" text-anchor="middle" font-family="Anton" font-size="146" letter-spacing="14" fill="#fff">SOBREVIVE?</text></g>')

def perfil():
    return raios(500, 520, 900) + fig("frente:com_medo:desespero", 500, 915, 1.6)
def mini():
    # precisa ler em 150 px: só a cabeça, com contorno claro
    c = desenho("cabeca:desespero")[0]
    return f'<circle cx="250" cy="250" r="238" fill="{LAR}" stroke="{INK}" stroke-width="18"/><g transform="translate(250 232) scale(1.12)">{c}</g>'
def banner():
    W, H = 2560, 1440
    esp = lambda x: f'<g transform="translate({x} 0)">'
    raio = "".join(f'<path d="M2170 300 L{2170+2600*math.cos(a):.0f} {300+2600*math.sin(a):.0f} L{2170+2600*math.cos(a+.09):.0f} {300+2600*math.sin(a+.09):.0f} Z" fill="#fff" opacity=".10"/>' for a in [i * .42 for i in range(15)])
    clip = '<clipPath id="faixa"><rect width="1081" height="1440"/></clipPath>'
    ondas = clip + "".join(esp(x) + '<g clip-path="url(#faixa)">' + C.cristas(830, 1050, 6, 31, "#D8F6FA", "#0F5C80") + "</g></g>" for x in (0, 1080, 2160))
    ilhota = lambda x, e: f'<g transform="translate({x} 802) scale({e})">' + forma("M-190 0 Q-150 -50 -90 -52 Q-40 -110 30 -84 Q100 -90 190 0 Z", "#5E9E7E", '<path d="M10 -120 Q60 -40 40 10 H200 V-120 Z" fill="#447D66"/>' + C.bolas(26, 9, -150, 150, -80, -4, (6, 13), "#7DBB92", .7), 5) + '</g>'
    areia = "M-20 1090 Q640 960 1300 1030 Q1960 1090 2580 1000 V1460 H-20 Z"
    mar = (C.grad("#2F9BDB", "#D5F1F3").replace('width="1080" height="1920"', f'width="{W}" height="{H}"') + C.halo(2170, 300, 620, "#FFF6C8", .9) + raio + '<circle cx="2170" cy="300" r="130" fill="#FFE27A"/><circle cx="2152" cy="282" r="98" fill="#FFF0AE"/>'
           + C.nuvem(560, 300, 1.4) + C.nuvem(1010, 170, .9) + C.nuvem(1720, 400, .9) + C.gaivota(900, 230, 1.2) + C.gaivota(1010, 300, .8) + C.gaivota(1850, 180, .9) + ilhota(1640, 1.0) + ilhota(420, .8)
           + f'<rect y="800" width="{W}" height="640" fill="#1F86AE"/><rect y="800" width="{W}" height="40" fill="#59C0D6"/><rect y="840" width="{W}" height="60" fill="#359FC2"/>' + ondas
           + f'<g transform="translate(0 -30)"><path d="{areia}" fill="#fff"/></g>' + forma(areia, "#F0D08D", '<path d="M-20 1330 Q1200 1210 2580 1320 V1460 H-20 Z" fill="#DDB56C"/>' + C.bolas(500, 21, 0, W, 1040, 1440, (1.5, 3.5), "#B98D48", .75) + C.tracos(60, 23, 0, 2500, 1060, 1430, "#C99E55", 5, (40, 120), .7))
           + C.caranguejo(1120, 1270, 1.35) + C.estrela(880, 1340, 1.2, 14))
    obj = lambda n, x, y, s: f'<g transform="translate({x} {y}) scale({s})">{C.OBJETOS[n]()[0]}</g>'
    mata = "".join(C.palmeira(x, y, e) for x, y, e in [(-20, 1030, .75), (330, 1010, .66), (2330, 1010, .7), (2560, 1020, .8)])
    arbustos = C.bolas(70, 81, -40, 520, 930, 1040, (26, 54), "#2F8046") + C.bolas(60, 82, -40, 500, 940, 1040, (14, 32), "#46A85C") + C.bolas(60, 83, 2250, 2600, 920, 1010, (26, 54), "#2F8046") + C.bolas(50, 84, 2260, 2600, 930, 1010, (14, 32), "#46A85C")
    espeto = linha("M500 1200 V1010 M720 1200 V1010 M480 1020 H740", 18) + linha("M500 1200 V1010 M720 1200 V1010 M480 1020 H740", 9, "#A9713F") + "".join(coxinha(x, 1030, .5) for x in (552, 610, 668))
    canto = C.folhagem(-50, 1480, 1.15) + C.folhagem(130, 1500, .8, 14, True)
    return (mar + C.vulcao(1090, 830, 1.12) + obj("barbatana", 1010, 965, .42)
            + C.destroco(1960, 1110, .92) + C.palmeira(190, 1240, 1.42) + C.palmeira(2440, 1210, 1.3) + C.papagaio(372, 432, 1.15)
            + obj("geladeira", 2170, 1290, .98) + espeto + obj("fogueira", 610, 1206, .56) + C.bau(1560, 1290, 1.25)
            + fig("frente:com_medo:desespero", 770, 800, .6) + nome(1430, 744, .78)
            + canto + f'<g transform="translate({W} 0) scale(-1 1)">{canto}</g>')
salvar("perfil_1000.png", 1000, 1000, perfil(), 1000)
salvar("marca_dagua_youtube_150.png", 500, 500, mini(), 150)
salvar("marca_dagua_grande.png", 500, 500, mini(), 1000)
salvar("banner_youtube_2560x1440.png", 2560, 1440, banner(), 2560)
salvar("letreiro_transparente.png", 1000, 580, nome(500, 325, .98), 2000)
