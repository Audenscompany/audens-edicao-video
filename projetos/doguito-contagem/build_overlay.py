"""Gera o index.html do anúncio Doguito (versão contagem) a partir do template e dos tempos da narração.

A comanda imprime um item por palavra falada e o contador gigante acompanha (1 a 8).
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

# (palavra falada, texto na comanda) — os 8 itens do Dog Tradicional no cardápio
ITEMS = [("pão", "PÃO"), ("duas", "SALSICHA <em>x2</em>"), ("maionese", "MAIONESE"), ("vinagrete", "VINAGRETE"),
         ("milho", "MILHO"), ("ervilha", "ERVILHA"), ("batata", "BATATA PALHA"), ("ketchup", "KETCHUP")]
TIMES = [start(w) for w, _ in ITEMS]

cut = [c[0] for c in CUTS]  # 0 pão, ..., 7 ketchup, 8 oito, 9 marca/CTA
BLOCKS = {
    "hook": (0.0, cut[0] - 0.06),
    "ticket": (cut[0] - 0.1, cut[9] - 0.06),
    "cta": (cut[9], DURATION),
}

# os números ficam apagados desde o início (comanda esperando os itens) e acendem quando o item é falado
rows = "\n".join(f'          <div class="row" id="r{k}"><span class="no">{k + 1:02d}</span><span class="tx">{txt}</span></div>'
                 for k, (_, txt) in enumerate(ITEMS))
count = "".join(f'<span class="sticker" id="n{k}">{k + 1}</span>' for k in range(len(ITEMS)))
tweens, sfx = [], []
for k, t in enumerate(TIMES):
    tweens.append(f'      tl.fromTo("#r{k} .tx", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.16, ease: "power3.out" }}, {t - 0.03:.3f});')
    tweens.append(f'      tl.fromTo("#r{k} .no", {{ opacity: 0.28 }}, {{ opacity: 1, duration: 0.1, ease: "none" }}, {t - 0.03:.3f});')
    if k:
        tweens.append(f'      tl.set("#n{k - 1}", {{ opacity: 0 }}, {t - 0.03:.3f});')
    tweens.append(f'      tl.fromTo("#n{k}", {{ opacity: 0, scale: 1.8, rotation: -6 }}, '
                  f'{{ opacity: 1, scale: 1, rotation: 0, duration: 0.22, ease: "power4.out" }}, {t - 0.03:.3f});')
    sfx.append(f'      <audio id="sx_i{k}" class="clip" src="assets/audio/sfx/key-press.mp3" data-start="{t - 0.02:.3f}" '
               f'data-duration="0.4" data-track-index="{14 + k}" data-volume="0.4"></audio>')
# "Oito!": o 8 pulsa
oito = start("oito")
tweens.append(f'      tl.to("#n7", {{ scale: 1.22, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }}, {oito - 0.03:.3f});')

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, out) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (out + 0.2 - s)
    page = (page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}")
            .replace(f"__{name}_out__", f"{out:.3f}"))

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("<!--ROWS-->", rows).replace("<!--COUNT-->", count)
        .replace("//ROW_TWEENS", "\n".join(tweens)).replace("<!--ITEM_SFX-->", "\n".join(sfx))
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__CUT1_SFX__", f"{cut[0] - 0.16:.3f}").replace("__CUT_CTA_SFX__", f"{cut[9] - 0.16:.3f}")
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
