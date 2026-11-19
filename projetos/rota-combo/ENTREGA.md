# Rota da Pizza · peça 2 "combo" v1 (12/11/2026)

Export: `exports/rota/rota_combo_v1.mp4` (19,9 s, 1080x1920, -14,4 LUFS, trilha 13,1 dB sob a voz).

- Oferta conferida no cardápio em 12/11/2026: **Combo Pizza G (8 fatias, escolha de 1 a 2 sabores) + Refri 1L, R$ 49,99**
  (de R$ 60,00). Calabresa e Bacon, os sabores dos takes, estão na lista do combo (Calabresa, Frango, Milho, Mussarela, Presunto, Bacon).
- Estilo 11 "TikTok nativo" (diferente da peça 1, estilo 01): caixa branca com marca-texto amarelo, selo "PRA QUEM NUNCA PEDIU"
  (loja nova), o preço aparece só na notificação do celular ("Pizza G + refri R$ 49,99 · 8 fatias · até 2 sabores · refri 1L"), card do Instagram.
- Voz: ElevenLabs **Ana Alice** (ORgG8rwdAiMYRug8RJwR), escolhida pelo Arthur entre Malu, Lucas, Ana Alice e Alice Creator
  (prévias em `../rota-pizza/vozes/opcoes`). eleven_v3, [excited], 1 geração com guarda "Valeu" cortada; colada em 1 passada.
  Whisper sem pista: 57 palavras certas, preço lido inteiro, fim decai em silêncio.
- Texto: "Se você é de Luís Eduardo e ainda não provou a Rota da Pizza, esse combo é pra você! Pizza grande de oito fatias com até
  dois sabores, tipo meio calabresa e meio bacon, e ainda vem um refri de um litro. Tudo isso por quarenta e nove e noventa e nove.
  Escolhe os seus sabores e pede pelo link!"
- Não há take de refrigerante: o refri aparece só na legenda e na notificação, sobre o plano do queijo puxando.
- Trilha: Piseiro Pulse - Norma Petty (151 BPM), favoritas/Forró piseiro (oferta, interior do Nordeste).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/rota/rota_combo_vN.mp4` (takes em ../rota-pizza/takes; `bash ../rota-pizza/mezz.sh` refaz).

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/rota/rota_combo_v2.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh rota-combo <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
