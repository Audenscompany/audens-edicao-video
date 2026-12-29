# Takes, imagem e cor

## Pegar os takes do Drive
- **Nunca baixe a pasta inteira** (o disco enche e o cliente pode limitar o que sai do Drive). Se o pedido diz
  para não baixar, pergunte antes de puxar qualquer coisa.
- O conector do Google Drive costuma listar só parte dos arquivos. Liste pela própria página da pasta no
  navegador (os itens têm `data-id`) e escolha pelas miniaturas:
  `https://drive.google.com/thumbnail?id=ID&sz=w240` (ou `sz=w1080` para ver a cor original em tamanho cheio).
- Puxe só os escolhidos com o `mezz.sh` do projeto: o ffmpeg lê direto de
  `https://drive.usercontent.google.com/download?export=download&confirm=t&id=ID` e grava um mezanino 1080x1920.
  26 takes deram 460 MB em vez de 1,5 GB.
- Guarde a lista de IDs no projeto (`takes/ids_drive.txt`) e apague os mezaninos depois da aprovação.
- Pastas por mês ("AGOSTO", "OUTUBRO"…) e pastas de lojas irmãs podem estar misturadas: confira de qual marca é
  cada lanche (Alles e Doguito dividem a mesma parede).

## Escolher os planos
- **Só take com ação (28/12/2026).** Antes de usar, diga em um verbo o que acontece: o queijo cai, o barbecue escorre, o fogo sobe, a mão gira o
  lanche, a sacola é grampeada, a pessoa morde. Sem verbo, o take não entra. Lanche parado na bancada e gente sem fazer nada foram reprovados.
  Olhe o trecho quadro a quadro e corte no segundo exato da ação; se ela acaba antes da fala, troque o trecho.
- **Enquadramento natural, sem macro.** O lanche inteiro com um pouco de volta. Recorte apertado do 4K (zoom exagerado) foi reprovado.
- **Cor viva e igual entre os planos.** Compare lado a lado: take opaco ganha um ajuste leve (contraste 1.10, saturação 1.26, um pouco mais quente)
  ou fica fora; take que já é vivo entra sem mexer. Escurecido por cima da comida também apaga: use leve e ponha o texto na área vazia.
- "Sem pessoas" quer dizer sem rosto e sem gente à toa: mão montando o lanche pode, é ela que dá a ação.
- **Claros e com luz uniforme.** Cozinha escura e neon foram reprovados; take que já chega com cor "de filme" do
  cliente também.
- **Foco:** confira a nitidez do trecho (variância do Laplaciano por segundo). Um herói desfocado de 6 a 10 s
  passou na prévia e foi notado pelo Arthur.
- **Gesto de verdade:** mão da equipe recentralizando o lanche ou alguém segurando sem morder = erro de
  gravação. Na dúvida, take só do produto.
- **Fotos contam:** fotos HEIC claras do iPhone viram planos 9:16 com avanço lento de ~7% (`pillow-heif` para ler).
- Plano de produto com pelo menos ~1,2 s. Junte frases curtas num plano em vez de cortar a cada palavra.
- Em velocidade normal, confira se o trecho bruto tem duração suficiente (senão o último quadro congela).
- Plano aberto no fim (o lanche inteiro). Close muito apertado foi reprovado.
- **O produto é o assunto de todo plano.** O lanche enche a tela, de perto, na mão ou no prato, com pouco fundo
  (referência: reels da @burguer_fc). Salão, mesa de amigos vista de cima e lanche mordido não seguram o plano
  sozinhos: se a fala é "olha como tá cheio", mostre o lanche com o salão cheio desfocado atrás. Recorte de até
  ~1,3x para o lanche encher o quadro é aceito. Pedido do Lucas na Tia Penha v1 (11/11/2026).
- **Lanche inteiro no quadro, sem laterais cortadas.** Close em que o pão ou a alface passam da borda e plano com o
  lanche baixo e meia tela de bancada vazia foram reprovados juntos ("quero takes com o burguer no centro", Santo Burger
  v1, 11/11/2026). Puxe os takes 4K em 1440x2560 (`hdrw`/`sdrw` no `projetos/santo-reels/mezz.sh`) para recentralizar
  com `quadro=` sem perder nitidez; take 1080p em close não tem sobra: troque o trecho. Monte uma folha com
  `projetos/santo-reels/comum/grade.py` (3 quadros por plano com grade 10x10) antes do build.
- **Estabilize os takes de mão.** Suavização de 1 s (`ESTAB = 30`) em todo plano e 2 s nos de mão mais solta; 0,5 s
  ainda deixou tremor (Santo v1). Meça o take bruto também: trecho que já treme mais de ~4 px não salva, troque. Tremor de celular apareceu e foi pedido para tirar (Tia Penha v2, 11/11/2026).
  O `montar_base` de `projetos/tiapenha-stories/comum/pipeline.py` estabiliza todo plano em 2 passadas (vidstab,
  suavização de 0,5 s para manter o movimento de câmera, `optzoom`) antes do zoom do plano (zoom que hoje não se usa mais,
  ver "Sem zoom animado"), e devolve a nitidez
  com um `unsharp` leve (a interpolação tirava ~30%). Meça antes e depois com `comum/medir_tremida.py`:
  tremor médio abaixo de ~1 px por plano.
