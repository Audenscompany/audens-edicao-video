"""Gera o index.html do anúncio Cabral Villa Gourmet (descoberta) a partir do template e dos tempos da narração.

Elementos da biblioteca recoloridos no dourado da marca: lista com check (06) para os sabores e card do
Instagram (01) no fechamento. Gancho em Anton, palavras de sensação em Instrument Serif itálico.
No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo) e {{E:...}} o fim.
Uso: python build_overlay.py
"""
import os
import re
import wave

from build_base import CUTS
from tempos import END, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
CHECK = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0e0b08" stroke-width="3.4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5 10 17 19 7"/></svg>')

c = CUTS  # 0 anota, 1 aqui, 2 e(sai), 3 tem, 4 tem, 5 e(olha), 6 são, 7 no(delivery), 8 clica
lombo2 = start("lombo", start("defumado")) - 0.04
BLOCKS = {
    "hook": (0.0, c[0] - 0.06),
    "brand": (c[0], c[1] - 0.06),
    "molho": (c[1], c[2] - 0.06),
    "forno": (c[2], c[3] - 0.06),
    "sab": (c[3], c[5] - 0.06),       # a lista continua nos dois planos (copa lombo e geleia)
    "queijo": (c[5], c[6] - 0.06),
    "num": (c[6], c[7] - 0.06),
    "ent": (c[7], c[8] - 0.06),
    "cta": (c[8], DURATION),
}

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, o) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (o + 0.18 - s)
    page = page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}").replace(f"__{name}_out__", f"{o:.3f}")
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__CHECK__", CHECK).replace("__T_LOMBO2__", f"{lombo2:.3f}")
        .replace("__CUT0_SFX__", f"{c[0] - 0.16:.3f}")
        .replace("main_template", "main"))


def _word(m):
    kind, w, after, off = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
    t = start(w, after) if kind == "S" else end(w, after)
    return f"{t + off:.3f}"


page = re.sub(r"\{\{([SE]):([^:}]+):([\d.]+):(-?[\d.]+)\}\}", _word, page)
assert "{{" not in page and "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", {k: (round(a, 2), round(b, 2)) for k, (a, b) in BLOCKS.items()})
