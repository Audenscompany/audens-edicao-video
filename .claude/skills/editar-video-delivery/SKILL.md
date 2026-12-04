---
name: editar-video-delivery
description: Fluxo do time Audens para editar anúncios de delivery (hamburgueria, pizzaria, hot dog) em 9:16 e vídeos do YouTube em 16:9 com HyperFrames, do cardápio ao export conferido. Use sempre que pedirem para criar, editar, revisar, refazer ou ajustar um vídeo, story, reels, anúncio, narração ou grafismo de cliente, mesmo sem dizer "skill" (ex.: "faz um story da hamburgueria X", "a voz ficou cortada", "troca os takes", "nova versão do anúncio").
---

# Editar vídeo de delivery (Audens)

Este repositório é o manual do time. Esta skill diz **em que ordem** usar cada parte dele. As regras completas e o
porquê de cada uma estão em `diretrizes/`; aqui ficam só os passos e os pontos onde mais se erra.

## 0. Antes de tudo
- Primeira vez nesta máquina, ou resultado abaixo do esperado: `python ferramentas/conferir_ambiente.py`, e avise cada FALTA.
  Modelo Opus e `git pull` antes de começar.
- Flyer estático, dono falando ou ângulo novo: `diretrizes/09_ideias_referencias_e_flyers.md`.
- Leia `diretrizes/01_regras_de_ouro.md` (uma página).
- Abra a ficha do cliente em `clientes/fichas.md`. Cliente novo: crie a ficha (cidade, Instagram, cardápio, cores, voz permitida).

## 1. Fatos
- Abra o **cardápio online de hoje** e anote no `copy.md` cada produto e preço que vai aparecer, com o link e a data.
- Nunca invente ingrediente, preço ou promoção. Lanche que saiu do cardápio sai também dos takes.
- **Preço só quando ele é o argumento** (oferta real, concorrência, "a conta", desafio de preço), e um só. Peça de
  desejo, marca, diferenciais ou ASMR fecha com dias e horário + card do Instagram. Ver `diretrizes/03_copy_e_cardapio.md`.

## 2. Formato e copy
- Escolha o estilo pelo número (01, 02…) em `diretrizes/07_estilos_aprovados.md` (cada um tem o vídeo de referência
  no Drive), sem repetir um estilo que o cliente já tem, e copie
  o projeto modelo indicado para uma pasta nova.
- Para escrever a copy, use a skill `senior-copywriter-alimenticio` (está neste repositório) e depois aplique
  `diretrizes/03_copy_e_cardapio.md`: cada frase precisa de um take que mostre aquilo, e as palavras que a voz
  erra saem (Catupiry, ketchup, ano por extenso, final átono curto).

## 3. Takes
- `diretrizes/05_takes_imagem_e_cor.md`. Nunca baixe a pasta inteira do Drive: escolha pelas miniaturas e use o
  `mezz.sh` do projeto. Se o pedido limita downloads, pergunte antes.
- Takes claros, em velocidade normal, sem filtro de cor; HDR do iPhone só com `libplacebo` spline + perceptual.

## 4. Narração (a edição segue a voz)
- `diretrizes/04_narracao_e_vozes.md`. Confira a **região** antes de escolher a voz: a "guia local" (47e015f2) é
  proibida em BH, Contagem e região.
- Gere **um** take. Você não consegue ouvir, então meça:
  `VOCAB="Loja, Bairro." python ferramentas/avaliar_voz.py texto.txt take.wav`
  (troca de palavra, palavra > 0,55 s, confiança < 0,75, subida no fim, estalo inicial, última sílaba).
- Prepare com o `colar` do projeto (encurta só silêncio > 0,45 s) e gere `narracao_palavras.json`.

## 5. Montagem e render
- Planos cortados nos tempos das palavras (`start("palavra") - 0,06`), grafismos no mesmo tempo.
- Antes de criar grafismo, procure em `biblioteca/` (fechamento padrão: card do Instagram, elemento 01).
- Para o HyperFrames em si, use as skills `hyperframes`, `hyperframes-cli` e `media-use` (instalação no README).
  Todo elemento visual precisa de `class="clip"` + `data-start` + `data-duration`.
- `npx --yes hyperframes@0.8.212 check`, `snapshot`, `render -q delivery -f 30`.
- Narrado sem som original dos takes; música das favoritas do Drive, escolhida pelo contexto do vídeo (`musicas/GUIA_FAVORITAS.md`); trocar é livre.

## 6. Export e conferência
- `loudnorm=I=-14:TP=-1.5:LRA=11` → `exports/<cliente>/<cliente>_<peca>_vN.mp4`.
- Faça o checklist de `diretrizes/08_conferencia_e_entrega.md` **no MP4 exportado**: transcrição, fim da voz,
  quadros de cada grafismo, sem congelamento, -14 LUFS.
- Guarde só as duas últimas versões de cada peça (as antigas para a lixeira).

## 7. Feedback
- Mude só o que foi reprovado e mantenha o resto aprovado (emende a frase nova no take bom com
  `ferramentas/emendar_trechos.py`).
- Registre no `copy.md` o que mudou e por quê. Regra nova que não está em `diretrizes/`: escreva lá, com o motivo.
- Aprovado: se o vídeo aprovado num **estilo novo** ganha o próximo número da lista (o próximo está em `diretrizes/07_estilos_aprovados.md`; em 04/12/2026 é o 20): suba o MP4 para a pasta [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH) do Drive com o nome `NN - Nome do estilo - Cliente.mp4` e acrescente a linha em `diretrizes/07_estilos_aprovados.md` com o link do vídeo. Número não muda nem é reaproveitado.
