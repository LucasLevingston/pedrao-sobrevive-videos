"""Organização dos temas e do próximo vídeo. Fonte: temas/temas.json. Gera PROXIMO.md e TEMAS.md.

python3 ferramentas/fila.py proximo                       # mostra o próximo vídeo
python3 ferramentas/fila.py listar [status]
python3 ferramentas/fila.py mover <id> <posicao>          # põe na fila nessa posição (1 = próximo)
python3 ferramentas/fila.py tirar <id>                    # volta a ser só ideia
python3 ferramentas/fila.py status <id> <status> [campo=valor ...]   # campos: video, agendado_para, url, id_publicacao, obs
python3 ferramentas/fila.py novo '<json do tema>'
python3 ferramentas/fila.py gerar                         # refaz PROXIMO.md e TEMAS.md
"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ARQ = os.path.join(R, "temas", "temas.json")
STATUS = ["ideia", "na_fila", "em_producao", "pronto", "agendado", "publicado", "descartado"]
ROTULO = dict(zip(STATUS, ["Ideia", "Na fila", "Em produção", "Pronto", "Agendado", "Publicado", "Descartado"]))
CAMPOS = ["video", "agendado_para", "url", "id_publicacao", "obs"]
TEXTO = ["id", "titulo", "categoria", "cenario", "gancho", "comida", "final_em_aberto"]
d = json.load(open(ARQ, encoding="utf-8")); T = {t["id"]: t for t in d["temas"]}
FRASE = json.load(open(os.path.join(R, "config.json"), encoding="utf-8"))["frase_final"]

def tema(i):
    if i not in T: raise SystemExit(f"tema não existe: {i}")
    return T[i]
def cen(t): return t["cenario"][5:] + " (desenhar)" if t["cenario"].startswith("novo:") else t["cenario"]
def proximo():
    """Um vídeo já em produção vem antes da fila."""
    em = [t for t in d["temas"] if t["status"] == "em_producao"]
    return em[0] if em else (T[d["fila"][0]] if d["fila"] else None)
def ficha(t):
    return (f"## {t['titulo']}\n\n- **Código:** `{t['id']}`\n- **Situação:** {ROTULO[t['status']]}\n- **Categoria:** {t['categoria']}\n- **Cenário:** {cen(t)}\n- **Gancho:** {t['gancho']}\n"
            f"- **Comida na história:** {t['comida']}\n- **Final em aberto:** {t['final_em_aberto']}\n- **Última fala:** \"{FRASE}\"\n")
def salvar():
    json.dump(d, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=1); gerar()
def gerar():
    p = proximo(); resto = [T[i] for i in d["fila"] if not p or i != p["id"]]
    s = "# Próximo vídeo\n\n" + (ficha(p) if p else "A fila está vazia. Escolha um tema em [TEMAS.md](TEMAS.md).\n") + "\n# Depois dele\n\n| Ordem | Tema | Categoria | Cenário |\n|---|---|---|---|\n"
    s += "".join(f"| {n} | {t['titulo']} | {t['categoria']} | {cen(t)} |\n" for n, t in enumerate(resto, 2))
    s += "\n*Arquivo gerado por `ferramentas/fila.py`. Para mudar a ordem: `python3 ferramentas/fila.py mover <codigo> <posicao>`.*\n"
    open(os.path.join(R, "PROXIMO.md"), "w", encoding="utf-8").write(s)
    s = f"# Temas do Pedrão Sobrevivência\n\n{len(d['temas'])} temas. O próximo vídeo está em [PROXIMO.md](PROXIMO.md).\n"
    for st in ["em_producao", "na_fila", "pronto", "agendado", "ideia", "publicado", "descartado"]:
        g = [T[i] for i in d["fila"]] if st == "na_fila" else [t for t in d["temas"] if t["status"] == st]
        if not g: continue
        s += f"\n## {ROTULO[st]} ({len(g)})\n\n| Tema | Categoria | Gancho | Final em aberto | Cenário | Código |\n|---|---|---|---|---|---|\n"
        s += "".join(f"| {t['titulo']} | {t['categoria']} | {t['gancho']} | {t['final_em_aberto']} | {cen(t)} | `{t['id']}` |\n" for t in g)
    open(os.path.join(R, "TEMAS.md"), "w", encoding="utf-8").write(s + "\n*Arquivo gerado por `ferramentas/fila.py` a partir de `temas/temas.json`.*\n")

a = sys.argv[1:] or [""]
if a[0] == "proximo": p = proximo(); print(ficha(p) if p else "fila vazia")
elif a[0] == "listar":
    for t in d["temas"]:
        if len(a) < 2 or t["status"] == a[1]: print(f"{t['status']:12} {t['id']:28} {t['titulo']}")
elif a[0] == "mover" and len(a) == 3:
    t = tema(a[1])
    if t["status"] not in ("ideia", "na_fila", "descartado"): raise SystemExit(f"'{t['id']}' já está {ROTULO[t['status']].lower()}; não volta para a fila")
    if t["id"] in d["fila"]: d["fila"].remove(t["id"])
    d["fila"].insert(max(int(a[2]) - 1, 0), t["id"]); t["status"] = "na_fila"; salvar()
elif a[0] == "tirar" and len(a) == 2:
    t = tema(a[1])
    if t["status"] != "na_fila": raise SystemExit("esse tema não está na fila")
    d["fila"].remove(t["id"]); t["status"] = "ideia"; salvar()
elif a[0] == "status" and len(a) >= 3:
    t = tema(a[1])
    if a[2] not in STATUS: raise SystemExit("status válidos: " + ", ".join(STATUS))
    if a[2] == "agendado" and t["status"] in ("agendado", "publicado"): raise SystemExit("BLOQUEADO: esse vídeo já foi agendado ou publicado; não agende de novo")
    for c in a[3:]:
        k, _, v = c.partition("=")
        if k not in CAMPOS: raise SystemExit("campos válidos: " + ", ".join(CAMPOS))
        t[k] = v or None
    if a[2] == "na_fila" and t["id"] not in d["fila"]: d["fila"].append(t["id"])
    if a[2] != "na_fila" and t["id"] in d["fila"]: d["fila"].remove(t["id"])
    t["status"] = a[2]; salvar()
elif a[0] == "novo" and len(a) == 2:
    n = json.loads(a[1]); falta = [k for k in TEXTO if not n.get(k)]
    if falta: raise SystemExit("faltam campos: " + ", ".join(falta))
    if n["id"] in T: raise SystemExit("já existe um tema com esse código")
    t = {k: n[k] for k in TEXTO} | {"status": "ideia", "video": None, "agendado_para": None, "url": None, "id_publicacao": None, "obs": n.get("obs", "")}
    d["temas"].append(t); T[t["id"]] = t; salvar()
elif a[0] == "gerar": gerar()
else: raise SystemExit(__doc__)
