"""Motor dos vídeos do Pedrão. Formato do roteiro em motor/FORMATO.md.

python3 motor/video.py videos/<id>/roteiro.json validar        # regras do canal (inclui a frase final)
python3 motor/video.py videos/<id>/roteiro.json blocos         # lista os blocos de voz: arquivo<TAB>texto
python3 motor/video.py videos/<id>/roteiro.json voz            # confere os áudios recebidos (duração, integridade, volume)
python3 motor/video.py videos/<id>/roteiro.json quadros 1 5 9  # quadros de teste, em segundos
python3 motor/video.py videos/<id>/roteiro.json video          # video.mp4 + capa.jpg + legenda.txt
"""
import io, json, math, os, re, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path[:0] = [AQUI, os.path.join(RAIZ, "kit")]
import cenarios, pedrao  # noqa: E402
CFG = json.load(open(os.path.join(RAIZ, "config.json"), encoding="utf-8"))
FRASE_FINAL = CFG["frase_final"]
W, H, FPS = 1080, 1920, 30
INK = (27, 20, 32)
CORES = {"amarelo": (255, 214, 64), "vermelho": (214, 62, 56), "azul": (92, 140, 196), "verde": (110, 190, 100), "branco": (255, 255, 255), "preto": INK, "creme": (241, 231, 208)}

