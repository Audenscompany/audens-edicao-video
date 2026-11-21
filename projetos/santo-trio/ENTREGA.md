# Santo Burger Atibaia · peça 3 "Santo Trio no fim de semana" v1 (21/11/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio_v1.mp4` (22,8 s, 1080x1920, -14,2 LUFS, trilha 12,4 dB sob a voz).

- Pedido: "nova versão de anúncios para o Santo Burger". Na pasta ANÚNCIOS do Drive havia a arte "[AUDENS] FLYER PROMO SANTO BURGUER"
  (Santo Trio R$ 59,90 de segunda a quinta). O cardápio de 21/11 mostra o Trio a R$ 75,00. Arthur: "faz um anúncio do Santo Trio no
  preço normal de R$ 75 (a promoção é válida só dia de semana, quero esse anúncio para final de semana)".
- Estilo 05 Editorial serifado (modelo `artesanato-editorial`): blocos rótulo Inter + Playfair Black + Instrument Serif, amarelo #f7c23a.
  Um preço só ("três burgers por setenta e cinco reais" / R$ 75 + "Salada · Onion · Bacon"). Fecha com "sexta, sábado e domingo
  a partir das 18h" + card do Instagram.
- Cardápio 21/11: Santo Trio = Salada, Onion e Bacon, burgers de 80 g no brioche selado na manteiga, R$ 75,00 ("não é possível
  alterar os burgers"). Na voz o Onion vira "o de anéis de cebola" (evita palavra em inglês); na tela fica "Onion". Gramas fora (80 g
  no Trio, as fotos são dos lanches de 160 g).
- Voz: Malu (eleven_v3), 1 geração com guarda "[pause] Beijo!" cortada em 24,5 s; colada (24,5 → 20,49 s). Whisper sem pista:
  palavras certas, preço lido inteiro, fim decai a -85 dB. Take cru em `vozes/malu_take1.mp3`.
- Planos: D16 casal à mesa (novo, DJI_162351 vertical), F21 Trio nas mãos, F27 Salada, F15 anel de cebola com barbecue, F04 Bacon,
  M38 fecha o pão, D16 casal comendo, E22 "ou não", F59 Trio nas mãos (preço), P30 caixa de delivery, F44 Bacon com batata, D16 fecho.
  F01 escondia o lanche de cima atrás do texto e F30 é horizontal (1945x972): trocadas. Vídeo sem zoom; foto com avanço a 4x
  (biblioteca 10 `montar_base`). Tremido medido: D16 no corte 0,27/0,24 px contra 0,26/0,25 no take.
- Trilha: American Burger - Christian Hartung (92 BPM, instrumental, calma: editorial), favoritas/Hamburgueria.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/santo_atibaia/santo_atibaia_trio_vN.mp4` (takes: `../santo-atibaia/mezz*.sh`).
