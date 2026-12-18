# Copy e cardápio

## De onde vêm os fatos
- **Só do cardápio online do dia, do Instagram do cliente e do briefing.** Nada de inventar ingrediente, gramatura,
  preço, promoção ou "o melhor da cidade".
- Anote no `copy.md`, para cada produto e preço: de onde veio (link) e a data em que foi conferido.
- **Preço na voz envelhece rápido.** Na reedição, reconfira (Alles: R$ 28 virou R$ 33 em cinco dias; Doguito
  subiu quatro preços numa semana). Se só o preço mudou, regrave só a frase do preço e emende no take aprovado.
- **Especial do mês some.** Pastas de gravação por mês costumam ter lanche especial: confirme que ainda existe
  antes de usar o take.
- Combo ou promoção do cardápio: avise no `copy.md` que precisa ser reconferido antes de subir o anúncio.

## Qual produto ofertar
- **Qual produto ofertar (Arthur, 18/12/2026):** na ordem, campeão de vendas ("MAIS PEDIDO"), destaque da vitrine, mais em conta. O ideal junta os três. Um combo só por vídeo,
  nunca o mais caro da lista, mesmo com desconto ou foto boa. A v1 do "Missão: matar a fome" (Santo Atibaia) foi reprovada na oferta por usar um combo de R$ 99,90.

## Quando o preço entra
Regra do Arthur (09/11/2026), depois de reprovar a peça "pedido" da Rubi'n, que tinha preço em cada item e um total
no fim: "ficou igual comercial de supermercado".
- **Sem preço por padrão** em peça de desejo, marca, diferenciais ou ASMR. O fechamento é dias e horário de
  funcionamento + card do Instagram (biblioteca 01; exemplo na biblioteca 11).
- **Preço só quando ele é o argumento:** oferta ou promoção real, concorrência ("a partir de", biblioteca 09),
  "a conta" (app x cardápio próprio), gancho de pergunta de preço, desafio mais barato x mais caro.
- **Um preço só**, falado ou mostrado uma vez. Nunca etiqueta de preço por item, lista de preços ou total.
- O número concreto da copy vem de outro lugar: gramatura, bairro, horário, quantos dias abre.

## A copy casa com o vídeo
- Cada frase da narração tem um plano que mostra **literalmente** aquilo. "Cheddar derretendo" entra no take do
  cheddar derretendo, "bacon crocante" no bacon.
- Se os takes misturam lanches, escreva copy genérica com o que todos mostram (chapa, pão brioche, queijo,
  camadas) em vez de vender um lanche específico que quase não aparece.
- Lanche filmado que não está no cardápio: fora dos takes também.

## Palavras que as vozes clonadas erram
| Evite | Use |
|---|---|
| Catupiry | "queijo cremoso" (na tela pode escrever Catupiry) |
| ketchup, nomes em inglês | reescreva a frase sem a palavra |
| ano por extenso ("mil novecentos e noventa e sete") | "há quase trinta anos"; "Desde 1997" só na tela |
| "Burguer" no nome da loja | escreva "Búrguer" no texto da voz (tônica como "hambúrguer") |
| "vinagrete" (sai "vinagrête") | escreva "vinagréti" no texto da voz; na legenda, grafia normal |
| "doura" (sai "dôra"), "agridoce" (sai "agridóce") | troque a palavra |
| vírgula entre dois complementos curtos ("na chapa, na hora") | tire a vírgula: ela trava a voz |

- Teste nome arriscado numa frase curta antes de gerar o texto inteiro, e fique com a grafia que o Whisper
  transcreve com mais confiança.
- O Whisper não ouve vogal aberta ou fechada. Para isso, meça o primeiro formante da vogal tônica
  (`projetos/doguito-stories/medir_vogal.py`): "é" aberto tem F1 maior que "ê" fechado.
- Confira o nome da cidade em todo take (uma voz leu "Padre Bernardo" como "Pé de Bernardo").

## Tom
- Criador indicando o lugar, não cliente fingindo ter comprado e não locutor de comercial.
- Dramatização em primeira pessoa ("achei um lugar…") é permitida com voz de criador, nunca com voz que se passe
  por cliente real.
- Gancho, estrutura e CTA: ver [guia de narração](originais/guia_narracao.md) (formatos, ritmo medido, modelos
  prontos para hamburgueria).

## Tipografia na tela
- Um sistema tipográfico por vídeo ([estudo de fontes](originais/estudo_de_fontes.md)).
- Bloco compacto: rótulo pequeno espaçado (IBM Plex Mono) + título forte (Playfair Display Black ou Inter Bold) +
  itálico (Instrument Serif) colado embaixo, num grupo só, numa zona fixa da tela.
- Em story, texto entre 270 e 1540 px de altura (fora das áreas do app).
- Contraste: cor do cliente só em fios, ticks e checks quando o fundo é da mesma cor (vermelho sobre carne crua
  ou parede vermelha não lê). Rótulos em creme ou branco, degradê escuro atrás.

## Nome da loja na voz
- Nome em inglês com apóstrofo pode sair com vogal errada: "Dan's" saiu "dens" nas duas vozes padrão. Para o Dan's Burger,
  escreva **"Dans"** (sem apóstrofo) no texto que vai para a voz; na tela continua "Dan's".
- Nome novo de risco: gere um teste curto com 4 ou 5 grafias numa geração só, corte cada uma num áudio e mande para o Arthur
  escolher de ouvido antes de narrar o vídeo inteiro.