@lru_cache(None)
def fonte(s): return ImageFont.truetype(os.path.join(RAIZ, "assets", "Anton.ttf"), max(8, int(s)))
@lru_cache(96)
def sprite(ident, h):
    """Desenho rasterizado na altura h (Pedrão: 1000 de altura = escala 1)."""
    mod = cenarios if ident.split(":")[0] in ("cenario", "objeto") else pedrao
    p = subprocess.run(["rsvg-convert", "-h", str(h)], input=mod.svg(ident).encode(), stdout=subprocess.PIPE, check=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
def altura(ident):
    if ident.startswith("objeto:"): return float(cenarios.OBJETOS[ident.split(":")[1]]()[1].split()[3])
    return float(pedrao.desenho(ident)[1].split()[3])
def suave(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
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

class Video:
    def __init__(self, arq):
        self.arq = os.path.abspath(arq); self.dir = os.path.dirname(self.arq)
        self.d = json.load(open(self.arq, encoding="utf-8")); self.cenas = self.d["cenas"]; self.vozdir = os.path.join(self.dir, "voz")

    # ---------------------------------------------------------------- regras
    def problemas(self):
        e = []
        if not self.cenas or self.cenas[-1].get("tipo") != "encerramento": e.append("a última cena precisa ser do tipo 'encerramento'")
        elif self.cenas[-1].get("fala") != FRASE_FINAL: e.append(f"a fala do encerramento precisa ser exatamente: {FRASE_FINAL}")
        if any(c.get("tipo") == "encerramento" for c in self.cenas[:-1]): e.append("só a última cena pode ser 'encerramento'")
        for i, c in enumerate(self.cenas):
            n = len(c.get("fala", "")); m = CFG["voz"]["max_caracteres_bloco"]
            if n > m: e.append(f"cena {i}: fala com {n} caracteres; divida em blocos de até {m}")
            for a in ([{"id": "cenario:" + c.get("fundo", "")}] + [{"id": x} for x in self.ids(c)]):
                try: (cenarios if a["id"].startswith(("cenario:", "objeto:")) else pedrao).svg(a["id"])
                except (KeyError, ValueError): e.append(f"cena {i}: o kit não tem '{a['id']}'")
        if not any(x.split(":")[0] in ("frente", "perfil", "costas", "cabeca") for c in self.cenas for x in self.ids(c)): e.append("o Pedrão não aparece em nenhuma cena")
        for k in ("titulo", "descricao", "hashtags"):
            if not self.d.get("post", {}).get(k): e.append(f"falta post.{k}")
        return e
    def ids(self, c): return [i for a in c.get("atores", []) for i in [a["id"]] + [t["id"] for t in a.get("troca", [])]]

    # ---------------------------------------------------------------- voz
    def blocos(self): return [(f"{i:02d}", c["fala"]) for i, c in enumerate(self.cenas) if c.get("fala")]
    def wav(self, k): return os.path.join(self.vozdir, k + ".wav")
    def conferir_voz(self):
        ok = True
        for k, t in self.blocos():
            try:
                w = wave.open(self.wav(k)); n = w.getnframes(); d = n / w.getframerate()
                assert w.getsampwidth() == 2, "o áudio precisa ser WAV 16 bits"
                x = np.frombuffer(w.readframes(n), np.int16) / 32768; pico = np.abs(x).max() if len(x) else 0; cps = len(t) / max(d, .01)
                er = [m for c, m in [(d < .4, "curto demais"), (pico < .05, "quase mudo"), (pico >= .999 and (np.abs(x) > .999).mean() > .002, "estourado"), (cps > 28, "rápido demais, pode ter cortado texto"), (cps < 6, "lento demais, pode ter silêncio ou repetição")] if c]
            except (OSError, EOFError, wave.Error, AssertionError) as ex: er, d = [str(ex) or "arquivo inválido"], 0
            ok &= not er; print(k, f"{d:.2f}s", "REFAZER: " + "; ".join(er) if er else "ok", "|", t)
        return ok

    # ---------------------------------------------------------------- linha do tempo
    def montar(self):
        t = 0.0; self.tl, self.vozes, self.leg = [], [], []
        for i, c in enumerate(self.cenas):
            c.setdefault("tipo", "cena"); d = 0; p = self.wav(f"{i:02d}")
            if c.get("fala"):
                if not os.path.exists(p): raise SystemExit(f"falta o áudio do bloco {i:02d} em {self.vozdir}")
                w = wave.open(p); d = w.getnframes() / w.getframerate(); self.vozes.append((p, t + .15))
                if c["tipo"] != "encerramento": self.leg += self.legendas(c["fala"], t + .15, d)
            fim = 1.6 if c["tipo"] == "encerramento" else .2
            dur = round(max(d + .15 + fim, c.get("min", 1.2)) * FPS) / FPS
            self.tl.append((t, t + dur, c, d)); t += dur
        self.total = t
    def legendas(self, fala, t0, d):
        gs, cur = [], []
        for w in fala.upper().split():
            cur.append(w)
            if len(cur) == 3 or w[-1] in ".,?!:" or len(" ".join(cur)) > 13: gs.append(" ".join(cur)); cur = []
        if cur: gs.append(" ".join(cur))
        tot = sum(map(len, gs)); out = []
        for g in gs: L = len(g) / tot * d; out.append((t0, t0 + L, g.strip(".,:"))); t0 += L
        return out

    # ---------------------------------------------------------------- desenho
    def ator(self, c, a, t):
        t0 = a.get("t", 0)
        if t < t0 or t >= a.get("ate", 1e9): return
        ident = a["id"]; tt = t - t0; tr = 0
        for x in a.get("troca", []):
            if t >= x["t"]: ident, tr = x["id"], x["t"]
        x, y, s = a.get("x", W / 2), a.get("y", 1660), a.get("escala", 1.0); k = suave(tt / a.get("dur", .5)); e = a.get("entra")
        if e == "esquerda": x = -500 + (x + 500) * k
        elif e == "direita": x = W + 500 - (W + 500 - x) * k
        elif e == "cima": y = -100 + (y + 100) * min(1, (tt / .35) ** 2)
        elif e == "baixo": y = H + 1000 - (H + 1000 - y) * k
        elif e == "pop": s *= max(.02, mola(tt / .35))
        if a.get("vai"):   # [x, y, inicio, duracao]: desloca durante a cena
            vx, vy, vi, vd = a["vai"]; q = min(max((t - vi) / vd, 0), 1); x += (vx - x) * q; y += (vy - y) * q
        for p in a.get("pula", []):
            if p <= t < p + .35: y -= 90 * math.sin((t - p) / .35 * math.pi)
        if a.get("corre"): y -= abs(math.sin(t * 13)) * 34
        if a.get("boia"): y += math.sin(t * 2.1 + a.get("fase", 0)) * a["boia"]; x += math.sin(t * 1.3 + a.get("fase", 0)) * a["boia"] * .7
        if a.get("treme"): x += math.sin(t * 60) * 6
        base = sprite(ident, max(8, round(altura(ident) * s)))
        # respiração e "amassadinha" na troca de pose
        sy = 1 + (.008 * math.sin(t * 3.2) if not a.get("parado") else 0)
        if a.get("troca") and tr and t - tr < .18: sy -= .06 * math.sin((t - tr) / .18 * math.pi)
        pe = 28 * s if not ident.startswith("objeto:") else 0
        rot = a.get("rot", 0) + a.get("gira", 0) * tt
        im = base if abs(sy - 1) < 1e-3 else base.resize((round(base.width / sy), round(base.height * sy)), Image.BILINEAR)
        if a.get("espelhar"): im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if rot:
            meio = y - im.height / 2; im = im.rotate(-rot, expand=True, resample=Image.BICUBIC); return colar(c, im, x - im.width / 2, meio - im.height / 2)
        if a.get("sombra", not ident.startswith("cabeca")) and not a.get("vai") and e != "cima":
            r = 210 * s if pe else im.width * .36; o = Image.new("RGBA", (int(2 * r), int(r * .3)), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((0, 0, o.width - 1, o.height - 1), fill=(0, 0, 0, 70))
            colar(c, o, x - r, a.get("y", 1660) - r * .16)
        colar(c, im, x - im.width / 2, y - im.height + pe)

    def cena(self, c0, t, d):
        c = sprite("cenario:" + c0["fundo"], H).copy()
        if c0.get("desfoque"): c = c.filter(ImageFilter.BoxBlur(c0["desfoque"]))
        if c0.get("escurecer"): c.alpha_composite(Image.new("RGBA", (W, H), INK + (c0["escurecer"],)))
        for a in c0.get("atores", []): self.ator(c, a, t)
        cam = c0.get("camera", {}); z0, z1 = cam.get("zoom", [1.0, 1.05]); z = z0 + (z1 - z0) * (suave(t / cam["em"]) if cam.get("em") else t / d)
        fx, fy = cam.get("foco", [W / 2, 1200]); tre = any(a <= t < b for a, b in cam.get("tremer", []))
        if z > 1.001 or tre:
            z = max(z, 1.03 if tre else 1); w, h = W / z, H / z
            x = min(max(fx - w / 2 + (math.sin(t * 70) * 14 if tre else 0), 0), W - w); y = min(max(fy - h / 2 + (math.cos(t * 83) * 14 if tre else 0), 0), H - h)
            c = c.resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h))
        for g in c0.get("tags", []):
            if g.get("t", 0) <= t < g.get("ate", 1e9):
                placa(c, g["texto"], g.get("x", W / 2), g.get("y", 420), g.get("tam", 64), CORES[g.get("cor", "branco")], CORES[g.get("cor_texto", "preto")], g.get("rot", -3), mola((t - g.get("t", 0)) / .3))
        return c

    def encerramento(self, c0, t, d):
        c = self.cena(dict(c0, desfoque=8, escurecer=120, tags=[]), t, d)
        e = mola(t / .35)
        if e > .02:
            texto(c, "PEDRÃO", W / 2, 330, 190 * e, CORES["amarelo"], 14); texto(c, "SOBREVIVE?", W / 2, 530, 190 * e, CORES["branco"], 14)
        placa(c, "COMENTA O QUE VOCÊ ACHA", W / 2, 1740 - 60, 78, CORES["vermelho"], CORES["branco"], -2, mola((t - .4) / .35) * (1 + .025 * math.sin(t * 7)))
        return c

    def quadro(self, T):
        for a, b, c0, _ in self.tl:
            if T < b: break
        t = min(T, b - 1e-6) - a; c = (self.encerramento if c0["tipo"] == "encerramento" else self.cena)(c0, t, b - a)
        for i, j, g in self.leg:
            if i <= T < j: texto(c, g, W / 2, c0.get("legenda_y", 1500), 118 * (.88 + .12 * mola((T - i) / .12)), borda=12); break
        return c.convert("RGB")

    # ---------------------------------------------------------------- saída
    def capa(self):
        k = self.d.get("capa", {}); c = self.cena({"fundo": k.get("fundo", self.cenas[0]["fundo"]), "atores": k.get("atores", [{"id": k.get("ator", "frente:panico:desespero"), "escala": 1.15}]), "camera": {"zoom": [1, 1]}}, 0.5, 1)
        for i, l in enumerate(k.get("texto", ["PEDRÃO", "SOBREVIVE?"])): texto(c, l, W / 2, 330 + 190 * i, 180, CORES["amarelo" if i == 0 else "branco"], 14)
        c.convert("RGB").save(os.path.join(self.dir, "capa.jpg"), quality=92)
    def render(self):
        tmp = os.path.join(self.dir, "partes"); os.makedirs(tmp, exist_ok=True)
        with ProcessPoolExecutor(os.cpu_count()) as ex: partes = list(ex.map(_parte, [(self.arq, i) for i in range(len(self.tl))]))
        lista = os.path.join(tmp, "lista.txt"); open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
        import audio
        wav = os.path.join(self.dir, "audio.wav"); audio.mix(self, wav); out = os.path.join(self.dir, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], check=True)
        self.capa(); p = self.d["post"]
        open(os.path.join(self.dir, "legenda.txt"), "w", encoding="utf-8").write(f'{p["descricao"]}\n\n{FRASE_FINAL}\n\n{" ".join(p["hashtags"])}\n')
        print("ok", out, f"{self.total:.1f}s")

