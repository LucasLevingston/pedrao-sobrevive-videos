---
name: pedrao-video
description: Produz vídeos do canal Pedrão Sobrevive, do roteiro à publicação. Use quando pedirem "vídeo do Pedrão", "próximo vídeo do Pedrão", "Pedrão sobrevive", mudar o visual do Pedrão, ou gravar a voz, revisar ou agendar um vídeo dele.
---

# Produzir um vídeo do Pedrão

Cada execução produz **um** vídeo vertical (1080x1920), original e engraçado, com o Pedrão como protagonista.

## Regras que não mudam
Só uma autorização explícita do usuário no chat altera estes pontos. Passe-os a todo agente que participar.

1. **Final.** A última fala de TODO vídeo é, exatamente: **"Comenta o que você acha, pedrão sobrevive?"** Nada vem depois. A história para com o destino do Pedrão em aberto.
2. **Personagem.** Pedrão é gordão, careca, de barba cheia, peludo e usa macacão de mecânico. Leia `references/personagem.md`.
3. **Vozes.** Narrador: "voz braba dos shorts". Falas do próprio Pedrão: "Pedrão (voz real)" (criada do áudio do usuário). As duas no VoiceStudio local, um bloco por vez. O Pedrão fala em todo vídeo. Leia `references/voz.md`. Nunca troque por outra voz ou ferramenta.
6. **Nunca sem som.** Só entregue o `video.mp4` que o comando `video` aprovar. Não monte prévia por fora do motor, não use silêncio ou áudio provisório no lugar de uma fala e não chame `render` por outro caminho. Faltou voz: não há vídeo, só quadros parados.
7. **Nada parado.** Pedrão se mexe o tempo todo, o cenário tem camadas em movimento e nenhum plano passa de 3,4 s sem corte. A história muda de imagem: hora do dia, maré, lugar, ângulo, objeto que vira outra coisa.
4. **Publicação.** Publer, 1 vídeo por dia às 12h (America/Sao_Paulo). Leia `references/publicacao.md`.
5. **Canal próprio.** Use só personagens, temas, arquivos e perfis do Pedrão Sobrevive. Não misture com outros canais do usuário.

## 0. Preparar
1. Anexe `LucasLevingston/pedrao-sobrevive-videos` com acesso de escrita, clone, atualize a `main` e rode `bash setup.sh`.
2. Leia `config.json`, `PROXIMO.md` e `motor/FORMATO.md`. Se a `main` não tiver `PROXIMO.md`, pare e avise que a organização do canal ainda não entrou na `main`.
3. Se `config.json > personagem.status` não for `aprovado`, não produza vídeo. Mostre as folhas de `personagem/` e peça a avaliação. Quando o usuário aprovar no chat, grave `aprovado` e siga.

## 1. Tema
Use o tema que o usuário pediu; sem pedido, use `python3 ferramentas/fila.py proximo`. Marque `fila.py status <id> em_producao` e envie a mudança, para outra sessão não repetir o tema.

## 2. Roteiro
Delegue ao agente `roteirista` ou, sem agentes, faça você. Siga `references/roteiro.md` e grave `videos/<id>/roteiro.json`. Depois rode:
```bash
python3 motor/video.py videos/<id>/roteiro.json validar
```

## 3. Voz
Siga `references/voz.md`: gere cada bloco, traga para `videos/<id>/voz/` e rode o comando `voz` até todos saírem `ok`. Se o VoiceStudio não responder, pare aqui, preserve o que já existe e apresente o diagnóstico.

## 4. Animação
Delegue ao agente `animador` ou faça você. Desenhe no `kit/` o que faltar, ajuste os tempos à voz e veja quadros:
```bash
python3 motor/video.py videos/<id>/roteiro.json quadros <6 a 10 tempos>
python3 motor/video.py videos/<id>/roteiro.json video
```

## 5. Revisão
Delegue ao agente `revisor`, que não participou da criação, ou siga você `references/qualidade.md`. Item reprovado volta para a etapa responsável; refaça só o que falhou e revise de novo.

## 6. Entregar e publicar
1. Mostre o vídeo ao usuário e marque `fila.py status <id> pronto video=videos/<id>`.
2. Siga `references/publicacao.md`. Sem perfil do canal configurado, pare em `pronto`.
3. Envie ao GitHub o roteiro, a legenda, mudanças do kit e a fila. O `video.mp4` e a `capa.jpg` também vão para o GitHub (pedido do usuário, para não perder). Os áudios de voz ficam fora, porque o repositório é público.

## Mensagem final
Diga em poucas linhas: tema, duração, situação (pronto, agendado com horário, ou travado e por quê) e qual é o próximo da fila.
