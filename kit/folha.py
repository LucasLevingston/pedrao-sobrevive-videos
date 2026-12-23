"""Gera a folha oficial do personagem em personagem/. Uso: python3 kit/folha.py"""
import io, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
import pedrao as P, cenarios as C
OUT = os.path.join(RAIZ, "personagem"); os.makedirs(OUT, exist_ok=True)
F = lambda s: ImageFont.truetype(os.path.join(RAIZ, "assets", "Anton.ttf"), s)
FUNDO, TINTA, VERM = "#EADFC8", "#1B1420", "#C9403A"

def png(ident, h):
    s = (C if ident.split(":")[0] in ("cenario", "objeto") else P).svg(ident)
    return Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-h", str(h)], input=s.encode(), stdout=subprocess.PIPE, check=True).stdout)).convert("RGBA")

def folha(nome, titulo, itens, cols, h, corte=None):
    """itens: (id, rótulo). corte: fração lateral removida de cada figura."""
    ims = [(png(i, h), r) for i, r in itens]
    cw = max(i.width for i, _ in ims); cx = int(cw * (corte or 0)); cw -= 2 * cx
    lin = -(-len(ims) // cols); M = 50; ch = h + 70
    im = Image.new("RGB", (cols * cw + 2 * M, lin * ch + 150 + M), FUNDO); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.width, 112), fill=TINTA); d.text((M, 56), titulo, font=F(58), fill="#fff", anchor="lm")
    for k, (g, r) in enumerate(ims):
        x, y = M + k % cols * cw, 135 + k // cols * ch
        im.paste(g, (x + (cw - g.width) // 2, y), g)
        d.text((x + cw // 2, y + h + 26), r.upper(), font=F(34), fill=TINTA, anchor="mm")
    im.save(os.path.join(OUT, nome)); print(nome, im.size)

if __name__ == "__main__":
    folha("1_vistas.png", "PEDRÃO · VISTAS", [("frente:em_pe:neutro", "Frente"), ("perfil:parado:neutro", "Perfil"), ("costas:em_pe", "Costas"), ("frente:em_pe:cansado:dano", "Depois do perrengue")], 4, 760, .19)
    ex = ["neutro", "feliz", "fome", "mastigando", "corajoso", "surpresa", "medo", "desespero", "bravo", "culpado", "cansado", "chorando"]
    folha("2_expressoes.png", "PEDRÃO · EXPRESSÕES", [(f"cabeca:{e}", e) for e in ex], 4, 400)
    folha("3_poses.png", "PEDRÃO · POSES", [("frente:acenando:feliz", "Acenando"), ("frente:apontando:surpresa", "Apontando"), ("frente:comendo:mastigando", "Comendo"), ("frente:barriga:fome", "Fome"),
          ("frente:comemorando:feliz", "Felicidade"), ("frente:chave:corajoso", "Corajoso"), ("frente:com_medo:medo", "Medo"), ("frente:panico:desespero", "Desespero"),
          ("perfil:correndo:medo", "Corrida"), ("perfil:fugindo:desespero", "Fuga"), ("frente:caindo:surpresa", "Queda"), ("frente:dando_ombros:culpado", "Não fui eu")], 4, 620, .06)
