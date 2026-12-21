# Santo Burger Atibaia · "Lê as avaliações" v1 (18/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_avaliacoes_v1.mp4` (32,2 s, 1080x1920, ~-14 LUFS). **Aprovado em 21/12/2026 = estilo 22.**

- Pedido do Arthur: vídeo sobre as avaliações do cardápio (app.cardapioweb.com/santo_burgerr_#avaliacoes), edição clean, print e escrita liberados.
- Estrutura: "Não acredita na gente?" → **print real** da página correndo até a nota 4,9 (244 avaliações) → 5 comentários reais em cartão igual ao do
  cardápio, cada um sobre a comida que combina → mural com 24 comentários + logo → dias e horário → cartão de avaliação em branco ("Você") + Instagram.
- Comentários usados (todos 5 estrelas, pedido verificado, texto letra por letra, conferidos em 18/12/2026): Priscila 25/11, Tais 24/08 (sem a 1ª frase,
  "Estava perfeito!!"), Iris 21/11, Ivone 25/09, Luís 30/10. Só o primeiro nome aparece, como na página.
- Nota e total mudam com o tempo: reconferir antes de reusar (`node capturar_print.cjs` refaz o print).
- Takes: T04 (gancho), V_montagem (Salada erguido e embalando), E22 (mordida), K05 (fumaça), F39 (bandeja com a maionese), P30 (Piscina de Cheddar na caixa),
  D16 (casal no salão), G29, F27. Vídeo sem zoom; só foto tem zoom a 4x. `recortar_pote.py` tira o pote de maionese da F39.
- Voz: Malu, eleven_v3, 1 geração (`vozes/malu_take1.mp3`), guarda "Valeu!" cortada, colada em 1 passada. "Taís" e "Íris" com acento só no texto da voz.
- Trilha: American Burguer 119 BPM (Kley Kley, favoritas/Hamburgueria). Sem som original dos takes.
- Fonte Rubik (a do próprio cardápio), branco, azul-marinho e o amarelo da estrela.
- Horário do cardápio em 18/12: todo dia 18h, terça fechado.
- Refazer: `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`, `python mixar_musica.py renders/render_vN.mp4 <saida>`.
