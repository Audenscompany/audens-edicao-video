"""Gera o index.html do anúncio Burger House a partir do template e dos tempos da narração.

Tipografia editorial das referências, num bloco compacto por cena: rótulo pequeno espaçado, palavra em serifa
pesada (números em vermelho) e serifa itálica creme encaixada logo abaixo.
No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo) e {{E:...}} o fim.
Uso: python build_overlay.py
"""
import os
import re
import wave

from build_base import CUTS
from tempos import END, VO_START, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)

cut = [c[0] for c in CUTS]  # 0 carne, 1 queijo, 2 pão, 3 montado, 4 isso (marca), 5 todo, 6 primeiro, 7 cinquenta, 8 clica
_camadas = start("e", start("brioche")) - 0.06  # "E tudo montado camada por camada" (âncora em "brioche": "macio" às vezes vem grafado errado)
BLOCKS = {
    "hook": (0.0, cut[0] - 0.06),
    "carne": (cut[0], cut[1] - 0.06),
    "queijo": (cut[1], cut[2] - 0.06),
    "pao": (cut[2], _camadas - 0.06),
    "camadas": (_camadas, cut[4] - 0.06),
    "brand": (cut[4], cut[5] - 0.06),
    "hora": (cut[5], cut[6] - 0.06),
    "desc": (cut[6], cut[7] - 0.06),
    "fid": (cut[7], cut[8] - 0.06),
    "cta": (cut[8], DURATION),
}

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, out) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (out + 0.18 - s)
    page = (page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}")
            .replace(f"__{name}_out__", f"{out:.3f}"))

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__POR2__", f"{start('montado'):.3f}")  # o segundo "por" (camada por camada)
        .replace("__CUT0_SFX__", f"{cut[0] - 0.16:.3f}").replace("__CUT_BRAND_SFX__", f"{cut[4] - 0.16:.3f}")
        .replace("__FID_SFX__", f"{cut[7] + 0.06:.3f}")  # pop do "50" (entra junto com o corte)
        .replace("__T_PRESS__", f"{start('clica') + 0.46:.3f}")  # mesmo instante do toque no botão (btnAt + 0.46)
        .replace("main_template", "main"))


def _word(m):
    kind, w, after, off = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
    t = start(w, after) if kind == "S" else end(w, after)
    return f"{t + off:.3f}"


page = re.sub(r"\{\{([SE]):([^:}]+):([\d.]+):(-?[\d.]+)\}\}", _word, page)
assert "{{" not in page and "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", {k: (round(a, 2), round(b, 2)) for k, (a, b) in BLOCKS.items()}, "| VO", VO_START, "+", round(vo_dur, 2))
