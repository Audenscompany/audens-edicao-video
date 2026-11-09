"""Roteiro real da aula: que trecho de cada take entra, em ordem, e por que o resto saiu.

Tempos medidos nas palavras do Whisper (transcricoes/*.json, ver palavras.py); cada trecho começa ~0,1 s
antes da 1ª palavra e termina ~0,1 s depois da última. Gera roteiro.json para o montar_base.py.
Ordem de gravação: IMG_0102 (aula até o CMV) → IMG_0105 (regravação do markup) → IMG_0106 (sistema).
IMG_0108 é o anúncio vertical e não entra aqui.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

TRECHOS = [
    # IMG_0102: abre em "Fala, meus queridos" (antes ele está mutando o celular)
    ("IMG_0102", 4.66, 537.60),      # abertura, por que precificar, insumos, carne... até "regra de três."
    # sai: "Mil dividido por 26,90. Ixi, fiz errado."
    ("IMG_0102", 546.50, 547.70),    # "É 26,90 dividido por mil,"
    # sai: "não é burro. Dividido por mil,"
    ("IMG_0102", 550.34, 665.56),    # "vezes 150 gramas" ... bacon, cheddar ... "Show de bola."
    # sai: procura da mussarela ("Cadê? ... erros de gravação ... vamos pular pro barbecue")
    ("IMG_0102", 681.06, 704.96),    # "Barbecue, que é aí sim o molho" ... "Então vamos fazer a continha,"
    # sai: conta errada "3 mil dividido por 35,89 vezes 10. Eita, que conta que eu fiz"
    ("IMG_0102", 714.10, 808.58),    # "É 35,89 dividido por 3 mil vezes 10" ... molho ... "20 gramas"
    ("IMG_0102", 809.18, 811.30),    # "Vamos dividir de novo a regrinha de 3"
    # sai: "Mil dividido por 18. É o contrário, Arthur tá aqui..."
    ("IMG_0102", 819.44, 822.30),    # "18 dividido por mil vezes 20"
    # sai: conversa com o Arthur atrás da câmera ("eu era ruim na escola...")
    ("IMG_0102", 832.38, 860.62),    # "36 centavos" ... tomate ... "Então vamos chegar"
    # sai: "Eu vou errar de novo a conta, quer ver?"
    ("IMG_0102", 863.30, 864.62),    # "É 9,90, né?"
    # sai: "Eu vou errar de novo a conta"
    ("IMG_0102", 866.95, 969.76),    # "Divido por mil vezes 40 gramas" ... alface, catupiry ... "Vamos ver quanto que a gente gasta"
    # sai: "Será que eu consigo acertar? 54,90 dividido por mil. É, 1.800 aí... eu errei"
    ("IMG_0102", 979.60, 996.78),    # "54,90 dividido por 1.800 ... 1,22 ... faltou a mussarela fatia"
    # sai: "que eu coloquei em algum lugar ... achei a mussarela, então vamos lá"
    ("IMG_0102", 1009.52, 1160.20),  # "atualmente a gente está fatiando ela" ... papel, embalagem, soma = CMV 11,83
    # sai: o resto do IMG_0102 (1161 s em diante): primeira tentativa do markup, que termina com a conta
    # errada (100 ÷ 65). O Lucas regravou essa parte inteira no IMG_0105.
    ("IMG_0105", 1.95, 181.75),      # "Chegamos no CMV, que foi 11,83" ... "100 menos 65, cheguei aqui em 35."
    # sai: "Então 35 dividido por 100, nós vamos chegar, é 100 dividido por 35, né?"
    ("IMG_0105", 189.28, 340.65),    # "100 dividido por 35 = markup de 2,85" ... preço de venda ... "em reais também"
    # sai: o fim do IMG_0105 (gancho do sistema), regravado no começo do IMG_0106
    ("IMG_0106", 1.16, 118.98),      # "Então, cara, imagina fazer isso de 50 hambúrgueres" ... "Há, por exemplo, uma taxa de entrega,"
    # sai: "vamos supor que eu gastei aqui, taxa de entrega," (ele repetiu)
    ("IMG_0106", 122.36, 170.55),    # "vamos supor que eu gastei aqui no mês R$ 5.000" ... insumos ... "barbecue"
    # pausa de digitação de 2,8 s encurtada
    ("IMG_0106", 172.95, 184.97),    # "barbecue, eu gasto aqui em quilos 3 mil ... 35,89"
    # pausa de digitação de 3 s encurtada
    ("IMG_0106", 187.52, 256.44),    # "Pronto, adicionei aqui" ... receitas, ficha técnica ... "Aqui, então já está o valor."
    # sai: "Está um pouquinho errado ... ela está cadastrada errado ... ele já corrigiu" (cadastro errado na demo)
    ("IMG_0106", 288.30, 465.34),    # "Por exemplo, eu vi aqui que eu gastava 15 g de alface" ... combo, iFood ... "eu tenho aqui essa notinha."
    # sai: conversa com a equipe sobre cadastrar o número ("Pode continuar, meu irmão?")
    ("IMG_0106", 490.04, 514.00),    # "Eu tenho um grupo de notas" ... "eu vou vir aqui, configurações,"
    # sai: "é configurações? Me ensina aí, Arthur"
    ("IMG_0106", 517.42, 520.12),    # "WhatsApp, leitura automática, olha só que fácil."
    # sai: ele fala o próprio telefone em voz alta
    ("IMG_0106", 528.14, 533.78),    # "Vou autorizar esse número ... no sistema do Finance."
    # sai: "Já está cadastrado? ... salvar o telefone do Finance, 319..., criar contato, salvei"
    ("IMG_0106", 557.24, 566.61),    # "O que eu faço? Vou lá naquela notinha ... encaminhar ela para o Finance."
    # pausa de 3,4 s encurtada
    ("IMG_0106", 569.49, 600.46),    # "Selecionei, enviei" ... "lança na parte de movimentação de caixa"
    # sai: "não vai estar aqui porque eu cadastrei meu telefone em outra conta ... conta de demonstração"
    ("IMG_0106", 610.95, 622.68),    # "ela já vai vir aqui automaticamente para a sua saída de caixa" ... entradas
    # sai: "Não, onde que eu vou? Aqui... Integrações?"
    ("IMG_0106", 626.88, 968.28),    # "Então, na parte de integrações" ... DRE, médico, notas, promoções, assinatura ... "Temos vários depoimentos,"
    # sai: "vou deixar o Arthur passando na tela ali, temos vários depoimentos" (não há depoimentos na tela)
    ("IMG_0106", 971.00, 1010.85),   # "de quem já está utilizando" ... "até os próximos vídeos."
]


def main():
    out = [{"take": t, "a": a, "b": b} for t, a, b in TRECHOS]
    json.dump(out, open(os.path.join(HERE, "roteiro.json"), "w", encoding="utf-8"), indent=1)
    tot = sum(b - a for _, a, b in TRECHOS)
    print(f"{len(out)} trechos, {tot / 60:.1f} min")


if __name__ == "__main__":
    main()
