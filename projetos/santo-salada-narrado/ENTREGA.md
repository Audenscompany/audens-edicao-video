# Santo Burger Atibaia · "Eu jurava" · Burger Salada narrado com caixinha v1 (21/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_salada_eu_jurava_v1.mp4` (32,7 s, 1080x1920). Segundo vídeo do estilo 23. **v1 aprovada de primeira em 28/12/2026.**

- Pedido do Arthur: "vamos fazer mais uma versão"; na escolha, "Outro produto do Santo" (Burger Salada).
- Narração: "Eu jurava que não existia hambúrguer bom assim aqui em Atibaia. Até eu pedir o Salada do Santo Burger! São cento e sessenta gramas de carne
  na grelha, com o queijo derretendo por cima. Depois vem tomate, cebola roxa, alface crocante e a maionese da casa, tudo no pão brioche selado na
  manteiga. Olha o tamanho disso! Na primeira mordida eu entendi por que ele é um dos mais pedidos. E sai por menos de trinta e cinco reais! Eu abro o
  cardápio, peço e pronto. Eles entregam aqui na região ou você retira lá. Deu vontade, né? Então clica no botão abaixo e pede o seu!"
- Voz: Arthur Audens v1 (eleven_v4), 1 geração, guarda "Valeu!" cortada, colada em 1 passada (31,4 s, 197 ppm). "Búrguer" só no texto da voz.
- Cardápio conferido em 21/12/2026 (segunda): Salada R$ 34,90, selo MAIS PEDIDO, 160 g. Na sexta 18/12 estava R$ 32. **"Menos de R$ 35" vale nos dois
  casos**, então roda a semana toda. Terça fechado, abre às 18h. Se o preço passar de R$ 35, refazer.
- Imagens: takes do Drive (`V_montagem`, E22, G29, N13, T04), sacola e maionese do bruto da montagem, fotos F27 e F63 (Salada de verdade), print real do
  produto (`capturar_salada.cjs`). Vídeo sem zoom. `limpar_montagem.sh` tira o adesivo "0%/100%" e o texto da comanda do `V_montagem`.
- Caixinha embaixo da legenda (classe `chao`) quando o lanche ou o rosto ocupa o alto. Respiro lateral mínimo 103 px.
- Trilha: Rei do Hambúrguer - TheTrend (122 BPM), favoritas/Hamburgueria. Sem som original dos takes.
- Refazer: `bash limpar_montagem.sh`, `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 <saida>`.
