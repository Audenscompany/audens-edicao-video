# 10 · Edição "fome" (cortes, letras e fontes)

![referência](referencia_tela.jpg)

**Vídeo de referência:** estilo 01 na [lista de estilos](../../estilos.md), [assistir no Drive](https://drive.google.com/file/d/1sBG5A1IBeynQPpZKHSMLC_QBSR-wWCjz/view).
Desde 10/11/2026 o vídeo de referência é a **promo do Dan's Burger** (`exports/dans/dans_promo_2burgers_v1.mp4`, projeto `dans-promo`),
escolhida pelo Arthur no lugar da Rubi'n. Atenção: ela é peça de **oferta** (2 burgers por R$ 69,99, gigantes SÓ HOJE / BACON / CHEDDAR,
bloco "os dois por R$ 69,99"). Em peça de desejo o estilo continua **sem preço**, fechando com dias e horário (modelo `rubin-fome`).

Estilo completo de edição aprovado pelo Arthur em 09/11/2026 (Rubi'n Burguer, `exports/rubin/rubin_fome_v2.mp4`,
projeto `rubin-fome`). Não é um grafismo solto: é o jeito de cortar, legendar e destacar o vídeo inteiro.
Serve para anúncio de desejo/UGC narrado em que o preparo do lanche aparece em planos curtos.

**Preço (regra de 09/11/2026):** o bloco de preço (nome + valor) **não entra por padrão**. Peça de desejo fecha
com dias e horário de funcionamento + card do Instagram; o bloco só volta quando a peça for de oferta ou o preço for o argumento.

**Mudança pedida ao salvar:** as palavras grandes que eram vermelhas (palavra gigante e valor do preço) agora são
**amarelo vivo `#ffd400`** (`--bib-fome-destaque`). As referências `referencia_*.jpg` ainda mostram o vermelho do
vídeo original; a `previa.html` já mostra o amarelo.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | CSS, blocos e funções GSAP (`bibFomeLegenda`, `bibFomeGigante`, `bibFomeFlash`, `bibFomePreco`) |
| `cortes_zoom.py` | Monta o vídeo base com ffmpeg: um plano por frase, corte seco, take original (zoom só em foto, a 4x) |
| `medir_tremor.py` | Mede o tremido entre quadros (px); o plano montado tem de dar o mesmo número do take |
| `previa.html` | Toca 9 s do estilo sobre quadros do Rubi'n; clique repete |
| `referencia_*.jpg` | Quadros do vídeo aprovado (legenda, gigante, sensação, preço) e a grade `referencia_tela.jpg` |
| `assets/` | Anton, Inter (Medium, ExtraBold), Instrument Serif itálico, sons e 6 fundos de exemplo |

## Transições (o corte)
- **Corte seco no tempo da voz**, um plano a cada ~1 s (1 a 2 palavras-chave por plano). Nada de dissolve, slide ou
  transição de CapCut: o ritmo vem do corte.
- **Take sem zoom (19/11/2026).** O vídeo entra exatamente como foi gravado: sem zoom, sem filtro de nitidez ou ruído, sem grade.
  O zoom lento por quadro do ffmpeg anda em degraus de 2 px e deixava os planos "tremidos" (5 a 8x o tremido do take, medido
  com `medir_tremor.py`). Só foto parada pode ter zoom suave, feito a 4x (`foto()` no `cortes_zoom.py`).
  (Até 18/11 o estilo tinha zoom lento alternado em todo plano; foi retirado.)
- **Flash branco** (55 % caindo em 0,14 s) só em 3 cortes: os dois primeiros cortes do gancho e a virada para o preço.
  Mais que isso cansa.
- Os cortes caem no início da palavra (`narracao_palavras.json`, campo `s`), em quadros inteiros a 30 fps.

## Letras e fontes
| Camada | Fonte | Tamanho / cor | Posição | Entrada e saída |
|---|---|---|---|---|
| Legenda | Inter ExtraBold 800 | 74 px, branco, minúscula, `-0.015em`, sombra | `top: 1250px`, centro | 2 a 4 palavras por vez; `scale .86→1`, `y 18→0`, `back.out(2.2)` 0,14 s, 0,03 s antes da palavra; some seca 0,02 s antes do próximo trecho |
| Sensação | Instrument Serif itálico | creme `#f3e6c4`; 1,45x dentro da legenda ("carne *artesanal*", "pão *brioche*") ou 2,3x sozinha ("*estalando*", "*derretendo*") | no lugar da legenda | igual à legenda |
| Palavra gigante | Anton | **300 px amarelo `#ffd400`** (245 px para 7+ letras: CHEDDAR), maiúscula | `top: 230px`, centro | cai de 1,45x com `expo.out` 0,22 s, 0,04 s antes da palavra; sai encolhendo para 0,92 em 0,12 s |
| Preço · nome | Instrument Serif itálico | 170 px creme | `top: 230px` | sobe 30 px, `expo.out` 0,3 s em "esse é o [nome]" |
| Preço · valor | Anton | **270 px amarelo**, "R$" 110 px branco | logo abaixo do nome | cai de 1,5x, `expo.out` 0,24 s no primeiro número falado |
| Fechamento | card do Instagram (biblioteca 01) | | `top: 1500px` | entra em "clica" |

- **Palavra gigante só nos gatilhos** (3 no vídeo todo: FOME, BACON, CHEDDAR). A legenda continua embaixo enquanto a
  gigante está no topo. A gigante é a palavra que **o plano mostra** (a copy casa com o vídeo).
- **Sensação** é a palavra de textura/ação (estalando, derretendo, artesanal, brioche); 1 por frase no máximo.
- **Um preço só**, do lanche que aparece, conferido no cardápio do dia. Nada de etiqueta por item (ver "sem cara de encarte").
- Sombras de topo (`.bib-fome-somT`, 760 px) e base (`.bib-fome-somB`, 1000 px) sempre ligadas: dispensam caixa atrás do texto.
- Amarelo sobre cheddar some: no plano da gigante, deixar o queijo **abaixo** de ~550 px (área escura no topo).

## Som
`whoosh-short` (0,14) 0,1 s antes dos cortes com flash, `pop` (0,2–0,22) em cada gigante, `impact-bass-1` (0,2) no
valor do preço, `click-soft` (0,24) no card do Instagram. Narrado sem som original dos takes; trilha 14 dB sob a voz, -14 LUFS.

## Roteiro que funcionou (~20 s de fala, ~22 s de vídeo)
> Duvido você assistir esse vídeo até o final sem ficar com FOME. Olha essa carne artesanal na chapa. O BACON
> estalando do lado. E o CHEDDAR derretendo em cima, olha isso! Aí fecha com o pão brioche e pronto! Ficou com
> fome, né? Esse é o [lanche], [preço por extenso]. Todo dia a partir das [hora], em [cidade]. Clica no link e pede o seu!

Voz enérgica e natural (Mariana, ElevenLabs v3 `[excited]`), uma geração, falas coladas.

## Combina com
01 (card do Instagram) no fechamento. Não misturar com 08 (ficha, editorial calmo) nem 09 (cartão branco de teste).
