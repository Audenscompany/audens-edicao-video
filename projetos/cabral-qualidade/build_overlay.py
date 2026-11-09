"""Gera o index.html do anúncio Cabral Villa Gourmet, versão "ficha de qualidade".

Cada diferencial falado vira um item numerado da ficha (rótulo mono + Playfair Black + Instrument Serif itálico),
uma faixa no topo acende uma marca por item, e o vídeo fecha no card do Instagram (biblioteca 01).
Uso: python build_overlay.py
"""
import os
import wave

from build_base import CUTS
from tempos import END, VO_START, WORDS, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
CK = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#120d08" stroke-width="3.4" '
      'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
E = 0.04  # o texto entra um pouco antes da palavra

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()

# cortes: 0 toda, 1 depois, 2 requeijão, 3 a (lombo canadense), 4 e (manjericão), 5 queijo puxando, 6 carnes, 7 lá, 8 pede
c = CUTS
t_lá = start("lá")
t_23 = next(x["s"] for x in WORDS if x["w"].strip(".,") in ("23", "vinte")) + VO_START
t_cta = start("link") - 0.1
T = {
    "HOOK_IT": 0.12, "HOOK_TTL": start("capricho") - E, "HOOK_MONO": start("capricho") + 0.4, "HOOK_OUT": c[0] - 0.2,
    "FICHA_S": c[0], "FICHA_OUT": t_lá - 0.2,
    "LOC_S": t_lá - E, "LOC_OUT": start("pede") - 0.2,
    "CTA_S": t_cta, "CTA_IG": t_cta + 0.15,
}
# (id, entra, sai, [(seletor da linha, instante)], [(chip, instante)])
CARDS = [
    ("#s1", c[0], c[1] - 0.18, [(".ttl", c[0] + 0.05), (".it", start("artesanal") - E)], []),
    ("#s2", c[1], start("copa") - 0.26, [(".ttl", start("recheio") - E), (".it", start("verdade") - E)], []),
    ("#s3", start("copa") - 0.08, c[3] - 0.18, [(".ttl", start("camadas") - E), (".it", start("generosas") - E)],
     [("#c3a", start("requeijão") - E), ("#c3b", start("molho", start("cremoso")) - E)]),
    ("#s4", c[3], c[5] - 0.18, [(".ttl", start("geleia") - E), (".it", start("amora") - E)],
     [("#c4a", start("manjericão") - E)]),
    ("#s5", c[5], c[6] - 0.18, [(".it", c[5] + 0.05), (".ttl", c[5] + 0.22)], []),  # plano curto: as duas linhas entram juntas
    ("#s6", c[6], t_lá - 0.2, [(".ttl", start("carnes") - E), (".it", start("selecionadas") - E)], []),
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
cards_js.append(f'      tl.fromTo("#s6 .big", {{ opacity: 0, y: 40, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, '
                f'ease: "back.out(1.7)", immediateRender: false }}, {t_23 - E:.3f});')

# som: clique suave em cada item e chip, whoosh na abertura e no card final
sfx = [("whoosh-short.mp3", T["HOOK_TTL"] - 0.05, 0.5, 0.18)]
sfx += [("click-soft.mp3", t_in, 0.37, 0.26) for _, t_in, *_ in CARDS]
sfx += [("click-soft.mp3", t, 0.37, 0.2) for *_, chips in CARDS for _, t in chips]
sfx += [("pop.mp3", t_23 - E, 0.3, 0.16), ("click-soft.mp3", T["LOC_S"], 0.37, 0.22), ("whoosh-short.mp3", T["CTA_IG"] - 0.05, 0.5, 0.16)]
sfx_html = [f'      <audio id="sx{i}" class="clip" src="assets/audio/sfx/{f}" data-start="{t:.3f}" data-duration="{d}" '
            f'data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(sfx)]

T.update({"HOOK_D": T["HOOK_OUT"] + 0.25, "FICHA_D": T["FICHA_OUT"] + 0.25 - T["FICHA_S"],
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
print("index.html gerado | duração", DURATION, "| voz", round(vo_dur, 2), "s | CTA", round(t_cta, 2), "| 23 em", round(t_23, 2))