def _parte(job):
    v = Video(job[0]); v.montar(); a, b, _, _ = v.tl[job[1]]; out = os.path.join(v.dir, "partes", f"{job[1]:02d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for n in range(round(a * FPS), round(b * FPS)): p.stdin.write(v.quadro(n / FPS + 1e-4).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(f"falha ao codificar a cena {job[1]}")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    v, modo = Video(sys.argv[1]), sys.argv[2]
    if modo == "blocos":
        for k, t in v.blocos(): print(f"{k}\t{t}")
        sys.exit()
    if modo == "voz": sys.exit(0 if v.conferir_voz() else 1)
    er = v.problemas()
    if er and modo in ("validar", "video"): raise SystemExit("REPROVADO\n- " + "\n- ".join(er))
    if modo == "validar": print("aprovado nas regras automáticas"); sys.exit()
    if modo == "video" and not v.conferir_voz(): raise SystemExit("REPROVADO: refaça os blocos de voz indicados")
    v.montar()
    if modo == "quadros":
        os.makedirs(os.path.join(v.dir, "teste"), exist_ok=True)
        for T in map(float, sys.argv[3:]): v.quadro(T).save(os.path.join(v.dir, "teste", f"{T:05.1f}.jpg"), quality=88)
        print(f"duração {v.total:.1f}s; cenas em " + " ".join(f"{a:.1f}" for a, *_ in v.tl))
    elif modo == "video": v.render()
    else: raise SystemExit(__doc__)
