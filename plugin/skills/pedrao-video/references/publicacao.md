# Publicação no Publer

Só depois do `APROVADO` do motor e da revisão. Horário em `config.json > publicacao`: 1 vídeo por dia, 12:00, America/Sao_Paulo.

O Publer é um serviço web: não se instala nada. O acesso é pelo conector `https://mcp.publer.com`, que o usuário adiciona no Claude e autoriza entrando na conta dele. Exige plano Business ou Enterprise.

1. Sem ferramentas do Publer na sessão: deixe o vídeo `pronto`, diga como conectar e pare.
2. Liste as contas do Publer e mostre ao usuário quais são do Pedrão Sobrevive. Grave os IDs em `config.json > publicacao.contas` só depois da confirmação dele. Nunca publique em conta de outro canal.
3. Confira a fila e os agendados do Publer para não repetir. Use o primeiro dia sem vídeo do canal.
4. Leia o schema atual das ferramentas antes de enviar a mídia e agendar. Não presuma como o envio do arquivo funciona.
5. Se o usuário pediu para produzir e agendar, isso vale como autorização. Se pediu só o vídeo, mostre contas, horário e texto e pergunte.
6. Confirme que o post aparece nos agendados, com a mídia. Depois registre: `python3 ferramentas/fila.py status <id> agendado agendado_para=<data> id_publicacao=<id>`.

Erro ou timeout: consulte os agendados antes de repetir. Não use outro agendador sem autorização.
