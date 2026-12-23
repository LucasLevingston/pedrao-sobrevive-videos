---
name: pedrao-temas
description: Organiza os temas e a fila de vídeos do Pedrão Sobrevivência no GitHub. Use para "qual o próximo vídeo do Pedrão", "lista de episódios", "novas ideias pro Pedrão", mudar a ordem, adicionar ou descartar temas.
---

# Temas e fila do Pedrão

Fonte: `temas/temas.json` no repositório `LucasLevingston/pedrao-sobrevive-videos`. `PROXIMO.md` e `TEMAS.md` são gerados; nunca edite à mão. Atualize a `main` antes de mudar e envie depois.

```bash
python3 ferramentas/fila.py proximo
python3 ferramentas/fila.py listar [status]
python3 ferramentas/fila.py mover <id> <posicao>
python3 ferramentas/fila.py tirar <id>
python3 ferramentas/fila.py status <id> <status> [campo=valor]
python3 ferramentas/fila.py novo '{"id":"...","titulo":"...","categoria":"...","cenario":"...","gancho":"...","comida":"...","final_em_aberto":"..."}'
```

## Criar temas
- Situação de sobrevivência que se entende numa frase, com perigo claro e uma tentação de comida.
- O final deixa dúvida real, para caber a pergunta "Comenta o que você acha, pedrão sobrevive?".
- Categorias: natureza, apocalipse, ficcao, terror, cotidiano.
- Cenário: um dos que existem no kit (ilha, floresta, gelo, oficina, cozinha) ou `novo:<nome>`.
- Compare com todos os temas existentes; não repita premissa nem final.
- Ideias originais, só do universo do Pedrão. Nada de outros canais, marcas, pessoas reais ou personagens conhecidos.

## Ordenar
O pedido do usuário manda. Sem pedido: evite duas categorias iguais seguidas, ponha antes temas ligados a uma data próxima e intercale os que exigem cenário novo. Mantenha pelo menos 7 na fila; abaixo disso, promova ideias e diga quais.

Responda com o próximo vídeo primeiro e depois a ordem.
