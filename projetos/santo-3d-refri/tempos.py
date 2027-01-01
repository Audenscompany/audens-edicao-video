"""Cortes e marcas de cada cena 3D a partir das palavras da voz. Grava tempos.json (lido pelo Blender e pelo build.py)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(AQUI, "narracao_palavras.json"), encoding="utf-8"))
assert len(W) == 118, len(W)
s = lambda i: W[i]["s"]
ini = dict(espera=0, motinho=s(8) - .05, seco=s(16) - .34, refri=s(25) - .04, pagou=s(39) - .04, estrelas=s(46) - .10, monta=s(56) - .05, dois=s(76) - .04, preco=s(80) - .04, moeda=s(93) - .04, final=s(102) - .04, fecho=s(106) - .04)
marcas = dict(espera=dict(e1=s(6), e2=s(7)), motinho={}, seco=dict(chega=s(16) + .05, sola=s(21) + .12), refri=dict(mordida=s(29) + .08, refri=s(36) + .02),
              pagou=dict(pagou=s(42) + .05), estrelas=dict(demorado=s(46) + .42, seco=s(47) + .05, caro=s(49) + .05, cinco=s(54)),
              monta=dict(carne=s(59) + .05, queijo=s(67) + .05, maionese=s(69) + .05, tomate=s(70) + .03, pao=s(72)), dois=dict(dois=s(77), batata=s(79) + .03),
              preco=dict(combo=s(88)), moeda=dict(sofreu=s(96), outros=s(99)), final={}, fecho=dict(refri=s(115) + .02))
fim = W[-1]["e"] + 1.05 if "e" in W[-1] else s(117) + 1.45
q = {k: round(v * 30) for k, v in ini.items()}
q["fim"] = round(fim * 30)
nomes = list(q)
T = {a: dict(inicio=q[a], quadros=q[b] - q[a], marcas={k: round(v - q[a] / 30, 3) for k, v in marcas[a].items()}) for a, b in zip(nomes, nomes[1:])}
json.dump(T, open(os.path.join(AQUI, "tempos.json"), "w", encoding="utf-8"), indent=1)
print({k: (round(v["inicio"] / 30, 2), v["quadros"]) for k, v in T.items()}, "fim", fim)
