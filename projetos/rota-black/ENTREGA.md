# Rota da Pizza · peça 3 "Black Friday" v1 (27/11/2026)

Export: `exports/rota/rota_black_v1.mp4` (28,6 s, 1080x1920, -14,5 LUFS, trilha 12,8 dB sob a voz).

- Pedido do Arthur: "frete grátis + 10% off hoje na black friday", com os materiais do Drive do cliente.
- Estilo **19 "Anúncio de evento"** (modelo `cozinha479-evento`, referência Tia Penha). A Rota já tinha 01 (fome) e 11 (combo).
- A oferta não aparece em público no cardápio (cardapioweb pede telefone para mostrar os 2 cupons; a capa mostra "10% OFF primeiro pedido").
  Vai do jeito que o Arthur passou, **sem código de cupom e sem preço em reais**.
- Conferido no cardápio em 27/11/2026: M 6 fatias e G 8 fatias com até 2 sabores, GG 12 fatias com até 3; borda recheada existe
  (cheddar, requeijão, catupiry, chocolate); abre às 18h (sexta).
- Voz ElevenLabs **Lucas** (7lu3ze7orhWaNeSPowWx, masculina como a referência), eleven_v3 [excited], 1 geração + 1 frase:
  no take o "Montada na hora" saiu "Untada" (sem o M, medido no envelope). Gerei "Feita na hora, ..." à parte e emendei só
  "Feita na hora," (a frase nova tinha "boda" no lugar de "borda"); o resto é o take original. Colada com `colar_junto.py`.
  Whisper sem pista: 88 palavras certas, 205 ppm, fim decai em silêncio.
- Texto: "Se liga, Luís Eduardo! A Rota da Pizza entrou na Black Friday e é só hoje! A partir das seis da tarde, dez por cento de
  desconto e frete grátis! Escolhe a sua: média de seis fatias, grande de oito ou a gigante de doze. Feita na hora, com borda
  recheada e saindo quentinha do forno. É isso mesmo, você ouviu! Dez por cento de desconto e frete grátis. Pra garantir, é só
  escolher os sabores e pedir pelo link. Chama a galera, porque essa Black vai ser de pizza!"
- Trilha: Clima Italia - Caos no Beat (135 BPM, vocal leve), favoritas/Pizzaria.
- Material novo no Drive (18-19/11): vídeos "Fazendo Borda", "Montando pizza", "Saindo do forno" (1080p, rotação -90, 59 fps),
  VID-20261113-WA0036 (pizza doce com M&M, não usada: sabor doce não confirmado no cardápio) e 13 fotos. Polaroides: M = 20261113_193136,
  G = IMG-20261113-WA0026, GG = IMG-20261113-WA0016 (3 sabores). Mezaninos em `takes/` via `mezz.sh` (MONTA tem 341 MB).
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render -o renders/render_vN.mp4 --quality delivery --crf 14`,
  `python mixar_musica.py renders/render_vN.mp4 ../../exports/rota/rota_black_vN.mp4`.
