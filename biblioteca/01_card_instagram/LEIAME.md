# 01 · Card do Instagram

![referência](referencia_card.png)

Fechamento do anúncio no lugar do botão de CTA: foto do perfil do cliente com o anel do Instagram, o @ e uma
linha curta de ação. Aprovado pelo Arthur em 30/10/2026 (Burger House ASMR v4, `exports/burgerhouse/burgerhouse_asmr_primeiro_pedido_v4.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o card animado sobre um quadro de exemplo (clique repete) |
| `referencia_card.png` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Foto de exemplo, fundo de exemplo e o som de entrada (`click-soft.mp3`) |

## O que trocar em cada cliente
- **Foto:** a do perfil do Instagram do cliente (150x150 basta). Pegar pela página do perfil e salvar em
  `assets/img/` do projeto.
- **@:** o perfil real do cliente, sempre conferido na página.
- **Subtítulo:** curto e verdadeiro. Aprovado: "peça no link abaixo" (o link do anúncio leva ao cardápio).
  Não usar "peça pelo link do perfil" (o Arthur trocou).

## Regras de uso
- **Posição:** centralizado, `top: 1480px` em 1080x1920. Fica acima da área de legenda e botões do Reels.
- **Quando entra:** junto com a palavra "clica" da narração (ou no início do bloco final, se não houver
  narração), e fica até o fim do vídeo.
- **Animação:** sobe 30 px e assenta em 0,55 s (`expo.out`); o anel gira -90° → 0° em 0,8 s.
- **Som:** `click-soft.mp3`, volume 0,24, no mesmo instante da entrada.
- **Fundo:** o vídeo continua rodando por trás. Se o plano for muito claro embaixo, usar um degradê escuro
  de baixo para cima (como o `.fadeb` da Burger House ASMR).
- **Em cima dele:** o nome da casa em Instrument Serif itálico (150 px) + rótulo pequeno espaçado
  ("DELIVERY EM AVARÉ") no topo do quadro, como no vídeo de referência.
