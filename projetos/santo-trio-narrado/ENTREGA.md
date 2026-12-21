# Santo Burger Atibaia · "Me arrependi" · Santo Trio narrado com caixinha v2 (21/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_trio_me_arrependi_v2.mp4` (33,8 s, 1080x1920). Piloto da "caixinha narrada". **v2 aprovada em 21/12/2026 = estilo 23.**

- v1 → v2, feedback do Arthur: "tomar cuidado com as bordas sempre, nenhum vídeo pode extrapolar a linha de respiro" e "só não gostei de usar muitas
  imagens". Caixinhas menores e frase longa em 2 linhas (respiro mínimo de 106 px, conferido com `ferramentas/conferir_bordas.cjs`); fotos caíram de 9 para 4
  momentos, no lugar entraram 18 planos de vídeo do bruto da montagem (`recortar.sh`). As comandas da bancada (nome, telefone e endereço de cliente,
  e o Trio a R$ 75) ficaram fora do quadro.

- Pedido do Arthur: piloto da caixinha narrada, com a voz dele clonada, para o Santo Trio.
- Copy: modelo Arrependimento. Saiu "pagava mais caro no aplicativo" (não conferido).
  Primeira pessoa mantida a pedido dele.
- Narração: "Eu pedi aquele trio que tá todo mundo falando aqui em Atibaia e me arrependi. Me arrependi por não ter pedido antes! Eu moro aqui
  na região e já tava cansado de pedir lanche e me frustrar. Aí conheci o Santo Burger. No Santo Trio vêm três lanches, um diferente do outro.
  O Salada, com alface, tomate e a maionese da casa. O de anéis de cebola com barbecue. E o Bacon com cheddar derretido. E não é mini não,
  olha o tamanho disso! De segunda a quinta os três saem por cinquenta e nove e noventa. Eu abro o cardápio, peço e pronto. Eles entregam
  aqui na região ou você retira lá. Clica no botão abaixo e pede o seu trio!"
- Voz: Arthur Audens v1 (eleven_v4), 1 geração, guarda "Valeu!" cortada, colada em 1 passada (37,4 → 32,5 s, 226 ppm). "Búrguer" só no texto da voz.
- Cardápio conferido em 21/12/2026: Santo Trio R$ 59,90 (riscado R$ 75, -20%), MAIS PEDIDO; Salada, Onion e Bacon de 80 g no brioche.
  **Rodar só de segunda a quinta** (no fim de semana o Trio volta a R$ 75). Terça fechado, abre às 18h.
- Imagens: só o Trio de verdade. Fotos F59 (2x), F21 e T19; vídeo da montagem (bruto de 07/12), com cor HDR convertida e recorte fixo;
  print real do produto no cardápio (`capturar_trio.cjs`, tela cheia, toque em Adicionar). Vídeo sem zoom.
- Visual: linha branca Montserrat + palavra forte Anton no amarelo #f7c23a, no alto; legenda de 1 a 3 palavras a 63%, ingrediente em amarelo.
- Trilha: BURGER SHACK - 5050 Music (127 BPM), favoritas/Hamburgueria. Sem som original dos takes.
- Refazer: `bash recortar.sh`, `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 <saida>`.
