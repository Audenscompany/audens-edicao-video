# Santo Burger Linhares · reels "descoberta" v1 (11/11/2026)

Público: quem mora em Linhares (ES) e ainda não conhece a casa. Objetivo: abrir o cardápio próprio e pedir.
Estilo **04 Descoberta cinética** (modelos `doguito` e `cabral`): voz de criadora contínua e um grafismo por frase
(etiqueta de ingrediente em cada palavra, selo, cartão), sem legenda corrida. Fecha com dias e horário + card do Instagram.
Sem preço (não é oferta).

## Por que o estilo 04
- O trunfo da marca são os nomes do cardápio (Pecador, Salvação, Iluminado, Misericórdia, Amém, Glorioso...). O 04 existe
  para apresentar a loja e o cardápio, e cada nome vira um grafismo que segura o olho. Os stories da casa já brincam com isso
  ("Sua segunda merece pecado").
- O que o cliente já tem rodando: AD01 ASMR e um anúncio de depoimento contra app (GTL, out/2026). Ficam fora o 02/03 (ASMR)
  e o 10 (depoimento). Nenhum estilo numerado deste repositório foi usado ainda para eles.
- Segunda opção, para a próxima peça: 01 "fome" (gigante amarela em PECADO, BACON).

## Narração (Malu, ElevenLabs eleven_v3)
Em Linhares tem uma hamburgueria que te faz escolher entre o pecado e a salvação. É o Santo Búrguer, lá em Interlagos.
O Pecador vem com duplo bacon e banana. A Salvação leva abacaxi com mel. No Iluminado o barbecue escorre por cima do bacon.
E pra quem tá com muita fome tem o Misericórdia, com dois blends e cebola caramelizada. Tudo no pão brioche chapeado.
Abre de terça a domingo a partir das seis da noite. Pede pelo link e escolhe o seu: Pecador ou Salvação.

## De onde vem cada afirmação (cardápio Cardápio Web, conferido em 11/11/2026)
Fonte: https://app.cardapioweb.com/santo_burger_ (aba "Mais informações" para Instagram, endereço e horário).
- Pecador: pão brioche, blend artesanal 130 g, duplo bacon, banana, mussarela, alface, tomate (R$ 38, campeão de vendas).
- Salvação: blend 130 g, bacon, mussarela, rodela de abacaxi com mel, alface, tomate (R$ 36).
- Iluminado: blend 130 g, mussarela, bacon, banana, molho barbecue (R$ 36, campeão de vendas).
- Misericórdia: 2 blends 130 g, cebola caramelizada, bacon, mussarela, alface, tomate (R$ 46, campeão de vendas).
  Nos takes ele aparece com um molho branco por cima que o cardápio não lista: a copy não fala de molho.
- "Pão brioche chapeado": descrição dos combos ("Pão Brioche chapeado") e todos os lanches levam pão brioche.
- Interlagos: endereço do cardápio (Av. Vasco Fernandes Coutinho, 2520, Interlagos, Linhares/ES).
- Horário: segunda fechado; terça a domingo 18h00 às 22h50.
- Instagram: @osantoburger (link na aba "Sobre" do cardápio).
- Preços acima só para registro: **nenhum preço entra no vídeo.**
- Promoções no ar hoje: 10% no primeiro pedido (cupom PRIMEIROPEDIDO), pontos de fidelidade, combos Celestial, Majestoso,
  Supremo e Amoroso. **"Pecador compre 2 leve 3"** (pasta BLACK NOVEMBER do Drive, 10/11) **não está no cardápio de hoje**:
  ficou fora. Se entrar no ar, dá uma peça de oferta separada (estilo 01 com preço único).

## Takes (Drive "12 - SANTO BURGUER / Santo Burger Linhares / vídeos" e "⭐ MELHORES TAKES")
Lista com IDs em `takes/ids_drive.txt`; `mezz.sh` puxa direto em 1080x1920 (HDR do iPhone com libplacebo spline + perceptual).

Planos (em ordem): 1107 Santo Burger triplo (gancho) · 1170 Pecador ("pecado") · 1297 Salvação ("salvação") · 1328 parede
SANTO BURGER (marca + Interlagos) · 1164 tampa fechando o Pecador · 1163 bacon por cima ("duplo bacon") · 1165 close bacon e banana
· 1293 Salvação com abacaxi · 3567 Iluminado montado · 3571 barbecue escorrendo · 3545 Misericórdia alto · 3539 cebola caramelizada
na carne · 3526 pão na chapa · 1164 Pecador nas luvas (horário) · 1297 (Pede pelo link) · 1170 (Pecador) · 1357 plano aberto (fim).
Evitar: 3545 de 1,7 a 9 s (câmera vazia na bancada); 1170 depois de 8 s (câmera solta); 1164 só tem 11 s.

