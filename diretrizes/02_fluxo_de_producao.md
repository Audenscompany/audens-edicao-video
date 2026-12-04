# Fluxo de produção

A regra que organiza tudo: **a edição segue a voz.** Primeiro a narração fica pronta e conferida; depois os
planos são cortados nos tempos das palavras, e os grafismos entram nesses mesmos tempos. Nunca esticar ou
apertar a voz para caber num corte.

## 1. Briefing e fatos
- Leia a [ficha do cliente](../clientes/fichas.md). Se for cliente novo, crie a ficha: cidade, Instagram,
  cardápio online, cores do logo, voz permitida.
- **Abra o cardápio do dia** (cardapioweb, anota.ai, menudino, Brendi, iFood). Anote no `copy.md` cada produto e
  preço que vai aparecer, com a fonte e a data.
- Confira o Instagram (bio, destaques) para diferenciais: "desde 1997", "caseiro", horário de funcionamento.

## 2. Takes
- Os brutos ficam no Drive do cliente. **Não baixe a pasta inteira.** Liste pelo navegador, escolha pelas
  miniaturas e puxe só os escolhidos, já em 1080x1920, com o `mezz.sh` do projeto (o ffmpeg lê direto da URL do
  Drive e o 4K nunca toca o disco). Ver [takes, imagem e cor](05_takes_imagem_e_cor.md).
- Olhe também as fotos da pasta: fotos claras do iPhone (HEIC) viram ótimos planos com avanço lento.
- Áudio dos brutos quase sempre tem a equipe dando direção: não serve para vídeo narrado.

## 3. Copy
- Escreva a narração a partir dos fatos do passo 1 e dos takes que você tem. Cada frase precisa de um plano que
  mostre aquilo. Ver [copy e cardápio](03_copy_e_cardapio.md).
- Escolha o formato pelo número nos [estilos aprovados](07_estilos_aprovados.md), assista ao vídeo de referência no
  Drive e não repita o mesmo estilo nas peças de um mesmo cliente.

## 4. Narração
- Escolha a voz (região do cliente!), gere **um** take, transcreva com o Whisper e meça: erros contra o texto,
  palavras por minuto, pausas, sílaba final. Ver [narração e vozes](04_narracao_e_vozes.md).
- Prepare a narração com o script `colar` do projeto: tira o estalo inicial, encurta só silêncio anormal e grava
  `assets/audio/narracao.wav` + `narracao_palavras.json` (tempo de cada palavra).

## 5. Montagem
- `build_base.py` (ou `comum/pipeline.py`): corta cada plano no tempo da palavra (`start("palavra") - 0,06 s`),
  em velocidade normal, e junta tudo numa `base.mp4` muda.
- `build_overlay.py` (ou `build.py`): gera o `index.html` do HyperFrames com os grafismos nos tempos das palavras,
  a narração e os efeitos sonoros.
- Elementos da biblioteca entram recoloridos com a cor do logo do cliente.

## 6. Checagem e render
```bash
npx --yes hyperframes@0.8.212 check
npx --yes hyperframes@0.8.212 snapshot --at 1,5,10
npx --yes hyperframes@0.8.212 render -q delivery -f 30 -o renders/<peca>_vN.mp4
```
- Todo elemento visual precisa de `class="clip"` + `data-start` + `data-duration`, senão o render pode não
  desenhar (o preview mostra, o MP4 não).

## 7. Finalização e conferência
```bash
ffmpeg -i renders/<peca>_vN.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k \
  -movflags +faststart exports/<cliente>/<peca>_vN.mp4
```
- Faça a [conferência da entrega](08_conferencia_e_entrega.md) **no arquivo exportado**.
- Registre no `copy.md` o que mudou na versão e por quê.

## 8. Depois da aprovação
- Mantenha só as duas últimas versões de cada peça em `exports/<cliente>/` e em `renders/`.
- Apague os takes baixados para a peça (o cliente costuma limitar o que sai do Drive) e deixe o `mezz.sh` +
  a lista de IDs no projeto para puxar de novo se vier revisão.
- Se nasceu um grafismo bom, proponha guardar na [biblioteca](../biblioteca/README.md).
- Se o vídeo aprovado num **estilo novo** ganha o próximo número da lista (o próximo está em `diretrizes/07_estilos_aprovados.md`; em 04/12/2026 é o 20): suba o MP4 para a pasta [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH) do Drive com o nome `NN - Nome do estilo - Cliente.mp4` e acrescente a linha em `diretrizes/07_estilos_aprovados.md` com o link do vídeo. Número não muda nem é reaproveitado.
