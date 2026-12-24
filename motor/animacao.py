"""Vida do Pedrão: transforma pose + tempo em ângulos, piscadas, boca e olhar. Nenhuma pose fica parada."""
import math, random
import pedrao as K
S = lambda t, hz, fase=0: math.sin(2 * math.pi * (hz * t + fase))
def suave(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def mola(t, k=1.9): t = min(max(t, 0), 1) - 1; return 1 + (k + 1) * t**3 + k * t**2
def mix(a, b, q): return tuple(x + (y - x) * q for x, y in zip(a, b))
TROCA = .55   # segundos para ir de uma pose à outra
def liso(t): t = min(max(t, 0), 1); return t * t * t * (t * (t * 6 - 15) + 10)   # acelera e freia sem tranco
def interp(a, b, q):
    if isinstance(a, tuple): return tuple(x + (y - x) * q for x, y in zip(a, b))
    return a + (b - a) * q

def base(pose):
    p = {**K.PADRAO, **K.P[pose]}
    return dict(E=p["E"][:2], D=p["D"][:2], pE=p["pE"], pD=p["pD"], giro=p["giro"], mE=p["E"][2], mD=p["D"][2], prop=p.get("prop"), frente=p.get("frente", 0), cab=(0, 0, 0), corpo=(1, 1), dx=0, dy=0)

def gesto(pose, t):
    """Movimento próprio de cada pose (somado aos ângulos): E, D, pernas, cabeça, corpo, deslocamento."""
    a, b = S(t, 1.1), S(t, 1.1, .25); g = dict(E=(4*a, 5*b), D=(4*b, 5*a), cab=(3.2*S(t, .55), 5*S(t, .55), 5*a), dx=9*S(t, .55), dy=0, corpo=(1 - .012*a, 1 + .02*a), giro=1.4*S(t, .55), pE=(0, 0), pD=(0, 0))
    if pose == "acenando": g.update(D=(8*S(t, 2.4), 30*S(t, 2.4)), cab=(7*S(t, 1.2), 0, 4*a), giro=2.4*S(t, 1.2))
    elif pose == "apontando": k = max(0, S(t, 1.8)); g.update(D=(-10 + 14*k, 5*k), E=(3*a, 14*b), cab=(6*k, 14*k, 0), dx=16*k, giro=2.5*k)
    elif pose == "comemorando": k = abs(S(t, 1.5)); g.update(E=(18*S(t, 3), 24*S(t, 3, .2)), D=(18*S(t, 3, .5), 24*S(t, 3, .7)), dy=0, salto=70*k, corpo=(1 + .05*(1-k), 1 - .07*(1-k)), cab=(7*S(t, 1.5), 0, -8*k), pE=(16*k, -22*k), pD=(16*k, -22*k))
    elif pose == "barriga": g.update(E=(5*S(t, 1.6), 13*S(t, 1.6, .25)), D=(5*S(t, 1.6, .5), 13*S(t, 1.6, .75)), corpo=(1 + .022*S(t, 1.6), 1 - .018*S(t, 1.6)), cab=(5*S(t, .8), 6*S(t, .8), 6*a))
    elif pose in ("comendo", "sorvete"): k = (1 + S(t, 1.7)) / 2; g.update(D=(-22*k, -46*k), E=(3*a, 10*b), cab=(5 - 7*k, 9*(1-k), 7*(1-k)), mastiga=11*S(t, 3.4), corpo=(1 + .02*k, 1 - .015*k))
    elif pose == "com_medo": g.update(E=(5*S(t, 7), 7*S(t, 8)), D=(5*S(t, 7, .4), 7*S(t, 8, .4)), dx=6*S(t, 9), cab=(3*S(t, 8), 4*S(t, 7), 0), corpo=(1.01, .97 + .012*S(t, 6)), pE=(3*S(t, 7), 0), pD=(3*S(t, 7, .5), 0))
    elif pose == "chave": g.update(D=(14*S(t, 2), 22*S(t, 2, .15)), E=(3*a, 9*b), cab=(5*S(t, 1), 0, 4*a), giro=2.5*S(t, 1), corpo=(1, 1 + .025*S(t, 2)))
    elif pose == "dando_ombros": k = max(0, S(t, 1.1)); g.update(E=(14*k, 12*k), D=(14*k, 12*k), dy=-10*k, cab=(9*S(t, .7), 0, 10*k))
    elif pose == "panico": g.update(E=(34*S(t, 2.7), 34*S(t, 2.7, .2)), D=(34*S(t, 2.7, .45), 34*S(t, 2.7, .65)), dx=15*S(t, 1.35), giro=4*S(t, 1.35), cab=(10*S(t, 1.35), 0, 7*S(t, 2.7)), pE=(10*max(0, S(t, 2.7)), -26*max(0, S(t, 2.7))), pD=(10*max(0, S(t, 2.7, .5)), -26*max(0, S(t, 2.7, .5))), salto=16*abs(S(t, 1.35)))
    elif pose == "caindo": g.update(E=(26*S(t, 3), 20*S(t, 3, .3)), D=(26*S(t, 3, .5), 20*S(t, 3, .8)), pE=(16*S(t, 3), 20*S(t, 3)), pD=(16*S(t, 3, .5), 20*S(t, 3, .5)), giro=8*S(t, 1.2))
    return g

def olhos(t, sem, expr):
    """Piscadas e olhadas em tempos irregulares, iguais a cada renderização."""
    r = random.Random(sem); b = r.uniform(.4, 1.4); pis = 0
    while b < t + .2:
        if 0 <= t - b < .16: pis = 1 - abs((t - b) / .08 - 1)
        b += r.uniform(1.3, 2.9)
    o = (0, 0); q = 0; nxt = r.uniform(.5, 1.1)
    while nxt < t:
        n = r.choice([(0, 0), (7, 0), (-7, 0), (5, -4), (-5, 3)]); q = suave((t - nxt) / .09); o = mix(o, n, q); nxt += r.uniform(.6, 1.5)
    return (0 if expr == "mastigando" else pis), o

def quadro(trilha, t, boca=None, sem=1):
    """trilha: [(início, 'frente:pose:expr:dano'), ...]. Devolve (id, ajustes, salto em pixels)."""
    i = max(k for k, (ini, _) in enumerate(trilha) if ini <= t or k == 0); ini, ident = trilha[i]; q = ident.split(":") + ["", "", ""]; vista, pose, expr = q[0], q[1], q[2] or "neutro"; tt = t - ini
    pis, olh = olhos(t, sem, expr)
    if i and tt < .2: pis = max(pis, math.sin(math.pi * tt / .2))          # pisca na troca de expressão
    an = dict(pisca=pis, olhar=olh, sobr=-5 * max(0, S(t, .7)) - (10 * boca if boca else 0))
    if boca is not None: an["boca"] = boca
    if vista == "perfil":
        pp = K.PP[pose or "parado"]; f = {"correndo": 2.6, "fugindo": 2.9, "andando": 1.5}.get(pose, 0); w = lambda x: S(t, f, x)
        if f:
            am = 1 if pose != "andando" else .5
            an.update(pp=(58*am*w(0), -38*am*max(0, w(.3)) - 14*am), pl=(58*am*w(.5), -38*am*max(0, w(.8)) - 14*am), cab=(4*w(0), 5*w(.25), 6*abs(w(0))), corpo=(1 + .03*w(.25), 1 - .04*abs(w(0))), giro=pp["giro"] + 2.5*w(0), dy=-26*am*abs(w(.25)))
            if pose == "fugindo": an.update(bp=(112 + 26*w(0), 10 + 22*w(.3)), bl=(128 + 26*w(.5), 14 + 22*w(.8)))
            else: an.update(bp=(-66*am*w(0), 60*am + 34*am*w(0)), bl=(66*am*w(0), 60*am - 34*am*w(0)))
        else: a = S(t, 1.1); an.update(bp=(8 + 5*a, 14 + 6*a), cab=(3*S(t, .5), 3*a, 4*a), corpo=(1, 1 + .02*a))
        return ident, an, 0
    if vista == "cabeca" or vista == "costas": return ident, an, 0
    n = base(pose or "em_pe"); g = gesto(pose, tt + .15)
    if i:
        ant = trilha[i - 1][1].split(":") + ["", ""]
        if ant[0] == "frente" and tt < TROCA:
            r = tt / TROCA; k = liso(r) + .07 * math.sin(math.pi * r) * r * r          # chega com um leve balanço
            o = base(ant[1] or "em_pe"); gv = gesto(ant[1] or "em_pe", t - trilha[i - 1][0] + .15)
            for c in ("E", "D", "pE", "pD"): n[c] = mix(o[c], n[c], k)
            n["giro"] = interp(o["giro"], n["giro"], k)
            # o gesto antigo se desfaz enquanto o novo nasce: sem salto de posição
            w = liso(r); zero = {"mastiga": 0, "salto": 0}
            g = {c: interp(gv.get(c, zero.get(c, 0)), g.get(c, zero.get(c, 0)), w) for c in {*g, *gv}}
            if r < .5: n["mE"], n["mD"], n["prop"], n["frente"] = o["mE"], o["mD"], o["prop"], o["frente"]
            am = math.sin(r * math.pi) ** 2; g["corpo"] = (g["corpo"][0] + .025*am, g["corpo"][1] - .035*am)
    an.update({k: v for k, v in n.items() if k not in ("mE", "mD", "E", "D")})
    for c in ("E", "D"): an[c] = (n[c][0] + g[c][0], n[c][1] + g[c][1], n["m" + c])
    for c in ("pE", "pD"): an[c] = (n[c][0] + g[c][0], n[c][1] + g[c][1])
    fala = 5 * (boca or 0)
    an.update(cab=(g["cab"][0] + fala * .5, g["cab"][1], g["cab"][2] - fala * 1.6), corpo=g["corpo"], dx=g["dx"], dy=g["dy"], giro=n["giro"] + g["giro"], mastiga=g.get("mastiga", 0) if expr == "mastigando" else 0)
    return ident, an, g.get("salto", 0)
