"""Gera o index.html do anúncio Perto do Fogo a partir do template e dos tempos da narração.

Legenda base em Inter branca, palavra por palavra; palavras de sensação em serifa itálica creme.
A abertura, o nome da casa, a busca e o CTA têm grafismos próprios no lugar da legenda.
Uso: python build_overlay.py
"""
import html
import json
import os
import re

from tempos import END, warp

HERE = os.path.dirname(os.path.abspath(__file__))
VO_START = 0.30
DURATION = round(END, 3)
CTA_START = round(warp(15.0), 3)

# palavras com legenda (texto exibido); os tempos vêm de narracao_palavras.json (encaixar_narracao.py)
CAPTION_TEXT = ["O", "hambúrguer", "é", "feito", "direto", "no", "fogo,", "na", "brasa.", "Olha", "esse,", "duas", "carnes,",
                "cheddar", "derretendo", "e", "bacon", "crocante.", "Fala", "sério,"]
ALL = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def _n(w):
    return w.strip().strip(".,:;!?").lower()


def find(word, after=0.0):
    """Primeira ocorrência da palavra depois de um instante."""
    return next(x for x in ALL if _n(x["w"]) == _n(word) and x["s"] >= after)


_first = next(i for i, x in enumerate(ALL) if _n(x["w"]) == "o" and x["s"] > 5)


def align():
    """Casa cada palavra da legenda com a transcrição; junta 2 palavras quando a transcrição dividiu uma
    (ex.: "cheddar" transcrito como "cheias da")."""
    out, j = [], _first
    for k, txt in enumerate(CAPTION_TEXT):
        x = ALL[j]
        nxt = CAPTION_TEXT[k + 1] if k + 1 < len(CAPTION_TEXT) else None
        if _n(txt) != _n(x["w"]) and nxt and j + 2 < len(ALL) and _n(ALL[j + 2]["w"]) == _n(nxt):
            out.append((txt, x["s"], ALL[j + 1]["e"]))
            j += 2
            continue
        if _n(txt) != _n(x["w"]):
            print(f"aviso: legenda '{txt}' alinhada com '{x['w']}'")
        out.append((txt, x["s"], x["e"]))
        j += 1
    return out


WORDS = align()
GROUPS = [(0, 4), (4, 7), (7, 9), (9, 11), (11, 13), (13, 15), (15, 18), (18, 20)]
ITALIC = {"fogo,", "brasa.", "derretendo", "crocante.", "sério,"}
QUERY = "hamburgueria em ponta grossa"
QUERY_START, QUERY_END = warp(5.05), warp(6.00)


def t(sec):
    return sec + VO_START


def window(g):
    a, b = GROUPS[g]
    start = t(WORDS[a][1]) - 0.08
    end = t(WORDS[b - 1][2]) + 0.25
    if g + 1 < len(GROUPS):
        end = min(end, t(WORDS[GROUPS[g + 1][0]][1]) - 0.1)
    return start, min(end, CTA_START)


def captions_html():
    out = []
    for g, (a, b) in enumerate(GROUPS):
        start, end = window(g)
        spans = " ".join(f'<span class="cw{" it" if WORDS[i][0] in ITALIC else ""}" id="w{i}">{html.escape(WORDS[i][0])}</span>'
                         for i in range(a, b))
        out.append(f'      <div id="cap{g}" class="clip cap" data-start="{start:.3f}" data-duration="{end - start:.3f}" '
                   f'data-track-index="5" data-track-kind="captions"><p>{spans}</p></div>')
    return "\n".join(out)


def captions_js():
    lines = []
    for g, (a, b) in enumerate(GROUPS):
        _, end = window(g)
        for i in range(a, b):
            if WORDS[i][0] in ITALIC:
                lines.append(f'      tl.fromTo("#w{i}", {{ opacity: 0, scale: 0.4, y: 20 }}, '
                             f'{{ opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(2.4)" }}, {t(WORDS[i][1]) - 0.04:.3f});')
            else:
                lines.append(f'      tl.fromTo("#w{i}", {{ opacity: 0, y: 12, filter: "blur(4px)" }}, '
                             f'{{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.14, ease: "power3.out" }}, {t(WORDS[i][1]) - 0.03:.3f});')
        lines.append(f'      tl.to("#cap{g} p", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {end - 0.1:.3f});')
    return "\n".join(lines)


