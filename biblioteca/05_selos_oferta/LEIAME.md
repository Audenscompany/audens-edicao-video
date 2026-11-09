# 05 · Selos de oferta empilhados

![referência](referencia.jpg)

Número da oferta gigante entre duas etiquetas ("FIDELIDADE / +50 / PONTOS PRA TROCAR", "1º PEDIDO / R$5 / DE DESCONTO"). Aprovado pelo Arthur em 30/10/2026 (Burger House depoimento v3, `exports/burgerhouse/burgerhouse_depoimento_v3.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, som `pop.mp3` |

## Regras de uso
- **Posição:** terço de cima (`top: 300px`), centralizado.
- **Tempo:** o número entra na palavra do número na narração; as etiquetas podem entrar cada uma na sua palavra
  ("primeiro" e "desconto") ou juntas com 0,25 s de intervalo.
- **Animação:** número bate de 200% para 100% (`power4.out`, 0,26 s); etiquetas caem com rebote.
- **Som:** `pop.mp3`, volume 0,3, no número.
- **Combina com:** edição UGC agressiva (legenda caixa alta com contorno). Em vídeo editorial/calmo, preferir algo mais leve.
- **O que trocar:** etiquetas de cima e de baixo, o número (dentro do `<em>`, fica amarelo), a cor (`--bib-oferta-cor`).
