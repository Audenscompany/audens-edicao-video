# Rota da Pizza · peça 1 "fome" v1 (12/11/2026)

Export: `exports/rota/rota_fome_v1.mp4` (19,6 s, 1080x1920, -14,1 LUFS, trilha 12,2 dB sob a voz).

- Cliente novo: Pizzaria Rota da Pizza, Luís Eduardo Magalhães (BA), @rotadapizzalem, cardápio app.cardapioweb.com/pizzariarotadapizza.
- Estilo 01 "fome" (biblioteca 10), desejo **sem preço**: "Duvido você ver essa pizza e não pedir hoje!". Gigantes amarelos BACON,
  QUEIJO, 2 SABORES; fecho "aberto TODO DIA · a partir das 18h" + card do Instagram (biblioteca 01, foto de perfil do IG).
- Voz: ElevenLabs Mariana, eleven_v3, [excited], 1 geração com guarda "[pause] Valeu!" cortada na pausa; colada em 1 passada.
  Whisper sem pista: todas as 52 palavras certas, fim decai em silêncio. Take cru em `vozes/mariana_take1.mp3`.
- Takes: os 6 vídeos do Drive (só existe uma pizza gravada, meio calabresa com cebola + meio bacon). D1-D4 1080p bt709 (sem HDR),
  W1/W2 são de WhatsApp (576x1024, mais moles): W2 só em 2 planos curtos (queijo puxando, mão pegando a fatia).
- Trilha: Tarantella pizza - Emiliano Branda (98 BPM, instrumental), favoritas/Pizzaria.
- Refazer: `bash mezz.sh` (se os takes foram apagados), `python build.py base`,
  `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 ../../exports/rota/rota_fome_vN.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/rota/rota_fome_v2.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh rota-pizza <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