def query_parts():
    spans = "".join(f'<span class="ch" id="q{k}">{html.escape(c) if c != " " else "&nbsp;"}</span>' for k, c in enumerate(QUERY))
    step = (QUERY_END - QUERY_START) / len(QUERY)
    tweens = "\n".join(f'      tl.set("#q{k}", {{ opacity: 1 }}, {QUERY_START + k * step:.3f});' for k in range(len(QUERY)))
    return spans, tweens


q_html, q_js = query_parts()
template = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
page = (template.replace("<!--CAPTIONS-->", captions_html()).replace("//CAPTION_TWEENS", captions_js())
        .replace("<!--QUERY-->", q_html).replace("//QUERY_TWEENS", q_js)
        .replace("__CTA_DUR__", f"{DURATION - CTA_START:.3f}").replace("__DURATION__", f"{DURATION}")
        .replace("main_template", "main"))
import wave
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as _w:
    _wav_dur = _w.getnframes() / _w.getframerate()
hook = [t(find(w)["s"]) - 0.02 for w in ("se", "você", "é", "de")]
brasa = t(find("brasa")["s"])
marks = {
    "__T_HOOK_A__": "[" + ", ".join(f"{v:.2f}" for v in hook) + "]",
    "__T_PONTA__": f"{t(find('ponta')['s']) - 0.02:.2f}",
    "__T_GROSSA__": f"{t(find('grossa')['s']) - 0.02:.2f}",
    "__T_PRESTA__": f"{t(find('presta')['s']) - 0.04:.2f}",
    "__T_EA__": f"{t(find('é', 2.5)['s']) - 0.04:.2f}",
    "__T_PERTO__": f"{t(find('perto')['s']) - 0.04:.2f}",
    "__T_BRASA_IN__": f"{brasa - 0.25:.2f}",
    "__T_BRASA_DUR__": f"{min(brasa + 0.5, warp(10.10)) - (brasa - 0.25):.2f}",
    "__T_BRASA_OUT__": f"{min(brasa + 0.5, warp(10.10)) - 0.16:.2f}",
    "__T_BRASA__": f"{brasa - 0.06:.2f}",
    "__T_BRASA_SFX__": f"{brasa - 0.02:.2f}",
    "__VO_DUR__": f"{_wav_dur:.3f}",
    "__T_DUAS__": f"{t(find('duas')['s']) - 0.04:.2f}",
    "__T_DUAS_T__": f"{t(find('duas')['s']) + 0.08:.2f}",
    "__T_DUAS_OUT__": f"{t(find('carnes')['e']) + 0.05:.2f}",
    "__T_DUAS_DUR__": f"{t(find('carnes')['e']) + 0.21 - (t(find('duas')['s']) - 0.04):.2f}",
    "__T_DUAS_SFX__": f"{t(find('duas')['s']) - 0.02:.2f}",
    "__T_DERR_SFX__": f"{t(find('derretendo')['s']) - 0.02:.2f}",
    "__T_CROC_SFX__": f"{t(find('crocante')['s']) - 0.02:.2f}",
    "__T_RISER__": f"{t(find('fala')['s']) - 2.30 + 0.25:.2f}",
    "__T_PRESS__": f"{warp(15.02) + 0.46:.3f}",  # mesmo instante do toque no botão (btnAt + 0.46 no template)
}
for k, v in marks.items():
    page = page.replace(k, v)
# tempos da edição original convertidos para a narração atual
page = re.sub(r"\{\{T:([\d.]+)\}\}", lambda m: f"{warp(float(m.group(1))):.3f}", page)
page = re.sub(r"\{\{D:([\d.]+):([\d.]+)\}\}", lambda m: f"{warp(float(m.group(1)) + float(m.group(2))) - warp(float(m.group(1))):.3f}", page)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", len(GROUPS), "legendas")
