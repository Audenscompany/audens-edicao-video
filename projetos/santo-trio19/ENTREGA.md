# Santo Burger Atibaia · peça 5 "Santo Trio de segunda a quinta" estilo 19 v1 (03/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio19_v1.mp4` (29,2 s, 1080x1920, -14,3 LUFS, trilha 12,9 dB sob a voz).

- Pedido do Arthur: "faz um criativo novo pra Santo Burger do santo trio versão 19". Ele escolheu a oferta de **R$ 59,90 de segunda
  a quinta** (a promoção do flyer do Drive) e a voz **Malu**.
- Cardápio conferido em 03/12/2026 (quinta): Santo Trio R$ 59,90 (riscado R$ 75,00, -20%), Salada, Onion e Bacon com burger de 80 g
  no pão brioche, todos com a maionese da casa. O Trio não gera cashback. Abre às 18h, fecha na terça. Um preço só: o R$ 75 não entra.
- Estilo 19 "Anúncio de evento" (modelo `rota-black`), com o amarelo #f7c23a da trio v2 como cor de destaque. Cenas: SE LIGA →
  SANTO TRIO "de segunda a quinta" → cartão 18H SEG A QUI ("terça a gente fecha") → contador 0-3 BURGERS + "PRA VOCÊ!" → polaroides
  Salada / Onion / Bacon (recortes da T57, selo "1 de 3", chips de ingrediente do cardápio) → BRIOCHE / MAIONESE DA CASA /
  "PRA DIVIDIR COM QUEM AMA (ou não)" → "VOCÊ OUVIU!" + R$ 59,90 + faixa "SEG A QUI · A PARTIR DAS 18H · TERÇA FECHADO" → passos no
  visor → "ESSA SEMANA VAI SER SANTA" → fecho SANTO TRIO + card do Instagram.
- Só fotos do Santo Trio (F59, WZ4, F23, T67, WZ5, T57, WZ1, T19, F21), com avanço suave a 4x. Nenhum outro lanche.
- Voz: Malu (eleven_v3), 1 geração com guarda "[pause] Beijo!" cortada em 30,83 s; colada (30,83 → 26,88 s), 89 palavras, 200 ppm,
  o fim decai em silêncio. O Whisper sem pista ouviu "Tibaia" e um "Entendeu?" depois de "seu": conferido por trechos, o "A" de
  Atibaia está lá e o "Entendeu?" era o fim do "seu" (com o texto como pista sai certo). Take cru em `vozes/malu_take1.mp3`.
- Trilha: American Burguer (versão 2) - Kley Kley (120 BPM), favoritas/Hamburgueria (ainda não usada na Santo).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_trio19_vN.mp4`.
