"""Gera o index.html do anúncio Doguito a partir do template e dos tempos da narração.

Tipografia cinética no lugar de legenda corrida: cada fala tem um grafismo próprio, palavra por palavra.
No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo) e {{E:...}} o fim.
As janelas de cada bloco seguem os cortes de build_base.py.
Uso: python build_overlay.py
"""
import os
import re
import wave

from build_base import CUTS
from tempos import END, VO_START, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
CHECK = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#140e0a" stroke-width="3.4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5 10 17 19 7"/></svg>')

cut = [c[0] for c in CUTS]  # 0 marca, 1 duas, 2 maionese, ..., 7 especiais, 8 abre
# blocos: (início, fim); o fim do bloco é o instante da saída (leave) e a janela fecha 0,16 s depois
BLOCKS = {
    "hook": (0.0, cut[0] - 0.06),
    "brand": (cut[0], cut[1] - 0.06),
    "duas": (cut[1], start("aí") - 0.04),
    "stack": (start("aí") - 0.04, cut[7] - 0.06),
    "esp": (cut[7], start("abre") - 0.1),
    "aberto": (start("abre") - 0.1, start("clica") - 0.14),
    "cta": (start("clica") - 0.1, DURATION),
}

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, out) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (out + 0.16 - s)
    page = (page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}")
            .replace(f"__{name}_out__", f"{out:.3f}"))

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__CHECK__", CHECK).replace("__CUT1_SFX__", f"{cut[0] - 0.16:.3f}")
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
