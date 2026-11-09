"""Lista dos grafismos da aula, marcados no tempo dos brutos, convertidos para o tempo da base.

Cada grafismo diz em que take e segundo ele entra ("de"), quanto dura na base ("dur") e, para conta,
lista e ficha, os segundos dos brutos em que cada linha acende ("em_fonte"). O tempo na base sai do
roteiro.json (mesma conta do montar_base.py: trechos colados em quadros de 1/30 s).
Gera graficos.json para o graficos/gerar.py.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30

G = [
    # --- IMG_0102: abertura
    dict(tipo="nome", de=("IMG_0102", 6.3), dur=5, titulo="Lucas Siqueira", apoio="@lucasramong_", ig=True, lado="esq"),
    dict(tipo="numero", de=("IMG_0102", 34.5), dur=5.5, rotulo="Aulas de precificação", valor="+800 mil",
         apoio="views na 2ª aula · a 1ª passou de 200 mil"),
    dict(tipo="numero", de=("IMG_0102", 56.4), dur=5.5, rotulo="Faturamento desta cozinha", valor="+R$ 300 mil",
         apoio="por mês · hamburgueria e pizzaria"),
    dict(tipo="capitulo", de=("IMG_0102", 83.0), dur=4.5, num="01", titulo="Por que *precificar*"),
    dict(tipo="numero", de=("IMG_0102", 274.8), dur=6, rotulo="Lucro real no delivery", valor="10 a 20%",
         apoio="de margem · 100% de lucro não existe"),
    dict(tipo="lista", de=("IMG_0102", 293.5), dur=16, rotulo="O preço de venda paga", w=560,
         itens=["CMV", "Custo fixo", "Custo variável", "Seu lucro"],
         em_fonte=[295.5, 296.3, 298.0, 308.9]),
    dict(tipo="capitulo", de=("IMG_0102", 336.5), dur=4.5, num="02", titulo="Custo de cada *insumo*"),
    dict(tipo="formula", de=("IMG_0102", 546.5), dur=13, rotulo="Regra de três · carne",
         linhas=["R$ 26,90 ÷ 1.000 g", "× 150 g", "*Carne* = R$ 4,00"], em_fonte=[546.6, 550.4, 559.9],
         apoio="preço do quilo ÷ 1.000 × gramas usadas"),
    # --- soma da ficha técnica (ordem em que ele fala os valores)
    dict(tipo="ficha", de=("IMG_0102", 1093.0), dur=36, rotulo="Ficha técnica · hambúrguer", w=540, y=96,
         itens=[("Pão", "R$ 1,85"), ("Carne 150 g", "R$ 4,00"), ("Bacon 30 g", "R$ 0,80"), ("Cheddar", "R$ 0,50"),
                ("Mussarela 35 g", "R$ 1,25"), ("Barbecue 10 g", "R$ 0,12"), ("Molho 20 g", "R$ 0,36"),
                ("Tomate 40 g", "R$ 0,40"), ("Alface 15 g", "R$ 0,23"), ("Catupiry 40 g", "R$ 1,22"),
                ("Acompanhamentos", "R$ 1,00"), ("Papel acoplado", "R$ 0,10")],
         em_fonte=[1095.7, 1097.4, 1099.5, 1101.1, 1103.5, 1105.2, 1108.2, 1110.7, 1112.5, 1114.1, 1115.9, 1118.1],
         total=("CMV", "R$ 11,83"), total_fonte=1120.7),
    dict(tipo="numero", de=("IMG_0102", 1153.8), dur=6.2, rotulo="CMV saudável · 1 carne", valor="R$ 10 a 12",
         apoio="dá espaço para promoção"),
    # --- IMG_0105: markup (regravado)
    dict(tipo="capitulo", de=("IMG_0105", 25.1), dur=4.5, num="03", titulo="Markup e *preço de venda*"),
    dict(tipo="formula", de=("IMG_0105", 45.2), dur=11, rotulo="Fórmula do markup", tam=46, w=700,
         linhas=["*Markup* = 100 ÷", "(100 − (CF + CV + ML))"], em_fonte=[45.6, 46.4],
         apoio="CF custo fixo · CV custo variável · ML margem de lucro, em % do faturamento"),
    dict(tipo="numero", de=("IMG_0105", 72.5), dur=6, rotulo="Começando em casa?", valor="2,3 a 2,5",
         apoio="markup médio do mercado"),
    dict(tipo="ficha", de=("IMG_0105", 120.9), dur=28, rotulo="Sobre o faturamento", w=520, y=230,
         itens=[("Custo fixo", "30%"), ("Custo variável", "15%"), ("Margem de lucro", "20%")],
         em_fonte=[121.6, 127.0, 130.4], total=("Soma", "65%"), total_fonte=145.4),
    dict(tipo="numero", de=("IMG_0105", 157.5), dur=7, rotulo="CMV no máximo", valor="35%",
         apoio="do preço de venda · 35 + 65 = 100"),
    dict(tipo="formula", de=("IMG_0105", 173.4), dur=16, rotulo="Markup do exemplo",
         linhas=["100 − 65 = 35", "100 ÷ 35", "*Markup* = 2,85"], em_fonte=[177.1, 189.4, 192.4]),
    dict(tipo="formula", de=("IMG_0105", 222.6), dur=33, rotulo="Preço de venda = CMV × markup", w=700,
         linhas=["R$ 11,83 × 2,85 = *R$ 33,70*", "R$ 11,83 × 2,3 = *R$ 27,20*"], em_fonte=[232.8, 250.6],
         apoio="markup menor, preço mais competitivo"),
    # --- IMG_0106: o sistema (tela do notebook: poucos grafismos, a tela já é o conteúdo)
    dict(tipo="capitulo", de=("IMG_0106", 21.1), dur=4.5, num="04", titulo="Audens *Finance*"),
    dict(tipo="lista", de=("IMG_0106", 34.0), dur=13, rotulo="Num sistema só", w=560,
         itens=["Precificação", "DRE", "Entradas e saídas", "Lucro do mês"], em_fonte=[35.2, 40.5, 42.1, 46.1]),
    dict(tipo="ficha", de=("IMG_0106", 387.2), dur=13, rotulo="Combo Argentina", w=600, y=200,
         itens=[("Sem desconto", "14% de margem"), ("Com 10% off", "R$ 3,00 de lucro"), ("Com 15% off", "prejuízo")],
         em_fonte=[387.6, 395.5, 398.6]),
    dict(tipo="numero", de=("IMG_0106", 436.5), dur=8, rotulo="O mesmo burger no iFood", valor="R$ 65 → R$ 83",
         apoio="abaixo disso, prejuízo"),
    dict(tipo="capitulo", de=("IMG_0106", 490.1), dur=4.5, num="05", titulo="Caixa pelo *WhatsApp*"),
    dict(tipo="lista", de=("IMG_0106", 627.0), dur=10, rotulo="Integra com o cardápio", w=520,
         itens=["Cardápio Web", "Brendi", "Saipos (chegando)", "MenuDino"], em_fonte=[629.4, 630.4, 632.0, 633.6]),
    dict(tipo="cta", de=("IMG_0106", 919.2), dur=8, titulo="Audens Finance", apoio="audensfinance.com.br"),
    dict(tipo="numero", de=("IMG_0106", 929.4), dur=6, rotulo="Assinatura anual", valor="< R$ 1 por dia",
         apoio="com o desconto do link", fora=True),  # saiu: ele se mexe e o cartão cobre o rosto
    dict(tipo="cta", de=("IMG_0106", 980.1), dur=8, titulo="Audens Finance", apoio="audensfinance.com.br",
         botao="Desconto no link"),
]


def base_de(take, t, roteiro):
    """Segundo do bruto → segundo da base (o trecho tem de conter t)."""
    ini = 0.0
    for r in roteiro:
        dur = round((r["b"] - r["a"]) * FPS) / FPS
        if r["take"] == take and r["a"] - 0.05 <= t <= r["b"] + 0.05:
            return ini + max(0.0, t - r["a"])
        ini += dur
    raise ValueError(f"{take} {t} está fora do roteiro (caiu num corte?)")


def main():
    roteiro = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))
    out = []
    for k, g in enumerate(G, 1):
        if g.get("fora"):  # mantém a numeração dos outros (os ids batem com o que já foi renderizado)
            continue
        g = dict(g)
        take, t = g.pop("de")
        em = round(base_de(take, t, roteiro), 3)
        g.update(id=f"g{k:02d}", em=em)
        if "em_fonte" in g:
            g["marcas"] = [round(base_de(take, x, roteiro) - em, 2) for x in g.pop("em_fonte")]
        if "total_fonte" in g:
            g["marca_total"] = round(base_de(take, g.pop("total_fonte"), roteiro) - em, 2)
        out.append(g)
    for a, b in zip(out, out[1:]):
        if a["em"] + a["dur"] > b["em"] - 0.5:
            print(f"aviso: {a['id']} encosta em {b['id']} ({a['em'] + a['dur']:.1f} > {b['em']:.1f})")
    json.dump(out, open(os.path.join(HERE, "graficos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)} grafismos")


if __name__ == "__main__":
    main()
