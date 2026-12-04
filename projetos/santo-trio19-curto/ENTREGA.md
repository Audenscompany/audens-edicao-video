# Santo Burger Atibaia · Santo Trio estilo 19, versão CURTA v1 (03/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio19_curto_v1.mp4` (16,9 s, 1080x1920, -14,5 LUFS, trilha 13,7 dB sob a voz).

- Pedido do Arthur, depois da versão de 29 s (`../santo-trio19`): "faz um mais curto". Mesma oferta (R$ 59,90 de segunda a quinta),
  voz Malu, trilha American Burguer v2 (Kley Kley, 120 BPM), fotos só do Santo Trio.
- Narração nova (Malu, eleven_v3, 1 geração, guarda "[pause] Beijo!" cortada em 16,23 s, colada 16,23 → 14,51 s, 48 palavras, 204 ppm):
  "Se liga, Atibaia! O Santo Trio tá em promoção de segunda a quinta! O Salada, o de anéis de cebola e o Bacon, tudo no pão brioche.
  É isso mesmo, você ouviu! Três burgers por cinquenta e nove e noventa. Pede pelo link, porque essa semana vai ser santa!"
  O Whisper sem pista ouve "Tibaia" de novo: o "A" está no envelope (0,44-0,52 s), como na versão longa.
- Cenas: SE LIGA (F59) → SANTO TRIO "de segunda a quinta" (WZ4) → polaroides Salada / Onion / Bacon → TUDO NO PÃO BRIOCHE (WZ5)
  → "VOCÊ OUVIU!" + "três burgers por" R$ 59,90 + faixa "SEG A QUI · A PARTIR DAS 18H · TERÇA FECHADO" → PEDE PELO LINK (F21)
  → "ESSA SEMANA VAI SER SANTA" (T57) → fecho SANTO TRIO + card do Instagram (F23). Saíram o cartão 18H, o contador, maionese,
  "pra dividir" e os passos no visor. O horário fica na faixa e no fecho.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_trio19_curto_vN.mp4`.
