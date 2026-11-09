# 07 · Cartão de lista ("e ainda tem")

![referência](referencia.jpg)

Mostrar variedade do cardápio (sabores, especiais) num cartão escuro por cima do plano. Aprovado pelo Arthur em 29/10/2026 (Doguito v1, `exports/doguito/doguito_anuncio_v1_sampadicas.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, fonte `Anton-Regular.ttf`, fonte `InstrumentSerif-Italic.ttf`, som `pop.mp3` |

## Regras de uso
- **Posição:** cartão centralizado (`left: 90px`, `top: 480px`, 900 px de largura); o plano escurece por trás (62%).
- **Tempo:** cartão entra no começo da frase ("e ainda tem..."); cada item na sua palavra; "e mais N no cardápio"
  logo depois do último item (só com o número real do cardápio).
- **Animação:** cartão sobe com rebote (0,4 s); itens batem de 190% girando (`power4.out`, 0,26 s).
- **Som:** `pop.mp3`, volume 0,26, em cada item.
- **Limite:** até 3 itens na lista; o resto vai no "e mais N".
- **Fontes:** Anton (título e itens), Inter (cabeçalho), Instrument Serif itálico (rodapé). Estão em `assets/`.
