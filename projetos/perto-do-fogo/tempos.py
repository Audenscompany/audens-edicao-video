"""Converte tempos da edição original para a narração atual.

A edição foi desenhada sobre a primeira narração (OLD_WORDS). Para qualquer narração nova
(narracao_palavras.json), warp(t) leva um instante da linha do tempo original para o instante
equivalente na nova, interpolando entre as palavras em comum.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VO_START = 0.30
OLD_END = 19.5
TAIL = 2.3  # segundos de imagem depois da última palavra (CTA)

OLD_WORDS = [
    ("se", 0.00), ("você", 0.52), ("é", 0.70), ("de", 0.84), ("ponta", 0.86), ("grossa", 1.12), ("presta", 1.66),
    ("atenção", 1.94), ("nesse", 2.28), ("lugar", 2.46), ("é", 3.18), ("perto", 3.28), ("do", 3.64), ("fogo", 3.84),
    ("ali", 4.62), ("nas", 4.86), ("oficinas", 5.04), ("do", 5.92), ("lado", 5.98), ("do", 6.16), ("posto", 6.34),
    ("tio", 6.66), ("mucufa", 6.80), ("o", 7.68), ("hambúrguer", 7.76), ("é", 8.18), ("feito", 8.32), ("direto", 8.46),
    ("no", 8.94), ("fogo", 9.04), ("na", 9.38), ("brasa", 9.46), ("olha", 9.88), ("esse", 10.02), ("duas", 10.72),
    ("carnes", 10.98), ("cheddar", 11.68), ("derretendo", 11.90), ("e", 12.50), ("bacon", 12.60), ("crocante", 12.78),
    ("fala", 13.60), ("sério", 13.98), ("clica", 14.70), ("no", 15.02), ("botão", 15.14), ("aqui", 15.40),
    ("embaixo", 15.50), ("e", 15.76), ("dá", 15.90), ("uma", 15.96), ("olhada", 16.06), ("no", 16.34), ("cardápio", 16.44),
]
OLD_LAST_END = 16.92


def _n(w):
    return w.strip().strip(".,:;!?").lower()


NEW = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def _anchors():
    pts, j = [(0.0, 0.0)], 0
    for word, old_s in OLD_WORDS:
        k = j
        while k < len(NEW) and k < j + 3 and _n(NEW[k]["w"]) != word:
            k += 1
        if k < len(NEW) and _n(NEW[k]["w"]) == word:
            pts.append((old_s + VO_START, NEW[k]["s"] + VO_START))
            j = k + 1
    last_new = NEW[-1]["e"] + VO_START
    pts.append((OLD_LAST_END + VO_START, last_new))
    pts.append((OLD_END, last_new + TAIL))
    clean = [pts[0]]
    for p in pts[1:]:
        if p[0] > clean[-1][0] and p[1] >= clean[-1][1]:
            clean.append(p)
    return clean


ANCHORS = _anchors()
END = ANCHORS[-1][1]


def warp(t):
    for (o0, n0), (o1, n1) in zip(ANCHORS, ANCHORS[1:]):
        if t <= o1:
            return n0 + (t - o0) * (n1 - n0) / (o1 - o0) if o1 > o0 else n0
    return ANCHORS[-1][1] + (t - ANCHORS[-1][0])


def word(w, after=0.0):
    """Tempo (na linha do tempo do vídeo) do início da palavra w na narração nova."""
    return next(x["s"] for x in NEW if _n(x["w"]) == _n(w) and x["s"] >= after) + VO_START
