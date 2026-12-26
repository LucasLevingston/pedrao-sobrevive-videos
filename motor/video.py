"""Motor dos vídeos do Pedrão. Formato do roteiro em motor/FORMATO.md.

python3 motor/video.py videos/<id>/roteiro.json validar        # regras do canal (inclui a frase final)
python3 motor/video.py videos/<id>/roteiro.json blocos         # blocos de voz: arquivo<TAB>quem<TAB>perfil<TAB>texto
python3 motor/video.py videos/<id>/roteiro.json voz            # confere os áudios (todos presentes, texto e perfil certos, volume)
python3 motor/video.py videos/<id>/roteiro.json quadros 1 5 9  # quadros de teste, em segundos
python3 motor/video.py videos/<id>/roteiro.json video          # video.mp4 + capa.jpg + legenda.txt

Não existe saída de vídeo sem som: o render exige todas as vozes e, no fim, procura cada fala dentro do arquivo pronto.
"""
import json, math, os, random, re, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path[:0] = [AQUI, os.path.join(RAIZ, "kit")]
import animacao, cenarios, pedrao, svg as SVG  # noqa: E402
CFG = json.load(open(os.path.join(RAIZ, "config.json"), encoding="utf-8")); FRASE_FINAL = CFG["frase_final"]; REG = CFG["qualidade"]
W, H, FPS, PASSO = 1080, 1920, 30, 30      # o boneco é redesenhado em todos os quadros
INK = (27, 20, 32)
CORES = {"amarelo": (255, 214, 64), "vermelho": (214, 62, 56), "azul": (92, 140, 196), "verde": (110, 190, 100), "branco": (255, 255, 255), "preto": INK, "creme": (241, 231, 208)}
PEDRAO = ("frente", "perfil", "costas", "cabeca"); PX0, PY0, PX1, PY1, PE = -800, -760, 800, 560, 452

@lru_cache(None)
def fonte(s): return ImageFont.truetype(os.path.join(RAIZ, "assets", "Anton.ttf"), max(8, int(s)))
@lru_cache(80)
def objeto(ident, h):
    s = cenarios.svg(ident); w0, h0 = map(float, re.search(r'width="([\d.]+)" height="([\d.]+)"', s).groups()); return SVG.raster(s, w0 * h / h0, h)
def altura(ident): return float(cenarios.OBJETOS[ident.split(":")[1]]()[1].split()[3])
@lru_cache(None)
def camadas(nome):
    """Camadas do cenário já recortadas: (imagem, x, y, movimento, pivô). Cenário sem camadas vira uma só."""
    if nome not in cenarios.CAMADAS: return [(SVG.raster(cenarios.svg("cenario:" + nome), W, H), 0, 0, lambda t, h: {}, None)]
    out = []
    for n, corpo, mov, piv in cenarios.CAMADAS[nome]():
        im = SVG.raster(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="1920" viewBox="-100 0 1280 1920">{corpo}</svg>', 1280, H)
        bb = im.getchannel("A").getbbox() or (0, 0, 1, 1)
        if piv: m = 30; bb = (max(0, bb[0] - m), max(0, bb[1] - m), min(1280, bb[2] + m), min(H, bb[3] + m))
        out.append((im.crop(bb), bb[0] - 100, bb[1], mov, piv))
    return out
def suave(t): t = min(max(t, 0), 1); return t * t * t * (t * (t * 6 - 15) + 10)
def mola(t, k=1.7): t = min(max(t, 0), 1) - 1; return 1 + (k + 1) * t**3 + k * t**2

def texto(c, s, x, y, tam, cor=(255, 255, 255), borda=10, maxw=980):
    f = fonte(tam); d = ImageDraw.Draw(c); w = d.textlength(s, font=f)
    if w > maxw: f = fonte(tam * maxw / w)
    d.text((x, y), s, font=f, fill=cor, stroke_width=int(borda), stroke_fill=INK, anchor="mm")

def placa(c, s, x, y, tam=56, cor=(255, 255, 255), cor_t=INK, rot=-3, esc=1.0):
    if esc <= .02: return
    f = fonte(tam * esc); w = ImageDraw.Draw(c).textlength(s, font=f); pad = 28 * esc
    t = Image.new("RGBA", (int(w + 2 * pad + 12), int(tam * esc * 1.6 + 12)), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle((5, 5, t.width - 6, t.height - 6), 16 * esc, fill=cor, outline=INK, width=6)
    d.text((t.width / 2, t.height / 2), s, font=f, fill=cor_t, anchor="mm")
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    colar(c, t, x - t.width / 2, y - t.height / 2)

def colar(c, im, x, y):
    x, y = int(x), int(y); a, b = max(0, -x), max(0, -y)
    r, q = min(im.width, W - x), min(im.height, H - y)
    if r > a and q > b: c.alpha_composite(im.crop((a, b, r, q)), (x + a, y + b))

def transparente(im, q):
    if q >= .995: return im
    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * q))); return im

