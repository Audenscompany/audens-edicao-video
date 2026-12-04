# Cozinha 479 | Xis Artesanal · promo "leve 3, pague 2" v1 (24/11/2026)

Pedido do Arthur: três anúncios da promo **leve 3 pague 2, de segunda a quinta, nos xis Salada, Frango e Calabresa**,
**sem citar preço** (o cliente vai mexer nos preços). Cardápio, takes e textos: `copy.md` nesta pasta.

| Versão | Estilo | Voz | Projeto | Export |
|---|---|---|---|---|
| 1 | 01 Edição "fome" (oferta sem preço) | Mariana [excited] | `cozinha479-fome` | `exports/cozinha479/cozinha479_leve3_fome_v1.mp4` |
| 2 | 12 Áudio de WhatsApp | Malu | `cozinha479-zap` | `exports/cozinha479/cozinha479_leve3_zap_v1.mp4` |
| 3 | 18 "Qual é o seu time?" com 3 faixas (Salada, Frango, Calabresa) | Ana Alice | `cozinha479-time` | `exports/cozinha479/cozinha479_leve3_time_v1.mp4` |

- Nenhum preço na voz ou na tela. A oferta aparece como "LEVE 3 PAGUE 2 · de segunda a quinta · Xis Salada · Frango · Calabresa".
- A promo ainda **não está no cardápio** Brendi (24/11). A copy não promete que dá pra misturar sabores.
- Vozes: ElevenLabs eleven_v3, 1 geração cada, com palavra de sobra no fim ("Valeu"/"Beijo") cortada no silêncio
  (`cortar_guarda.py`), coladas com `comum/colar_junto.py`. Whisper large-v3 sem pista: todas as palavras certas, fim decai a
  -88/-79/-94 dB. "479" foi escrito "quatro sete nove" no texto gerado.
- Takes (`takes/`, `mezz.sh takes/ids_videos.txt` refaz): vídeos entram como gravados (sem zoom, sem filtro), fotos com avanço
  suave a 4x. Tremido medido na V1: plano 0,86/1,07 px contra 0,88/1,09 px no take a 30 fps.
- Trilhas (favoritas/Hamburgueria): V1 BURGER SHACK (127 BPM), V2 American Burger - Christian Hartung (92 BPM),
  V3 Rei do Hambúrguer (122 BPM). Sem som original dos takes.
- Refazer cada uma: V1/V3 `python build.py base`; V2 `python build_base.py && python build_overlay.py`; depois
  `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4` e
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/cozinha479/<peça>_vN.mp4`.

## V4 · estilo 19 "Anúncio de evento" (24/11/2026)
Arthur mandou a peça da Black da Tia Penha (instagram.com/p/Df74__GhHGE, feita fora do edit-v2) para virar estilo e ser testada aqui.
Referência salva em `referencias/tiapenha/ref_tiapenha_Df74.mp4`, no Drive como `19 - Anúncio de evento - Tia Penha.mp4`
(id 1ireTVC3uJddeRl-OLnnkPFnabQJKcoHW) e na tabela de `estilos.md` como **19** (o Convite da Artesanato, ainda sem aprovação, fica com o próximo número livre).
- Projeto `cozinha479-evento`, export `exports/cozinha479/cozinha479_leve3_evento_v1.mp4` (27,9 s, -14,3 LUFS, trilha 13,4 dB sob a voz).
- Mesma sequência de cenas da referência, nas cores do logo (laranja ferrugem #ee6a2c + creme): SE LIGA → COZINHA 479 "vai mudar a sua
  semana" → cartão "SEG A QUI / LEVE 3 PAGUE 2" → contador 1-2-3 XIS + carimbo PAGUE 2 → polaroides de Salada, Frango e Calabresa (selo 150G,
  chips com check) sobre fundo com letreiro correndo → PÃO DOCE / MAIONESE CASEIRA / ATÉ A BORDA → "leva 3 PAGA 2" + "VOCÊ OUVIU!" →
  passos no visor (escolhe 3 xis, pede pelo link, chama a galera) → ESSA SEMANA VAI SER RECHEADA → fecho LEVE 3 PAGUE 2 + card do Instagram.
  O "CORRE PRA + endereço" ficou de fora: a loja é delivery e a promo não tem endereço de evento.
- Voz ElevenLabs **Lucas - Social Media Voice** (masculina, como a referência), eleven_v3 [excited], 1 geração, "Valeu" cortado; Whisper:
  82 palavras certas, 196 ppm. Trilha American Burguer (versão 2) - Kley Kley (120 BPM).
- Refazer: `python build.py base`, render, `python mixar_musica.py renders/render_vN.mp4 ../../exports/cozinha479/cozinha479_leve3_evento_vN.mp4`.

## Arte do cardápio · banner "Leve 3 pague 2" v1 (24/11/2026)
- Espaço de banner do Brendi: 686x456 (carrossel abaixo da capa; o atual é o do cupom CLIENTEVIP10). Arte feita em 2x, 1372x912:
  `exports/cozinha479/cozinha479_leve3_banner_cardapio_v1.jpg`. Projeto `cozinha479-arte` (`banner.html` + Chrome headless).
- Três painéis com os xis de verdade: Salada = T26 41,5 s (aberto com luva), Frango = T25 2,0 s, Calabresa = foto F07. Embaixo
  "LEVE 3 PAGUE 2" (Anton, creme e ferrugem), "DE SEGUNDA A QUINTA", "recheado até a borda" e o nome da loja. Sem preço.
- O logo só existe em 120-150 px (Brendi e Instagram): o nome vai em tipo. Com o logo em alta, dá pra trocar.
- Feed 1080x1080 e stories 1080x1920 (24/11): `exports/cozinha479/cozinha479_leve3_{feed,stories}_v1.jpg`, mesmo layout em
  `modelo.html` + `gera.py` (recortes em `recortes.py`). Nos stories, nada importante abaixo de ~1670 px (barra de resposta).
- Feed e stories v2 (24/11, Arthur achou a v1 poluída): uma foto só (F07, calabresa fechada no xis), sabores numa linha mono,
  "LEVE 3 PAGUE 2", selo DE SEGUNDA A QUINTA e o nome. `modelo_v2.html` + `gera_v2.py`; export `cozinha479_leve3_{feed,stories}_v2.jpg`.
