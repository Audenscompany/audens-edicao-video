# Artesanato da Pizza · 3 peças premium v1 (18/11/2026)

Cliente novo: Artesanato da Pizza, Alípio de Melo, Belo Horizonte (@artesanatodapizza, "desde 2015"). Ticket mais alto,
pedido do Arthur: trabalhar o produto de forma **premium**, 3 modelos diferentes, **sem a peça de diferenciais**.
Fatos e fontes em `copy.md`. Nenhuma peça tem preço; todas fecham com dias e horário + card do Instagram (biblioteca 01).

| Peça | Estilo | Voz / som | Export |
|---|---|---|---|
| "Feita à mão" | 05 Editorial serifado | Malu, Pizza e Tarantella (pinegroove, 87 BPM) | `exports/artesanato/artesanato_editorial_v1.mp4` (27,0 s, -14,6 LUFS, trilha 12,4 dB sob a voz) |
| "Do forno à mesa" | 03 ASMR sem voz | só o som dos takes (Demucs), sem música | `exports/artesanato/artesanato_asmr_v1.mp4` (25,2 s, -14,0 LUFS) |
| "Convite" de confraternização | **novo**, candidato ao nº 19 | Mariana [excited], Italian Pizza (Kley Kley, 100 BPM) | `exports/artesanato/artesanato_convite_v1.mp4` (27,7 s, -14,4 LUFS, trilha 12,0 dB sob a voz) |

## Takes
- Drive 1vhmnArL89EmU-P8SwllKGKMveMRaWeHL: 174 arquivos (~90 vídeos iPhone HLG em pé com rotação, 4K e 1080p; ~80 fotos HEIC;
  5 JPG do salão com luzes 1200x1600). Lista completa em `takes/ids_drive.txt`, medidas em `takes/probe.txt`.
- Usados em `takes/ids_usar.txt` (códigos D massa, M montagem, Q queijo, F forno, C corte/mesa, V vinho, S salão, P pizza doce,
  SF fotos do salão). `bash mezz.sh` busca de novo (libplacebo spline+perceptual: cor conferida com a miniatura do Drive).
  Os mezaninos não usados foram apagados (D3, M2, Q1, Q3, Q4, F2, F4, P3, P4, B1, S5, S6, S7); o mezz.sh refaz se precisar.
- Fora das peças: massas (espaguete, lasanha, canelone, conchiglione), petit gâteau e taças de sorvete. Parecem ser a "nova fase"
  do post de 14/11, mas o cardápio é só no catálogo do WhatsApp e não deu para conferir. Dois reels já editados pelo cliente
  (copy_4D7273D0, copy_A071288F) e os vídeos 1024x576 também ficaram fora.

## Peça 1 · Editorial (`../artesanato-editorial`)
- Voz Malu (fhtZMBwha5du5OxuvexO), eleven_v3, 1 geração com guarda "[pause] Beijo!" cortada no silêncio (27,38 s), colada em
  1 passada (→ 24,68 s). Whisper sem pista: 75 palavras certas, 186 ppm, fim decai a -90 dB. Take cru em `vozes/malu_take1.mp3`.
