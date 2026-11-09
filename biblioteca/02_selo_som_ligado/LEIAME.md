# 02 · Selo "som ligado"

![referência](referencia.jpg)

Abertura de vídeo com som importante (ASMR, chapa, crocância): pede para ligar o som. Aprovado pelo Arthur em 30/10/2026 (Burger House ASMR v4, `exports/burgerhouse/burgerhouse_asmr_primeiro_pedido_v4.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo |

## Regras de uso
- **Posição:** centro da tela (`top: 900px`). O Arthur pediu no meio, não no topo.
- **Tempo:** entra a 0,15 s do vídeo e sai em ~2 s, antes do primeiro corte.
- **Animação:** sobe 24 px saindo do desfoque (0,4 s, `expo.out`); sai com desfoque (0,22 s).
- **Som:** nenhum próprio (o som do vídeo é o assunto).
- **Texto:** sempre "som ligado", minúsculo.
