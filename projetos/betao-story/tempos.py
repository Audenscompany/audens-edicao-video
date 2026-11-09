"""Tempos da narração na linha do tempo do vídeo (a edição segue a voz).

narracao_palavras.json vem de colar_narracao.py; a voz entra em VO_START.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VO_START = 0.30
TAIL = 1.55  # card do Instagram depois da fala (o trecho nítido do plano final acaba em 13,6 s)

WORDS = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


NUMEROS = {"7": "sete", "30": "trinta"}  # o whisper ora escreve o número por extenso, ora em algarismos


def _n(w):
    w = w.strip().strip(".,:;!?").lower()
    return NUMEROS.get(w, w)


def find(w, after=0.0):
    """Primeira ocorrência da palavra w que começa depois de `after` (tempo do vídeo)."""
    return next(x for x in WORDS if _n(x["w"]) == _n(w) and x["s"] + VO_START >= after)


def start(w, after=0.0):
    return find(w, after)["s"] + VO_START


def end(w, after=0.0):
    return find(w, after)["e"] + VO_START


def start_after(w, k=1, after=0.0):
    """Início da k-ésima palavra depois de w (útil quando a palavra-alvo pode vir escrita em algarismos)."""
    i = WORDS.index(find(w, after))
    return WORDS[i + k]["s"] + VO_START


END = round(WORDS[-1]["e"] + VO_START + TAIL, 3)