- Blocos: rótulo Inter espaçado + Playfair Black + Instrument Serif itálico creme; números (2015, 50, 18h) no amarelo do logo #f7c23a.
  Pop/whoosh baixos em cada palavra grande. Planos de 1,3 a 2,7 s em velocidade normal; duas fotos do salão (SF1, SF4).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/artesanato/artesanato_editorial_vN.mp4`.

## Peça 2 · ASMR sem voz (`../artesanato-asmr`)
- 13 planos (massa no ar, mãos abrindo a massa, molho, pimentão, cebola, ovo e milho, queijo, forno, pizza saindo, cortador,
  queijo puxando no salão, vinho, fatia saindo da mesa). Sussurros "queijo até a borda." e "agora olha isso.".
- Som: Demucs (htdemucs) em cada take, bateria + baixo + outros em `assets/audio/sem_voz`, mixado com `biblioteca/11/som_asmr.py`
  (leito do forno F2 a -38 dB). Fala: o stem de voz de cada trecho usado fica entre -53 e -89 dB; o Whisper "ouve" frases em cima
  do raspar da pá (no_speech 0,6-0,8), é alucinação.
- Refazer: `python build.py base`, `python build.py audio`, render, `som_asmr.exportar(...)`.

## Peça 3 · Convite (`../artesanato-convite`)
- Gancho do momento: "Já decidiu onde vai ser a confraternização de fim de ano?". Um convite de papel creme com borda dourada
  dupla sobe girando ("Confraternização / de fim de ano / Local: ?" → "Artesanato da Pizza"), sai para o salão e a comida com
  legendas em serifa itálica, e volta no fim sendo preenchido no tempo da voz: ocasião trocando (Aniversário → Formatura →
  Confraternização), Reservas com o WhatsApp da Karla (31) 99797-0005 e Quando (quarta a domingo, a partir das 18h).
- Voz Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], guarda "[pause] Valeu!" cortada (30,04 s), colada em 1 passada
  (→ 25,24 s). Whisper sem pista: 80 palavras certas ("Karla" sai "Carla", que soa igual), 194 ppm, fim decai a -90 dB.
- A Mariana saiu mais baixa aqui: `mixar_musica.py` põe o leito 5,3 dB sob a voz antes do ducking (dá 12 dB depois).
- Se aprovado, vira o **estilo 19** ("Convite": reserva de espaço, eventos, datas) e sobe para a pasta 01 do Drive.

## Para conferir com o cliente
- Vinho: os takes mostram vinho servido na mesa e a voz do convite fala "vinho pra brindar". Confirmar que servem vinho.
- Número de reserva: usei o da Karla (31) 99797-0005, que é o dos posts de reserva; o da caixa é (31) 98582-8505.
- Horário: post de 08/10 (qua, qui, dom 18h-23h; sex e sáb 18h-23h30). Os vídeos dizem só "de quarta a domingo, a partir das 18h".

## v2 (19/11/2026): ajustes da cliente (Alice)
Pedido: "remover as legendas durante o vídeo e deixar só as do final" (ASMR); "mudar a voz pra mesma voz do outro vídeo, achei essa
muito IA" (convite); "tentar melhorar a qualidade desses vídeos" (prints do convite, legendas sobre o salão). "De resto, está ok."
- **ASMR v2** (`exports/artesanato/artesanato_asmr_v2.mp4`): sem "som ligado" e sem os dois sussurros; só o fechamento (dias,
  horário, card do Instagram). Takes com limpeza leve + nitidez (`hqdn3d=2:2:5:5,unsharp=5:5:0.6`, cor intacta), zoom de abertura
  1,10 → 1,05, render `--quality delivery --crf 14`. Som igual à v1.
- **Convite v2** (`exports/artesanato/artesanato_convite_v2.mp4`): voz trocada para a **Malu** (a mesma do editorial), 1 geração
  com guarda "[pause] Beijo!", colada (28,79 → 25,32 s), 80 palavras certas, fim a -78 dB. Take cru em `vozes/malu_take1.mp3`;
  a Mariana da v1 ficou em `vozes/narracao_mariana_v1.wav`.
  Qualidade: o que deixava os prints "sujos" era a faixa escura atrás das legendas e a sombra larga do texto. Agora as legendas
  são **etiquetas de papel creme com borda dourada** (mesma linguagem do convite), uma por plano e presas aos cortes ("pizza saindo
  do forno" caía nos azeites, agora cai no forno). Mesma limpeza/nitidez nos takes, zoom máx. 1,04, render em qualidade alta.
  Trilha 12,0 dB sob a voz (`mixar_musica.py` voltou para 2,8 dB, valor da Malu).
- Editorial sem mudança (v1).
- Mandar como **documento** no WhatsApp: enviado como vídeo, o WhatsApp recomprime e a qualidade cai de novo.

## v3 convite / v3 ASMR / v2 editorial (19/11/2026): takes "tremidos"
Arthur: "tem vários vídeos que ficam meio tremidos... acho que você está mexendo na originalidade deles".
- Causa (medida com `medir_tremor.py`, correlação de fase entre quadros): o zoom lento por quadro (`scale` com largura inteira +
  `crop`) andava em degraus de 2 px e fazia o plano tremer 5 a 8x mais que o take (0,2 px → 0,9-1,65 px).
- Correção nos três: vídeo entra **exatamente como gravado** (sem zoom, sem hqdn3d/unsharp). Fotos do salão com zoom suave feito
  a 4x (zoompan em 4320x7680 → 1080x1920, 0,1 px). Conferido nos exports: mural 0,18 = take 0,18; pimentão 0,24 ≈ take 0,23.
- Exports: `artesanato_convite_v3.mp4` (Malu, etiquetas de papel), `artesanato_asmr_v3.mp4` (sem textos no meio),
  `artesanato_editorial_v2.mp4` (mesma montagem da v1). v1 do convite e do ASMR foram para a Lixeira.
- O mesmo zoom em degraus está na biblioteca 10 (`cortes_zoom.py`) e nos builds de rubin, dans, santo, rota e doguito-comparacao.

## Lote 2 · 3 anúncios com o Ronaldo (27/11/2026)
Material: pasta 25/11/26 do Drive (1XwQs_5y3AeMFWnIWjPEH7GOen6TstAmS), subpasta "Celular Arthur - Pizzas & Cozinha": o Arthur
entrevistando o pizzaiolo e dono, Ronaldo, enquanto ele faz as pizzas. Todas as falas transcritas (`takes2/transcricoes/RESUMO.md`).
Mezaninos com áudio em `takes2/` (`bash mezz2.sh <códigos>` refaz); voz limpa pelo Demucs em `takes2/sep/htdemucs/<take>/vocals.wav`.
Montagem das peças faladas: `artesanato-processo/comum/fala.py` (imagem e voz originais do mesmo instante, sem zoom, só cortes;
nenhuma palavra trocada; fim pelo som, ou fim fixo quando a próxima palavra cola). Legenda Inter palavra a palavra com contorno
escuro (sem faixa atrás), etiquetas de papel creme, nome dele, trilha ~14-15 dB sob a voz (fala real fica na frente).

| Peça | Estilo | Export |
|---|---|---|
| "O processo" (37,9 s) | 13 talking head, sem zoom | `exports/artesanato/artesanato_processo_ronaldo_v1.mp4` (-15,4 LUFS, Tarantella pizza) |
| "O que o Ronaldo não abre mão" (44,5 s) | novo, candidato: "dono com opinião", 4 itens numerados | `exports/artesanato/artesanato_jeito_ronaldo_v1.mp4` (-15,1 LUFS, Italian Pizza) |
| ASMR pizza doce (24 s) | 02 ASMR foodporn | `exports/artesanato/artesanato_asmr_doce_v1.mp4` (-14,4 LUFS, sem música) |

- Processo: "primeiro a gente começa pegando a massa" → fermentação 24-72 h (de frente para a câmera) → "gosto de abrir as massas na
  mão" → borda aerada "até com azeitezinho" → "a gente pica sempre no dia" → "Somos mineiros… mineiros gostam de queijo" →
  fatia com queijo puxando (0829) + horário + card. O "Vamos lá" do começo já vem cortado na gravação: a peça começa em "primeiro".
- Não abre mão: 1 mussarela por cima "pra não queimar" · 2 bacon cru "solta o sabor" (a frase "nosso forno aqui, ele é bem, ele é
  bem, atinge…" tem hesitação: ficou só "assa em cima da pizza e acaba soltando o sabor") · 3 carne seca feita na casa, "proposta
  artesanal" · 4 mesmas marcas "vai sentir o mesmo sabor" → queijo puxando (0852) + horário + card.
- ASMR doce: brigadeiro, morango, leite condensado, pizza pronta, fatia saindo (0880; o 0871 tem alguém contando até 40). Sem texto
  no meio (pedido da cliente no ASMR anterior). Fala dele no fim, "Você vai provar, você vai me falar desse brigadeiro", pouco nítida
  na gravação: entra com a citação na tela e o som da comida abaixa ~14 dB.
- Conferido: Whisper sem pista nos exports bate com o roteiro (o "aqui" de "proposta que a gente tem aqui" era comido pelo corte
  pelo som; fim fixo em 45,40 s); nenhuma legenda sobreposta; fala da equipe fora do ASMR.
- Para a próxima: a história da casa (0767: eventos → pandemia → delivery no bar do pai → garagem → ponto próprio → salão) rende
  uma peça "história do dono".
- **Processo v2 (27/11):** Arthur: "esse eu falo 'pode ir' no começo, tire isso". O 0777 abre com o "pode ir" dele (0,17-1,0 s, baixo,
  fora de quadro) e o Whisper sem pista tinha lido como "Vamos lá". O 1º trecho agora começa em 1,06 s (silêncio entre as falas); a fala
  montada abre em "Primeiro" e nem com a pista "pode ir" o Whisper acha a fala dele. Tempos da legenda do 1º trecho medidos na fala
  cortada. Export `exports/artesanato/artesanato_processo_ronaldo_v2.mp4` (37,1 s, -15,3 LUFS).
