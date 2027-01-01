# Santo Burger Atibaia · "Deixa o refri do lado" · animação 3D sobre a má experiência do delivery v1 (01/01/2027)

Export: `exports/santo_atibaia/santo_atibaia_3d_refri_do_lado_v1.mp4` (36,2 s, 1080x1920). Aprovado em 01/01/2027, na v1 = estilo 25 (Copy em 3D).

- Pedido do Arthur: copy diferente da "Pedra Grande", mais agressiva e com palavras normais ("aperitivo é uma palavra pouco usada"); tema: má experiência
  no delivery da concorrência (lanche seco, entrega demorada, caro pelo que entrega). Ele escolheu o roteiro 1 e a voz do Lucas.
- Narração: "Atibaia, você pede um hambúrguer e espera. Espera. E espera mais um pouco. Uma hora depois, chega. Frio, seco, a carne parecendo sola de chinelo!
  Você dá a primeira mordida e precisa de um gole de refri pra descer. Aí lembra quanto pagou. Dá raiva, né? Demorado, seco e caro. E ainda te pedem cinco estrelas!
  Agora, olha o Santo Burger. Cento e sessenta gramas de carne, queijo derretendo, maionese, tomate e pão selado na manteiga. São dois! Com batata.
  Separado, noventa e quatro e setenta. No combo, setenta e quatro e noventa. Seu dinheiro já sofreu demais na mão dos outros. Pede no Santo Burger.
  Ou pede lá de novo. Mas já deixa o refri do lado."
- Cenas: relógio que dispara, motinho que acelera e não anda, lanche que cai feito tijolo e abre com uma sola de chinelo, mordida seca + copo de refri, etiqueta R$$$ que
  esmaga o lanche, cinco estrelas que caem até sobrar uma; a cor entra com a montagem do Burger Salada; moeda com curativo; fecho com o refri.
- Nenhum concorrente é citado pelo nome. Não promete entrega rápida: falta o tempo médio do Santo Burger.
- Voz: Lucas - Social Media Voice (eleven_v4), 1 geração, guarda "Valeu!" cortada, colada em 1 passada (35,2 s).
- Cardápio conferido em 01/01/2027 (sexta): 2 Burger Salada + batata M R$ 74,90; separado 94,70. Em 21/12 (segunda) o combo estava R$ 86,90: **rodar de sexta a domingo** e reconferir.
- 3D: Blender 5.3 (EEVEE), `blender/pecas.py` (igual ao santo-3d-pedra) e `blender/cenas.py` (peças novas: relógio, moto, chinelo, copo, estrela, moeda, mordida).
- Trilha: Rock (instrumental, 141 BPM) - FantomStudio, favoritas/Rock.
- Refazer: `python tempos.py`, `bash render3d.sh`, `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 <saida>`.
