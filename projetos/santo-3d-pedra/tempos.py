"""Cortes e marcas de cada cena 3D a partir das palavras da voz. Grava tempos.json (lido pelo Blender e pelo build.py)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(AQUI, "narracao_palavras.json"), encoding="utf-8"))
s = lambda i: W[i]["s"]
ini = dict(atibaia=0, pequeno=s(14) - .05, monumento=s(22) - .04, caixa=s(35) - .04, balanca=s(44) - .04, monta=s(55) - .06, dois=s(66) - .04, preco=s(71) - .04, coracao=s(85) - .03, final=s(96) - .04)
marcas = dict(atibaia=dict(pedra=s(12)), pequeno=dict(cai=s(20), pequeno=s(21) + .1), monumento={}, caixa=dict(abre=s(37) + .1, aperitivo=s(43)),
              balanca=dict(cai=s(49) + .05, cento=s(51)), monta=dict(queijo=s(55) + .16, tomate=s(57) + .03, cebola=s(58) + .03, alface=s(60) + .03, topo=s(62) + .04),
              dois=dict(dois=s(68), batata=s(70) + .03), preco=dict(combo=s(80)), coracao=dict(curtir=s(89) + .2, fome=s(94)))
q = {k: round(v * 30) for k, v in ini.items()}
nomes = list(q)
T = {}
for a, b in zip(nomes, nomes[1:]):
    T[a] = dict(inicio=q[a], quadros=q[b] - q[a], marcas={k: round(v - q[a] / 30, 3) for k, v in marcas[a].items()})
T["final"] = dict(inicio=q["final"], quadros=round(31.9 * 30) - q["final"], marcas={})
json.dump(T, open(os.path.join(AQUI, "tempos.json"), "w", encoding="utf-8"), indent=1)
print({k: (v["inicio"] / 30, v["quadros"]) for k, v in T.items()})
