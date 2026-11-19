# Santo Burger Atibaia · peça 2 "Rastreio do pedido" v1 (13/11/2026)

Export: `exports/santo_atibaia/santo_atibaia_rastreio_v1.mp4` (25,4 s, 1080x1920, -13,6 LUFS, trilha 12,5 dB sob a voz).

- Pedido: "o cliente colocou mais vídeos na pasta, faz um segundo vídeo". A pasta passou de 4 para 45 vídeos (13/11, ~11h30).
- Estilo 17 "Rastreio do pedido" (modelo `dans-rastreio` v2, sem fundo), escolhido porque a loja é **só delivery** e é diferente
  da peça 1 (estilo 01). Etapas: Confirmado ("Pedido"), Na grelha ("grelha"), Montando ("queijo"), A caminho ("sai"), Entregue ("chegou").
  Cabeçalho "Santo Burger · Burger + Batata Supreme · delivery" com a foto de perfil do IG. Sem preço, sem tempo de entrega e sem
  número de pedido. Fecha com "só delivery, todo dia a partir das 18h, menos terça" + card do Instagram (bib. 01).
- Cardápio reconferido em 13/11 (Batata Supreme: cheddar da casa + farofa de bacon; burgers de 160 g no brioche; horários iguais).
- Voz: padrão **Malu** (fhtZMBwha5du5OxuvexO, eleven_v3, sem tag), para não repetir a Mariana da peça 1. 1 geração com sobra
  "[pause] Beijo!" cortada no silêncio (24,6 s), colada em 1 passada (→ 23,37 s). Whisper sem pista: palavras certas ("vê" sai como
  "ver", que soa igual), fim decai a -90 dB. Take cru em `vozes/malu_take1.mp3`.
- Takes (mezaninos em `../santo-atibaia/takes`, `../santo-atibaia/mezz2.sh` com `ids_v2_usar.txt`; HLG com libplacebo, paisagem
  1920x1080 recortada em 9:16): T03/T04 torre de burgers na espátula, G10 burgers crus + labareda, G08 marcas da grelha, Q14 (DJI)
  queijo nos burgers, M38 Bacon duplo sendo fechado, B23/B24/B07 Batata Supreme (cheddar, farofa, fechando a embalagem),
  P30 Piscina de Cheddar na caixa, E21 menino mordendo, E22 rapaz mordendo, M39 Salada duplo, E18 reação (camiseta da loja).
- Trilha: BURGER SHACK - 5050 Music (127 BPM), favoritas/Hamburgueria. `mixar_musica.py` agora acerta o leito pela voz
  (a Malu sai ~5 dB mais alta que a Mariana; com o alvo fixo a trilha ficava 19,5 dB abaixo).
- Fora: sobremesas (não estão no cardápio), reels do CapCut com texto ("VOCÊ PRECISA DE TERAPIA", "EU ♥ BATATA"), o take com a
  figurinha "CLICA AQUI E PEDE O SEU" (4E99C583) e a gravação de tela.
- Refazer: `bash ../santo-atibaia/mezz2.sh` (se os takes foram apagados), `python build.py base`,
  `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_rastreio_vN.mp4`.

## v2 (13/11/2026): troca do último plano
Arthur: "o último take do rapaz ficou estranho, ele tá descentralizado e com uma cara feia, troque". Causa: os takes DJI e IMG_02xx/03xx
vêm 1920x1080 **com rotação** (são verticais) e eu os tinha tratado como paisagem, recortando a parte de cima ampliada. Q14, E18, E21
e E22 foram refeitos inteiros (tipo S no `ids_v2_usar.txt`), e o fecho agora é o E20 (IMG_0215, 0,3 s): o menino sorrindo para a câmera
com o lanche e a batata na frente, centralizado. Narração, etapas e trilha iguais. Export: `exports/santo_atibaia/santo_atibaia_rastreio_v2.mp4`.
Ainda sem estabilização (vidstab) nos planos de mão.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/santo_atibaia/santo_atibaia_rastreio_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh santo-rastreio <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
