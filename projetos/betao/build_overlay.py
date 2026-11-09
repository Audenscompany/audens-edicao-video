"""Gera o index.html do anúncio de diferenciais do Betão Burguer (ficha de qualidade, biblioteca 08, no vermelho do logo).

Cada diferencial falado vira um item numerado da ficha (rótulo mono + Playfair Black + Instrument Serif itálico),
uma faixa no topo acende uma marca por item, e o vídeo fecha no card do Instagram (biblioteca 01).
Uso: python build_overlay.py
"""
import os
import wave

from build_base import CUTS
from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
CK = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#120d08" stroke-width="3.4" '
      'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
E = 0.04  # o texto entra um pouco antes da palavra

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()

# cortes: 0 preto, 1 aqui, 2 tem, 3 maionese, 4 e (a novidade), 5 bacon (alface e tomate), 6 não, 7 pede
c = CUTS
t_não = start("não")
t_cta = start("link") - 0.1
T = {
    "FICHA_S": 0.10, "FICHA_OUT": t_não - 0.2,
    "LOC_S": t_não - E, "LOC_OUT": t_cta,
    "CTA_S": t_cta, "CTA_IG": t_cta + 0.15,
}
# (id, entra, sai, [(seletor da linha, instante)], [(chip, instante)])
CARDS = [
    ("#s1", 0.10, c[1] - 0.18, [(".ttl", 0.15), (".it", start("rio") - E)], []),       # abre o vídeo: "Desde 1997"
    ("#s2", c[1], c[2] - 0.18, [(".ttl", start("caseiro") - E), (".it", start("cheddar") - E)], []),
    ("#s3", c[2], c[4] - 0.18, [(".ttl", start("bacon") - E), (".it", start("crocante") - E)],
     [("#c3a", start("maionese") - E)]),
    ("#s4", c[4], t_não - 0.2, [(".ttl", start("fora") - E), (".it", start("curva") - E)],
     [("#c4a", start("queijo") - E), ("#c4b", start("bacon", start("empanado")) - E)]),
]

cards_js, ticks_js = [], []
for k, (cid, t_in, t_out, lines, chips) in enumerate(CARDS):
    cards_js.append(f'      cardIn("{cid}", {t_in:.3f});')
    for sel, t in lines:
        cards_js.append(f'      rise("{cid} {sel}", {t:.3f});')
    for sel, t in chips:
        cards_js.append(f'      chip("{sel}", {t:.3f});')
    cards_js.append(f'      out("{cid}", {t_out:.3f});')
    ticks_js.append(f'      tl.to("#ficha .ticks i:nth-child({k + 1}) b", {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, {t_in:.3f});')
    T[f"S{k + 1}_S"], T[f"S{k + 1}_D"] = t_in, t_out + 0.25 - t_in

# som: clique suave em cada item e chip, whoosh no card final
sfx = [("click-soft.mp3", t_in, 0.37, 0.26) for _, t_in, *_ in CARDS]
sfx += [("click-soft.mp3", t, 0.37, 0.2) for *_, chips in CARDS for _, t in chips]
sfx += [("click-soft.mp3", T["LOC_S"], 0.37, 0.22), ("whoosh-short.mp3", T["CTA_IG"] - 0.05, 0.5, 0.16)]
sfx_html = [f'      <audio id="sx{i}" class="clip" src="assets/audio/sfx/{f}" data-start="{t:.3f}" data-duration="{d}" '
            f'data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(sfx)]

T.update({"FICHA_D": T["FICHA_OUT"] + 0.25 - T["FICHA_S"],
          "LOC_D": T["LOC_OUT"] + 0.25 - T["LOC_S"], "CTA_D": DURATION - t_cta})
page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
page = (page.replace("<!--SFX-->", "\n".join(sfx_html)).replace("//CARDS", "\n".join(cards_js))
        .replace("//TICKS", "\n".join(ticks_js)).replace("__CK__", CK)
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}"))
for k in sorted(T, key=len, reverse=True):
    page = page.replace(f"__{k}__", f"{T[k]:.3f}")
page = page.replace("main_template", "main")
assert "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado | duração", DURATION, "| voz", round(vo_dur, 2), "s | CTA", round(t_cta, 2))
