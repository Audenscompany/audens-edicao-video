# Dan's Burger · peça 4, formato novo "Rastreio do pedido" v1 (11/11/2026)

Export: `exports/dans/dans_rastreio_v1.mp4` (20,8 s, 1080x1920, -14,7 LUFS, trilha 13,2 dB sob a voz).

- Pedido: "uma nova versão para o Dan's que não exista ainda". Formato que não está nos estilos 01-16; se aprovado, vira o **17 · Rastreio do pedido**.
- Como funciona: POV de quem pede. Um cartão de rastreio (logo do Dan's, "1x Cheese Salad · delivery") desce no topo e acende uma etapa
  por vez no tempo da fala: Confirmado (na palavra "Pedido"), Na brasa ("direto"), Montando ("cheddar"), A caminho ("sai"), Entregue ("chegou").
  Bola da etapa fica amarela do logo (#ffcf1f) com pop, a barra avança, a frase de status troca embaixo ("Seu burger está na brasa"...).
  Som "ping" nas etapas e de notificação no "Entregue". Legenda Inter ExtraBold 72 px branca, palavra-chave em amarelo.
  Sem preço (não é oferta), sem tempo de entrega e sem número de pedido. Fecha com dias e horário + card do Instagram (bib. 01).
- Cardápio conferido em 11/11/2026 (Cheese Salad, horários, delivery). Ver `copy.md`.
- Voz padrão Mariana (eleven_v3, [excited]): 1 geração já com sobra "[pause] Valeu!" no fim, cortada no silêncio antes dela;
  não precisou regerar nada. Whisper sem pista: todas as palavras certas, fim decai a -95 dB.
- Takes (mezaninos em `takes/`, `mezz.sh`): T89 (comanda, cozinha, carne na grelha sobre brasa, embalagem com logo, cheddar),
  B02 (labareda), T80 (montagem do Cheese Salad), T87 (os dois comendo).
- Trilha: Rei do Hambúrguer - TheTrend (122 BPM), favoritas/Hamburgueria.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/dans/dans_rastreio_vN.mp4`.

## v2 (11/11/2026): sem o fundo do cartão
Arthur gostou da ideia, mas o contorno/fundo cinza claro do cartão brigava com os takes. Agora os elementos ficam direto sobre o vídeo:
textos brancos com sombra, bolas das etapas escuras translúcidas com borda branca (acesas ficam amarelas), trilho branco translúcido
com preenchimento amarelo, e um degradê escuro no topo (760 px) para dar contraste. Export: `exports/dans/dans_rastreio_v2.mp4`.

## v3 (11/11/2026): pronúncia do nome
Arthur: a voz dizia "dens"; o certo é Dan's com A. Só as frases com o nome foram regeradas com a grafia "Dans" (escolhida por ele de ouvido) e emendadas nas pausas (`../dans-pronuncia/emendar_dans.py`); o resto da narração e da edição é o mesmo. Export: `exports/dans/dans_rastreio_v3.mp4`.

## v4 (11/11/2026): "pede no Dans" sem pausa
Na v3 a primeira frase regerada saiu "pé...de no Dans" (silêncio dentro do "pede", 0,84 s). Regerada de novo (pede 0,46 s, sem pausa) e emendada; o "Dans Burger" do fim é o da v3. Export: `exports/dans/dans_rastreio_v4.mp4`, também a referência 17 no Drive.

## v5 (11/11/2026): "Dans" sem esticar, aprovado
Na v4 o "Dans" no fim da frase saía esticado ("daaans", 0,5 s). Regerei "...pede no Dans: pedido confirmado..." (nome no meio da frase, ~0,3 s) e usei só o trecho até o "Dans" (`../dans-pronuncia/emendar_rastreio5.py`); o "Pedido confirmado..." é o original. Arthur aprovou a narração antes de remontar. Export: `exports/dans/dans_rastreio_v5.mp4`, também a referência 17 no Drive.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/dans/dans_rastreio_v6.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh dans-rastreio <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
