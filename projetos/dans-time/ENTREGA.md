# Dan's Burger · peça 5, formato novo "Qual é o seu time?" v1 (11/11/2026)

Export: `exports/dans/dans_time_v1.mp4` (27,5 s, 1080x1920, -14,3 LUFS, trilha 14 dB sob a voz).

- Pedido: "faz mais uma versão nova pro Dan's". Formato que não está nos estilos 01-17; se aprovado, vira o **18 · Qual é o seu time?**.
- Como funciona: grade 2x2 (quatro takes a 540x960, tocando a 0,5x e congelando no último quadro), cada quadrado com selo amarelo
  do time (Montserrat Black) + nome do burger (Inter). Abre com o selo "QUAL É O SEU TIME?" no topo. Quando a voz chama um time,
  o quadrado ganha borda amarela e os outros escurecem; depois abre em tela cheia com selo do time + nome em Anton 170 px no topo e
  os ingredientes como legenda Inter embaixo. Fecha com a grade inteira, "COMENTA O SEU TIME", dias e horário e card do Instagram.
  Sons: pop no destaque e nos selos, whoosh ao abrir cada time. Sem preço.
- Times (cardápio de 11/11/2026, ver `copy.md`): clássico = Cheese Salad, bacon = Duplo Bacon, queijo forte = BaconZola, diferentão = Pancetta.
- Voz padrão Malu (eleven_v3), 1 geração com sobra "[pause] Beijo!" cortada no silêncio; nada regerado. Whisper sem pista: 69 palavras
  certas ("Dan's" sai "Deens", como na peça 3 aprovada), fim decai a -75 dB.
- Takes (mezaninos em `takes/`, `mezz.sh`): T80, T86, T85, T12, A10, T91.
- Trilha: American Burguer (versão 1) - Kley Kley (119 BPM), favoritas/Hamburgueria.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/dans/dans_time_vN.mp4`.

## v2 (11/11/2026): pronúncia do nome
Arthur: a voz dizia "dens"; o certo é Dan's com A. Só as frases com o nome foram regeradas com a grafia "Dans" (escolhida por ele de ouvido) e emendadas nas pausas (`../dans-pronuncia/emendar_dans.py`); o resto da narração e da edição é o mesmo. Export: `exports/dans/dans_time_v2.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/dans/dans_time_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh dans-time <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
