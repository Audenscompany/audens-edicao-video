"""Santo Burger Atibaia (SP), peça 4: estilo 11 "TikTok nativo" para quem nunca pediu. Oferta real do cardápio (21/11/2026):
10% OFF no primeiro pedido com o cupom PRIMEIROPEDIDO (não vale para produtos promocionais). A oferta aparece só na
notificação do celular (bib. 03), selo "PRA QUEM NUNCA PEDIU" (bib. 04), legenda em caixa branca com marca-texto, card do
Instagram (bib. 01). Voz ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], 1 geração com guarda "Valeu" cortada,
colada em 1 passada. Takes em ../santo-atibaia/takes; vídeo entra como gravado (sem zoom, cortes_zoom.montar_base).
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


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte)
SHOTS = [
    ("T03", 6.0, 0),      # "Nunca pediu na Santo Burger?": torre de burgers na espátula, fumaça · selo
    ("G10", 0.5, 5),      # "Então presta atenção": burgers crus na grelha, labareda
    ("K05", 0.5, 8),      # "no seu primeiro pedido": grelha com fumaça
    ("G29", 1.5, 14),     # "você ganha dez por cento de desconto": marcas da grelha · notificação
    ("M38", 0.5, 19),     # "É só usar o cupom primeiro pedido": bacon sobre o cheddar
    ("B07", 9.3, 26),     # "na hora de finalizar": fecha a embalagem
    ("T04", 3.0, 30),     # "Burger de cento e sessenta gramas na grelha": torre de seis burgers
    ("Q14", 1.5, 38),     # "queijo derretendo": queijo nos burgers
    ("B23", 7.5, 41),     # "e a batata coberta de cheddar": cheddar caindo na batata
    ("B24", 2.0, 46),     # "com farofa de bacon": farofa por cima
    ("D16", 7.0, 50),     # "Escolhe o seu e pede pelo link!": casal comendo + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]
END = round(VOZ + 2.2, 2)

if len(sys.argv) > 1 and sys.argv[1] == "base":
    montar_base(SHOTS, CUTS, END, TAKES, os.path.join(HERE, "assets", "footage"))

# legenda em caixa branca: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "nunca pediu na <mark>Santo Burger</mark>?"), (5, "então presta atenção"), (8, "no seu <mark>primeiro pedido</mark>"),
       (12, "você ganha"), (14, "<mark>10% de desconto</mark>"), (19, "é só usar o cupom"), (24, "<mark>PRIMEIROPEDIDO</mark>"),
       (26, "na hora de finalizar"), (30, "burger de <mark>160 g</mark> na grelha"), (38, "<mark>queijo</mark> derretendo"),
       (41, "e a batata coberta"), (44, "de <mark>cheddar</mark>"), (46, "com farofa de bacon"), (50, "escolhe o seu"),
       (53, "e <mark>pede pelo link!</mark>")]
legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

N_IN, N_OUT = w(14) - 0.25, w(30) - 0.12     # notificação com a oferta e o cupom (o único lugar onde a oferta aparece)
G_IN, G_OUT = 0.12, CUTS[1] - 0.1             # selo do gancho
IG = w(53)

CORPO = "\n".join(
    [f'        <div class="cap" id="{a}"><div class="box"><span class="t">{t}</span></div></div>' for a, t, _, _ in legs]
    + ['        <div class="bib-gancho-row"><div class="bib-gancho">PRA QUEM NUNCA PEDIU</div></div>',
       '        <div class="bib-notif"><div class="bib-notif-app"><img src="assets/img/perfil.jpg" alt="" /></div><div style="flex:1">'
       '<div class="bib-notif-hd"><span>SANTO BURGER</span><span>agora</span></div>'
       '<div class="bib-notif-tt"><b>10% OFF</b> no 1º pedido</div>'
       '<div class="bib-notif-tx">cupom PRIMEIROPEDIDO · exceto promoções</div></div></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      .cap { position: absolute; inset: 0; z-index: 4; opacity: 0; pointer-events: none; }
      .cap .box { position: absolute; left: 0; width: 1080px; top: 1250px; display: flex; justify-content: center; }
      .cap .box span.t { display: inline-block; max-width: 980px; text-align: center; background: #fff; color: #111; white-space: nowrap;
                         font-family: "Inter", sans-serif; font-weight: 700; font-size: 54px; line-height: 1.22; padding: 16px 30px 18px;
                         border-radius: 22px; box-shadow: 0 10px 30px rgba(0,0,0,.25); }
      .cap mark { background: linear-gradient(180deg, transparent 52%, #ffe45c 52%, #ffe45c 92%, transparent 92%); color: inherit; padding: 0 4px; }
      .bib-gancho-row { position: absolute; left: 0; width: 1080px; top: 200px; display: flex; justify-content: center; z-index: 5; }
      .bib-gancho { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 46px; letter-spacing: 0.02em; color: #111; opacity: 0;
                    background: #ffe45c; padding: 14px 30px; border-radius: 16px; transform: rotate(-2deg); box-shadow: 0 10px 30px rgba(0,0,0,.3); }
      .bib-notif { position: absolute; left: 50px; width: 980px; top: 110px; display: flex; gap: 24px; align-items: center; z-index: 5; opacity: 0;
                   background: rgba(250,250,250,.97); border-radius: 40px; padding: 26px 30px; box-shadow: 0 18px 50px rgba(0,0,0,.35); box-sizing: border-box; }
      .bib-notif-app { flex: none; width: 104px; height: 104px; border-radius: 26px; overflow: hidden; background: #111; }
      .bib-notif-app img { width: 104px; height: 104px; display: block; }
      .bib-notif-hd { display: flex; justify-content: space-between; font-family: "Inter", sans-serif; font-weight: 600; font-size: 30px; color: #6b6b6b; }
      .bib-notif-tt { font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #111; margin-top: 4px; }
      .bib-notif-tt b { background: linear-gradient(180deg, transparent 50%, #ffe45c 50%, #ffe45c 92%, transparent 92%); padding: 0 4px; }
      .bib-notif-tx { font-family: "Inter", sans-serif; font-weight: 500; font-size: 34px; color: #333; margin-top: 2px; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js = []
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
js += [
    f'tl.fromTo(".bib-gancho", {{ scale: 0.4, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: -2, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }}, {G_IN:.3f});',
    f'tl.to(".bib-gancho", {{ opacity: 0, y: -20, duration: 0.16, ease: "power2.in" }}, {G_OUT:.3f});',
    f'tl.fromTo(".bib-notif", {{ y: -320, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, {N_IN:.3f});',
    f'tl.to(".bib-notif", {{ y: -320, opacity: 0, duration: 0.3, ease: "power3.in" }}, {N_OUT:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
]
JS = "\n      ".join(js)

SFX = [("pop.mp3", G_IN, 0.26), ("notification.mp3", N_IN, 0.34), ("click-soft.mp3", IG, 0.24)]
SFX += [("click-soft.mp3", t0, 0.12) for _, _, t0, _ in legs[:-1]]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.9" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: normal; }}\n      ' for n, a, wt in [
    ("Inter", "Inter-Medium.ttf", 500), ("Inter", "Inter-SemiBold.ttf", 600), ("Inter", "Inter-Bold.ttf", 700),
    ("Inter", "Inter-ExtraBold.ttf", 800), ("Montserrat", "Montserrat-Black.ttf", 900)])

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {FONTES}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
{CORPO}
        {AUD}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {JS}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(c, 2) for c in CUTS])
