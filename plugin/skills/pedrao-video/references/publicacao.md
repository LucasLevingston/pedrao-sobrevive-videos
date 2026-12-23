# Publicação no Metricool

Só depois do `APROVADO`. Regras em `config.json > publicacao`.

1. `metricool_blogId` vazio: o perfil do canal ainda não foi conectado. Deixe o vídeo `pronto`, avise e pare. **Nunca publique em outro perfil que apareça na conta.**
2. Confirme em `getBrandSettings` que o ID existe e é do Pedrão Sobrevivência. Para configurar pela primeira vez, mostre o nome do perfil ao usuário e grave o ID só depois da confirmação dele.
3. Confira o tema na fila e `getScheduledPosts`: se o vídeo já estiver agendado ou publicado, não envie de novo. Escolha o primeiro dia sem vídeo do canal, às 12:00 em America/Sao_Paulo, um por dia.
4. O Metricool precisa de um link público do vídeo e da capa. Suba os dois numa branch temporária `envio-<id>` e confira que os links respondem.
5. Leia o schema atual de `createScheduledPost`. Monte Reels, TikTok e YouTube Shorts apenas nas redes que o perfil tiver, com título, texto de `legenda.txt`, capa e data no fuso certo.
6. O pedido para produzir e agendar vale como autorização. Se o usuário pediu só o vídeo, mostre perfil, horário e texto e pergunte antes de agendar.
7. Confirme com `getScheduledPosts` que o post existe e que a mídia já está no Metricool. Resposta de envio não prova publicação.
8. Registre: `python3 ferramentas/fila.py status <id> agendado agendado_para=<data> id_publicacao=<id> url=<link>`. Só use `publicado` com confirmação do Metricool. Depois apague a branch temporária.

Erro ou timeout: consulte `getScheduledPosts` antes de repetir, para não duplicar. Se a rede recusar, deixe `pronto`, anote o erro em `obs` e avise. Não use outra API ou agendador sem autorização.
