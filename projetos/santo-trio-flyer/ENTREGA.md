# Santo Burger Atibaia · flyer de story do Santo Trio v1 (03/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio_flyer_story_v1.png` (1080x1920, imagem parada).

- Pedido do Arthur: "faça um flyer do santo trio para story", depois dos vídeos estilo 19 (`../santo-trio19`, `../santo-trio19-curto`).
- Mesma oferta e mesmo visual dos vídeos: R$ 59,90 de segunda a quinta (cardápio conferido em 03/12), fundo escuro com letreiro,
  amarelo #f7c23a, Anton + Instrument Serif + IBM Plex Mono + Inter. Um preço só (o R$ 75 não entra).
- De cima para baixo: SANTO BURGER · ATIBAIA / SANTO TRIO / "de segunda a quinta" → polaroides Salada, Onion e Bacon (recortes da T57,
  as mesmas dos vídeos) → "três burgers por" R$ 59,90 → chips pão brioche / maionese da casa → SEG A QUI · A PARTIR DAS 18H · TERÇA FECHADO
  → botão PEÇA PELO LINK. A faixa de baixo (abaixo de ~1700 px) fica livre para o adesivo de link do story.
- Refazer: editar `flyer.html` e gerar com o Edge headless:
  `msedge --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=3000 --screenshot=<saída.png> file:///<caminho>/flyer.html`

## v2 (03/12/2026): mais agressivo, com foto original e textos mais limpos

Export: `exports/santo_atibaia/santo_atibaia_trio_flyer_story_v2.png` (arquivo `flyer2.html`).

- Pedido do Arthur: "faz mais agressivo, com fotos originais e escritas mais cleans".
- A foto original F21 ocupa a tela inteira, com as cores sem tratamento: três mãos segurando o Bacon, o Salada e o Onion na parede azul.
  Só há sombras em degradê em cima e embaixo, para dar leitura ao texto.
- Saíram as polaroides, o letreiro, a serifa, os chips e a faixa mono. Ficaram quatro blocos:
  1. SANTO BURGER · ATIBAIA + **SANTO TRIO** (Anton 240)
  2. Etiqueta amarela inclinada com "3 BURGERS POR" e **R$ 59,90**
  3. DE SEGUNDA A QUINTA (Montserrat Black)
  4. A PARTIR DAS 18H · PEÇA PELO LINK
- Abaixo de cerca de 1760 px a tela fica livre para o adesivo de link.

## Flyer "para tudo" v1 (03/12/2026): outra pegada, copy mais agressiva

Export: `exports/santo_atibaia/santo_atibaia_trio_flyer_para_tudo_v1.png (peça separada, para não passar de 2 versões por peça)` (arquivo `flyer3.html`).

- Pedido do Arthur: "faz um outro flyer com outra pegada e copy mais agressiva". A v2 continua valendo; esta é uma alternativa.
- A foto original F59 ocupa a tela inteira: uma mão segura o Onion, o Salada e o Bacon na parede azul, e os burgers ficam maiores na tela.
- A pegada é de liquidação ou aviso. Etiqueta amarela inclinada com "PARA TUDO, ATIBAIA!", depois **3 BURGERS** em branco e **R$ 59,90**
  em amarelo, as duas linhas gigantes. Embaixo, duas fitas cruzadas: a amarela diz "★ SANTO TRIO ★ SÓ DE SEGUNDA A QUINTA ★" e a preta
  diz "A PARTIR DAS 18H · PEÇA PELO LINK".
- Tem um preço só. O "SÓ" de segunda a quinta dá urgência sem inventar prazo.
