# Formato do `roteiro.json`

Cada vídeo mora em `videos/<codigo-do-tema>/roteiro.json`. Uma cena = um bloco de voz. A duração sai do áudio. `"voz": "03"` dá nome ao bloco; `"quem": "pedrao"` faz a fala ser dele, com a boca mexendo (padrão: narrador). O Pedrão precisa falar pelo menos uma vez.

```json
{
  "cenas": [
    {"fundo": "ilha", "fala": "Pedrão acordou numa ilha deserta.",
     "atores": [{"id": "frente:em_pe:cansado:dano", "x": 400, "troca": [{"t": 1.6, "id": "frente:apontando:fome:dano"}]}],
     "tags": [{"texto": "DIA 1", "y": 300, "cor": "amarelo"}],
     "camera": {"zoom": [1, 1.1]}},
    {"tipo": "encerramento", "fundo": "ilha", "fala": "Comenta o que você acha, pedrão sobrevive?",
     "atores": [{"id": "frente:com_medo:desespero:dano", "treme": true}]}
  ],
  "capa": {"fundo": "ilha", "ator": "frente:panico:desespero", "texto": ["PEDRÃO", "SOBREVIVE?"]},
  "post": {"titulo": "...", "descricao": "...", "hashtags": ["#pedraosobrevive"]}
}
```

A última cena é sempre `encerramento`, com a frase final exata do `config.json`. A tela dela é montada pelo motor.

## Cena
`fundo`, `fala`, `atores`, `tags`, `camera`, `sons`, `min` (duração mínima), `tensao: true` (trilha tensa), `escurecer` (0 a 255), `desfoque`, `legenda_y` (padrão 1500).

## Atores
- Pedrão: `frente:<pose>:<expressao>[:dano]`, `perfil:<pose>:<expressao>[:dano]`, `costas:em_pe`, `cabeca:<expressao>`.
  - Poses de frente: em_pe, acenando, apontando, comemorando, barriga, comendo, com_medo, chave, dando_ombros, panico, caindo.
  - Poses de perfil (olha para a direita): parado, andando, correndo, fugindo.
  - Expressões: neutro, feliz, fome, medo, desespero, surpresa, corajoso, bravo, culpado, mastigando, cansado, chorando.
  - `dano`: macacão rasgado, quando a história justificar. Depois de rasgar, continua rasgado até o fim do vídeo.
- Objetos: `objeto:` geladeira, geladeira_fechada, geladeira_vazia, geladeira_barco, onda, navio, fogueira, barbatana, coxinha, chave.
- `x` = centro, `y` = pés (padrão 1660), `escala` (1 = tamanho normal), `t`/`ate` = quando aparece e some.
- `entra`: esquerda, direita, cima, baixo, pop. `vai`: [x, y, início, duração]. `troca`: [{t, id}]. `pula`: [segundos]. `boia` (balanço em pixels, com `fase`), `corre`, `treme`, `espelhar`, `rot` (graus), `sombra: false`, `gira` (graus por segundo).

Cenários animados (só eles passam na validação): ilha, mar_noite, fundo_mar, dentro_geladeira, padaria. O que faltar é desenhado em `kit/cenarios.py`, no mesmo traço.

## Movimento (obrigatório)
- `cortes`: [{"f": 0.55, ...}] troca fundo, atores, câmera, tags ou sons no meio da fala (`f` = fração do áudio; `t` = segundos). Nenhum plano passa de 3,4 s.
- `transicao` na cena: chicote, coxinha, onda, zoom. `hora`: 0 dia, 1 noite, ou [de, para, início, duração]. `particulas`: [{tipo, x, y, t, n}] (areia, agua, migalha, brilho, bolha, lagrima).

## Som (obrigatório)
O comando `video` recusa gerar sem todas as vozes, com o áudio certo de quem fala, e no fim procura cada fala dentro do arquivo pronto.

## Tags, câmera e sons
- `tags`: [{texto, x, y, t, ate, tam, cor, cor_texto, rot}]. Cores: amarelo, vermelho, azul, verde, branco, preto, creme.
- `camera`: `zoom` [início, fim], `em` (segundos do zoom rápido), `foco` [x, y], `tremer` [[início, fim]].
- `sons`: [[t, nome]]: pop, whoosh, ding, thud, ronco, agua, splash, crunch, tada, fail. Entradas e tags já têm som.

Área segura: nada importante acima de y=200 nem abaixo de y=1720.
