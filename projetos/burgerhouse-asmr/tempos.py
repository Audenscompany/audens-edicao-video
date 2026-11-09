"""Tempos da narração na linha do tempo do vídeo (a edição segue a voz).

narracao_palavras.json vem de colar_narracao.py; a voz entra em VO_START, depois do bloco só de ASMR.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# bloco de abertura só com som original (sem voz): duração de cada plano em segundos, na ordem de build_base.SHOTS
ASMR_DURS = [2.2, 1.9, 2.4, 1.9, 2.6, 2.6]
ASMR_LEN = round(sum(ASMR_DURS), 3)
VO_START = ASMR_LEN + 0.05
TAIL = 2.6  # segundos de CTA depois da última palavra

WORDS = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def _n(w):
    return w.strip().strip(".,:;!?").lower()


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