def fundo(nome, t, h):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for im, x, y, mov, piv in camadas(nome):
        m = mov(t, h); q = m.get("alfa", 1)
        if q <= .01: continue
        if m.get("rot"): im = im.rotate(-m["rot"], resample=Image.BILINEAR, center=(piv[0] - x, piv[1] - y))
        colar(c, transparente(im, q), x + m.get("dx", 0), y + m.get("dy", 0))
    return c

PART = {"areia": ((222, 184, 116), 7, 1500), "agua": ((226, 244, 252), 9, 1500), "migalha": ((217, 138, 51), 8, 1700), "brilho": ((255, 236, 150), 9, 200), "bolha": ((210, 238, 250), 12, -500), "lagrima": ((158, 216, 246), 10, 1300)}
def particulas(c, ps, t):
    d = ImageDraw.Draw(c, "RGBA")
    for k, p in enumerate(ps):
        dt0 = t - p["t"]; r = random.Random(k * 97 + int(p["t"] * 1000)); cor, raio, g = PART[p["tipo"]]; dur = p.get("dur", .9); cont = p.get("continuo", 0)
        for _ in range(p.get("n", 24)):
            dt = dt0 - r.uniform(0, cont) if cont else dt0; a = r.uniform(-math.pi, 0); v = r.uniform(250, 900) * p.get("forca", 1); q = r.uniform(.5, 1.4)
            if not 0 <= dt < dur: continue
            x = p["x"] + r.uniform(-1, 1) * p.get("larg", 40) + math.cos(a) * v * dt; y = p["y"] + math.sin(a) * v * dt + g * dt * dt / 2; z = raio * q * (1 - dt / dur * .6)
            d.ellipse((x - z, y - z, x + z, y + z), fill=cor + (int(255 * (1 - (dt / dur) ** 3)),), outline=INK + (150,) if raio > 7 else None)

