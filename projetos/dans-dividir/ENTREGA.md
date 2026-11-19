# Dan's Burger · promo 2 burgers, versão 2 "pra dividir" v1 (10/11/2026)

Export: `exports/dans/dans_dividir_v1.mp4` (17,9 s, 1080x1920, -14,5 LUFS, trilha 12,5 dB sob a voz).

- Pedido: segunda versão diferente da promo aprovada (`dans-promo`, estilo 01 fome). Mesma oferta conferida no cardápio de 10/11:
  Duplo Burger Bacon + Cheese Salad por **R$ 69,99**, só hoje.
- Ângulo: dividir com alguém ("Me fala quem você chamaria pra dividir isso aqui"), um burger pra você e outro pra pessoa.
- Estilo 11 "TikTok nativo": legenda em caixa branca com marca-texto amarelo, selo de gancho "SÓ HOJE NO DAN'S" (bib. 04),
  preço uma vez só, como notificação do celular com o logo do Dan's (bib. 03), card do Instagram @dansburgerpira (bib. 01), cor natural.
- Voz padrão Mariana (eleven_v3, [excited]). O take cortou o "link" do fim; regerei só a última frase com sobra ("[pause] Valeu!")
  e emendei no silêncio antes do "Manda" (`emendar_fim.py`). Whisper sem pista: todas as palavras certas; fim decai a -96 dB.
- Takes (mezaninos em `../dans-promo/takes`): T87 (#3 Ensaio/Vídeo 08: os dois da equipe comendo juntos, letreiro neon),
  T89 (#3 Ensaio/Vídeo 10: Cheese Salad montado na cozinha, sem o trecho do empanado), T12 (bacon caindo no queijo), T85/T86 (os dois na tábua), T16 (tomate).
- Trilha: Flor de Piseiro - Teddy Kettle (150 BPM), favoritas/Forró piseiro (indicada para TikTok nativo; Piracicaba é interior).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 ../../exports/dans/dans_dividir_vN.mp4`.

## v2 (11/11/2026): pronúncia do nome
Arthur: a voz dizia "dens"; o certo é Dan's com A. Só as frases com o nome foram regeradas com a grafia "Dans" (escolhida por ele de ouvido) e emendadas nas pausas (`../dans-pronuncia/emendar_dans.py`); o resto da narração e da edição é o mesmo. Export: `exports/dans/dans_dividir_v2.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/dans/dans_dividir_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh dans-dividir <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
