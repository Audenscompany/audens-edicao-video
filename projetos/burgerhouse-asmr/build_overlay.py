"""Gera o index.html do anúncio Burger House ASMR foodporn a partir do template e dos tempos da narração.

Abertura só com som original, tela cheia; duas frases curtas em serifa itálica; depois a oferta para
o primeiro pedido, em blocos limpos, sincronizada com a voz.
No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo) e {{E:...}} o fim.
Uso: python build_overlay.py
"""
import os
import re
import wave

from build_base import CUTS
from tempos import ASMR_DURS, END, VO_START, end, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)

c = [0.0]
for d in ASMR_DURS:
    c.append(round(c[-1] + d, 3))
t50 = start_after("vale", 1) - 0.06  # "cinquenta" (pode vir grafado em algarismos)
BLOCKS = {
    "prim": (VO_START - 0.1, CUTS[6] - 0.1),          # até o corte do "o seu primeiro pedido"
    "o5": (start("cinco") - 0.25, CUTS[7] - 0.12),    # até o corte do "e ainda vale"
    "o50": (CUTS[7], CUTS[8] - 0.12),                 # até o corte do "clica"
    "cta": (CUTS[8], DURATION),
}
WH = {"WH1": (c[2] + 0.3, c[3] - 0.25), "WH2": (c[4] + 0.3, c[6] - 0.3)}  # cheddar / queijo + mordida

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, o) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (o + 0.24 - s)
    page = page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}").replace(f"__{name}_out__", f"{o:.3f}")
for name, (s, o) in WH.items():
    page = page.replace(f"__{name}_S__", f"{s:.3f}").replace(f"__{name}_D__", f"{o + 0.24 - s:.3f}").replace(f"__{name}_OUT__", f"{o:.3f}")
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("__DURATION__", f"{DURATION}").replace("__VO_START__", f"{VO_START:.3f}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__T_50__", f"{t50:.3f}").replace("__T_PRESS__", f"{start('clica'):.3f}")  # o @ entra no "clica"
        .replace("main_template", "main"))


def _word(m):
    kind, w, after, off = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
    t = start(w, after) if kind == "S" else end(w, after)
    return f"{t + off:.3f}"


page = re.sub(r"\{\{([SE]):([^:}]+):([\d.]+):(-?[\d.]+)\}\}", _word, page)
assert "{{" not in page and "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", {k: (round(a, 2), round(b, 2)) for k, (a, b) in {**BLOCKS, **WH}.items()})
