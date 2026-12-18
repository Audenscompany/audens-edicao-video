# Santo Burger Atibaia · "Não assista com fome" v1 (18/12/2026)

Export: `exports/santo_atibaia/santo_atibaia_nao_assista_com_fome_v1.mp4` (29,7 s, 1080x1920, -14 LUFS).

- Pedido do Arthur: promoção para o fim de semana, testando os ângulos fora do padrão, com os vídeos mais food porn da pasta.
  Piloto do **modelo 10** do estudo (psicologia reversa + loop aberto). Ainda sem número de estilo: só vira 20 se for aprovado.
- Oferta (cardápio de 18/12/2026): **2 Burger Salada + Batata Frita + Refrigerante 600ml, R$ 84,99** (de R$ 99,90, MAIS PEDIDO). Um preço só.
- Estrutura: aviso com fita (3 s, voz) → 9 s de food porn só com o chiado original e cronômetro "sem pedir há" → "você aguentou 12 segundos"
  → passeio pela bandeja do combo → preço → sex/sáb/dom a partir das 18h → casa → fecho com oferta e Instagram.
- Food porn: T03, G10 (labareda), G29, Q14, T04, R33, B07 + B24 (Batata Supreme), P30 (Piscina de Cheddar), V_montagem (Salada).
  O que não é do combo leva etiqueta com o nome do cardápio. Na oferta só entra Salada; a bandeja é a foto F39, com os itens exatos.
  E22 = cliente mordendo; F27 = Salada no salão. Fora: M38/M39/N01 (duplos que não estão no cardápio), sobremesas, takes com texto queimado.
- Som: chiado de K05, G29, T03, N12 e R33 (Demucs sem voz). G10, V_montagem e P30 têm música ou fala no original: usam chiado de outro take da casa.
  Trilha BURGER SHACK (127 BPM) só na oferta.
- Voz: Malu, eleven_v3, 1 geração (`vozes/malu_take1.mp3`), guarda cortada, colada; `comum/aparar.py` encurta a pausa "burgers / Salada" e parte em gancho e oferta.
- Refazer: `python build.py base som`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`, `python mixar.py renders/render_vN.mp4 <saida>`.