class Video:
    def __init__(self, arq):
        self.arq = os.path.abspath(arq); self.dir = os.path.dirname(self.arq)
        self.d = json.load(open(self.arq, encoding="utf-8")); self.cenas = self.d["cenas"]; self.vozdir = os.path.join(self.dir, "voz"); self._ult = {}

    # ---------------------------------------------------------------- regras
    def quem(self, c): return c.get("quem", "narrador")
    def ids(self, c): return [i for q in [c] + c.get("cortes", []) for a in q.get("atores", []) for i in [a["id"]] + [t["id"] for t in a.get("troca", [])]]
    def problemas(self):
        e = []; C = self.cenas
        if not C or C[-1].get("tipo") != "encerramento": e.append("a última cena precisa ser do tipo 'encerramento'")
        elif C[-1].get("fala") != FRASE_FINAL: e.append(f"a fala do encerramento precisa ser exatamente: {FRASE_FINAL}")
        if any(c.get("tipo") == "encerramento" for c in C[:-1]): e.append("só a última cena pode ser 'encerramento'")
        for i, c in enumerate(C):
            n = len(c.get("fala", "")); m = CFG["voz"]["max_caracteres_bloco"]
            if n > m: e.append(f"cena {i}: fala com {n} caracteres; divida em blocos de até {m}")
            if self.quem(c) not in ("narrador", "pedrao"): e.append(f"cena {i}: 'quem' deve ser narrador ou pedrao")
            for f in [c["fundo"]] + [q["fundo"] for q in c.get("cortes", []) if "fundo" in q]:
                if f not in cenarios.CENARIOS: e.append(f"cena {i}: o kit não tem o cenário '{f}'")
                elif f not in cenarios.CAMADAS: e.append(f"cena {i}: o cenário '{f}' ainda é parado; crie as camadas dele em kit/cenarios.py")
            for x in self.ids(c):
                try: cenarios.svg(x) if x.startswith("objeto:") else pedrao.svg(x)
                except (KeyError, ValueError): e.append(f"cena {i}: o kit não tem '{x}'")
            if self.quem(c) == "pedrao" and not any(x.split(":")[0] in PEDRAO for x in self.ids(c)): e.append(f"cena {i}: o Pedrão fala, mas não aparece")
        if not any(c.get("fala") and self.quem(c) == "pedrao" for c in C): e.append("o Pedrão precisa falar pelo menos uma vez")
        for k in ("titulo", "descricao", "hashtags"):
            if not self.d.get("post", {}).get(k): e.append(f"falta post.{k}")
        return e

    # ---------------------------------------------------------------- voz
    def chave(self, i): return self.cenas[i].get("voz", f"{i:02d}")
    def perfil(self, c): return CFG["voz" if self.quem(c) == "narrador" else "voz_pedrao"]["perfil_id"]
    def blocos(self): return [(self.chave(i), c) for i, c in enumerate(self.cenas) if c.get("fala")]
    def wav(self, k): return os.path.join(self.vozdir, k + ".wav")
    def conferir_voz(self, mostrar=True):
        reg = os.path.join(self.dir, "voz.json"); reg = json.load(open(reg, encoding="utf-8")) if os.path.exists(reg) else {}; ok = True; vistos = {}
        for k, c in self.blocos():
            er, d, t = [], 0, c["fala"]; r = reg.get(k)
            if not r: er.append("sem registro em voz.json")
            else:
                if r.get("texto") != t: er.append("o áudio é de outro texto")
                if r.get("perfil") != self.perfil(c): er.append(f"voz errada para {self.quem(c)}")
                if vistos.setdefault(r.get("audio_id"), k) != k: er.append(f"áudio repetido do bloco {vistos[r['audio_id']]}")
            try:
                w = wave.open(self.wav(k)); n = w.getnframes(); d = n / w.getframerate(); assert w.getsampwidth() == 2, "o áudio precisa ser WAV 16 bits"
                x = np.frombuffer(w.readframes(n), np.int16) / 32768; pico = np.abs(x).max() if n else 0; j = max(1, w.getframerate() // 50); fr = np.sqrt((x[:n // j * j].reshape(-1, j) ** 2).mean(1)) if n >= j else np.zeros(1)
                er += [m for q, m in [(d < .3, "curto demais"), (pico < .1, "sem som ou quase mudo"), ((fr > .02).mean() < .35, "quase todo em silêncio"), (pico >= .999 and (np.abs(x) > .999).mean() > .002, "estourado"), (len(t) / max(d, .01) > 28, "rápido demais, pode ter cortado texto"), (len(t) / max(d, .01) < 5, "lento demais, pode ter silêncio ou repetição")] if q]
            except (OSError, EOFError, wave.Error, AssertionError) as ex: er.append("áudio não existe" if isinstance(ex, FileNotFoundError) else str(ex) or "arquivo inválido")
            ok &= not er
            if mostrar or er: print(k, self.quem(c), f"{d:.2f}s", "REPROVADO: " + "; ".join(er) if er else "ok", "|", t)
        return ok
    @lru_cache(None)
    def envelope(self, k):
        w = wave.open(self.wav(k)); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; j = sr // PASSO; n = -(-len(x) // j); x = np.pad(x, (0, n * j - len(x)))
        e = np.sqrt((x.reshape(n, j) ** 2).mean(1)); e = e / (np.percentile(e, 92) + 1e-6); return np.convolve(np.clip(e, 0, 1) ** .8, [.2, .6, .2], 'same')   # a boca abre e fecha sem piscar

    # ---------------------------------------------------------------- linha do tempo
    def montar(self):
        t = 0.0; self.tl, self.vozes, self.leg, self.planos = [], [], [], []
        for i, c in enumerate(self.cenas):
            c.setdefault("tipo", "cena"); d = 0; k = self.chave(i); ini = c.get("espera", .12)
            if c.get("fala"):
                p = self.wav(k)
                if not os.path.exists(p): raise SystemExit(f"REPROVADO: falta o áudio do bloco {k}. Não existe vídeo sem som.")
                w = wave.open(p); d = w.getnframes() / w.getframerate(); self.vozes.append((p, t + ini, self.quem(c)))
                if c["tipo"] != "encerramento": self.leg += self.legendas(c["fala"], t + ini, d, self.quem(c))
            dur = round(max(d + ini + (1.5 if c["tipo"] == "encerramento" else c.get("sobra", .15)), c.get("min", .8)) * FPS) / FPS
            for q in c.get("cortes", []): q["_t"] = q["t"] if "t" in q else ini + q["f"] * d
            ts = [0] + [q["_t"] for q in c.get("cortes", []) if q["_t"] < dur] + [dur]; self.planos += [(t + a, t + b) for a, b in zip(ts, ts[1:])]
            self.tl.append((t, t + dur, c, d)); t += dur
        self.total = t
    def legendas(self, fala, t0, d, quem):
        gs, cur = [], []
        for w in fala.upper().split():
            cur.append(w)
            if len(cur) == 3 or w[-1] in ".,?!:" or len(" ".join(cur)) > 13: gs.append(" ".join(cur)); cur = []
        if cur: gs.append(" ".join(cur))
        tot = sum(map(len, gs)); out = []
        for g in gs: L = len(g) / tot * d; out.append((t0, t0 + L, g.strip(".,:"), quem)); t0 += L
        return out

    # ---------------------------------------------------------------- desenho
    def ator(self, c, a, t, boca, sem):
        t0 = a.get("t", 0)
        if t < t0 or t >= a.get("ate", 1e9): return
        ident = a["id"]; tt = t - t0; vivo = ident.split(":")[0] in PEDRAO
        for x in a.get("troca", []):
            if t >= x["t"]: ident = x["id"]
        x, y, s = a.get("x", W / 2), a.get("y", 1660), a.get("escala", 1.0); k = suave(tt / a.get("dur", .5)); e = a.get("entra"); rot = a.get("rot", 0) + a.get("gira", 0) * tt; ex = ey = 1
        if e == "esquerda": x = -500 + (x + 500) * k
        elif e == "direita": x = W + 500 - (W + 500 - x) * k
        elif e == "cima":
            y = -100 + (y + 100) * min(1, (tt / .35) ** 2)
            if .35 <= tt < .75: q = math.sin((tt - .35) / .4 * math.pi) * (1 - (tt - .35) / .4); ex, ey = 1 + .16 * q, 1 - .2 * q
        elif e == "baixo": y = H + 1000 - (H + 1000 - y) * k
        elif e == "pop": s *= max(.02, mola(tt / .35))
        for v in [a["vai"]] if a.get("vai") and not isinstance(a["vai"][0], list) else a.get("vai", []):   # [x, y, inicio, duracao, giro]
            q = suave((t - v[2]) / v[3]) if len(v) < 6 else min(max((t - v[2]) / v[3], 0), 1); x += (v[0] - x) * q; y += (v[1] - y) * q; rot += (v[4] if len(v) > 4 else 0) * q
        if a.get("arco"): x1, y1, i0, du, alt = a["arco"]; q = min(max((t - i0) / du, 0), 1); x += (x1 - x) * q; y += (y1 - y) * q - alt * math.sin(math.pi * q)
        for p in a.get("pula", []):
            if p <= t < p + .35: y -= 90 * math.sin((t - p) / .35 * math.pi)
        if a.get("boia"): y += math.sin(t * 2.6 + a.get("fase", 0)) * a["boia"]; x += math.sin(t * 1.6 + a.get("fase", 0)) * a["boia"] * .7; rot += math.sin(t * 2 + a.get("fase", 0)) * a.get("inclina", 0)
        if a.get("corre_agua"): x += -(t * a["corre_agua"]) % (200 * s) - 100 * s
        if a.get("treme"): x += math.sin(t * 60) * 6
        if a.get("cresce"): s *= 1 + (a["cresce"] - 1) * min(1, tt / a.get("dur_cresce", 2))
        if s <= .02: return
        if a.get("sombra", vivo) and not a.get("vai") and not a.get("arco") and e != "cima":
            r = 210 * s; o = Image.new("RGBA", (int(2 * r), int(r * .3)), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((0, 0, o.width - 1, o.height - 1), fill=(0, 0, 0, 70)); colar(c, o, x - r, a.get("y", 1660) - r * .16)
        if not vivo:
            im = objeto(ident, max(8, round(altura(ident) * s)))
            if ex != 1: im = im.resize((round(im.width * ex), round(im.height * ey)), Image.BILINEAR)
            if a.get("espelhar"): im = im.transpose(Image.FLIP_LEFT_RIGHT)
            if a.get("alfa") is not None: im = transparente(im, a["alfa"])
            if rot: m = y - im.height / 2; im = im.rotate(-rot, expand=True, resample=Image.BILINEAR); return colar(c, im, x - im.width / 2, m - im.height / 2)
            return colar(c, im, x - im.width / 2, y - im.height)
        tq = math.floor(t * PASSO + 1e-6) / PASSO; tr = [(t0, a["id"])] + [(q["t"], q["id"]) for q in a.get("troca", [])]
        ident, an, salto = animacao.quadro(tr, max(tq, t0), boca if a.get("fala", True) else None, sem); y -= salto * s; s2 = s
        # só desenha o pedaço que aparece na tela
        m = 0 if rot else 1; fx = -1 if a.get("espelhar") else 1
        bx = sorted(((0 - x) / s2 * fx, (W - x) / s2 * fx)); x0, x1 = (max(PX0, bx[0] - 4), min(PX1, bx[1] + 4)) if m else (PX0, PX1); y0, y1 = (max(PY0, (0 - y) / s2 + PE - 4), min(PY1, (H - y) / s2 + PE + 4)) if m else (PY0, PY1)
        if x1 - x0 < 2 or y1 - y0 < 2: return
        cv = (ident, tq, round(s2, 3), boca, round(x0), round(y0), round(x1), round(y1)); im = self._ult.get(id(a))
        if not im or im[0] != cv:
            corpo = pedrao.desenho(ident, an)[0]; w, h = (x1 - x0), (y1 - y0)
            im = (cv, SVG.raster(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x0} {y0} {w} {h}">{corpo}</svg>', w * s2, h * s2)); self._ult[id(a)] = im
        im = im[1]
        if fx < 0: im = im.transpose(Image.FLIP_LEFT_RIGHT); x0 = -x1
        if rot: im = im.rotate(-rot, expand=True, resample=Image.BILINEAR); cy = y + ((y0 + y1) / 2 - PE) * s2; return colar(c, im, x - im.width / 2, cy - im.height / 2)
        colar(c, im, x + x0 * s2, y + (y0 - PE) * s2)

    def cena(self, c0, t, d, T=0, dv=0, k=None):
        pl, ini, fim = c0, 0, d
        for q in c0.get("cortes", []):
            if t >= q["_t"]: pl = {**c0, **q}; ini = q["_t"]
            else: fim = q["_t"]; break
        tl = t - ini; dp = max(fim - ini, .1); boca = None
        if k and self.quem(c0) == "pedrao":
            e = self.envelope(k); n = int((t - c0.get("espera", .12)) * PASSO + 1e-6); boca = round(float(e[n]), 2) if 0 <= n < len(e) else 0.0
        ho = pl.get("hora", 0); ho = ho[0] + (ho[1] - ho[0]) * min(max((t - ho[2]) / ho[3], 0), 1) if isinstance(ho, list) else ho
        tq = math.floor((T + .001) * 15) / 15; cv = (pl["fundo"], tq, round(ho, 3)); b = self._ult.get("fundo")
        if not b or b[0] != cv: b = (cv, fundo(pl["fundo"], tq, ho)); self._fundo = b
        self._ult["fundo"] = b; c = b[1].copy()
        if pl.get("desfoque"): c = c.filter(ImageFilter.BoxBlur(pl["desfoque"]))
        if pl.get("escurecer"): c.alpha_composite(Image.new("RGBA", (W, H), INK + (pl["escurecer"],)))
        ta = tl if "atores" in pl and pl is not c0 and any("atores" in q and q["_t"] == ini for q in c0.get("cortes", [])) else t
        for j, a in enumerate(pl.get("atores", [])): self.ator(c, a, ta, boca, int(T0(self, c0)) + j)
        if pl.get("particulas"): particulas(c, pl["particulas"], ta)
        cam = pl.get("camera", {}); z0, z1 = cam.get("zoom", [1.0, 1.07]); z = z0 + (z1 - z0) * (suave(tl / cam["em"]) if cam.get("em") else tl / dp)
        fx, fy = cam.get("foco", [W / 2, 1150]); f2 = cam.get("para", [fx, fy]); q = suave(tl / cam.get("em", dp)); fx += (f2[0] - fx) * q; fy += (f2[1] - fy) * q; tre = any(a <= t < b for a, b in cam.get("tremer", []))
        z = max(z, 1.04 if tre else 1.012); w, h = W / z, H / z      # câmera na mão: nunca trava
        x = min(max(fx - w / 2 + 5 * math.sin(T * 1.7) + (math.sin(t * 70) * 16 if tre else 0), 0), W - w); y = min(max(fy - h / 2 + 6 * math.sin(T * 1.3) + (math.cos(t * 83) * 16 if tre else 0), 0), H - h)
        c = c.resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h))
        for g in pl.get("tags", []):
            if g.get("t", 0) <= t < g.get("ate", 1e9): placa(c, g["texto"], g.get("x", W / 2), g.get("y", 420), g.get("tam", 64), CORES[g.get("cor", "branco")], CORES[g.get("cor_texto", "preto")], g.get("rot", -3) + 1.5 * math.sin(T * 5), mola((t - g.get("t", 0)) / .3))
        return c

    def encerramento(self, c0, t, d, T, dv, k):
        c = self.cena(dict(c0, desfoque=8, escurecer=110, tags=[]), t, d, T, dv, k); e = mola(t / .35)
        if e > .02:
            p = 1 + .03 * math.sin(T * 6); texto(c, "PEDRÃO", W / 2, 330 + 8 * math.sin(T * 3), 190 * e * p, CORES["amarelo"], 14); texto(c, "SOBREVIVE?", W / 2, 530 + 8 * math.sin(T * 3 + 1), 190 * e * p, CORES["branco"], 14)
        placa(c, "COMENTA O QUE VOCÊ ACHA", W / 2, 1690, 78, CORES["vermelho"], CORES["branco"], -2 + 1.5 * math.sin(T * 5), mola((t - .4) / .35) * (1 + .03 * math.sin(T * 7)))
        return c

    def _cru(self, i, T):
        a, b, c0, dv = self.tl[i]; t = min(T, b - 1e-6) - a; return (self.encerramento if c0["tipo"] == "encerramento" else self.cena)(c0, t, b - a, T, dv, self.chave(i) if c0.get("fala") else None)
    def quadro(self, T):
        i = next((n for n, x in enumerate(self.tl) if T < x[1]), len(self.tl) - 1); a, b, c0, _ = self.tl[i]; c = self._cru(i, T); t = T - a; tr = c0.get("transicao")
        if tr and i and t < TRANS:
            if getattr(self, "_ant", (None,))[0] != i: v = self._ult; self._ult = {}; self._ant = (i, self._cru(i - 1, a - 1 / FPS)); self._ult = v
            c = transicao(tr, self._ant[1], c, t / TRANS)
        for m, n, g, quem in self.leg:
            if m <= T < n: texto(c, g, W / 2, c0.get("legenda_y", 1500), 118 * (.86 + .14 * mola((T - m) / .12)), CORES["amarelo" if quem == "pedrao" else "branco"], borda=12); break
        return c.convert("RGB")

    # ---------------------------------------------------------------- saída
    def capa(self):
        k = self.d.get("capa", {}); c = self.cena({"fundo": k.get("fundo", self.cenas[0]["fundo"]), "hora": k.get("hora", 0), "atores": k.get("atores", [{"id": k.get("ator", "frente:panico:desespero"), "escala": 1.15}]), "camera": {"zoom": [1, 1]}}, 0.5, 1)
        for i, l in enumerate(k.get("texto", ["PEDRÃO", "SOBREVIVE?"])): texto(c, l, W / 2, 330 + 190 * i, 180, CORES["amarelo" if i == 0 else "branco"], 14)
        c.convert("RGB").save(os.path.join(self.dir, "capa.jpg"), quality=92)
    def render(self):
        """Só entrega video.mp4 se passar antes E depois. Reprovado, não sobra arquivo de vídeo."""
        final = os.path.join(self.dir, "video.mp4")
        if os.path.exists(final): os.remove(final)
        er = self.problemas()
        if er: raise SystemExit("REPROVADO\n- " + "\n- ".join(er))
        if not self.conferir_voz(): raise SystemExit("REPROVADO: sem todas as vozes não existe vídeo")
        self.montar(); lon = [f"{a:.1f}s a {b:.1f}s" for a, b in self.planos[:-1] if b - a > REG["plano_max_s"]]
        if lon: raise SystemExit("REPROVADO: plano parado tempo demais (" + ", ".join(lon) + "). Divida com 'cortes'.")
        tmp = os.path.join(self.dir, "partes"); os.makedirs(tmp, exist_ok=True); tarefas = [(self.arq, i, a, min(a + 60, round(e * FPS))) for i, (s, e, _, _) in enumerate(self.tl) for a in range(round(s * FPS), round(e * FPS), 60)]
        with ProcessPoolExecutor(os.cpu_count()) as ex: partes = list(ex.map(_parte, tarefas))
        lista = os.path.join(tmp, "lista.txt"); open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
        import audio, conferir
        wav = os.path.join(self.dir, "audio.wav"); audio.mix(self, wav); ras = os.path.join(tmp, "rascunho.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", audio.filtro_volume(wav), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", ras], check=True)
        er = conferir.arquivo(self, ras)
        if er: os.remove(ras); raise SystemExit("REPROVADO na conferência do arquivo pronto\n- " + "\n- ".join(er))
        os.replace(ras, final); self.capa(); p = self.d["post"]
        open(os.path.join(self.dir, "legenda.txt"), "w", encoding="utf-8").write(f'{p["descricao"]}\n\n{FRASE_FINAL}\n\n{" ".join(p["hashtags"])}\n'); print("APROVADO", final, f"{self.total:.1f}s")

def T0(v, c0): return next((a * 10 for a, _, c, _ in getattr(v, "tl", []) if c is c0 or c.get("fala") == c0.get("fala")), 0)
TRANS = .4
def transicao(tipo, a, b, q):
    if tipo == "chicote":
        k = suave(q); x = int(W * k); c = Image.new("RGBA", (W, H)); c.paste(a, (-x, 0)); c.paste(b, (W - x, 0)); f = int(70 * math.sin(math.pi * q)); return c.resize((max(8, W // (1 + f // 4)), H), Image.BILINEAR).resize((W, H), Image.BILINEAR) if f > 4 else c
    if tipo == "coxinha":      # abre no formato da coxinha
        h = int(20 + 5200 * q ** 2.2); m = objeto("objeto:coxinha", 400).getchannel("A").resize((int(h * .9), h)); k = Image.new("L", (W, H), 0); k.paste(m, (int(W / 2 - m.width / 2), int(1050 - h * .58))); return Image.composite(b, a, k)
    if tipo == "onda":         # a água cobre a tela
        c = (a if q < .5 else b).copy(); im = objeto("objeto:onda", 2300); y = H + 100 - (H + 500) * suave(q * 2) if q < .5 else -400 - 2300 * 0 + (H + 700) * suave(q * 2 - 1) ; colar(c, im, W / 2 - im.width / 2 + 300 * q, y); return c
    if tipo == "zoom":
        z = 1 + 1.6 * q * q; w, h = W / z, H / z; y = min(max(1000 - h * .52, 0), H - h); k = a.resize((W, H), Image.BILINEAR, box=(W / 2 - w / 2, y, W / 2 + w / 2, y + h)); return Image.blend(k, b, suave(q))
    raise ValueError(f"transição desconhecida: {tipo}")

_V = {}
def _parte(job):
    arq, i, n0, n1 = job
    if arq not in _V: _V[arq] = Video(arq); _V[arq].montar()
    v = _V[arq]; out = os.path.join(v.dir, "partes", f"{n0:05d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(v.quadro(n / FPS + 1e-4).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(f"falha ao codificar a cena {i}")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    v, modo = Video(sys.argv[1]), sys.argv[2]
    if modo == "blocos":
        for k, c in v.blocos(): print(f"{k}\t{v.quem(c)}\t{v.perfil(c)}\t{c['fala']}")
    elif modo == "voz": sys.exit(0 if v.conferir_voz() else 1)
    elif modo == "validar":
        er = v.problemas()
        if er: raise SystemExit("REPROVADO\n- " + "\n- ".join(er))
        print("aprovado nas regras do roteiro")
    elif modo == "quadros":
        v.montar(); os.makedirs(os.path.join(v.dir, "teste"), exist_ok=True)
        for T in map(float, sys.argv[3:]): v.quadro(T).save(os.path.join(v.dir, "teste", f"{T:05.1f}.jpg"), quality=88)
        print(f"duração {v.total:.1f}s; cenas em " + " ".join(f"{a:.1f}" for a, *_ in v.tl))
    elif modo == "video": v.render()
    else: raise SystemExit(__doc__)