- **Lanche no centro do quadro.** "Os hambúrgueres estão fora de enquadramento" (Tia Penha v3, 11/11/2026). Marque o
  centro do lanche no começo, meio e fim de cada plano (base `ENQ_DEBUG=1`, grade 10x10) e use `quadro=` no build: o
  recorte 9:16 segue o lanche. Take 4:3 entra inteiro (1440 px) para sobrar espaço. Se o lanche já está cortado na borda
  do take original, troque o trecho ou o take: recorte não inventa o que não foi filmado.

## Sem zoom animado (19/11/2026)
- **O take entra exatamente como foi gravado.** Nada de zoom lento por plano, nem `unsharp`/`hqdn3d` para "melhorar".
  O zoom com `scale=w='trunc(1080*z/2)*2':eval=frame,crop` anda em degraus de 2 px: os planos tremiam 5 a 8x mais
  que o take (0,2 px → 0,9-1,65 px) e o Arthur viu na hora ("vídeos meio tremidos... você está mexendo na
  originalidade"). Nem o zoom supersampled (zoompan a 4x) volta ao original (0,41 contra 0,23 px).
- Recorte **fixo** (enquadrar o lanche, até ~1,3x) continua valendo: o que treme é o zoom que muda a cada quadro.
- **Foto parada** pode ter avanço suave: amplie a foto a 4320x7680 e use `zoompan` para 1080x1920 (`foto()` em
  `biblioteca/10_edicao_fome/cortes_zoom.py`, mede 0,1 px).
- **Meça:** `biblioteca/10_edicao_fome/medir_tremor.py <video> <início> <duração>` no take e no plano montado. Os dois
  números têm de bater. Pedido de "mais qualidade": tire faixas escuras e sombras largas atrás do texto, renderize
  com `--quality delivery --crf 14` e mande como documento no WhatsApp (como vídeo ele recomprime).
- **Peças antigas refeitas (19/11/2026):** Dan's (promo v3, dividir v3, rastreio v6, times v3), Doguito comparação v2,
  Rota (fome v2, combo v2), Rubi'n (diferenciais v4, ASMR v3, fome v3) e Santo Atibaia (fome v2, rastreio v3) saíram de
  novo sem zoom: no `base()` de cada uma, `z = min(z0, z1)` (enquadramento fixo, na prática o take original) e foto com
  zoompan a 4x. Script: `projetos/refazer_sem_zoom.sh projeto cliente/arquivo.mp4 ...`. Confira plano montado contra o
  take (diferença de 1-3 níveis = só compressão); medir tremido no vídeo final engana (cortes, texto animado, take com
  taxa de quadros variável, como o RD3 da Rota a ~39,5 fps). Projeto antigo que você for reaproveitar: troque o zoom antes.

## Cor
- **Nenhum filtro.** Sem LUT, contraste, saturação ou "Aprimorar" do CapCut. "Tire todo o filtro, deixe original."
- Take HDR do iPhone (HLG, bt2020, `arib-std-b67`) precisa só da conversão técnica para SDR. Use:
  ```
  libplacebo=...:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709
  ```
  Medido contra a miniatura do Drive: spline + perceptual errou 10 níveis em média; bt.2390 errou ~30 (mais
  claro e alaranjado) e foi reprovado.
- **Sem GPU (sessão na nuvem, 17/12/2026):** o libplacebo só roda com Vulkan por software (lavapipe:
  `apt install mesa-vulkan-drivers`, `VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.json` e
  `-init_hw_device vulkan=vk:0 -filter_hw_device vk` antes do `-i`). Nele o `contrast_recovery` padrão (0,3) desenha um
  **xadrez de retângulos** no céu e nas paredes (Queen's Pub); use `contrast_recovery=0`, que deixa a cor igual e a
  imagem limpa. Leva ~2 min por take 4K de 6 s com 4 núcleos: converta só os takes escolhidos.
- Lote novo: compare um quadro convertido com a miniatura do Drive antes de converter tudo, **em tamanho grande** (o
  xadrez passou despercebido nas miniaturas de 216 px).
- iPhone 4K costuma vir com rotação -90 (retrato): o ffmpeg aplica sozinho, mas confira.

## Tela
- 1080x1920, 30 fps, tela cheia. Sem tarja preta (letterbox foi reprovado).
- Story: deixe os textos entre 270 e 1540 px de altura.
- Legenda de story UGC (estilo 07) em 1310 px de altura, com o card do Instagram menor (anel de 100 px) em 1420 px
  logo abaixo, terminando em 1540. A 1120 px ficou "muito em cima" e a 1240 px pediram "mais um pouco pra baixo"
  (Tia Penha v1 e v5, 11/11/2026).
- YouTube é 16:9 e tem guia próprio: [guia de estilo YouTube](originais/guia_de_estilo_youtube.md).
