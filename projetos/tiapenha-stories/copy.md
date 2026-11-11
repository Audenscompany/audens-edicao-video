# Tia Penha Burger · story UGC (11/11/2026)

Público: quem mora em BH, perto do Santa Inês. Objetivo: clicar e pedir pelo cardápio online.
Estilo **07 · UGC clean (story)** (primeiro vídeo da Tia Penha neste repositório, então não repete estilo).
Voz: **ElevenLabs Malu - Casual Explainer** (`fhtZMBwha5du5OxuvexO`, eleven_v3, 1 geração): voz padrão para descoberta.
BH: a voz "guia local" (47e015f2) é proibida aqui.
Música: BRAZILIAN FUNK VIRAL (SOUNDCUT, 101 BPM), favorita do Drive sugerida para o estilo 07, baixa sob a voz.
Sem preço (peça de descoberta/desejo): fecha com horário + card do Instagram.

## Narração
Gente, olha como tá cheia essa hamburgueria aqui em Belo Horizonte. É a Tia Penha, na rua Contagem. O campeão de vendas é o de gorgonzola, com cebola crocante e farofa de bacon com mel. E pra quem chega com fome de verdade tem o Duplo Bacon, com duas carnes e cheddar em dobro. Abre todo dia, das seis às onze da noite. Pede no link aqui embaixo e depois me conta o que achou.

## Planos (um take por frase)
| Fala | Take | O que mostra |
|---|---|---|
| Gente, olha como tá cheia… | IMG_8938 | salão claro e cheio |
| É a Tia Penha, na rua Contagem | IMG_8986 | amigos com os lanches na mesa (de cima) |
| O campeão de vendas é o de gorgonzola | IMG_8947 | Gorgonzola Special no prato |
| com cebola crocante e farofa de bacon com mel | IMG_8974 | Gorgonzola Special nas mãos, close das camadas |
| E pra quem chega com fome… Duplo Bacon | IMG_0377 | Duplo Bacon no prato |
| com duas carnes e cheddar em dobro | IMG_8971 | Duplo Bacon nas mãos |
| Abre todo dia… | IMG_8992 | amigos comendo (lanches mordidos) |
| Pede no link… | IMG_0382 | mesa aberta com vários lanches + card do Instagram |

## De onde vem cada afirmação (Cardápio Web, loja "Tia Penha Burger", consultado em 11/11/2026)
- Gorgonzola Special, "CAMPEÃO DE VENDAS 🏆" no nome do item: blend Angus 180 g, gorgonzola, cebola crispy, farofa de bacon com mel, molho da casa (R$ 47, preço fora da peça).
  Na voz: "cebola crocante" (crispy em inglês é palavra de risco) e "o de gorgonzola" (sem "Special").
- Duplo Bacon: dois blends Angus de 180 g, cheddar duplo, bacon crocante, molho da casa (R$ 48, fora da peça).
- Endereço: R. Contagem, 1743, Santa Inês, Belo Horizonte (cadastro da loja).
- Horário: todos os dias, 18h às 23h (cadastro da loja). Na voz: "das seis às onze da noite".
- Instagram: @tiapenhaburger (cadastro da loja). Logo: o do Cardápio Web.
- "Tá cheia": take IMG_8938 (salão cheio, captação 09/11).
- Takes: Drive "02 - TIA PENHA/CAPTAÇÃO 09.11", ids em `takes/ids_drive.txt`, puxados com `mezz.sh`.

## Entrega v1 (11/11/2026)
Exports: `exports/tiapenha/tiapenha_story_ugc_v1.mp4` (com música) e `tiapenha_story_ugc_sem_musica_v1.mp4`. 21,3 s, 1080x1920, 30 fps, -14,1 LUFS, música 14 dB sob a voz.
- Voz: Malu (eleven_v3), 1 geração do texto inteiro. A voz falou "Santo Inês" (Whisper sem pista "Santo" e o F1 da vogal confirmou "o/u"),
  então só a 1ª frase foi regerada como "aqui em Belo Horizonte" e emendada na pausa antes de "É a Tia Penha" (`vozes/malu_final.wav`).
  "Santa Inês" fica só no pino da tela. Whisper do export: 75 palavras iguais ao texto, fim do som 20,19 s, cai a -39 dB.
