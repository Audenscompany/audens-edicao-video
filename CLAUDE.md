# Instruções para o Claude Code

Este repositório guarda as diretrizes de edição de vídeo da Audens (anúncios de delivery em 9:16 e vídeos do
YouTube em 16:9). Quem pede é o time de edição; responda em português.

## Antes de editar qualquer peça
Na primeira vez nesta máquina (ou se o resultado estiver abaixo do esperado), rode `python ferramentas/conferir_ambiente.py`
e avise quem pediu sobre cada FALTA. Use o modelo Opus. Rode `git pull` antes de começar.
Use a skill `editar-video-delivery` (em `.claude/skills/`); para escrever copy, `senior-copywriter-alimenticio`.
Se as skills do HyperFrames não estiverem instaladas, rode `bash ferramentas/instalar_skills.sh`.
Vídeos de referência, músicas (comece pelas favoritas), efeitos sonoros e fontes ficam no Drive [🔒AUDENS EDIÇÃO DE VÍDEO](https://drive.google.com/drive/folders/1_GpiD3nkls5TGortTQs_0Aep4cmzv8Wr)
(01 referências, 02 músicas, 03 efeitos, 04 fontes); o README lista os links de cada pasta.

1. Leia `diretrizes/01_regras_de_ouro.md` e siga `diretrizes/02_fluxo_de_producao.md`.
2. Abra a ficha do cliente em `clientes/fichas.md` e **o cardápio online do dia**. Nunca invente ingrediente,
   preço ou promoção; anote fonte e data no `copy.md` do projeto.
3. Confira a região do cliente antes de escolher a voz: a voz "guia local" (47e015f2) é proibida em BH, Contagem
   e região.
4. Procure o grafismo em `biblioteca/` antes de criar um novo; o fechamento padrão é o card do Instagram (01).
5. Para flyer estático, peça com o dono falando ou ângulo novo, leia `diretrizes/09_ideias_referencias_e_flyers.md`.
6. Escolha o estilo pelo número (01, 02…) em `diretrizes/07_estilos_aprovados.md`, assista à referência no Drive
   e parta do projeto modelo indicado.

## Regras de trabalho
- A edição segue a voz: narração pronta e conferida primeiro, cortes e grafismos nos tempos das palavras.
- Gere **uma** narração por vez. Confira todo take com `ferramentas/avaliar_voz.py` (você não consegue ouvir:
  meça). O fim da fala vem do som, não do Whisper.
- Takes do Drive: nunca baixar a pasta inteira; usar o `mezz.sh` do projeto. Perguntar antes se o pedido limita
  downloads.
- Sem filtro de cor. HDR do iPhone só com `libplacebo tonemapping=spline:gamut_mode=perceptual` para bt709.
- Vídeo narrado sem o som original dos takes. Música: favoritas do Drive primeiro, escolhidas pelo contexto (`musicas/GUIA_FAVORITAS.md`); trocar por outra é livre.
- HyperFrames `0.8.212`: todo elemento visual com `class="clip"`, `data-start` e `data-duration`. Rode
  `check` e `snapshot`, e confira os quadros **do MP4 exportado**.
- Export com `loudnorm=I=-14:TP=-1.5:LRA=11` em `exports/<cliente>/<cliente>_<peca>_vN.mp4`; guarde só as duas
  últimas versões de cada peça (as antigas vão para a lixeira, nunca apagar direto).
- Mídia (vídeo, áudio, renders, takes) nunca entra no Git; o `.gitignore` já bloqueia.

## Quando aprender algo novo
Se uma peça for reprovada por um motivo que não está nas diretrizes, ou aprovada com uma receita nova, escreva a
regra no arquivo certo de `diretrizes/` (com o porquê) e atualize `clientes/fichas.md`. Se o vídeo aprovado num **estilo novo** ganha o próximo número da lista (o próximo está em `diretrizes/07_estilos_aprovados.md`; em 04/12/2026 é o 20): suba o MP4 para a pasta [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH) do Drive com o nome `NN - Nome do estilo - Cliente.mp4` e acrescente a linha em `diretrizes/07_estilos_aprovados.md` com o link do vídeo. Número não muda nem é reaproveitado.
