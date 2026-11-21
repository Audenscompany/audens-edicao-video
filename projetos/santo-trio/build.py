"""Santo Burger Atibaia (SP), peça 3: estilo 05 Editorial serifado, Santo Trio para o FIM DE SEMANA, preço cheio R$ 75
(pedido do Arthur em 21/11/2026: a promoção de R$ 59,90 vale só de segunda a quinta; este anúncio roda no fim de semana).
Um preço só, dito uma vez. Voz ElevenLabs Malu (fhtZMBwha5du5OxuvexO), eleven_v3, 1 geração com guarda "[pause] Beijo!"
cortada no silêncio, colada em 1 passada. Takes e fotos em ../santo-atibaia/takes. Vídeo entra como gravado (sem zoom);
só foto tem avanço suave a 4x (biblioteca 10, cortes_zoom.montar_base). Fecha com dias + horário + card do Instagram.
Uso: python build.py [base]"""
import json
import os
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
sys.path.insert(0, os.path.join(HERE, "..", "biblioteca", "10_edicao_fome"))
from cortes_zoom import montar_base

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
END = round(VOZ + 2.3, 2)   # segura o card do Instagram depois da última palavra


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom ini, zoom fim só para foto)
SHOTS = [
    ("D16", 1.0, 0),                  # "Fim de semana chegou": casal à mesa com os burgers
    ("F21", 0, 5, 1.0, 1.06),         # "e a fome é de três": os três burgers do Trio nas mãos (F01 escondia o de cima atrás do texto)
    ("F27", 0, 10, 1.06, 1.0),        # "O Santo Trio vem com o Salada": Salada na mão
    ("F15", 0, 17, 1.0, 1.06),        # "o de anéis de cebola": anel de cebola e barbecue
    ("F04", 0, 22, 1.06, 1.0),        # "e o Bacon": burger com bacon e cheddar
    ("M38", 5.5, 27),                 # "(todos no) pão brioche selado na manteiga": fecha o pão brioche
    ("D16", 6.5, 32),                 # "Pra dividir com a galera": os dois comendo
    ("E22", 5.6, 37),                 # "ou não.": rapaz sozinho mordendo
    ("F59", 0, 39, 1.0, 1.06),        # "São três burgers por setenta e cinco reais": Trio nas mãos · preço
    ("P30", 8.0, 47),                 # "Santo Burger, só delivery aqui em Atibaia": caixa de delivery
    ("F44", 0, 54, 1.06, 1.0),        # "sexta, sábado e domingo a partir das seis": Bacon com batata (F30 é horizontal: o recorte pegava um lanche só)
    ("D16", 9.0, 62),                 # "Pede pelo link!": casal comendo + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]

if len(sys.argv) > 1 and sys.argv[1] == "base":
    montar_base(SHOTS, CUTS, END, TAKES, os.path.join(HERE, "assets", "footage"))

# Blocos: (id, entra, sai, [(classe, texto, tamanho px, entra)]). Classes: lab (rótulo), big (Playfair), it (itálico), sub.
# "y" no fim da classe = amarelo.
L = [
    ("b0", 0.10, w(10) - 0.12, [("lab", "fim de semana", 34, 0.10), ("big", "a fome", 190, w(6)), ("it", "é de três.", 170, w(8))]),
    ("b1", w(10), w(25) - 0.12, [("lab", "santo trio", 34, w(11)), ("big", "Salada", 150, w(16)), ("big", "Onion", 150, w(19)), ("big", "Bacon", 150, w(24))]),
    ("b2", w(25), w(32) - 0.12, [("lab", "todos no", 34, w(25)), ("it", "brioche", 200, w(28)), ("sub", "selado na manteiga", 46, w(29))]),
    ("b3", w(32), w(39) - 0.12, [("lab", "pra dividir", 34, w(32)), ("it", "com a galera", 150, w(35)), ("sub", "ou não", 52, w(37))]),
    ("b4", w(39), w(47) - 0.12, [("lab", "3 burgers por", 34, w(40)), ("bigy", "R$ 75", 260, w(43)), ("sub", "Salada · Onion · Bacon", 46, w(45))]),
    ("b5", w(47), w(54) - 0.12, [("lab", "só delivery · atibaia", 34, w(49)), ("big", "Santo", 190, w(47)), ("it", "Burger", 180, w(48))]),
    ("b6", w(54), END, [("lab", "sexta, sábado e domingo", 34, w(54)), ("it", "a partir das", 130, w(58)), ("bigy", "18h", 260, w(61))]),
]
IG_IN = w(62) + 0.25
SFX = []   # (arquivo, tempo, volume)
for bid, t0, _, parts in L:
    for cls, _, _, at in parts:
        if cls.startswith("big"):
            SFX.append(("pop.mp3", at, 0.22))
        elif cls == "it":
            SFX.append(("whoosh-short.mp3", max(at - 0.08, 0), 0.16))
SFX.append(("click-soft.mp3", IG_IN + 0.05, 0.3))

blocos = []
for bid, t0, t1, parts in L:
    linhas = "".join(f'<div class="{c}" style="font-size:{px}px">{t}</div>' for c, t, px, _ in parts)
    blocos.append(f'      <div class="lock" id="{bid}"><div class="scrim"></div><div class="inner">{linhas}</div></div>')

js = []
for bid, t0, t1, parts in L:
    js.append(f'tl.fromTo("#{bid} .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }}, {max(t0, 0):.3f});')
    for k, (c, _, _, at) in enumerate(parts):
        sel = f"#{bid} .inner > :nth-child({k + 1})"
        if c.startswith("big"):
            js.append(f'tl.fromTo("{sel}", {{ scale: 1.3, opacity: 0, filter: "blur(16px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.36, ease: "expo.out", immediateRender: false }}, {at:.3f});')
        elif c == "it":
            js.append(f'tl.fromTo("{sel}", {{ y: 50, opacity: 0, filter: "blur(12px)" }}, {{ y: 0, opacity: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {at:.3f});')
        else:
            js.append(f'tl.fromTo("{sel}", {{ y: 10, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: "power3.out", immediateRender: false }}, {at:.3f});')
    if t1 < END:
        js.append(f'tl.to("#{bid} .inner", {{ opacity: 0, y: -18, filter: "blur(8px)", duration: 0.16, ease: "power3.in" }}, {t1:.3f});')
        js.append(f'tl.to("#{bid} .scrim", {{ opacity: 0, duration: 0.16 }}, {t1:.3f});')
js += [
    f'tl.to("#somB", {{ opacity: 1, duration: 0.4 }}, {IG_IN - 0.2:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
]
audios = [f'      <audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for k, (arq, t, vol) in enumerate(SFX):
    audios.append(f'      <audio id="sx{k}" class="clip" src="assets/audio/sfx/{arq}" data-start="{t:.3f}" data-duration="0.6" data-track-index="{11 + k}" data-volume="{vol}"></audio>')

fontes = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {s}; }}\n      ' for n, a, wt, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-SemiBold.ttf", 600, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Playfair Black", "PlayfairDisplay-Black.ttf", 900, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {fontes}
      :root {{ --ink: #120d0a; --white: #fff; --cream: #f6ead2; --yellow: #f7c23a; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .lock {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 20; pointer-events: none; }}
      .scrim {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1000px; opacity: 0;
               background: linear-gradient(180deg, rgba(18,13,10,.76) 0%, rgba(18,13,10,.42) 58%, rgba(18,13,10,0) 100%); }}
      .inner {{ position: absolute; left: 0; top: 160px; width: 1080px; display: flex; flex-direction: column; align-items: center; }}
      .inner > * {{ opacity: 0; }}
      .lab {{ font-family: "Inter", sans-serif; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: var(--cream);
             text-shadow: 0 2px 12px rgba(0,0,0,.6); margin-bottom: 6px; }}
      .big, .bigy {{ font-family: "Playfair Black", serif; font-weight: 900; line-height: 0.92; letter-spacing: -0.02em; color: var(--white);
              text-shadow: 0 8px 40px rgba(0,0,0,.45); white-space: nowrap; font-variant-numeric: lining-nums; font-feature-settings: "lnum" 1; }}
      .bigy {{ color: var(--yellow); text-shadow: 0 0 36px rgba(0,0,0,.55), 0 8px 30px rgba(0,0,0,.5); }}
      .it {{ font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; line-height: 0.9; color: var(--cream);
            text-shadow: 0 4px 24px rgba(0,0,0,.55); white-space: nowrap; }}
      .big + .it, .bigy + .it {{ margin-top: -0.05em; }}
      .it + .big, .it + .bigy {{ margin-top: -0.04em; }}
      .sub {{ font-family: "Inter", sans-serif; font-weight: 600; color: var(--white); margin-top: 14px;
             text-shadow: 0 2px 6px rgba(0,0,0,.8), 0 0 20px rgba(0,0,0,.6); }}
      #somB {{ position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 18; opacity: 0;
               background: linear-gradient(0deg, rgba(12,9,7,.8) 20%, rgba(12,9,7,0)); }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 22; }}
      .bib-ig {{ display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }}
      .bib-ig-ring {{ width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }}
      .bib-ig-ring img {{ display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }}
      .bib-ig-handle {{ font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }}
      .bib-ig-sub {{ font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
{chr(10).join(audios)}
      <div id="somB"></div>
{chr(10).join(blocos)}
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      gsap.set(".big, .bigy, .it", {{ transformOrigin: "50% 60%" }});
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(c, 2) for c in CUTS])
