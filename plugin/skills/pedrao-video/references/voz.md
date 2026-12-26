# Voz por partes no VoiceStudio

O VoiceStudio roda no computador do usuário e chega pelo MCP local. Procure as ferramentas com "voicestudio" no nome (com prefixo de dispositivo remoto numa sessão na nuvem). Leia o schema atual antes de usar; não invente operações.

## Verificado em 23/12/2026
- Operações usadas: `check_health`, `list_voices`, `generate_speech` (`text`, `profile_id`, `language`).
- O perfil "voz braba dos shorts" (`722402e9`) recusou gerar: não tem transcrição e não havia modelo de transcrição instalado.
- O perfil "voz braba dos shorts (mcp)" (`d3ffebf1`) tem transcrição e gerou a frase final: 2,95 s de áudio em 54 s, na CPU. É o perfil do `config.json`.
- O resultado foi um WAV no computador, com o caminho em `output_path`.
- Os blocos seguintes levaram 63, 110 e 137 s. Depois, até uma frase de quatro palavras estourou o tempo várias vezes, com `check_health` ainda respondendo `ok`. Saúde `ok` não prova que ele gera.
- Geração que estoura o tempo pode aparecer no histórico, mas o arquivo não foi gravado na pasta: refaça o bloco.
- A voz do Pedrão é o perfil "Pedrão (voz real)" (`1ec80a8a`), clonado do áudio do usuário. Gere com `speed` 1.8 (na velocidade normal sai arrastada); se a transcrição mostrar palavra errada, repita com 1.5 a 1.6.
- O serviço não informou limite de texto. Os 180 caracteres por bloco são uma escolha de segurança, não um limite medido.

## Frase final
Não gere a frase final: copie `assets/frase_final.wav` para `videos/<id>/voz/<bloco>.wav` e registre em `voz.json` com o perfil do narrador e `"audio_id": "frase_final"`. Ela já tem a pausa e a entonação de pergunta que o usuário pediu (feita com `ferramentas/pergunta.py`).

## Passos
1. `check_health`. Falhou: tente mais uma vez; persistindo, pare e diga o que falta (computador ligado, aplicativo do Claude e VoiceStudio abertos).
2. `list_voices` e confirme os perfis de `voz` (narrador) e `voz_pedrao` do `config.json`. Se sumiu, procure pelo nome oficial e confirme com o usuário. Não use outra voz.
3. Liste os blocos: `python3 motor/video.py videos/<id>/roteiro.json blocos`. Guarde o andamento em `videos/<id>/voz.json`: `{"00": {"texto": "...", "perfil": "d3ffebf1", "audio_id": "..."}}`.
4. Gere **um bloco por vez**, em ordem, e espere terminar. Não gere em paralelo: isso não foi confirmado como suportado.
5. Se der timeout, consulte `list_history` antes de repetir; a geração pode ter terminado. Máximo de 2 novas tentativas por bloco. Persistindo, pare: peça para reabrir o VoiceStudio e pausar programas pesados, e retome do primeiro bloco que falta.
6. Traga cada WAV para `videos/<id>/voz/<bloco>.wav`. Na nuvem, copie de `output_path` pelas ferramentas de arquivos do computador; se a pasta não estiver conectada, peça acesso a ela uma vez. Se não for WAV PCM de 16 bits, converta com ffmpeg.
7. Rode `python3 motor/video.py videos/<id>/roteiro.json voz`. Ele confere integridade, duração, volume e ritmo. Refaça só os blocos reprovados.
8. O motor junta os blocos em ordem na montagem. Confira pausas e volume no vídeo final.

Ao retomar, pule os blocos `ok` cujo texto não mudou. Guarde os áudios até o vídeo ser aprovado.
O nome de cada bloco vem do campo `voz` da cena; o comando `blocos` lista bloco, quem fala, perfil e texto. O motor só conhece os arquivos `<bloco>.wav`; se a integração mudar, atualize apenas este documento e o `config.json`.
