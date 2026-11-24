# Tia Penha Burger · Black "É BOMBA!" (story 9:16, 24/11/2026)

Pedido (24/11/2026): editar no estilo da peça Black já feita ("BLACK TIA PENHA.mp4", Drive, id
1uMsOcgaa0VmyMCK1eANGgx6VGYnDA6g4) usando o áudio do vídeo de tela preta enviado no pedido, e "só amenizar o corte
do ÉEEE BOMBA pro resto". Peça de oferta: preço é o argumento (R$ 1).

## Áudio (não foi gerado: veio pronto no pedido)
"É bomba! A Black da Tia Penha é hoje! Hambúrguer artesanal de cem gramas por apenas um real! É isso mesmo! Os
primeiros cem clientes vão ter direito a um hambúrguer quase de graça. Mas atenção, é somente um por pessoa e é pra
comer aqui na loja, hein? Só lembrando que não acompanha a batata. E pra pegar o seu por um real, tem que postar e
marcar a Tia Penha Burger no Instagram. Começa hoje às seis da tarde. Então já chama quem vai com você e chega cedo,
porque é só pros cem primeiros."

Emenda (`comum/preparar_audio.py`), medida no original: o "É BOMBA!" (0–2,43 s) estava 7 dB acima do resto
(-11,1 x -18,2 LUFS), mais brilhante, e terminava num corte seco com a voz entrando 80 ms depois. Agora: -5 dB e
-3 dB de agudo no "bomba", fade de 70 ms com cauda curta de ambiência (~0,4 s) e 0,22 s de respiro antes de "A Black…";
um whoosh baixo passa por cima da troca de plano. Resultado: "bomba" ~2 LU acima da voz (era 7). O resto do áudio
não foi mexido.

## De onde vem cada afirmação
- Arte oficial da Black no Drive ("BLACK FRIDAY.TIA PENHA.png", 18/11/2026, pasta 02 - TIA PENHA): Smash Blend
  Angus 100 g, queijo prato e molho da casa, R$ 1,00, 24/11 a partir das 18 horas, primeiros 100 clientes, um lanche
  por pessoa, somente consumo no local, não acompanha batata, Avenida Contagem, 1743, Santa Inês, BH.
- Postar e marcar @tiapenhaburger: narração do pedido.
- Foto do polaroide: recorte do lanche da mesma arte oficial (o smash da ação não foi filmado).

## Edição
- Estilo da peça Black (Anton creme/vermelho, rótulo Plex Mono, itálico Instrument Serif, polaroide em fundo escuro,
  R$ 1 gigante, passos numerados com moldura de câmera, fechamento "SMASH R$ 1" + card do Instagram, biblioteca 01).
- Takes (CAPTAÇÃO 09.11): 8971, 0377, 8964, 8974, 8988, 8965, 8986 (4:3 SDR) e 20261109_201700 / 202038 (SDR).
  Os HDR da peça Black (8914 neon, 8915 salão, 8923 balcão) ficaram de fora: o libplacebo na nuvem sai com grade
  (ver diretrizes/05). Neon: 201700; salão: 202038; "comer aqui na loja": 8986.
- Música: BURGER SHACK (5050 Music, 127 BPM), favoritas/Hamburgueria, desde o 0 da faixa — é a mesma da peça Black
  (achada por correlação de espectro). Leito 13 LU abaixo da voz com sidechain.
- Export: `exports/tiapenha/tiapenha_black_bomba_v1.mp4`, 34,1 s, -14,0 LUFS, pico -1,4 dB.

## Refazer
```
bash mezz.sh
ffmpeg -i <áudio do pedido .mp4> -vn -ar 48000 -ac 2 story/assets/audio/narracao.wav   # v2: sem tratamento
WMODEL=small python -I comum/palavras.py   # depois corrija "É bom, pai!" para "É"(0) e "bomba!"(1,2 s) no json
python story/build.py
cd story && npx --yes hyperframes@0.8.212 render -q delivery -f 30 -o renders/story_vN.mp4
python comum/exportar.py story/renders/story_vN.mp4 N
```

## v2 (24/11/2026) — feedback na v1
"Os elementos ficaram meio fora do lugar, não gostei da fonte do texto e o fade bugou, usa esse áudio aq, mudei só o
fade." Sobre a fonte: "quero algo bem agressivo mesmo".
- Áudio: o do 2º pedido (`8fc39c52-1124_11.mp4`), com o fade do "É BOMBA!" feito pelo time, entra **sem tratamento**
  (o `preparar_audio.py` da v1 fica só de histórico). Sem o whoosh que eu tinha posto em cima da emenda.
- Fonte: Montserrat Black Italic em caixa alta com sombra dura preta, rótulo em tarja vermelha inclinada, frase de
  apoio em tarja branca, pílulas e selos com sombra dura; entradas com "slam" e tremida nas palavras fortes.
- Lugar: tudo num bloco centralizado a partir de 290 px (a v1 começava em 200, fora da área segura 270-1540); cada
  título medido com a fonte para caber em 940 px; câmera/EXIF e rodapé dentro da área segura.
- Export: `exports/tiapenha/tiapenha_black_bomba_v2.mp4`, 33,9 s, -14,1 LUFS, pico -1,4 dB.
