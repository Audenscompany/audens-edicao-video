# Rubi'n Burguer · vídeo 4 ASMR (09/11/2026)

Export: `exports/rubin/rubin_asmr_v1.mp4` (23 s, 1080x1920, -15,7 LUFS). Sem voz e sem narração, sem música.

- Som: o original de cada take, lido do Drive só em áudio. O Demucs (htdemucs, runtime do VoiceStudio) separou a voz,
  e o vídeo usa bateria + baixo + outros (`assets/audio/sem_voz`).
  - Passa-alta em 90 Hz contra o ronco da coifa. Cada plano nivelado (-21 a -26 dB) e leito contínuo da chapa vazia (5483) a -36 dB.
  - Transcrição do mix: só "Tchau/Obrigado" alucinado sobre o vapor do cheddar. O stem de voz desse trecho está em -64 dB, então não há fala da equipe.
  - Fala nos brutos: 5498 0,6 s ("Vai"), 5508 8,6-13,9 s, 5510 0-1 s. Nenhum desses trechos entra no vídeo.
- Ordem: cheddar com vapor (abre com "som ligado", biblioteca 02), bacon na chapa, carne virada, bacon chiando,
  cheddar na carne, bacon por cima, brioche na chapa, maionese, fecha, corte, metades, lanche girando.
- Texto: "escuta esse bacon." e "agora olha o cheddar." (Instrument Serif creme), "Rubi'n Grill",
  "R$ 22,99 · todo dia a partir das 18h" (cardápio de 09/11/2026) e card do Instagram (biblioteca 01).
- Refazer: `python build.py base`, `python build.py audio`, render, e depois juntar o asmr.wav com o loudnorm I=-14 (ver histórico).

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/rubin/rubin_asmr_v3.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh rubin-asmr <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
