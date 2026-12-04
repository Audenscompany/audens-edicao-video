# Cozinha 479 | Xis Artesanal · anúncios de fim de semana v1 (27/11/2026)

Pedido do Arthur: 3 anúncios para o fim de semana **sem a promoção leve 3 pague 2**, um no estilo 01 e dois em estilos que ainda
não foram usados no cliente (já tinham 01, 12, 18, 19), **sem WhatsApp**. Sem preço; fecham com dias e horário + card do Instagram.
Copy, cardápio conferido e mapa de takes: `copy.md`.

| Versão | Estilo | Voz | Projeto | Export |
|---|---|---|---|---|
| V1 | 01 Edição "fome" | Mariana [excited] | `cozinha479-fds-fome` | `exports/cozinha479/cozinha479_fds_fome_v1.mp4` |
| V2 | 17 Rastreio do pedido | Malu | `cozinha479-rastreio` | `exports/cozinha479/cozinha479_fds_rastreio_v1.mp4` |
| V3 | 08 Ficha de qualidade | Ana Alice | `cozinha479-ficha` | `exports/cozinha479/cozinha479_fds_ficha_v1.mp4` |

- V1: abre com "FIM DE SEMANA" gigante no xis aberto; "150 G" e "ATÉ A BORDA" em Anton amarelo; bloco "sábado e domingo /
  11H ÀS 15H / 18H ÀS 23H59 / DELIVERY EM TRAMANDAÍ". Trilha American Burguer (versão 1) - Kley Kley (119 BPM).
- V2: rastreio no topo na cor do logo (Confirmado na chapa com o ovo, Na chapa nas iscas, Montando no xis frango, A caminho na
  sacola fechada, Entregue quando o dono abre a sacola "VOCÊ PEDIU, CHEGOU!"); "todo dia" + horário antes do card.
  Trilha BRAZILIAN FUNK VIRAL - SOUNDCUT (101 BPM). Destaques da legenda em laranja claro #ff9a5c (o #e2652c sumia no fundo claro).
- V3: ficha "FICHA DO XIS" com 5 itens (Pão doce / 150 g + chip hambúrguer · frango · calabresa / Ovo e queijo / Maionese /
  Até a borda), pílula do horário e fecho "Delivery em Tramandaí · Cozinha 479". Itálico em #ff9a5c e degradê do topo mais
  escuro (o laranja do logo não lia sobre o recheio). Trilha Rock - Old guitar riff style mid-tempo - MAKOOTO (100 BPM).
- Vozes: eleven_v3, 1 geração cada, sobra "Valeu"/"Beijo" cortada no silêncio (`../cozinha479/cortar_guarda.py`), coladas com
  `comum/colar_junto.py`; `vozes.sh` refaz tudo. Whisper sem pista: todas as palavras, fim decai a -95/-89/-94 dB.
  Na V3 a colagem deixou 0,05 s depois de "chapa" e o Whisper passou a ouvir "chá"/"chave": `cozinha479-ficha/respiro.py` põe
  0,1 s ali e ele volta a ouvir "chapa" (1,00). "Recheado" isolado sai "recheado" (0,96).
- Takes sem zoom (vídeo como gravado); fotos F06, F07, F09, F18, F19 com avanço suave a 4x. F18/F19 baixadas hoje
  (IMG_20261108_133644/133651, xis de hambúrguer empilhado). Nada de áudio dos takes.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/cozinha479/<peça>_vN.mp4`.
