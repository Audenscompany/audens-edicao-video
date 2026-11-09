"""Gera o index.html do anúncio UGC do Betão Burguer em formato de story do Instagram.

Um criador mostra o lugar num story: barras de progresso no topo e figurinhas nativas do app no lugar de legenda
(localização, "aberto desde 1997", slider de vontade, etiquetas, enquete tocada, texto máquina de escrever),
fechando no card do Instagram (biblioteca 01).
Uso: python build_overlay.py
"""
import html
import os
import wave

from build_base import CUTS
from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
E = 0.04  # a figurinha entra um pouco antes da palavra

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()

# cortes: 0 que, 1 o (Betão), 2 o (hambúrguer), 3 e (bacon), 4 lançaram, 5 com (queijo), 6 abre, 7 das, 8 combo, 9 deixei
c = CUTS
t_cta = start("link") - 0.1
# cada story é um trecho da fala; a barra dele enche no tempo do trecho
STORIES = [0.0, c[1], c[4], c[6], c[8], c[9], DURATION]


def letras(txt):
    """Cada letra num <span> para a máquina de escrever acender uma por uma."""
    return "".join(f"<span>{'&nbsp;' if ch == ' ' else html.escape(ch)}</span>" for ch in txt)


T = {
    "G1_D": c[0] - 0.15 + 0.2, "G2_S": c[0], "G2_D": c[1] - 0.15 - c[0] + 0.2,
    "G3_S": c[1], "G3_D": c[2] - 0.1 - c[1] + 0.2,
    "G4_S": c[2], "G4_D": c[4] - 0.15 - c[2] + 0.2,
    "G5_S": c[4], "G5_D": c[6] - 0.15 - c[4] + 0.2,
    "G6_S": c[6], "G6_D": c[8] - 0.15 - c[6] + 0.2,
    "G7_S": c[8], "G7_D": t_cta - 0.15 - c[8] + 0.2,
    "CTA_S": t_cta, "CTA_IG": t_cta + 0.15, "CTA_D": DURATION - t_cta,
}
TEXTO = {"TW1": "achei um lugar em Rio Preto", "TW2": "ter a dom", "TW3": "19h às 00h"}

js, sfx = [], []
# 1 · gancho
js += [f'      pop(".loc", 0.20, -4);', f'      type("#g1 .tw p", {start("achei") - E:.3f});', f'      out("#g1 .loc, #g1 .tw", {c[0] - 0.15:.3f});']
sfx += [("pop.mp3", 0.20, 0.3, 0.3), ("typing.mp3", start("achei") - E, 1.1, 0.22)]
# 2 · aberto desde 1997
t2 = start("há") - E
js += [f'      pop(".since", {t2:.3f}, 3);', f'      out(".since", {c[1] - 0.15:.3f});']
sfx += [("pop.mp3", t2, 0.3, 0.3)]
# 3 · olha isso: slider de vontade enche até quase o fim
t3, t_olha = c[1] + 0.05, start("olha") - 0.2  # aparece com o lanche de perto e enche no "olha isso"
js += [f'      pop(".slider", {t3:.3f}, -2);',
       f'      tl.to(".slider .fill", {{ scaleX: 0.92, duration: 0.7, ease: "power2.out" }}, {t_olha:.3f});',
       f'      tl.fromTo(".slider .knob", {{ x: 0 }}, {{ x: 618, duration: 0.7, ease: "power2.out", immediateRender: false }}, {t_olha:.3f});',
       f'      out(".slider", {c[2] - 0.1:.3f});']
sfx += [("pop.mp3", t3, 0.3, 0.3)]
# 4 · etiquetas, uma por palavra
for tid, palavra in (("#t1", "caseiro"), ("#t2", "cheddar"), ("#t3", "bacon")):
    t = start(palavra) - E
    js.append(f'      tl.fromTo("{tid}", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "power4.out", immediateRender: false }}, {t:.3f});')
    sfx.append(("pop.mp3", t, 0.3, 0.24))
js.append(f'      out("#g4 .tags", {c[4] - 0.15:.3f});')
# 5 · enquete: aparece no nome do lanche e o dedo toca "ainda não" no "empanado"
t5, t_tap = start("fora") - 0.1, start("empanado") - 0.2
js += [f'      pop(".poll", {t5:.3f});',
       f'      tl.fromTo(".tap", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "power2.out", immediateRender: false }}, {t_tap:.3f});',
       f'      tl.to(".tap", {{ opacity: 0, scale: 0.7, duration: 0.25, ease: "power2.in" }}, {t_tap + 0.28:.3f});',
       f'      tl.to("#opB .hi", {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, {t_tap + 0.15:.3f});',
       f'      tl.to("#opB .ck", {{ scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, {t_tap + 0.2:.3f});',
       f'      out(".poll", {c[6] - 0.15:.3f});']
sfx += [("pop.mp3", t5, 0.3, 0.3), ("click-soft.mp3", t_tap + 0.1, 0.37, 0.35)]
# 6 · horário na máquina de escrever
for k, (palavra, depois) in enumerate((("terça", 0.0), ("sete", 0.0)), start=2):
    t = start(palavra) - E + depois
    js.append(f'      type("#g6 .tw p:nth-child({k - 1})", {t:.3f});')
    sfx.append(("typing.mp3", t, 0.6, 0.2))
js.append(f'      out("#g6 .tw", {c[8] - 0.15:.3f});')
# 7 · Combo Betão: o cartão entra no nome do combo e a faixa vermelha no "Coca"
t7, t_coca = start("combo") - E, start("coca") - E
js += [f'      pop(".combo", {t7:.3f}, -3);',
       f'      tl.fromTo(".combo em", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "power4.out", immediateRender: false }}, {t_coca:.3f});',
       f'      out(".combo", {t_cta - 0.15:.3f});']
sfx += [("pop.mp3", t7, 0.3, 0.3), ("pop.mp3", t_coca, 0.3, 0.26)]

# barras: as anteriores ficam cheias, a atual enche no tempo do story
bars_html = "".join("<i><b></b></i>" for _ in STORIES[:-1])
bars_js = ['      gsap.set("#bars b", { scaleX: 0 });']
for k, (a, b) in enumerate(zip(STORIES, STORIES[1:])):
    bars_js.append(f'      tl.fromTo("#bars i:nth-child({k + 1}) b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {b - a:.3f}, ease: "none", immediateRender: false }}, {a:.3f});')

sfx.append(("whoosh-short.mp3", T["CTA_IG"] - 0.05, 0.5, 0.16))
sfx_html = [f'      <audio id="sx{i}" class="clip" src="assets/audio/sfx/{f}" data-start="{t:.3f}" data-duration="{d}" '
            f'data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(sfx)]

page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
page = (page.replace("<!--SFX-->", "\n".join(sfx_html)).replace("//TWEENS", "\n".join(js))
        .replace("<!--BARS-->", bars_html).replace("//BARS_JS", "\n".join(bars_js))
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}").replace("__TAP_Y__", "700"))
for k, v in TEXTO.items():
    page = page.replace(f"__{k}__", letras(v))
for k in sorted(T, key=len, reverse=True):
    page = page.replace(f"__{k}__", f"{T[k]:.3f}")
page = page.replace("main_template", "main")
assert "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado | duração", DURATION, "| voz", round(vo_dur, 2), "s | stories", [round(s, 2) for s in STORIES])
