# Audens Finance · vídeo YT 3.0 (aula de precificação no papel)

Export: `exports/audens/audens_yt3_precificacao_v3.mp4` · 1920x1080, 30 fps, SDR · 38:14 · voz em −14 LUFS.
v2 (04/11): cor refeita (a v1 estava estourada) e Instagram @lucasramong_ no cartão do nome. v3 (04/11): sem filtro nenhum, só a conversão HDR→SDR.
Estilo: modo longo do `youtube/guia_de_estilo_youtube.md`.

Capa: `exports/audens/audens_yt3_capa_v2.jpg` (1920x1080; print do Lucas em 12:03,5 da base, comando `python fazer_capa.py f_lucas_pratica.png 1.03 300 -20 <saida>`), feita com `capa/fazer_capa.py` no molde da capa da 2ª aula.

## Capítulos (colar na descrição do YouTube)

```
00:00 Abertura
01:18 Por que precificar
05:31 Custo de cada insumo
08:52 Regra de três na prática
16:45 Ficha técnica e CMV
18:16 Markup
21:26 Preço de venda
23:44 Audens Finance na prática
29:10 Combos, promoções e iFood
30:28 Caixa pelo WhatsApp
```

## Como os takes foram montados

Ordem de gravação: IMG_0102 (24:36) → IMG_0105 (6:17) → IMG_0106 (16:52). IMG_0108 (2 min, vertical) é o anúncio e não entra.

| Take | Usado | Por quê |
|---|---|---|
| IMG_0102 | 0:04 → 19:20 | Aula até o CMV de R$ 11,83. O resto (19:21 → fim) é a 1ª tentativa do markup, que acaba com a conta errada (100 ÷ 65): substituído pelo IMG_0105. |
| IMG_0105 | 0:02 → 5:40 | Regravação do markup e do preço de venda. O fim (gancho do sistema) foi regravado no IMG_0106. |
| IMG_0106 | 0:01 → 16:50 | Demonstração do sistema e fechamento. |

Cortes dentro dos takes (todos listados com o motivo em `montar_roteiro.py`):
- contas erradas na calculadora corrigidas na hora (carne, barbecue, molho, tomate, catupiry): fica só a conta certa;
- procura da mussarela ("Cadê? ... erros de gravação") e conversas com o Arthur atrás da câmera;
- na demo: o cadastro errado da alface corrigido ao vivo, a conversa da equipe sobre o número, o telefone do Lucas falado em voz alta, o "conta de demonstração, não vai aparecer aqui" e o "vou deixar o Arthur passando os depoimentos na tela" (não há depoimentos);
- três pausas de digitação de ~3 s encurtadas. Nenhuma outra pausa mexida.

## Grafismos (25)

Lista completa com textos e tempos em `montar_graficos.py`. Nome na abertura, 5 capítulos, números-chave,
regra de três, ficha técnica que acende enquanto ele soma, fórmula e contas do markup, preço de venda,
combo, iFood, integrações e 2 cartões do Audens Finance com "link na descrição".

## Refazer

```
python montar_roteiro.py && python montar_base.py      # base sem grafismos (renders/base.mp4)
python montar_graficos.py && cd graficos && python gerar.py && npx --yes hyperframes@0.8.212 render --format mov -o renders/graficos.mov
python aplicar.py ../../exports/audens/<nome>.mp4       # --de 120 --ate 180 exporta só um trecho
```
Trocar um grafismo só: `python gerar.py g09` e renderizar o .mov que ele imprimir. Revisão visual: `python revisar.py`.
Emendas: `python conferir_emendas.py` transcreve 3 s de cada lado de cada corte.
