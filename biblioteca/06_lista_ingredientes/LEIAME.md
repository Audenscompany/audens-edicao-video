# 06 · Lista de ingredientes com check

![referência](referencia.jpg)

Enumeração de ingredientes ou itens, uma etiqueta por palavra falada. Aprovado pelo Arthur em 29/10/2026 (Doguito v1, `exports/doguito/doguito_anuncio_v1_sampadicas.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, fonte `InstrumentSerif-Italic.ttf`, som `click-soft.mp3` |

## Regras de uso
- **Posição:** alinhada à esquerda (`left: 70px`, `top: 250px`), em cima do plano; o produto fica livre embaixo.
  Usar um degradê escuro no topo se o plano for claro.
- **Tempo:** cada etiqueta entra 0,04 s antes da palavra do item na narração.
- **Animação:** entra da esquerda com rebote (`back.out(2.2)`, 0,28 s). A palavra extra em serifa itálica
  ("crocante") entra por último, na palavra dela.
- **Som:** `click-soft.mp3`, volume 0,3, em cada etiqueta.
- **Destaque:** o último item (ou o principal) usa a classe `destaque` (fundo amarelo, check vermelho).
- **Limite:** até 5 itens; complemento pequeno opcional com `<small>`.
