# Santo Burger Atibaia · peça 1 "fome" v1 (13/11/2026)

Export: `exports/santo_atibaia/santo_atibaia_fome_v1.mp4` (25,2 s, 1080x1920, -14,1 LUFS, trilha 12,2 dB sob a voz).

- Cliente novo: Santo Burger Atibaia (SP), @santoburgeratibaia, cardápio app.cardapioweb.com/santo_burgerr_, só delivery.
  Outra loja da marca de Linhares (ES). Fatos e takes em `copy.md`.
- Estilo 01 "fome" (biblioteca 10), desejo **sem preço**: "Duvido você ver isso e não pedir hoje!". Gigantes amarelos 160G, BACON,
  CHEDDAR; fecho "aberto TODO DIA · a partir das 18h · menos terça" + card do Instagram (biblioteca 01, foto de perfil do IG).
- Voz: ElevenLabs Mariana, eleven_v3, [excited], 1 geração com guarda "[pause] Valeu!" cortada no silêncio (27,25 s);
  colada em 1 passada (27,25 → 23,21 s). Whisper sem pista: as 69 palavras certas ("Santo Búrguer" no texto sai "Santo Burger"),
  fim decai em silêncio. Take cru em `vozes/mariana_take1.mp3`.
- Takes: grelha (V_grelha) e montagem do Salada (V_montagem), HLG → SDR com libplacebo spline/perceptual, cor conferida com a
  miniatura do Drive. A montagem tem figurinha "0%/100%" queimada: delogo em x370 y1205 360x150, coberta pela legenda.
  Clarão no take de 13,2 a 14,2 s: não usar. Fotos do Drive (F03, F07, F16, F27, F39, F42, F44, F53, F56, F59) como planos de ~1-1,7 s
  com zoom lento.
- Trilha: Rei do Hambúrguer - TheTrend (122 BPM, instrumental), favoritas/Hamburgueria.
- Refazer: `bash mezz.sh` (se os takes foram apagados), `python build.py base`,
  `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_fome_vN.mp4`.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/santo_atibaia/santo_atibaia_fome_v2.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh santo-atibaia <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
