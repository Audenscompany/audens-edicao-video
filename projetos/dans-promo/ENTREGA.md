# Dan's Burger · promo "2 burgers no precinho" v1 (10/11/2026)

Export: `exports/dans/dans_promo_2burgers_v1.mp4` (19,5 s, 1080x1920, -14,4 LUFS, trilha 12,8 dB sob a voz).

- Pedido: nova versão da arte "2 Burgers no precinho" (Duplo Burger Bacon + Cheese Salad), agora **R$ 69,99**, usando só as informações da arte e os elementos da nossa edição.
- Estilo 01 "fome" (biblioteca 10): corte seco no tempo da voz com zoom alternado, gigantes em Anton amarelo (SÓ HOJE, BACON, CHEDDAR), legenda Inter, sensação em serifa creme, flash em 3 cortes, um preço só ("os dois por R$ 69,99" + rótulo DUPLO BACON + CHEESE SALAD), card do Instagram @dansburgerpira (biblioteca 01).
- Voz: ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], 1 geração (escolhida pelo Arthur entre 7 opções), colada com 1 passada. Whisper sem pista: todas as palavras certas ("Dan's" sai "Dance", pronúncia em inglês), fim decai em silêncio.
- Takes (Drive do cliente, mezaninos sem áudio em takes/, `mezz.sh` refaz): T80 e T86 e T85 (ENSAIOS/Antigos/#3 Ensaio/Vídeo 01, 07, 06), T16 (#FEED/2 - Sexta/#REEL.mp4), T12 (ENSAIOS/#6 Ensaio/Vídeos/triploburguer@dans.mp4, só chapa: bacon, carnes, queijo; o Triplo pronto ficou fora).
- Trilha: BURGER SHACK - 5050 Music (127 BPM), favoritas/Hamburgueria.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 ../../exports/dans/dans_promo_2burgers_vN.mp4`.

Pendências com o cliente: a promo não está cadastrada no cardápio online (10/11); avulsos somam R$ 87,98, então o desconto é ~20 % (o "+30 %" da arte antiga não vale). Planos dos dois juntos têm batata e latas ao fundo (ensaio de combo).

## v2 (11/11/2026): pronúncia do nome
Arthur: a voz dizia "dens"; o certo é Dan's com A. Só as frases com o nome foram regeradas com a grafia "Dans" (escolhida por ele de ouvido) e emendadas nas pausas (`../dans-pronuncia/emendar_dans.py`); o resto da narração e da edição é o mesmo. Export: `exports/dans/dans_promo_2burgers_v2.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/dans/dans_promo_2burgers_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh dans-promo <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
