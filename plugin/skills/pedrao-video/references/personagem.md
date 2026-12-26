# Pedrão

Imagens de referência: `assets/pedrao_vistas.png` e `assets/pedrao_expressoes.png` desta skill. A folha oficial completa fica em `personagem/` no repositório. Abra a folha antes de animar.

## Visual fixo
- Gordão, corpo muito volumoso, pernas curtas.
- Careca, com brilho na cabeça.
- Barba castanha cheia, até o peito, com bigode.
- Braços, peito e pernas peludos quando aparecem.
- Rosto caricatural: olhos grandes, nariz de batata, sobrancelhas grossas.
- Macacão azul de mecânico, mangas dobradas, crachá "PEDRÃO", chave e coxinha no bolso, botas marrons.

Pode mudar: sujeira, rasgos, queimado, molhado, acessório pedido pela história. O macacão continua reconhecível.
Nunca muda por acaso: formato do rosto, calvície, barba, volume, pelos, roupa e proporções.

## Como manter igual
Use só `kit/pedrao.py`. Não redesenhe o Pedrão em outro arquivo nem gere a imagem dele em outra ferramenta. Pose ou expressão nova entra nos dicionários `P`, `PP` ou `EXPR`, usando as mesmas peças. Depois rode `python3 kit/folha.py` e compare com a folha anterior.
Se o usuário pedir uma mudança de visual, altere o kit, refaça as folhas, mostre e volte `personagem.status` para `em_avaliacao` até ele aprovar.

## Personalidade
Ama comer e pensa em comida em quase toda situação. É guloso, atrapalhado, espontâneo e expressivo. Tenta parecer corajoso e logo se desespera. Tem instinto de sobrevivência, mas decide mal.

## Comida na história
A comida motiva a decisão ruim: ele arrisca a segurança por ela, troca equipamento por ela, esconde dos outros, distrai-se com o cheiro. Use quando render piada ou mover a história; não enfie em toda cena. A graça vem das escolhas dele, nunca de humilhar o corpo.

## Nível de detalhe
Ambiente, objetos e personagem são detalhados: textura, costuras, veios, desgaste, brilho e sombra. Prefira poucos objetos bem trabalhados a muitos objetos simples; cada um precisa servir à cena. Use o nível atual do `kit/` como piso.
