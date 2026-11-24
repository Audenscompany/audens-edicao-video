# 08 · Ficha de qualidade

![referência](referencia.jpg)

**Vídeo de referência:** estilo 08 na [lista de estilos](../../diretrizes/07_estilos_aprovados.md), [assistir no Drive](https://drive.google.com/file/d/1cWg_nwphdY8Zz1Qjw4I4LoGPhUcx_TpN/view).

Diferenciais da marca como itens numerados de uma ficha: rótulo mono com número e traço, título grande em serifa
e complemento em itálico, com uma faixa "FICHA DE QUALIDADE" no topo que acende uma marca por item. Aprovado pelo
Arthur em 31/10/2026 (Cabral Villa Gourmet, `exports/cabral/cabral_qualidade_ficha_v2.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`. Variações: `referencia_etiquetas.jpg` (com etiquetas de
ingrediente) e `referencia_numero.jpg` (com número grande, "23 SABORES").

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra a faixa e três itens (simples, com etiquetas, com número); clique repete |
| `referencia*.png` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, fontes Playfair Display Black, Instrument Serif itálico, IBM Plex Mono (Medium e SemiBold), som `click-soft.mp3` |

## Regras de uso
- **Quando:** anúncio de qualidade/diferenciais, em tom calmo e premium. Um item por diferencial falado, até 6 itens.
  Só diferenciais que estão no cardápio ou no Instagram da loja.
- **Posição:** faixa em `top: 150px`, item em `left: 70px`, `top: 232px`, sempre no mesmo lugar (um item sai, o
  próximo entra). Degradê escuro no topo (`.bib-ficha-sombra`); o produto fica livre embaixo.
- **Tempo:** número e traço entram no corte do plano do item; cada linha (título, itálico) sobe na sua palavra
  (0,04 s antes); etiquetas na palavra do ingrediente; o item sai 0,18 s antes do próximo corte. Em plano curto
  (menos de 1,5 s), as duas linhas entram juntas logo no corte para dar tempo de ler.
- **Animação:** linhas sobem de dentro de uma máscara (`expo.out`, 0,5 s); traço e marcas da faixa crescem da
  esquerda; etiquetas entram da esquerda com rebote; número grande sobe com rebote.
- **Som:** `click-soft.mp3`, volume 0,26 em cada item e 0,2 em cada etiqueta.
- **Texto:** título com no máximo ~10 letras por linha (132 px); itálico de 2 a 3 palavras; rótulo do item curto
  ("MOLHO", "COPA LOMBO"). Etiquetas com até 2 por item.
- **Cor:** `--bib-ficha-cor` recebe a cor do logo do cliente (dourado `#d9a94a` na Cabral); o resto não muda.
- **Combina com:** 01 (card do Instagram) no fechamento. Não misturar com 06/07 (linguagem de guia/cardápio).
