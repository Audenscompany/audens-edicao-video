# Doguito · concorrência refeita do zero: "criador comparando" (UGC) v1 (11/11/2026)

Export: `exports/doguito/doguito_comparacao_v1.mp4` (23,0 s, 1080x1920, -14,3 LUFS, trilha 13,3 dB sob a voz).

- Pedido: o Arthur não gostou de nada da tela dividida (v5 a v7, `doguito-stories/conc`) e escolheu refazer tudo
  na linha "criador comparando (UGC)": roteiro, voz, takes, música e design novos.
- Cardápio conferido em 11/11/2026 (pedido.anota.ai/loja/doguito-hot-dog-1): Dog Tradicional R$ 27 (duas salsichas,
  maionese, ketchup, milho, ervilha, vinagrete, batata palha); especiais de bacon R$ 32, coração R$ 37, alcatra R$ 38.
  Black November: 10% pagando online (não usado: um preço só).
- Voz padrão Malu (eleven_v3, `fhtZMBwha5du5OxuvexO`), 1 geração com sobra "[pause] Beijo!" cortada no silêncio,
  "vinagréti" no texto gerado. Colada em 1 passada (`comum/colar_junto.py`): 69 palavras certas no Whisper sem pista,
  202 ppm, fim decai a -91 dB. A vogal de "vinagrete" mediu F1 425 Hz (inconclusivo): ouvir.
- Roteiro: "Fiz o teste: cachorro-quente comum contra o da Doguito, lá no Taboão. No comum vem uma salsicha e o recheio
  some na primeira mordida. Na Doguito vêm duas, com vinagrete, milho, ervilha e muita batata palha até a ponta do pão.
  E ainda tem de bacon, de coração e de alcatra, tudo na chapa. O tradicional sai vinte e sete reais. Pede no link e tira
  a prova você também!"
- Design: legenda Inter ExtraBold palavra a palavra (palavra-chave amarela), cartão branco de anotações no topo
  (gancho "o teste: ~~dog comum~~ × Doguito"; "dog comum" com ✗ 1 salsicha / o recheio some; "Doguito" com ✓ 2 salsichas,
  vinagrete milho e ervilha, batata palha até a ponta, de bacon coração ou alcatra), cartão do preço "Dog tradicional R$ 27",
  card do Instagram (bib. 01). Na parte do comum a tela mostra só a chapa desfocada e escura (nunca o produto da loja).
- Takes novos (mezaninos em `takes/`, `mezz.sh`): 3090 (atendente com o dog no prato), 3062 (chapa, desfocada), 3066 (as duas
  salsichas no pão), 3077 (dog montado), 6233 (dog cortado), 3063 (bacon), 3058 (coração), 3095 (corte do de alcatra),
  6229 (tradicional prensado), 3352 (cliente mordendo).
- Trilha: BRAZILIAN FUNK VIRAL - SOUNDCUT (101 BPM), favoritas/Funk (instrumental com voz leve).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -q delivery -f 30 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/doguito/doguito_comparacao_vN.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/doguito/doguito_comparacao_v2.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh doguito-comparacao <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
