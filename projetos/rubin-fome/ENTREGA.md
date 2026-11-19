# Rubi'n Burguer · vídeo 3 "fome" (09/11/2026)

Export: `exports/rubin/rubin_fome_v2.mp4` (22,2 s, 1080x1920, -14 LUFS, trilha 14 dB sob a voz).

- Ângulo: provocação de desejo, "Duvido você assistir esse vídeo até o final sem ficar com fome". Um preço só (Rubi'n Grill R$ 22,99, cardápio de 09/11/2026).
- Voz: ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], 1 geração (a última frase foi regerada à parte porque o ElevenLabs cortou o "seu" no fim do take; emenda em vozes/mariana_emendada.wav), colada com 1 passada (`comum/colar_junto.py`). Conferida no Whisper palavra por palavra.
- Takes: IMG_5484, 5486, 5489, 5490, 5492, 5493, 5494, 5501, 5503, 5504 (nenhum usado nos vídeos 1 e 2), cor original (`mezz.sh`).
  Os stories antigos do Drive ficaram de fora porque têm texto ou adesivo queimado.
- Grafismo: legenda palavra por palavra em Inter; FOME, BACON e CHEDDAR em Anton vermelho; sensação em Instrument Serif creme; flash em 3 cortes; card do Instagram (biblioteca 01).
- Trilha: musica.mp3 = rubin musica_b (ElevenLabs Music, sem vocal pelo Demucs).
- Refazer: `python build.py base`, render, depois `python mixar_musica.py renders/render_v3.mp4 ../../exports/rubin/rubin_fome_v2.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/rubin/rubin_fome_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh rubin-fome <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
