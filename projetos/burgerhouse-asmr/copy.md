# Burger House Avaré · ASMR foodporn para o primeiro pedido (30/10/2026)

Quarto estilo (diferente do editorial, do depoimento e do TikTok nativo): 13,6 s só de imagem e som original
(ASMR), faixas de cinema, cor quente de foodporn, câmera lenta 0,6x só no cheddar e no queijo; depois a voz curta
com a oferta. Tipografia mínima (Instrument Serif itálico + Inter).
Voz: @rolezandocuritiba (6cb0eb7f), speed 0.95, take 1 de 4 (os takes 2 e 3 começavam com "Se..."/"C...").
Export: exports/burgerhouse/burgerhouse_asmr_primeiro_pedido_v1.mp4 (24,2 s).

## v2 (30/10/2026): ajustes do Arthur
- Pergunta sem entonação: a voz lia "Primeira vez na Burger House?" como afirmação (tom caía 0,60x no fim).
  Regerada só a pergunta em 3 frases x 3 takes, medida com pitch.py (scratchpad): "É a sua primeira vez na Burger
  House?" take qb_2 sobe 1,13x no fim. Emendada antes do resto do take 1 no silêncio medido (2,06 s).
- Muito zoom no queijo e no final: queijo esticando agora vem do bruto IMG_3970 (corte aberto do Cheese Explosion,
  156+21 s, com som do próprio take sem a voz da equipe); final é o burger pronto inteiro IMG_4038 (49,8 s);
  "50 pontos" passou para as metades do IMG_4042.
- Frases sussurradas subiram (1240 px); "som ligado" foi para o meio da tela.
- Botão trocado pelo Instagram: foto do perfil (logo, assets/img/perfil_150.jpg) + @burgerhouseavare + "peça pelo
  link do perfil" (a bio tem o link do cardápio).
Export: exports/burgerhouse/burgerhouse_asmr_primeiro_pedido_v2.mp4 (24,6 s).

## Narração v1 (entra em 13,65 s)
Primeira vez na Burger House? O seu primeiro pedido tem cinco reais de desconto e ainda vale cinquenta pontos de
fidelidade. Clica no botão e pede o teu.
Textos na tela: "som ligado", "escuta isso.", "você ainda não provou?", "R$5 de desconto no 1º pedido",
"+50 pontos de fidelidade pra trocar por produtos e descontos", "Pedir agora".

## Som (build_audio.py)
Os brutos têm a equipe falando por cima. O Demucs (htdemucs, runtime do VoiceStudio) separa a voz e o anúncio usa
só bateria + baixo + outros de cada trecho: chiado da chapa (2E7D3150, IMG_3946), cheddar e cebola (IMG_3980),
mordida (IMG_3913, sem voz nenhuma), corte com queijo (IMG_4042), faca (IMG_3978). Os .mp4 editados do cliente
(A97F6870, B2443A09, 41B947B4) têm música: só imagem. Leito de chapa contínuo, planos nivelados em -22 dB,
ASMR abaixa 16 dB sob a voz. Conferido por transcrição: nenhuma fala da equipe vazou.
Stems: scratchpad asmr/sep/htdemucs (regerar com demucs se precisar).

## Takes
chapa 2E7D3150 1 s · prensa IMG_3946 3,8 s · cheddar IMG_3980 17,7 s (0,6x) · cebola IMG_3980 36,5 s ·
queijo A97F6870 8,45 s (0,6x, depois do texto queimado) · mordida IMG_3913 23,3 s · faca IMG_3978 20,3 s ·
camadas B2443A09 13,4 s · queijo puxando 41B947B4 19,4 s · fio de queijo A97F6870 17,6 s (0,6x).

## Para subir
- Botão: https://burgerhouseavare.com.br/burger_house_ · confirmar cupom de R$ 5 ativo.

## v4 (30/10/2026)
Faixas pretas de cinema removidas (pedido do Arthur): tela cheia o vídeo todo. Export: exports/burgerhouse/burgerhouse_asmr_primeiro_pedido_v4.mp4.
