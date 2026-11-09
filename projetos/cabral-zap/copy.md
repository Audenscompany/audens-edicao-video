# Cabral Villa Gourmet · anúncio UGC/depoimento "áudio de WhatsApp" (30/10/2026)

Segunda versão da Cabral, estilo diferente da descoberta: um amigo pergunta no chat, a resposta vem como mensagem
de voz (onda calculada da própria narração, acende conforme a fala), os pontos-chave aparecem como mensagens
enviadas no fio de conversa do topo, e fecha no card do Instagram (biblioteca 01). Cor natural de celular.
Voz: @gabrielbruno (9c69c0e6), speed 0.95, take 4 de 4, ruído de ambiente inicial cortado.
Export: exports/cabral/cabral_audio_zap_v1.mp4 (24,8 s).

## v2 (30/10/2026): voz mais fluida e onda sincronizada
- Narração da v1 (@gabrielbruno) ficou travada: voz arrastada e 1,4 s de pausas cortadas em 8 pontos.
  Testadas @goianiaeregiao (~197 ppm) e Narrador guia local (237 ppm); escolhido guia local take 2
  (alternativas_voz/guia_2.wav), que já sai corrido e não precisou de nenhum corte. 18,2 s de fala.
- Bug da mensagem de voz: as barras ocupavam ~600 px e o ponto corria ~700 px, então o ponto ia na frente do verde.
  Agora as barras ocupam a largura toda e cada uma acende quando o ponto chega nela (posição medida no navegador).
Export: exports/cabral/cabral_audio_zap_v2.mp4 (20,8 s).

## v3 (30/10/2026): voz feminina
Pedido do Arthur: mesma versão, voz feminina. @guiacapixaba (8cc55e0b), speed 1.0, take 3 de 4
(alternativas_voz/capixaba_3.wav, 226 ppm, transcrição perfeita; estalo inicial removido pela colagem).
Os outros takes erraram "salgado", engoliram o "e" de "delivery e retirada" ou tinham ruído inicial longo.
Export: exports/cabral/cabral_audio_zap_v3_feminina.mp4 (21,3 s).

## v4 (30/10/2026): voz masculina + sons de WhatsApp
- A @guiacapixaba ficou fina e subia no fim das frases. Regra nova: Narrador guia local NÃO pode ser usado em BH,
  Contagem e região. Testadas 4 vozes masculinas (2 takes cada), medindo erros, ppm, tom médio e subidas no fim de
  frase: Arthur v3 (5c4f6c67) take 1 = 0 erros, 220 ppm, tom mais grave (133 Hz), nenhuma subida no fim. Escolhido.
  (@rolezandocuritiba 1 erro, 178 Hz; @goianiaeregiao subiu em 7/11 frases; depoimento 208 Hz, mais agudo.)
- Colagem mais leve (MAX_GAP 0,20 / respiro de 0,15 s entre frases): a v1 cortava tudo acima de 0,08 s e soava travada.
- Sons de app de mensagem sintetizados (gerar_sons_zap.py, não são os do WhatsApp): "ding" ao receber, "tuc" ao enviar,
  clique do play do áudio e "digitando..." (bolha com 3 pontinhos) antes do "manda o link!!".
Export: exports/cabral/cabral_audio_zap_v4.mp4 (21,2 s).

## v5 (30/10/2026): @sampadicas, fala natural, final completo
- Arthur não gostou da voz do Arthur v3. @sampadicas (e19257bd) com steps 64 (antes 32), speed 1.0, take 2 de 4:
  0 erros, 235 ppm, tom mais grave dos 4, 1/12 subidas no fim de frase. Arquivo: alternativas_voz/sampa64_2.wav.
- "Robotizada": a colagem cortava as pausas de respiração. Agora só encurta silêncio acima de 0,45 s; nesse take não
  cortou nada (fala exatamente como gerada).
- Atraso no "lombo com geleia de amora": a bolha entrava em "geleia" (1,4 s depois do começo da frase). Agora todas as
  bolhas entram no começo da frase.
- Final completo: "depois me conta qual foi a tua" vira mensagem enviada, o amigo digita e responde "pedindo agora!!",
  a conversa fica na tela e o card do Instagram entra no lugar do áudio.
Export: exports/cabral/cabral_audio_zap_v5_sampadicas.mp4 (22,0 s).

## Narração (primeira pessoa)
Todo mundo me pergunta onde eu peço pizza aqui em Contagem. É na Cabral Villa Gourmet, lá no Cabral. Olha o
recheio dessa: copa lombo, requeijão cremoso e molho defumado. E essa aqui é de lombo com geleia de amora, doce
e salgada ao mesmo tempo. São vinte e três sabores, e eu ainda não provei todos. Pede pelo link aqui embaixo,
tem delivery e retirada. Depois me conta qual foi a tua.

## Mensagens na tela
amigo: "onde tu pede pizza aí em Contagem??" · "Cabral Villa Gourmet, lá no Cabral" · "copa lombo, requeijão e
molho defumado" · "lombo com geleia de amora" · "são 23 sabores" · amigo: "manda o link!!" · "tem delivery e retirada"

## Fatos (cardápio cabralvg.menudino.com e Instagram)
- Copa lombo, requeijão cremoso, barbecue defumado: "Pizza Copa Lombo, Requeijão Cremoso e Barbecue".
- Lombo com geleia de amora, agridoce: "Pizza Lombo Canadense com Geleia de Amora" ("sabor agridoce").
- 23 sabores, delivery e retirada, Cabral (Contagem): cardápio e bio.

## Atenção
A fala em primeira pessoa é uma dramatização (voz clonada de criador, não de cliente da casa). Para rodar como
depoimento, regravar a mesma copy com um cliente real.

## Takes (todos diferentes da versão descoberta)
borbulha 20260523_212139 · caixa com logo 20260523_215647 · barbecue na caixa 20260620_200026 ·
barbecue de perto 20260830_203438 · geleia 20260530_203951 · gratinada 20260905_213945 · outro sabor
20260627_203944 · faca 20260815_202518 · gratinada 20260905_213925 · final 20260509_230358 (pizza na pá).

## Para subir
- Link do anúncio: https://cabralvg.menudino.com
