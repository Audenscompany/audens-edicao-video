# Santo Burger Atibaia · "Missão: matar a fome" v1 (18/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_missao_fome_v1.mp4` (18,8 s, 1080x1920, -14,3 LUFS). Piloto do modelo 5 (POV videogame). Sem número até aprovar (próximo: 21).

- Oferta (cardápio 18/12/2026): **2 Burger Bacon + Batata Frita + Refrigerante 600ml, R$ 99,90** (de R$ 109,90). Um preço só.
- Sem narração. Trilha e efeitos 8-bit originais, sintetizados em `trilha.py` (140 BPM, 44 tempos); chiado real da chapa bem baixo. Cortes na batida.
- Roteiro: FOME NÍVEL 99 (labareda) → 4 fases (grelha, bacon com COMBO x3, queijo, fritura), barra de fome caindo e inventário enchendo → "juntando itens 99%"
  → Burger Bacon sai do pixel (14, 28, 56 px) até a foto real → ficha → combo + preço → CONTINUAR? SIM, PEDIR JÁ / NÃO, PASSAR FOME → Instagram.
- Takes: G10, G29, V_grelha, C37, N13, R33. Fotos: #106 (recorte do Burger Bacon), F68 (fecho), F39 (batata e refri 600 ml).
  As fotos 1, 2, 8, 18, 28 e 40 são do Mega Cheddar Melt (cebola caramelizada): não usar como Bacon.
- `itens.py`: recorte, sprites e ícones em pixel desenhados à mão. Estética genérica: nada de personagem, logo ou música de jogo existente
  (por isso também não usa o "GTA Burger" do cardápio). Fonte Press Start 2P (OFL, Google Fonts).
- Refazer: `python trilha.py`, `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`, e trocar o áudio pelo `trilha.wav` com ffmpeg (-c:v copy).

## v2 (18/12/2026): oferta trocada
Arthur gostou do vídeo, mas o combo da v1 (2 Bacon, R$ 99,90) era caro e pouco atrativo. Regra nova: oferta sai do produto mais em conta, em destaque ou campeão de vendas.
- Agora: **2 Burger Salada + Porção de Batata Frita, R$ 74,90** (de R$ 86,90): vitrine de Destaques, combo mais barato para dois; o Salada é MAIS PEDIDO. "ECONOMIA DE R$ 12" = 86,90 - 74,90.
- Fases: grelha, queijo, salada (cebola, alface, COMBO x3), fritura. Sem bacon e sem refri, porque não vêm nesse combo. Export `santo_atibaia_missao_fome_v2.mp4`. v1 em `v1/`.
- Recorte do Salada: foto F63. Batata: foto 50. As fotos 12, 14, 25, 39 e 46 são do **Chicken** (empanado e picles), não do Salada.
- V_montagem tem uma distorção de transição por volta de 6,0-6,35 s: começar depois.
