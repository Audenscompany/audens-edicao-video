# Dan's Burger · peça 3, cliente novo no delivery, "áudio de WhatsApp" v1 (11/11/2026)

Export: `exports/dans/dans_zap_cliente_novo_v1.mp4` (27,6 s, 1080x1920, -13,9 LUFS, trilha 14,8 dB sob a voz).

- Pedido: versão totalmente nova, sem promoção, para atrair cliente novo no delivery.
- Estilo 12 "Áudio de WhatsApp" (modelo `cabral-zap`): a amiga pergunta onde pedir hambúrguer em Piracicaba, a resposta é um áudio
  com onda que acende no ritmo da fala, os pontos-chave entram como mensagens enviadas, a amiga responde "pedindo agora!!" e o card do
  Instagram entra no lugar do áudio. Sem preço (não é oferta).
- Cardápio conferido em 11/11/2026: Pancetta Burger (Angus 150 g, parmesão, panceta de rolo, geleia de pimenta), BaconZola
  (Angus 200 g, gorgonzola, geleia de bacon), cliente novo ganha 10 pontos automaticamente, abre todo dia menos quarta
  (seg/ter/dom 18h; qui-sáb 17h45, almoço qui e sex), banner "Respeitamos a chapa, mas amamos a brasa!".
- Voz: **Malu - Casual Explainer** (fhtZMBwha5du5OxuvexO, eleven_v3), primeira peça com ela. 1 geração; o fim do "achou" veio cortado,
  regerei só as duas últimas frases com sobra ("[pause] Beijo!") e emendei **só a última** ("Pede pelo link...") na pausa antes do "Pede",
  porque na regerada a transcrição ouviu "todo dia a menos quarta". Whisper sem pista: 75 palavras iguais ao texto, fim decai a -72 dB.
- Takes novos (nenhum usado nas promos), mezaninos em `takes/` (`mezz.sh`): B02 (#2 Ensaio/02, carne na brasa com labareda),
  T91 (#3 Ensaio/Vídeo 12, montagem do Pancetta), A10 (#4 Ensaio/10, gorgonzola derretendo e o corte ao meio), A05 (#4 Ensaio/05, herói),
  T89 (#3 Ensaio/Vídeo 10, cozinha e equipe). Na tela o BaconZola aparece com tiras de bacon; o cardápio diz geleia de bacon.
- Trilha: American Burger - Christian Hartung (92 BPM), favoritas/Hamburgueria (o guia pede calma e baixa no estilo 12).
- Refazer: `python build_base.py`, `python build_overlay.py`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/dans/dans_zap_cliente_novo_vN.mp4`.

## v2 (11/11/2026): pronúncia do nome
Arthur: a voz dizia "dens"; o certo é Dan's com A. Só as frases com o nome foram regeradas com a grafia "Dans" (escolhida por ele de ouvido) e emendadas nas pausas (`../dans-pronuncia/emendar_dans.py`); o resto da narração e da edição é o mesmo. Export: `exports/dans/dans_zap_cliente_novo_v2.mp4`.
