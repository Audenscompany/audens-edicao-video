"""Gera o index.html do anúncio Burger House estilo depoimento a partir do template e dos tempos da narração.

Legenda UGC: o texto da copy (não a transcrição) casado palavra a palavra com os tempos, em blocos de até
3 palavras; palavras-chave em amarelo e as da "dor" em vermelho riscado. "Burger House" vira carimbo.
No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo) e {{E:...}} o fim.
Uso: python build_overlay.py
"""
import html
import os
import re
import wave

from build_base import CUTS
from tempos import END, VO_START, WORDS, end, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)

COPY = ("Se você é de Avaré, não assiste esse vídeo com fome. Eu tava cansado de pedir hambúrguer e chegar murcho, "
        "seco, com recheio contado. Até que eu pedi na Burger House. Pão brioche, carne prensada na chapa, queijo "
        "escorrendo pelos lados. Eles não economizam em nada. E eu peço direto pelo cardápio deles. No primeiro pedido "
        "ainda ganha cinco reais de desconto e cinquenta pontos pra trocar por produtos. Clica no botão aqui embaixo "
        "e faz o teu. Depois me agradece.").split()
HI = {"avaré", "fome", "brioche", "chapa", "escorrendo", "nada", "cardápio", "cinco", "reais", "cinquenta", "pontos",
      "clica", "agradece"}
PAIN = {"murcho", "seco", "contado"}
SKIP = {"burger", "house"}  # viram o carimbo


def _n(w):
    return w.strip(".,:;!?").lower()


# texto da copy casado com os tempos da transcrição (mesma quantidade de palavras)
if len(COPY) != len(WORDS):
    raise SystemExit(f"copy tem {len(COPY)} palavras e a transcrição {len(WORDS)}: alinhar antes de gerar")
words = [(txt, w["s"] + VO_START, w["e"] + VO_START) for txt, w in zip(COPY, WORDS)]

# blocos de até 3 palavras, quebrando depois de pontuação
chunks, cur = [], []
for k, (txt, s, e) in enumerate(words):
    if _n(txt) in SKIP:
        if cur:
            chunks.append(cur)
            cur = []
        continue
    cur.append(k)
    if len(cur) == 3 or txt[-1] in ".,?!":
        chunks.append(cur)
        cur = []
if cur:
    chunks.append(cur)

cap_html, cap_js = [], []
for g, ids in enumerate(chunks):
    s0 = words[ids[0]][1] - 0.05
    nxt = words[chunks[g + 1][0]][1] - 0.05 if g + 1 < len(chunks) else DURATION
    e0 = min(words[ids[-1]][2] + 0.45, nxt - 0.02)
    spans = []
    for k in ids:
        txt = words[k][0]
        cls = "cw" + (" hi" if _n(txt) in HI else "") + (" pain" if _n(txt) in PAIN else "")
        spans.append(f'<span class="{cls}" id="w{k}">{html.escape(txt.strip(".,"))}</span>')
        cap_js.append(f'      tl.fromTo("#w{k}", {{ opacity: 0, scale: 0.55, y: 18 }}, '
                      f'{{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.6)" }}, {words[k][1] - 0.03:.3f});')
        if _n(txt) in PAIN:
            cap_js.append(f'      tl.fromTo("#w{k}", {{ "--strike": 0 }}, {{ "--strike": 1, duration: 0.18, ease: "power2.out" }}, {words[k][2] - 0.02:.3f});')
    cap_html.append(f'      <div id="cap{g}" class="clip cap" data-start="{s0:.3f}" data-duration="{e0 - s0:.3f}" '
                    f'data-track-index="5" data-track-kind="captions"><p>{" ".join(spans)}</p></div>')

cut = CUTS  # 0 eu (dor), 1 até (revela), 2 pão, 3 carne, 4 queijo, 5 eles, 6 peço, 7 primeiro, 8 cinquenta, 9 clica
punch = '      gsap.set("#base", { scale: 1 });\n' + "\n".join(
    f'      tl.fromTo("#base", {{ scale: 1.09 }}, {{ scale: 1, duration: 0.32, ease: "power3.out", immediateRender: false }}, {c:.3f});'
    for c in cut)
cut_sfx = "\n".join(f'      <audio id="sx_cut{i}" class="clip" src="assets/audio/sfx/whoosh-short.mp3" data-start="{c - 0.12:.3f}" '
                    f'data-duration="0.57" data-track-index="{18 + i}" data-volume="0.14"></audio>'
                    for i, c in enumerate(cut) if i not in (0, 1))  # dor e revelação têm som próprio
t50 = start_after("desconto", 2) - 0.04
BLOCKS = {
    "stamp": (start("burger") - 0.05, cut[2] - 0.08),
    "b5": (cut[7], cut[8] - 0.06),
    "b50": (cut[8], cut[9] - 0.06),
    "cta": (cut[9], DURATION),
}

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, out) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (out + 0.16 - s)
    page = (page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}")
            .replace(f"__{name}_out__", f"{out:.3f}"))
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("<!--CAPTIONS-->", "\n".join(cap_html)).replace("//CAPTION_TWEENS", "\n".join(cap_js))
        .replace("//PUNCH_TWEENS", punch).replace("<!--CUT_SFX-->", cut_sfx)
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__CUT_DOR__", f"{cut[0] - 0.05:.3f}").replace("__CUT_REV__", f"{cut[1]:.3f}")
        .replace("__REV_SFX__", f"{cut[1] - 0.3:.3f}").replace("__T_50__", f"{t50:.3f}")
        .replace("__T_PRESS__", f"{start('clica') + 0.46:.3f}")  # mesmo instante do toque no botão (btnAt + 0.46)
        .replace("main_template", "main"))


def _word(m):
    kind, w, after, off = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
    t = start(w, after) if kind == "S" else end(w, after)
    return f"{t + off:.3f}"


page = re.sub(r"\{\{([SE]):([^:}]+):([\d.]+):(-?[\d.]+)\}\}", _word, page)
assert "{{" not in page and "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", len(chunks), "blocos de legenda |", {k: (round(a, 2), round(b, 2)) for k, (a, b) in BLOCKS.items()})