- Plano 1 (IMG_8938) começa em 6,5 s: de 2,4 a 5,5 s um funcionário passa colado na câmera.
- Base: o concat com "-c copy" deixava dois quadros com o mesmo tempo na emenda dos planos e o render segurava a imagem ~0,1 s.
  `comum/pipeline.py` agora junta quadro a quadro num encoder só (640 quadros, nenhum repetido no export).
- Para refazer: `bash mezz.sh` → `python ugc/build.py` → `npx --yes hyperframes@0.8.212 render -q delivery -f 30 -o renders/atual.mp4` (dentro de ugc/) → `python comum/mixar_musica.py`.

## v2 (11/11/2026) · feedback do Lucas na v1
> "a legenda tá muito em cima… um dedinho pra baixo" · "os takes têm que sempre dar ênfase no produto… tipo os do Instagram da Burguer FC"
- Legenda desceu de 1120 para 1240 px (degradê junto, 860 → 980); card do Instagram de 1330 para 1370 px, logo abaixo da legenda e antes de 1540.
- Takes com o lanche enchendo a tela (referência @burguer_fc: lanche de perto, na mão ou no prato, pouco fundo).
  Saíram o salão (8938), os amigos de cima (8986) e os lanches mordidos (8992). Planos da v2:
  8965 Cheddar Bacon (zoom 1,3, salão cheio desfocado atrás) · 0373 Crispy Chicken na mão · 8947 Gorgonzola (zoom 1,15) ·
  8974 Gorgonzola na mão · 0377 Duplo Bacon · 0369 Duplo Bacon na mão (troca do 8971, mais nítido) · 8954 Crispy no prato (de 3,8 s, zoom 1,15) ·
  0382 mesa com o Duplo Bacon na frente (zoom 1,2).
- Voz, música, texto e tempos iguais à v1. Export: `tiapenha_story_ugc_v2.mp4` e `_sem_musica_v2.mp4`, 640 quadros sem repetição, -14,1 LUFS.

## v3 (11/11/2026) · feedback na v2
> "ficou show de bola, agora só quero que você melhore a estabilização"
- Todo plano estabilizado em 2 passadas (vidstab, suavização de 15 quadros = 0,5 s, optzoom) antes do zoom do plano,
  com `unsharp` leve depois (a interpolação tirava ~30% da nitidez; com ele ficou acima da v2).
- Tremor médio por plano (`comum/medir_tremida.py`): v2 de 1,5 a 5,2 px → v3 de 0,3 a 0,6 px no export.
- Crispy no prato (8954) com o recorte mais à esquerda (zoom 1,1). Resto igual à v2.
- Exports: `tiapenha_story_ugc_v3.mp4` e `_sem_musica_v3.mp4`, 640 quadros sem repetição, -14,1 LUFS. A v1 foi para a lixeira (ficam v2 e v3).

## v4 (11/11/2026) · feedback na v3
> "os hambúrgueres estão meio fora de enquadramento, não parece que eles estão no centro"
- Cada plano ganhou `quadro=(aproximação, [(fração, centro x, centro y)])`: o recorte 9:16 segue o centro do lanche,
  marcado à mão na base de conferência (`ENQ_DEBUG=1 python ugc/build.py`, grade 10x10 no take estabilizado).
- Takes 4:3 entram inteiros (`IMG_NNNNw`, 1440 px de largura, tipo `sdr43w` no mezz.sh) para sobrar espaço de recorte.
- Trocados porque o lanche já estava na borda no take original: Gorgonzola 8947 → 8951, Crispy no prato 8954 → 8961;
  a mesa final (0382) começa em 1 s, quando a câmera chega no Duplo Bacon.
