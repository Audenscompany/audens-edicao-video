# 09 · Teste do hambúrguer (formato de concorrência)

![referência](referencia_tela.jpg)

**Vídeo de referência:** estilo 15 na [lista de estilos](../../diretrizes/07_estilos_aprovados.md), [assistir no Drive](https://drive.google.com/file/d/1_kvFYJsUVmWzBxwioK6WVYLAc0IkEs6L/view).

Formato completo de anúncio de **concorrência sem citar ninguém**: o espectador faz um "teste" com três perguntas
sobre o lanche que ele pede hoje, a lista vai se marcando com o produto da loja, a dor aparece só em texto sobre
fundo escuro, e a cor volta com flash no nome da loja, com placar "3/3", preço e endereço. Aprovado pelo Arthur
em 09/11/2026 (Alles Burguer, `exports/alles/alles_story_concorrencia_v2.mp4`, projeto `alles-stories/conc`).
É um dos padrões para anúncio de concorrência (o outro é a tela dividida "lanche comum" da `doguito-stories`).

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, blocos e funções GSAP prontos (gancho, lista, dor, virada, onde) com exemplo de tempos |
| `previa.html` | Abre no navegador e toca o formato inteiro com os tempos da Alles; clique repete |
| `referencia_*.jpg` / `referencia_tela.jpg` | Quadros do vídeo aprovado: gancho, lista, dor, placar e preço, onde, fechamento |
| `assets/` | Anton, Inter (SemiBold, Bold, ExtraBold), sons (`impact-bass-1/2`, `click-soft`, `pop`, `whoosh-short`) e fundo de exemplo |

## Roteiro modelo (~16 s de fala, ~18 s de vídeo)
> Antes de pedir hambúrguer hoje em [cidade], faz esse teste. Tem [gramas] gramas de carne? O pão é [pão]?
> A maionese é [artesanal]? Se faltou alguma, você tá pagando por menos do que merece. Na [loja] isso é o padrão,
> e sai a partir de [preço por extenso]. É lá no [bairro], todo dia. Clica aqui e vem comparar.

- As três perguntas são **diferenciais que todos os lanches da casa têm** (conferir no cardápio do dia: gramatura,
  pão, molho da casa). Nada de ingrediente de um lanche só.
- O preço é o do **lanche mais barato que cumpre as três perguntas**, conferido no cardápio no dia da produção
  e anotado no `copy.md` com a data. Preço muda: na reedição, reconferir (Alles: R$ 28 virou R$ 33 em 5 dias).
- Narração por extenso ("cento e cinquenta gramas", "trinta e três reais"); terminar numa palavra tônica
  ("comparar", não "prova"). Voz didática e natural, de pessoa comum (aprovada: @rolezandocuritiba, speed 1.0).
- **Nunca** nome de concorrente nem de aplicativo. A comparação é com "o lanche que você pede".

## Planos (um por frase, velocidade normal)
| Fala | Plano | Grafismo |
|---|---|---|
| Antes de pedir... faz esse teste | lanche da casa inteiro, aberto | gancho: rótulo + "FAZ ESSE / TESTE" (Anton 180) |
| Tem 150 g de carne? | carnes na chapa | lista branca no topo, 1º item + check na palavra "carne" |
| O pão é brioche? | lanche na mão ou no prato com o pão visível **abaixo** do cartão | 2º item + check em "brioche" |
| A maionese é artesanal? | maionese visível abaixo do cartão | 3º item + check em "artesanal" |
| Se faltou alguma... merece | **fundo escuro, sem comida** | dor: "SE FALTOU ALGUMA / PAGANDO / POR MENOS" |
| Na [loja] isso é o padrão | lanche diante do logo da casa | flash branco no corte + placar "3/3 · NA [LOJA] · É O PADRÃO" |
| e sai a partir de... | mesmo plano ou outro lanche | preço "A PARTIR DE / R$ 00" |
| É lá no [bairro], todo dia | fachada | pino com bairro e horário |
| Clica aqui e vem comparar | lanche inteiro, plano aberto | card do Instagram (biblioteca 01) |

O cartão da lista fica no **topo** (`top: 280px`) para o produto aparecer inteiro embaixo: escolher planos em que
carne, pão e maionese estejam abaixo de ~700 px. Na dor, nunca pôr lanche da própria loja em preto e branco (passa a
ideia de que o lanche dela é o ruim): usar um plano escuro sem comida, por exemplo
`ffmpeg -f lavfi -i "color=c=0x16110e:s=1080x1920:r=30:d=6" -vf "noise=alls=7:allf=t,vignette=PI/4,format=yuv420p" fundo_escuro.mp4`.

## Regras de uso
- **Tempo:** gancho bate em "faz" (0,06 s antes); cada item da lista entra no início da pergunta e o check pula
  0,08 s depois da palavra que responde; a dor sobe em "pagando"; o flash é no corte para a loja; placar em "isso",
  preço em "e sai"; onde em "É lá". Cada bloco sai 0,1 a 0,16 s antes do próximo corte.
- **Animação:** gancho e selos entram em escala 1,3–1,4 → 1 com `power4.out` (0,26–0,3 s); itens da lista entram da
  esquerda (24 px, `power3.out`) e o check com `back.out(3)`; placar e preço levemente tortos (-3° e 2°).
- **Som:** `impact-bass-1` no gancho (0,16), `click-soft` em cada check (0,24), `whoosh-short` na dor (0,12),
  `impact-bass-2` no flash (0,18), `pop` no placar, no preço (0,26) e no onde (0,2). Sem som original dos takes.
- **Cor:** `--bib-teste-cor` recebe a cor forte do logo (vermelho `#c8201f` na Alles; vai nos checks, rótulo da lista e
  placar) e `--bib-teste-destaque` a cor de apoio (ouro `#f6b81c`; "TESTE", "3/3" e o selo de preço).
- **Combina com:** 01 (card do Instagram) no fechamento. Não misturar com 08 (ficha, linguagem editorial calma).
