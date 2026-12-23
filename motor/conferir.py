"""Confere o ARQUIVO pronto, não a intenção: cada fala precisa ser encontrada no som do vídeo e a imagem precisa se mexer."""
import json, subprocess
import numpy as np
SR = 16000
def _som(p, canais=1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-vn", "-ac", str(canais), "-ar", str(SR), "-f", "s16le", "-"], stdout=subprocess.PIPE).stdout, np.int16).astype(np.float64) / 32768
def achar(ref, x, t, folga=.25):
    """Semelhança (0 a 1) entre a fala original e o som do vídeo no lugar onde ela deveria estar."""
    a = max(0, int((t - folga) * SR)); seg = x[a:a + len(ref) + int(2 * folga * SR)]
    if len(seg) < len(ref) * .8 or not np.any(seg): return 0.0
    n = 1 << (len(seg) + len(ref)).bit_length(); c = np.fft.irfft(np.fft.rfft(seg, n) * np.conj(np.fft.rfft(ref, n)), n)[: int(2 * folga * SR) + 1]; k = int(np.argmax(c)); s = seg[k:k + len(ref)]; r = ref[: len(s)]
    return float((s * r).sum() / (np.linalg.norm(s) * np.linalg.norm(r) + 1e-9))
def arquivo(v, mp4, mostrar=True):
    import video
    q = video.REG; e = []; st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,channels,duration,width,height", "-of", "json", mp4], stdout=subprocess.PIPE).stdout)["streams"]
    vi = [s for s in st if s["codec_type"] == "video"]; au = [s for s in st if s["codec_type"] == "audio"]
    if not au: return ["o vídeo não tem faixa de som"]
    if au[0]["channels"] != 2: e.append("o som não está em estéreo")
    if abs(float(au[0]["duration"]) - float(vi[0]["duration"])) > .3: e.append("som e imagem têm durações diferentes")
    if (vi[0]["width"], vi[0]["height"]) != (1080, 1920): e.append("tamanho diferente de 1080x1920")
    x = _som(mp4)
    for (k, c), (arq, t, quem) in zip(v.blocos(), v.vozes):
        s = achar(_som(arq), x, t)
        if mostrar: print(f"fala {k} ({quem}) ouvida no vídeo: {s:.2f}")
        if s < q["fala_min"]: e.append(f"a fala {k} não foi encontrada no som do vídeo ({s:.2f}): {c['fala']}")
    j = SR // 10; r = 20 * np.log10(np.sqrt((x[: len(x) // j * j].reshape(-1, j) ** 2).mean(1)) + 1e-9); mudo = cur = 0
    for z in r[:-6]: cur = cur + 1 if z < -45 else 0; mudo = max(mudo, cur)
    if mudo > 5: e.append(f"trecho mudo de {mudo/10:.1f}s")
    l = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; lu = float(l[l.rindex("I:"):].split()[1])
    if not -16.5 <= lu <= -12: e.append(f"volume fora do padrão: {lu} LUFS")
    im = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp4, "-vf", "fps=10,scale=108:192", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 192, 108).astype(np.int16)
    mv = np.abs(np.diff(im, axis=0)).mean((1, 2)); jan = np.convolve(mv, np.ones(10) / 10, "valid"); ruim = [i / 10 for i in range(0, len(jan), 10) if jan[i] < q["movimento_min"]]
    if mostrar: print(f"volume {lu} LUFS; movimento médio {mv.mean():.2f}, pior segundo {jan.min():.2f}; {len(v.planos)} planos em {v.total:.0f}s")
    if ruim: e.append("imagem parada demais perto de " + ", ".join(f"{z:.0f}s" for z in ruim))
    return e