- O recorte agora vem antes da estabilização (o vidstab alisa os degraus de pixel do recorte que anda). Tremor médio no
  export: 0,3 a 0,7 px por plano (v3: 0,3 a 0,6; v2: até 5,2).
- Exports: `tiapenha_story_ugc_v4.mp4` e `_sem_musica_v4.mp4`, 640 quadros sem repetição, -14,1 LUFS. A v2 foi para a lixeira (ficam v3 e v4).

## v5 (11/11/2026) · feedback na v4
> "esse último take do duplo bacon ficou meio paia pq ficou meio queimado"
- Não era luz: o plano final tinha a menor área estourada do vídeo (1,4%). O Duplo Bacon do take 0382 é que parece
  queimado (carne escura, seca e esfarelada). Trocado pelo 8946 de 3,0 s (Duplo Bacon inteiro no prato, carne suculenta,
  cheddar escorrendo, salão atrás, nitidez 170 a 300, nada estourado), centralizado e mais alto no quadro para o card
  do Instagram cair no prato e não em cima do pão.
- Resto igual à v4. Exports: `tiapenha_story_ugc_v5.mp4` e `_sem_musica_v5.mp4`, 640 quadros sem repetição, -14,1 LUFS,
  tremor do plano final 0,4 px. A v3 vai para a lixeira (ficam v4 e v5).

## v6 (11/11/2026) · feedback na v5
> "baixa mais um pouco a legenda irmão, e usa outros tipos de legenda se achar mais legal"
- Legenda desceu de 1240 para 1310 px. O card do Instagram ficou menor (anel de 100 px) e foi para 1420 px, terminando em 1540.
- Duas opções de legenda para o Lucas escolher (mesmo vídeo, voz e música):
  - `tiapenha_story_ugc_v6.mp4` · **karaokê** (`LEGENDA=karaoke`, padrão): Inter ExtraBold branca, a palavra falada acende em
    amarelo e sobe 7 px; palavra-chave fica amarela. Aumentar a palavra acesa comia o espaço da vizinha, então é só cor e movimento.
  - `tiapenha_story_ugc_v6_caixa.mp4` · **caixa** (`LEGENDA=caixa`): caixa branca arredondada, texto preto, marca-texto amarelo
    na palavra-chave e clique baixinho a cada caixa (receita do estilo 11, `burgerhouse-ugc`).
- Para gerar uma ou outra: `LEGENDA=caixa python ugc/build.py --sem-base` e render. Exports com e sem música, 640 quadros,
  -14,1 LUFS. A v4 foi para a lixeira (ficam v5 e as duas v6).

## Final (11/11/2026) · post de feed de hoje
> "gostei da caixa branca, mas tirei o som aq… ele vai ser um post de feed de hoje"
- Escolhida a v6 **caixa branca**. O Lucas exportou a versão final sem a música (só a voz): `TIA PENHA - FEED1.mp4`
  (1440x2560 HEVC, 20,5 s), cópia em `exports/tiapenha/`.
- Drive: `01 - TIA PENHA - SOCIAL MEDIA / 2026-11 - NOVEMBRO / 2026-11 - SEMANA 02 - 09 a 15 NOV / QUARTA - 11/11/2026`
  / FEED (https://drive.google.com/file/d/1_l5xdOlXHAfijZe9kNBhP2_F3rQ4hbjC/view). O vídeo tem 29 MB e o conector do
  Drive só sobe até 10 MB: o Lucas subiu à mão; conferido (29.075.601 bytes, igual ao arquivo local). O dia tem as
  pastas FEED e STORY.
- Organização do Drive no mesmo dia: "SEMANA 2" renomeada no padrão de outubro; "CAPTAÇÃO 09.11" e "ENTRADAS" movidas
  para `02 - TIA PENHA / 01 - MATERIAL BRUTO` (os ids não mudam; o mezz.sh continua funcionando).
