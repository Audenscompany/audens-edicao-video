"""Cortes e marcas de cada cena a partir das palavras da voz. Grava tempos.json (lido pelo Blender e pelo build.py)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(AQUI, "narracao_palavras.json"), encoding="utf-8"))
assert len(W) == 105, len(W)
s = lambda i: W[i]["s"]
ini = dict(azar=0, pilha=s(10) - .05, promessa=s(22) - .05, bumerangue=s(36) - .04, quebra=s(49) - .04, fogo=s(54) - .05, cliente=s(58) - .03, nota=s(70) - .04, desconto=s(79) - .04, pede=s(92) - .04, fecho=s(94) - .04)
marcas = dict(azar=dict(azar=.42, costume=s(9) + .05), pilha=dict(pede=s(10) + .1, espera=s(11) + .05, frio=s(18) + .05, seco=s(19) + .05, caro=s(21) + .05),
              promessa=dict(nunca=s(25) + .05, sexta=s(32) + .05, novo=s(35)), bumerangue=dict(volta=s(45) + .1), quebra=dict(quebra=s(50) + .12), fogo={}, cliente={},
              nota=dict(nota=s(76) + .05), desconto=dict(dez=s(87) + .05), pede={}, fecho=dict(novo=s(98), conversa=s(104)))
q = {k: round(v * 30) for k, v in ini.items()}
q["fim"] = round(((W[-1]["e"] + 1.05) if "e" in W[-1] else s(104) + 1.7) * 30)
nomes = list(q)
T = {a: dict(inicio=q[a], quadros=q[b] - q[a], marcas={k: round(v - q[a] / 30, 3) for k, v in marcas[a].items()}) for a, b in zip(nomes, nomes[1:])}
json.dump(T, open(os.path.join(AQUI, "tempos.json"), "w", encoding="utf-8"), indent=1)
print({k: (round(v["inicio"] / 30, 2), v["quadros"]) for k, v in T.items()}, "fim", q["fim"] / 30)
