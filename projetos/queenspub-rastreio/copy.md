# Queen's Pub Pizzaria · peça 1, estilo 17 "Rastreio do pedido" (17/12/2026)

**Aprovado em 17/12/2026: v3 (voz Malu, take da fatia no fim) é a versão final.** v1 (Mariana) e v2 (Malu) também foram aprovadas antes.

Pedido: "vídeo narrado, pode escolher o estilo" + "pegue uma voz boa no ElevenLabs". Cliente novo, nenhum estilo usado ainda.
Escolhido o 17 porque os takes cobrem cada etapa: massa aberta na mão, molho em espiral, recheio, borda de cheddar, forno de
esteira, corte, caixa com a marca e a fatia saindo. Sem preço (não é oferta): fecha com dias e horário + card do Instagram.

## Conferido no cardápio em 17/12/2026 (queenspub.com.br/queenspubpizzaria, API Cardápio Web)
- Descrição: "A Queens pub Pizzaria está em Toledo a 10 anos. Entregamos pizzas e porções de segunda a segunda."
  ("Entrega mais rápida da cidade" também está lá, mas não entrou: não dá para provar.)
- Horário: dom, ter, qua, qui, sex 17h50–23h30; seg e sáb 17h40–23h30 → "todo dia, a partir das 17h50".
- Sabores têm molho de tomate e mussarela (ex.: Pepperoni: mussarela, molho de tomate, pepperoni e orégano).
- Bordas opcionais: cheddar, catupiry, chocolate preto e branco (+R$ 16) → "se quiser, borda de cheddar" (o take mostra cheddar).
- Endereço: Av. Parigot de Souza, 3293, Jardim La Salle, Toledo/PR. Instagram queenspubpizzariaechoperia.
- Instagram não conferido (instagram.com bloqueado neste ambiente).

## Narração (Mariana, eleven_v3, [excited], 1 geração com guarda "[pause] Valeu!")
> Olha o que acontece quando você pede na Queen's. Pedido confirmado, e a massa já é aberta na mão. Vem o molho de tomate,
> a mussarela, o recheio até a borda e, se quiser, borda de cheddar. Vai pro forno, sai fatiada e vai direto pra caixa.
> Quando você vê, chegou! Queen's Pub, há dez anos em Toledo, aberto todo dia. Pede pelo link!

"Vem o molho" em vez de "Molho de tomate" no começo da frase: a regra do M depois de pausa (Lucas engoliu o M de "Montada").
Avaliação: 0 trocas reais (só pro/para o, dez/10, guarda), "Queen's" ouvido como "Queens" nas duas vezes. 24,7 s → 22,0 s colada.

## Etapas x takes
| Fala | Etapa | Take |
|---|---|---|
| Olha o que acontece / quando você pede na Queen's | (cartão entra) | IMG_2100 letreiro, IMG_2112 dono na frente |
| Pedido confirmado, e a massa já é aberta na mão | 1 Confirmado | IMG_2121, IMG_2122 massa |
| Vem o molho de tomate, a mussarela, o recheio até a borda | 2 Montando | IMG_2123 molho, COPY queijo, IMG_2125 recheio |
| e, se quiser, borda de cheddar | 2 Montando | IMG_2135 cheddar na borda |
| Vai pro forno, sai fatiada | 3 No forno | IMG_2134 esteira, IMG_2183 corte |
| e vai direto pra caixa | 4 A caminho (em "caixa") | IMG_2216 caixa com a marca |
| Quando você vê, chegou! | 5 Entregue | IMG_2218 caixa abrindo, IMG_2184 fatia |
| Queen's Pub, há dez anos em Toledo, aberto todo dia | completo | IMG_2201 caixa "10 anos", IMG_2171 dono com a pizza |
| Pede pelo link! | card do Instagram | IMG_2152 dono com a pizza |

Trilha: Tarantella pizza - Emiliano Branda (98 BPM), favoritas/Pizzaria.

## v1 (17/12/2026)
Export `exports/queenspub/queenspub_rastreio_v1.mp4`: 24,0 s, 1080x1920, -14,1 LUFS, trilha 13,0 dB sob a voz.
Conferido no MP4: transcrição igual ao texto, voz termina decaindo a -81 dB, sem quadro congelado, quadros vistos.
Takes: os primeiros mezaninos saíram com um xadrez (libplacebo no lavapipe, `contrast_recovery` padrão); refeitos com
`contrast_recovery=0` (regra em `diretrizes/05_takes_imagem_e_cor.md`). Ler o take direto do Drive com o ffmpeg derrubava
a conexão no meio (take cortado): o `mezz.sh` agora baixa para um temporário e apaga depois.
Refazer: `bash mezz.sh`, `python build.py base`, `npx hyperframes@0.8.212 render -q delivery -f 30 -o renders/render_vN.mp4`,
`python mixar_musica.py renders/render_vN.mp4 ../../exports/queenspub/queenspub_rastreio_vN.mp4`.

## v2 (17/12/2026): voz Malu
Pedido: "escolha outra voz pro vídeo". Escolhida a Malu (`fhtZMBwha5du5OxuvexO`, eleven_v3, sem tag), a padrão para passo a passo,
mesmo texto e mesma edição. 1 geração, 0 trocas reais; o "vê" que o Whisper ouviu como "ver" no áudio inteiro deu "vê" (0,80)
recortado, até sem pista. A Malu fala "pro"/"pra" como uma palavra (64 palavras contra 66 da Mariana): índices do `build.py`
remapeados. 26,1 s → 20,9 s colada. A Malu sai mais alta depois do loudnorm: `ALVO` da trilha foi de -24,5 para -18,8
(13,1 dB sob a voz). Export `exports/queenspub/queenspub_rastreio_v2.mp4`: 22,9 s, -14,3 LUFS, fim da voz a -84 dB, sem quadro
congelado. A narração da v1 está em `assets/audio/narracao_mariana_v1.wav` + `narracao_palavras_mariana_v1.json`
(fora do Git; para refazer a v1, copie de volta e use os índices do commit da v1).

## v3 (17/12/2026): troca de take
Cliente gostou e pediu para trocar o take do dono andando com a pizza (IMG_2171, no "aberto todo dia") por um take de pizza.
Entrou IMG_2172 a partir de 2,2 s: fatia levantada da tábua com o queijo puxando. O resto é igual à v2 (voz Malu).
Export `exports/queenspub/queenspub_rastreio_v3.mp4`: 22,9 s, -14,3 LUFS, sem quadro congelado. A v1 foi para a lixeira
(ficam só as duas últimas).
