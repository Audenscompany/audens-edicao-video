# Regras de ouro

As reprovações que mais se repetiram. Cheque esta lista antes de mandar qualquer versão.

## Conteúdo
1. **Nunca invente ingrediente, preço ou promoção.** Tudo o que aparece na tela ou na voz sai do cardápio online
   do dia, do Instagram ou do briefing. Anote a fonte e a data no `copy.md`.
2. **Abra o cardápio antes de produzir.** O lanche filmado pode ter saído do cardápio (especial do mês) e o preço
   pode ter subido. Lanche fora do cardápio sai dos takes, não só da copy.
3. **A copy casa com o plano.** Cada frase da voz tem um take que mostra exatamente aquilo. Se os takes misturam
   lanches, a copy fala do que todos têm em comum (pão brioche, queijo derretendo, chapa).
4. **Nunca cite concorrente pelo nome** (iFood, 99Food, outra loja). Diga "aplicativo" ou desenhe um "lanche comum".
5. **Pessoa mexendo na comida só se o gesto for de verdade** (morder, servir). Mão da equipe ajeitando o lanche
   é erro de gravação: na dúvida, use um take só do produto.
6. **Preço só quando ele é o argumento.** Peça de desejo, marca, diferenciais ou ASMR sai sem preço e fecha com
   dias e horário de funcionamento + card do Instagram. Preço entra em oferta real, concorrência ("a partir de"),
   "a conta" e desafio de preço, e mesmo assim um só. Etiqueta em cada item e lista com total ficaram "igual
   comercial de supermercado" (Rubi'n, 09/11/2026).

## Voz
7. **Narração contínua, como alguém falando normal.** Sem buracos entre frases, mas sem picotar respiração.
   Só encurte silêncio anormal (mais de 0,45 s vira 0,25 s).
8. **Voz do dia a dia, não de locutor.** Enérgica e natural, cara de criador de conteúdo. Nada de "voz de rádio".
9. **Gere uma narração por vez.** Se sair errada, corrija o texto e gere outra. Não gere duas para comparar.
10. **Fuja das palavras que a voz erra.** Catupiry, ketchup, ano por extenso (1997), marcas em inglês. Reescreva
   em vez de remendar a grafia ("queijo cremoso empanado", "há quase trinta anos").
11. **Não termine a fala numa palavra átona curta** ("depois me conta."): a voz engole a última sílaba. Feche numa
    tônica ("depois me conta o que achou.").
12. **A voz "guia local" (47e015f2) é proibida para clientes de BH, Contagem e região.** Ela é de um guia
    conhecido de BH; lá, soaria como ele indicando a loja.

## Imagem
13. **Takes claros, luz do dia.** Takes escuros de cozinha e de neon foram reprovados.
14. **Velocidade normal.** Câmera lenta só em queijo derretendo, e só no ASMR. O ritmo calmo vem da voz e da
    duração dos planos (1,2 a 3,8 s), não de slow motion.
15. **Cor original.** Nada de filtro, LUT, contraste ou saturação. Take HDR do iPhone passa só pela conversão
    técnica para SDR (ver [takes, imagem e cor](05_takes_imagem_e_cor.md)).
    **E sem zoom animado no vídeo:** o take entra como foi gravado, sem zoom lento, sem nitidez nem redução de ruído.
    O zoom por quadro do ffmpeg anda em degraus e deixou os planos "tremidos" (Artesanato da Pizza, 19/11/2026).
    Movimento suave só em foto parada, feito a 4x.
16. **Tela cheia, sem tarja preta.** E plano aberto no final (o lanche inteiro), não close apertado.

## Som
17. **Vídeo narrado não leva o som original dos takes**, nem chiado de chapa baixinho. Só voz, efeitos e música.
    Som de comida é só para peça ASMR.
18. **Música: comece pelas favoritas do Drive** (`02 - MÚSICAS/CAPCUT/00 - ★ FAVORITOS`), sem restrição de uso, e escolha
    pelo contexto do vídeo (produto, público, época, narração, ritmo). Pode trocar por qualquer outra, inclusive de
    fora (Instagram, YouTube…). Ver [guia das favoritas](../musicas/GUIA_FAVORITAS.md).

## Grafismo e entrega
- **Linha de respiro: nada encosta na borda, em vídeo nenhum** (21/12/2026). Todo texto, caixinha, selo e card fica a pelo
  menos **90 px de cada lado** no quadro de 1080, contando o "pulo" da animação de entrada. Frase comprida quebra em duas
  linhas, não estica a caixa. Rode `node ferramentas/conferir_bordas.cjs <projeto>/index.html` antes de renderizar.
- **Comanda na bancada fica fora do quadro.** Ela mostra nome, telefone e endereço de cliente e o preço de outro dia.
  Recorte o take acima dela e confira em tamanho real.
- **Vídeo antes de foto.** Olhe o bruto inteiro antes de recorrer a fotos; foto só onde o vídeo não mostra o que a copy diz.
19. **Antes de criar, procure na [biblioteca](../biblioteca/README.md).** Fechamento padrão: card do Instagram
    (foto de perfil + @ + "peça no link abaixo"), elemento 01.
20. **Blocos de texto compactos:** rótulo pequeno espaçado + título forte + itálico logo embaixo, num grupo só.
    Palavras espalhadas pela tela parecem amadoras. Contraste sempre legível (texto vermelho sobre carne não passa).
21. **Confira o arquivo exportado, não a prévia.** O render pode perder elemento que aparecia no preview.
    Veja os quadros, ouça o fim da voz e meça o volume (-14 LUFS).
22. **Exports em `exports/<cliente>/`, só as duas últimas versões de cada peça.** As antigas vão para a lixeira.
