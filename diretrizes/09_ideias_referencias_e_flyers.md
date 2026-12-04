# Ideias, referências e flyers

O que surgiu depois de 24/11/2026 e não cabe nos estilos numerados: de onde tirar ângulos novos, como montar a pasta de
referências para o cliente gravar, peças com o dono falando e o flyer estático de story.

## Estudo de criativos fora do padrão (26/11/2026)
Busca na Biblioteca de Anúncios da Meta (Brasil, anúncios ativos, vídeo, por impressões) atrás do que foge do "apresentar o lanche".
O que dura meses no ar:
- **Tem cara de post, não de anúncio:** meme da equipe, dono dando opinião, POV, criador local.
- **Concorrência cutucada sem nome:** "sem taxa de aplicativo", versão por bairro.
- **"1ª da cidade"** segura anos no ar.
- **Caixinha de perguntas respondida pelo dono** quase não existe em anúncio de comida: espaço livre.

Saíram 10 modelos **candidatos**. Nenhum tem número ainda: só vira estilo 20, 21… depois de aprovado num vídeo real (regra de
[estilos aprovados](07_estilos_aprovados.md)). Caixinha e avaliação precisam de **print real**, nunca pergunta inventada.
As 27 referências (vídeo e capa) estão no Drive em **05 - REFERÊNCIAS DE MERCADO**, porque o link da Biblioteca some quando o
anúncio sai do ar. Repita a busca no começo de cada mês. Para baixar mais: o `src` do `<video>` do card na página `?id=` da
Biblioteca é um link fbcdn assinado; baixe com `curl` e tire a capa com `ffmpeg -ss 1.5`.

## Referências virais por nicho (para o cliente gravar)
Pasta do Drive [05 - EXEMPLOS DE MATERIAIS](https://drive.google.com/drive/folders/1f5eUCrT3QC0WtuVg0GKPK-hnWfVEgnjN), com 📖 LEIA-ME
na raiz e um nicho por pasta: 🍔 01 Hambúrguer artesanal, 🥪 02 Hambúrguer tradicional (podrão), 🍕 03 Pizzaria, 🌭 04 Hot dog,
🍱 05 Marmita, 🧄 06 Pão de alho, 📸 07 Fotos de cardápio. Em cada nicho:
- `🔥 VIRAIS DO INSTAGRAM`: **10 a 15 vídeos** (nem mais, nem menos), nome `01 - 11,5 mi views - @perfil.mp4`, em ordem de views;
- `📋 COMO GRAVAR — <nicho>`: Google Doc com o formato, o que gravar e o link;
- `📁 REFERÊNCIAS ANTERIORES`: o que já existia, sem mexer.

**Critério (o Arthur cortou vídeos com milhões de views por isso):** o produto do nicho aparece e é o centro (montagem, close,
recheio, embalagem). Meme, esquete ou trend em que o produto é coadjuvante, ou é outro, fica fora. Exemplos cortados: trend em família
na pasta de marmita, caixa aberta que mostrava costela na pasta de pão de alho, esquete de motoboy no podrão. Só restaurante
brasileiro gravando no celular na própria loja (o que o cliente consegue reproduzir); fora comercial de produtora, gringo e influenciador.

Método de busca: `instagram.com/explore/search/keyword/?q=` com o navegador logado; curtidas no `og:description` de `/p/CODE/`
(o Instagram bloqueia depois de ~500 acessos); views só na aba `/<perfil>/reels/`; `yt-dlp -S vcodec:h264` baixa.

## Peça com o dono falando (Artesanato, 27/11/2026)
Quando o cliente manda a gravação do dono explicando o processo:
- **Só corte**, sem dublar: imagem e voz do **mesmo instante**, com a voz limpa no Demucs (`projetos/artesanato-processo/comum/fala.py`).
- Legenda com contorno escuro (nada de faixa escura atrás) e trilha ~15 dB abaixo da fala.
- Se alguém entrevista fora do quadro, as deixas ("pode ir") vêm logo antes da fala: comece o corte na **primeira palavra do dono**,
  conferida com transcrição com pista e o vale de energia.
- Modelos: `artesanato-processo` (estilo 13), `artesanato-opiniao` (candidato "dono com opinião", itens numerados) e
  `artesanato-asmr-doce` (estilo 02 com a frase do dono no fim).

## Flyer estático de story (03/12/2026)
Imagem 1080x1920 feita em HTML e salva em PNG com o navegador sem janela:

```bash
msedge --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 \
  --virtual-time-budget=3000 --screenshot=saida.png file:///CAMINHO/flyer.html
```
(Chrome aceita os mesmos parâmetros.) Fontes por `@font-face` apontando para `assets/fonts/`.

- **Foto original do produto ocupando a tela inteira**, com as cores do jeito que foi tirada; só degradê escuro em cima e embaixo para
  ler o texto. A v1 com polaroides recortadas e enfeites foi trocada: o Arthur pediu "mais agressivo, fotos originais e escritas mais
  cleans".
- Poucos blocos de texto (4 no máximo): nome da oferta, preço (um só, quando é o argumento), dias/horário e "peça pelo link".
- Deixe ~200 px livres embaixo para o adesivo de link do story.
- Modelos: `projetos/santo-trio-flyer/` (`flyer2.html` = foto cheia + etiqueta de preço; `flyer3.html` = "PARA TUDO" com fitas de aviso)
  e `projetos/cozinha479-arte/` (banner do cardápio Brendi, 1372x912).