## v1 (11/11/2026) · `exports/santo/santo_reels_descoberta_v1.mp4`
- 34,0 s, 1080x1920, 30 fps, **-13,8 LUFS**, trilha 12,4 dB sob a voz.
- Voz: Malu, 1 geração do texto inteiro (31,4 s). O fim veio **cortado** (arquivo termina com a voz em -28 dB no meio de
  "Salvação", como no Dan's): regerei só a última frase com sobra ("[pause] Beijo!") e emendei na pausa antes de "Pede"
  (`vozes/malu_final.wav`). Whisper sem pista no export: todas as palavras iguais ao texto (Búrguer→Burger, seis→6 são grafia);
  fim decai a -73 dB. 166 ppm (Malu é mais calma); "sobe no fim" 4/10, a última é a pergunta "Pecador ou Salvação?" de propósito.
- Trilha: **Rei do Hambúrguer - TheTrend** (122 BPM, instrumental), Drive 02 - MÚSICAS/CAPCUT/00 - ★ FAVORITOS/Hamburgueria,
  indicada no guia para descoberta (04). `mixar_musica.py` com ALVO -21.
- Grafismos: rótulo mono + nome em Anton creme por lanche, etiquetas com check (bib. 06) recoloridas em creme/amarelo/preto,
  cartão do horário (bib. 07), selo do logo + pino de Interlagos, card do Instagram (bib. 01) em 1460 px com "ter a dom · a partir das 18h".
- Conferido no export: transcrição, fim da voz, quadros de cada grafismo, sem congelamento, -14 LUFS. `check` sem erros.
- Refazer: `python build.py` → `npx --yes hyperframes@0.8.212 render -q delivery -f 30 -o renders/render_vN.mp4` →
  `python mixar_musica.py renders/render_vN.mp4 ../../../exports/santo/santo_reels_descoberta_vN.mp4`.

## v2 (11/11/2026) · `exports/santo/santo_reels_descoberta_v2.mp4`
Feedback da v1, com prints do gancho (1107), do Pecador na tábua (1164), da Salvação (1293) e do Iluminado (3567):
> "esses takes foram ruins o do misericórdia tbm, quero takes com o burguer no centro e com uma estabilização melhor"
- Mesma narração e grafismos; só os planos mudaram. Saíram todos os closes com o lanche mais largo que o quadro e os
  planos com o lanche baixo e muita bancada vazia. Entraram: 1129 (Santo Burger inteiro nas mãos), 1169 e 1166 (Pecador
  inteiro), 1356 e 1290 (Salvação inteira), 3681 e 3682 (Misericórdia inteiro no prato, luz do dia), 3548 (Misericórdia
  nas mãos). Takes 4K puxados em 1440x2560 (`hdrw`/`sdrw` no `mezz.sh`) e recortados com `quadro=` no centro do lanche.
- Iluminado: só existe filmado de perto, na mão (3570/3571); ficou o trecho centralizado. Se reprovar de novo, pedir
  regravação do Iluminado inteiro, de dia, no prato ou na mão com sobra nas laterais.
- Estabilização: vidstab com suavização de 1 s em todos os planos (era 0,5 s e desligado em vários) e 2 s nos de mão
  mais solta. Tremor médio por plano (`descoberta/tremor_v2.txt`, `comum/medir_tremida.py`): 0,2 a 1,3 px; o pão (3,7 px) é
  a mão mexendo o pão, não a câmera. O 1328 de 6,4 s em diante tremia 4,4 px já no bruto e saiu do "Pede pelo link".
  Modo tripé do vidstab só ajudou no 3682; nos planos com avanço de câmera ele piorou (até 8 px).
- 34,0 s, -13,8 LUFS, trilha 12,4 dB sob a voz. Conferido no export: quadros de todos os planos, transcrição, volume.

## Alertas
- Os stories de segunda-feira do Drive ("Comece a semana com o Santo", "Sua segunda merece pecado") convidam para pedir na
  segunda, mas o cardápio diz **segunda fechado**. Vale avisar a social media.
