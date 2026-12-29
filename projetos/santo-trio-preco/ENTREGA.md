# Santo Burger Atibaia · "O preço de três" · Santo Trio direto no preço v3 (29/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio_preco_de_tres_v3.mp4` (17,4 s, 1080x1920). **Aprovado em 29/12/2026 = estilo 24, "O preço na tela"** ([Drive](https://drive.google.com/file/d/1We4lbzDzDN0UhQbte0EgfSSqY763shvN/view)).

- Pedido do Arthur, depois de reprovar o "Três é demais?" (cartazes de letra gigante): "não gostei, faz uma nova versão diferente dessa. mais direta ao
  ponto falando de preço com a voz do Arthur". Continua valendo: só produto na tela, sem pessoas.
- Narração: "Cinquenta e nove e noventa não é o preço de um hambúrguer. É o preço de três! No Santo Trio vem um Salada, um Bacon e um com anéis de cebola
  e barbecue. Dá menos de vinte reais cada um! É de segunda a quinta, a partir das seis da tarde, no Santo Burger Atibaia. Clica no botão abaixo e pede o seu!"
- Voz: Arthur Audens v1 (eleven_v4), 1 geração, guarda "Valeu!" cortada, colada em 1 passada (16 s).
- Cardápio conferido em 28/12/2026 (segunda): Santo Trio R$ 59,90. **Rodar só de segunda a quinta** (fim de semana é R$ 75). Terça fechado, abre às 18h.
- Formato: preço fixo no alto desde o quadro 0, comida em tela cheia, câmera atravessa a foto do Trio contando 1, 2, 3.
- v2 (mesmo dia): o Arthur achou a v1 com foto demais ("quero mais vídeos, de resto, ok"). Texto, voz, preço e trilha iguais; vídeo em 14,3 dos 17,4 s.
- v3 (29/12): a v2 foi reprovada nos takes (lanche parado, zoom exagerado, cor opaca). Agora todo plano tem ação, em enquadramento natural.
- Imagens da v3: Salada girando na mão (abertura e "1 Salada", V_montagem limpo), fogo na grelha (G10), Bacon na mão, anéis colocados com a pinça,
  barbecue escorrendo, queijo caindo na carne (N13), carnes com fumaça (G29), pilha de carnes (T04), sacola sendo grampeada, Bacon e Salada indo até a câmera.
  Do 4K "Montagem trio bruto" (`recortar.sh`), com cor levemente puxada e comandas borradas. Aparecem mãos, nenhum rosto. Foto só na passada 1, 2, 3 (F30, 1,2 s).
- Trilha: Rock - FantomStudio (141 BPM), favoritas/Rock. Sem som original dos takes.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 <saida>`.
