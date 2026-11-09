"""Gera o index.html do anúncio Burger House UGC (cliente novo) a partir do template e dos tempos da narração.

Estilo TikTok nativo: cada trecho de frase numa caixa branca arredondada, palavra-chave com marca-texto amarelo;
a oferta entra como notificação do celular descendo do topo. O texto vem da copy, casado palavra a palavra com
os tempos da transcrição. No template, {{S:palavra:depois_de:ajuste}} vira o início da palavra (tempo do vídeo).
Uso: python build_overlay.py
"""
import html
import os
import re
import wave

from build_base import CUTS
from tempos import END, VO_START, WORDS, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)

COPY = ("Gente, você que é de Avaré e nunca pediu na Burger House: o seu primeiro pedido vem com vantagem. São cinco "
        "reais de desconto logo de cara. E você ainda ganha cinquenta pontos de fidelidade, que depois dá pra trocar por "
        "produto e desconto. E olha o que chega na sua casa: pão brioche, carne feita na chapa, queijo derretendo. "
        "Funciona todo dia, das seis e meia às onze. Clica no botão aqui embaixo e faz o seu primeiro pedido.").split()
MARK = {"avaré", "nunca", "vantagem", "cinco", "reais", "cinquenta", "pontos", "brioche", "chapa", "derretendo",
        "todo", "dia", "primeiro"}
MAX_WORDS = 5
APP_ICON = ('<svg width="62" height="62" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M4 11a8 6 0 0 1 16 0z"/><path d="M3.5 14h17"/>'
            '<path d="M4 17.5h16a0 0 0 0 1 0 0 2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/></svg>')


def _n(w):
    return w.strip(".,:;!?").lower()


if len(COPY) != len(WORDS):
    raise SystemExit(f"copy tem {len(COPY)} palavras e a transcrição {len(WORDS)}: alinhar antes de gerar")
words = [(txt, w["s"] + VO_START, w["e"] + VO_START) for txt, w in zip(COPY, WORDS)]

# trechos curtos (até 5 palavras), quebrando depois de pontuação
chunks, cur = [], []
for k, (txt, _, _) in enumerate(words):
    cur.append(k)
    if len(cur) == MAX_WORDS or txt[-1] in ".,:?!":
        chunks.append(cur)
        cur = []
if cur:
    chunks.append(cur)

cap_html, cap_js, box_sfx = [], [], []
for g, ids in enumerate(chunks):
    s0 = words[ids[0]][1] - 0.06
    nxt = words[chunks[g + 1][0]][1] - 0.06 if g + 1 < len(chunks) else DURATION
    e0 = min(words[ids[-1]][2] + 0.5, nxt - 0.02)
    parts = []
    for k in ids:
        t = html.escape(words[k][0].rstrip(".,:"))
        parts.append(f"<mark>{t}</mark>" if _n(words[k][0]) in MARK else t)
    cap_html.append(f'      <div id="cap{g}" class="clip cap" data-start="{s0:.3f}" data-duration="{e0 - s0:.3f}" '
                    f'data-track-index="5" data-track-kind="captions"><div class="box"><span class="t">{" ".join(parts)}</span></div></div>')
    cap_js.append(f'      tl.fromTo("#cap{g} .t", {{ opacity: 0, scale: 0.88, y: 16 }}, '
                  f'{{ opacity: 1, scale: 1, y: 0, duration: 0.18, ease: "back.out(2)" }}, {s0:.3f});')
    box_sfx.append(f'      <audio id="sx_b{g}" class="clip" src="assets/audio/sfx/click-soft.mp3" data-start="{s0:.3f}" '
                   f'data-duration="0.37" data-track-index="{14 + g % 20}" data-volume="0.12"></audio>')

cut = CUTS  # 0 o seu primeiro, 1 são, 2 e você ainda, 3 que depois, 4 olha, 5 pão, 6 carne, 7 queijo, 8 funciona, 9 clica
n1 = start("cinco") - 0.2
n2 = start("cinquenta") - 0.2
BLOCKS = {
    "tag": (0.15, cut[0] - 0.1),
    "n1": (n1, cut[2] - 0.15),
    "n2": (n2, cut[4] - 0.1),
    "cta": (cut[9], DURATION),
}

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
for name, (s, out) in BLOCKS.items():
    dur = (DURATION - s) if name == "cta" else (out + 0.32 - s)
    page = (page.replace(f"__{name}_s__", f"{s:.3f}").replace(f"__{name}_d__", f"{dur:.3f}")
            .replace(f"__{name}_out__", f"{out:.3f}"))
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
page = (page.replace("<!--CAPTIONS-->", "\n".join(cap_html)).replace("//CAPTION_TWEENS", "\n".join(cap_js))
        .replace("<!--BOX_SFX-->", "\n".join(box_sfx)).replace("__APP_ICON__", APP_ICON)
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__TAG_S__", f"{BLOCKS['tag'][0]:.3f}").replace("__N1_S__", f"{n1:.3f}").replace("__N2_S__", f"{n2:.3f}")
        .replace("__T_PRESS__", f"{start('clica') + 0.46:.3f}")  # mesmo instante do toque no botão (btnAt + 0.46)
        .replace("main_template", "main"))


def _word(m):
    kind, w, after, off = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
    t = start(w, after) if kind == "S" else end(w, after)
    return f"{t + off:.3f}"


page = re.sub(r"\{\{([SE]):([^:}]+):([\d.]+):(-?[\d.]+)\}\}", _word, page)
assert "{{" not in page and "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", len(chunks), "caixas |", {k: (round(a, 2), round(b, 2)) for k, (a, b) in BLOCKS.items()})
