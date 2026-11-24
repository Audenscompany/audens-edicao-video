# Tia Penha Burger · Black da Tia Penha (24/11/2026)

Peça de oferta (evento no salão). Preço é o argumento: R$ 1 pelo hambúrguer.
Voz: **clonada do áudio enviado pelo pedido** (vídeo do YouTube "JAMES GUNN DEMITIDO…"), uso **autorizado pelo dono
da voz** (confirmado no pedido em 24/11/2026). ElevenLabs Instant Voice Clone `L64gZux0CID4ryb0PIQT` (ver catálogo de vozes). BH: guia local (47e015f2) proibida.
Copy entregue pronta no pedido; o "É BOMBA!" do começo saiu a pedido, a voz abre com "A Black da Tia Penha é hoje!".

## Narração
Ver `narracao.txt` (números por extenso: "cem gramas", "um real", "seis da tarde").

## De onde vem cada afirmação
- Promoção (R$ 1, 100 primeiros, um por pessoa, só para comer na loja, postar e marcar @tiapenhaburger, começa hoje às
  18h): **briefing do pedido de 24/11/2026**. Não está no Cardápio Web (consultado em 24/11/2026), o que bate com uma
  ação só no salão.
- Lanche: Smash Angus 100 g, queijo prato, molho da casa, sem batata: briefing do pedido. No cardápio (24/11/2026), os
  lanches são blend Angus 180 g e "Os sanduíches não acompanham batata"; o Kids é smash de 80 g. O smash de 100 g é
  exclusivo da ação.
- Horário: loja abre às 18h todos os dias (ficha do cliente), bate com "seis da tarde".

## Narração gerada (24/11/2026)
- take1: eleven_v3, `[excited]`, `language_code: pt`, 1 geração, 36,2 s. `avaliar_voz.py`: as 9 "trocas" são só o Whisper
  escrevendo número ("100", "R$ 1,00", "6"); 193 ppm; sobe no fim 1/12; a última sílaba cai até -53 dB antes do fim.
  Ouvido em trechos: "e marcar a Tia Penha" ok; "Smash Angus de cem gramas" com o "de" colado (conferir de ouvido).
- `colar_narracao.py` (fim pelo som, -38 dB + 0,2 s): 35,9 s → `assets/audio/narracao.wav` + `narracao_palavras.json`.
  As pausas de 0,8 s (depois de "é hoje!") e 0,64 s ficaram porque têm respiração (não são silêncio).

## Versão com "É BOMBA!" (24/11/2026, pedido do time)
- O segundo áudio enviado (ytsave_vgE8bChg.mp3, 84 s) **não tem "É bomba"**: transcrito palavra a palavra e com a voz
  separada no Demucs; o único trecho sem palavra (77,6-79,9 s) é risada, logo depois de "eu tô sorrindo mesmo".
- Gerado com o clone: `[shouting] É BOMMMMMBA!` (eleven_v3, 1 geração, 1,5 s, Whisper "É bomba!" 0,83), mesmo volume da
  narração (-15,2 x -15,4 LUFS), fade de 80 ms no fim, respiro de 0,22 s e a narração colada.
  → `assets/audio/narracao_bomba.wav` (37,6 s) + `narracao_palavras_bomba.json` (narração deslocada em +1,66 s).
