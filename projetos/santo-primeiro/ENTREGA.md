# Santo Burger Atibaia · peça 4 "1º pedido" v1 (21/11/2026)

Export: `exports/santo_atibaia/santo_atibaia_primeiro_pedido_v1.mp4` (19,8 s, 1080x1920, -14,8 LUFS, trilha 12,5 dB sob a voz).

- Pedido do Arthur (21/11): "faz um vídeo do 1° pedido". Oferta real no cardápio de 21/11: "10% OFF PARA NOVOS CLIENTES! Utilize o
  cupom PRIMEIROPEDIDO. Não é válido para produtos promocionais."
- Estilo 11 TikTok nativo (modelo `rota-combo`): selo "PRA QUEM NUNCA PEDIU", legenda em caixa branca com marca-texto amarelo,
  oferta só na notificação ("10% OFF no 1º pedido · cupom PRIMEIROPEDIDO · exceto promoções"), card do Instagram. Sem preço de lanche.
- Voz: Mariana [excited] (eleven_v3), 1 geração com guarda "Valeu" cortada em 20,65 s; colada (→ 17,64 s). O cupom é dito
  "primeiro pedido". Whisper sem pista: palavras certas, fim decai a -86 dB. Take cru em `vozes/mariana_take1.mp3`.
- Planos (todos vídeo, sem zoom): T03 torre na espátula, G10 labareda, K05 grelha com fumaça (novo), G29 marcas da grelha (novo),
  M38 bacon no cheddar, B07 fecha a embalagem, T04 torre de seis, Q14 queijo, B23 cheddar na batata, B24 farofa, D16 casal comendo.
  Tremido medido: T04 no corte 1,02/0,88 px contra 1,02/0,86 no take.
- Trilha: American Burguer - Kley Kley (119 BPM, instrumental), favoritas/Hamburgueria. `mixar_musica.py` com leito 5,8 dB sob a voz
  antes do ducking (a Mariana sai ~6 dB mais baixa que a Malu).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_primeiro_pedido_vN.mp4`.
