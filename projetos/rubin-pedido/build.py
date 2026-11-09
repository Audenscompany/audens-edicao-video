"""Rubi'n Burguer · vídeo 2, ângulo "cada um quer uma coisa, cabe num pedido só" (skill de copy, B2C).
Só fotos noturnas do letreiro neon (pasta Fotos do Drive), nenhuma usada no vídeo 1. Cada item falado ganha uma
etiqueta com nome e preço do cardápio de 09/11/2026; no fim, o "pedido da casa" com o total e o card do Instagram.
Voz ElevenLabs Isabel (6hkkfs8V3kXPsN2SsF3W), eleven_v3, uma geração, falas coladas (comum/colar_junto.py).
Uso: python build.py"""
import json
import os
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def t(palavra, n=1):
    k = 0
    for w in W:
        if w["w"].strip(".,!?").lower() == palavra.lower():
            k += 1
            if k == n:
                return w["s"]
    raise KeyError(palavra)


def antes(palavra, n=1):
    """Início da palavra que vem n posições antes de `palavra` (para "E a porção", "com entrega")."""
    for k, w in enumerate(W):
        if w["w"].strip(".,!?").lower() == palavra.lower():
            return W[k - n]["s"]
    raise KeyError(palavra)


END = round(VOZ + 2.8, 2)

# (foto, zoom inicial, zoom final, foco x, foco y, instante do corte). Foco em fração da foto (0,5 = centro).
SHOTS = [
    ("f30", 1.00, 1.07, .50, .55, 0.0),                  # "Um quer hambúrguer": Rubi'n Cheddar
    ("f33", 1.00, 1.07, .45, .55, t("outro")),           # "outro quer cachorro-quente"
    ("f12", 1.00, 1.07, .50, .50, t("e")),               # "e a criança só quer milkshake": morango
    ("f8", 1.02, 1.10, .50, .55, t("Na")),               # "Na Rubin isso cabe num pedido só": letreiro
    ("f18", 1.00, 1.06, .50, .52, t("Tem")),             # "Tem o hambúrguer com duas carnes, bacon": Rubi'n Onion
    ("f18", 1.45, 1.52, .50, .44, t("anel")),            # "e anel de cebola empanado, por 27,99": anéis de perto
    ("f35", 1.00, 1.06, .50, .55, t("Cachorro", 2)),     # "Cachorro-quente com bacon e batata palha": Dog Bacon
    ("f35", 1.40, 1.48, .50, .52, t("dezesseis")),       # "16,99": bacon e batata palha de perto
    ("f14", 1.00, 1.07, .40, .52, t("Milkshake", 2)),    # "Milkshake a partir de 15,99"
    ("f17", 1.00, 1.07, .45, .58, antes("porção", 2)),  # "E a porção de anel de cebola pra dividir"
    ("f19", 1.00, 1.07, .50, .55, t("Abre")),            # "Abre todo dia às seis da tarde"
    ("f36", 1.00, 1.07, .55, .50, antes("entrega")),     # "com entrega em Padre Bernardo": letreiro DELIVERY
    ("f8", 1.10, 1.16, .50, .50, t("Clica")),            # "Clica no link e pede tudo de uma vez": fundo do pedido
]
S = [s[5] for s in SHOTS]

ITENS = [  # (id, nome, descrição, prefixo do preço, preço, palavra do preço)
    ("i1", "Rubi'n Onion", "2 carnes, bacon e anel de cebola", "", "27,99", ("vinte", 1)),
    ("i2", "Dog Bacon", "bacon, queijo e batata palha", "", "16,99", ("dezesseis", 1)),
    ("i3", "Milkshake", "300 ml · morango, Nutella, Ovomaltine", "a partir de", "15,99", ("quinze", 1)),
    ("i4", "Anéis de cebola", "porção P · 5 unidades", "a partir de", "11,90", ("anel", 2)),
]
INI_ITEM = [S[4], S[6], S[8], S[9]]
FIM_ITEM = [S[6], S[8], S[9], S[10]]

PIN = '<svg viewBox="0 0 24 24"><path fill="#e3261c" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2Z"/></svg>'
RELOGIO = '<svg viewBox="0 0 24 24" fill="none" stroke="#e3261c" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/></svg>'

CSS = """
      :root { --verm: #e3261c; --lar: #f28a1a; --tinta: #16110d; --papel: #fffaf2; }
      .foto { position: absolute; inset: 0; overflow: hidden; opacity: 0; }
      .foto img { position: absolute; left: 50%; top: 50%; height: 1920px; width: auto; min-width: 1080px; transform-origin: 50% 50%; }
      #sombra { position: absolute; left: 0; top: 0; width: 1080px; height: 900px; z-index: 2; opacity: 0;
                background: linear-gradient(180deg, rgba(10,7,5,.72) 0%, rgba(10,7,5,.38) 50%, rgba(10,7,5,0) 100%); }
      #fadeB { position: absolute; inset: 0; z-index: 2; opacity: 0; background: rgba(10,7,5,.62); }
      .mono { font-family: "Plex Mono", monospace; font-weight: 600; letter-spacing: .18em; text-transform: uppercase; }
      .anton { font-family: "Anton", sans-serif; text-transform: uppercase; line-height: 1.02; }

      #rot { position: absolute; left: 70px; top: 160px; z-index: 3; font-size: 30px; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.7); }
      .adesivo { position: absolute; left: 70px; z-index: 3; opacity: 0; display: flex; align-items: center; gap: 18px;
                 background: var(--papel); color: var(--tinta); padding: 14px 34px 18px 18px; border-radius: 22px; box-shadow: 0 16px 40px rgba(0,0,0,.45); }
      .adesivo i { font-style: normal; font-family: "Anton", sans-serif; font-size: 44px; width: 64px; height: 64px; border-radius: 50%;
                   background: var(--verm); color: #fff; display: flex; align-items: center; justify-content: center; }
      .adesivo b { font-family: "Anton", sans-serif; text-transform: uppercase; font-weight: 400; font-size: 76px; line-height: 1; }
      #a1 { top: 220px; rotate: -3deg; } #a2 { top: 340px; rotate: 2deg; } #a3 { top: 460px; rotate: -2deg; }

      #um { position: absolute; left: 70px; top: 170px; z-index: 3; }
      #um small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 54px; color: #fff; opacity: 0; text-shadow: 0 4px 18px rgba(0,0,0,.7); }
      #um .anton { font-size: 200px; color: #fff; opacity: 0; text-shadow: 0 8px 30px rgba(0,0,0,.55); }
      #um .anton u { position: relative; text-decoration: none; isolation: isolate; padding: 0 10px; }
      #um .anton u::before { content: ""; position: absolute; inset: 18% -4px 6% -4px; background: var(--verm); z-index: -1; transform: scaleX(var(--m, 0)); transform-origin: left center; }

      .etq { position: absolute; left: 60px; top: 160px; z-index: 3; opacity: 0; background: var(--papel); color: var(--tinta);
             border-radius: 30px; padding: 26px 40px 30px; box-shadow: 0 22px 60px rgba(0,0,0,.5); min-width: 560px; }
      .etq small { display: block; font-size: 24px; color: var(--verm); margin-bottom: 8px; }
      .etq .anton { font-size: 92px; }
      .etq .desc { font-family: "Inter", sans-serif; font-weight: 600; font-size: 34px; color: rgba(22,17,13,.78); margin-top: 6px; white-space: nowrap; }
      .etq .preco { display: flex; align-items: baseline; gap: 12px; margin-top: 14px; opacity: 0; }
      .etq .preco em { font-style: normal; font-family: "Inter", sans-serif; font-weight: 700; font-size: 30px; color: rgba(22,17,13,.7); }
      .etq .preco b { font-family: "Anton", sans-serif; font-weight: 400; font-size: 104px; line-height: 1; color: var(--verm); }
      .etq .preco b span { font-size: 52px; margin-right: 8px; }

      .pilula { position: absolute; left: 0; right: 0; top: 170px; display: flex; justify-content: center; z-index: 3; opacity: 0; }
      .pilula span { display: flex; align-items: center; gap: 16px; background: var(--papel); color: var(--tinta); font-family: "Inter", sans-serif; font-weight: 800;
                     font-size: 46px; padding: 18px 36px 18px 26px; border-radius: 999px; box-shadow: 0 16px 40px rgba(0,0,0,.45); white-space: nowrap; }
      .pilula svg { width: 46px; height: 46px; }

      #pedido { position: absolute; left: 110px; width: 860px; top: 230px; z-index: 3; opacity: 0; box-sizing: border-box; background: var(--papel); color: var(--tinta);
                border-radius: 34px; padding: 40px 50px 36px; box-shadow: 0 30px 80px rgba(0,0,0,.6); }
      #pedido .anton { font-size: 84px; }
      #pedido .sub { font-size: 24px; color: var(--verm); margin-top: 6px; }
      #pedido .tr { border-top: 3px dashed rgba(22,17,13,.3); margin: 26px 0; }
      #pedido .lin { display: flex; justify-content: space-between; align-items: baseline; font-family: "Inter", sans-serif; font-weight: 700; font-size: 40px; line-height: 1.7; opacity: 0; }
      #pedido .lin i { font-style: normal; color: var(--verm); margin-right: 14px; }
      #pedido .tot { display: flex; justify-content: space-between; align-items: baseline; opacity: 0; }
      #pedido .tot span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 44px; }
      #pedido .tot b { font-family: "Anton", sans-serif; font-weight: 400; font-size: 120px; color: var(--verm); line-height: 1; }
      #pedido .nota { font-family: "Inter", sans-serif; font-weight: 500; font-size: 24px; color: rgba(22,17,13,.6); margin-top: 10px; }

      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 3; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

fotos = "\n        ".join(f'<div class="foto" id="sh{i}"><img src="assets/img/fotos/{f}.jpg" alt="" /></div>' for i, (f, *_r) in enumerate(SHOTS))
etqs = "\n        ".join(
    f'<div class="etq" id="{i}"><small class="mono">No cardápio da Rubi\'n</small><div class="anton">{n}</div><div class="desc">{d}</div>'
    f'<div class="preco">{f"<em>{pre}</em>" if pre else ""}<b><span>R$</span>{p}</b></div></div>' for i, n, d, pre, p, _ in ITENS)
linhas = "\n          ".join(f'<div class="lin"><span><i>1x</i>{n}</span><span>R$ {p}</span></div>' for _, n, _, _, p, _ in ITENS)

CORPO = f"""
        {fotos}
        <div id="sombra"></div><div id="fadeB"></div>
        <div id="rot" class="mono">Cada um quer uma coisa</div>
        <div class="adesivo" id="a1"><i>1</i><b>Hambúrguer</b></div>
        <div class="adesivo" id="a2"><i>2</i><b>Cachorro-quente</b></div>
        <div class="adesivo" id="a3"><i>3</i><b>Milkshake</b></div>
        <div id="um"><small>Na Rubi'n, cabe em</small><div class="anton">1 <u>pedido</u> só</div></div>
        {etqs}
        <div class="pilula" id="p1"><span>{RELOGIO}Todo dia, a partir das 18h</span></div>
        <div class="pilula" id="p2"><span>{PIN}Entrega em Padre Bernardo</span></div>
        <div id="pedido">
          <div class="anton">Pedido da casa</div><div class="sub mono">Rubi'n Burguer · Padre Bernardo</div>
          <div class="tr"></div>
          {linhas}
          <div class="tr"></div>
          <div class="tot"><span>Total</span><b>R$ 72,87</b></div>
          <div class="nota">exemplo com os preços de 09/11/2026, sem a taxa de entrega</div>
        </div>
        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div><div><div class="bib-ig-handle">@rubinburguer</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
"""

js = []
for i, (f, z0, z1, fx, fy, a) in enumerate(SHOTS):
    b = END if i == len(SHOTS) - 1 else S[i + 1]
    # foco: desloca a imagem para que o ponto (fx, fy) fique no centro do quadro
    js.append(f'tl.set("#sh{i}", {{ opacity: 1 }}, {a:.3f}); tl.set("#sh{i}", {{ opacity: 0 }}, {b:.3f});')
    js.append(f'tl.fromTo("#sh{i} img", {{ xPercent: {-100 * fx:.1f}, yPercent: {-100 * fy:.1f}, scale: {z0} }}, '
              f'{{ xPercent: {-100 * fx:.1f}, yPercent: {-100 * fy:.1f}, scale: {z1}, duration: {b - a:.3f}, ease: "none", immediateRender: {"true" if i == 0 else "false"} }}, {a:.3f});')
JS_FOTOS = "\n      ".join(js)

js = []
for k, (i, n, d, pre, p, (pw, pn)) in enumerate(ITENS):
    a, b = INI_ITEM[k], FIM_ITEM[k]
    js.append(f'tl.fromTo("#{i}", {{ opacity: 0, y: -40, scale: .94 }}, {{ opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(1.6)", immediateRender: false }}, {a:.3f});')
    js.append(f'tl.fromTo("#{i} .preco", {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .35, ease: "back.out(2.2)", transformOrigin: "0 70%", immediateRender: false }}, {t(pw, pn) - 0.05:.3f});')
    js.append(f'tl.to("#{i}", {{ opacity: 0, y: -30, duration: .18, ease: "power2.in" }}, {b - 0.2:.3f});')
JS_ITENS = "\n      ".join(js)

JS = f"""
      const sobe = (s, at, d = .35, y = 26) => tl.fromTo(s, {{ opacity: 0, y }}, {{ opacity: 1, y: 0, duration: d, ease: "expo.out", immediateRender: false }}, at);
      const sai = (s, at, d = .16) => tl.to(s, {{ opacity: 0, duration: d, ease: "power2.in" }}, at);
      {JS_FOTOS}

      // gancho: rótulo e 1º adesivo já no quadro 0, os outros na palavra
      tl.set("#sombra", {{ opacity: 1 }}, 0); tl.set("#rot", {{ opacity: 1 }}, 0);
      tl.set("#a1", {{ opacity: 1 }}, 0); tl.fromTo("#a1", {{ scale: 1.12 }}, {{ scale: 1, duration: .4, ease: "back.out(2)" }}, 0);
      for (const [s, at] of [["#a2", {t("cachorro") - 0.05:.3f}], ["#a3", {t("milkshake") - 0.05:.3f}]])
        tl.fromTo(s, {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(2.2)", immediateRender: false }}, at);
      for (const s of ["#rot", "#a1", "#a2", "#a3"]) sai(s, {S[3] - 0.16:.3f});

      // "1 pedido só"
      sobe("#um small", {S[3]:.3f}); sobe("#um .anton", {t("cabe") - 0.04:.3f}, .4, 40);
      tl.fromTo("#um .anton u", {{ "--m": 0 }}, {{ "--m": 1, duration: .3, ease: "power2.out", immediateRender: false }}, {t("pedido") - 0.04:.3f});
      sai("#um", {S[4] - 0.18:.3f});

      // um item por fala, com o preço na palavra do preço
      {JS_ITENS}

      // horário e entrega
      for (const [p, a, b] of [["#p1", {S[10]:.3f}, {S[11] - 0.16:.3f}], ["#p2", {S[11]:.3f}, {S[12] - 0.16:.3f}]]) {{
        tl.fromTo(p, {{ opacity: 0 }}, {{ opacity: 1, duration: .01, immediateRender: false }}, a);
        tl.fromTo(p + " span", {{ scale: .8 }}, {{ scale: 1, duration: .4, ease: "back.out(2)", immediateRender: false }}, a);
        sai(p, b);
      }}

      // fechamento: o pedido da casa inteiro, total no "tudo", card do Instagram
      tl.to("#sombra", {{ opacity: 0, duration: .2 }}, {S[12]:.3f}); tl.to("#fadeB", {{ opacity: 1, duration: .3 }}, {S[12]:.3f});
      tl.fromTo("#pedido", {{ opacity: 0, y: 60, scale: .95 }}, {{ opacity: 1, y: 0, scale: 1, duration: .45, ease: "back.out(1.5)", immediateRender: false }}, {S[12]:.3f});
      tl.fromTo("#pedido .lin", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: .25, ease: "power3.out", stagger: .14, immediateRender: false }}, {S[12] + 0.3:.3f});
      tl.fromTo("#pedido .tot", {{ opacity: 0, scale: .85 }}, {{ opacity: 1, scale: 1, duration: .35, ease: "back.out(2)", transformOrigin: "100% 60%", immediateRender: false }}, {t("tudo") - 0.05:.3f});
      tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: .94 }}, {{ opacity: 1, y: 0, scale: 1, duration: .55, ease: "expo.out", immediateRender: false }}, {S[12] + 0.6:.3f});
      tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: .8, ease: "expo.out", immediateRender: false }}, {S[12] + 0.6:.3f});
"""

SFX = [("pop.mp3", 0.02, .18), ("pop.mp3", t("cachorro") - 0.05, .18), ("pop.mp3", t("milkshake") - 0.05, .18),
       ("whoosh-short.mp3", S[3] - 0.1, .14), ("impact-bass-1.mp3", t("pedido") - 0.04, .2)]
for k, (i, *_r, (pw, pn)) in enumerate(ITENS):
    SFX += [("click-soft.mp3", INI_ITEM[k], .26), ("pop.mp3", t(pw, pn) - 0.05, .2)]
SFX += [("click-soft.mp3", S[10], .24), ("click-soft.mp3", S[11], .24), ("whoosh-short.mp3", S[12] - 0.1, .14),
        ("typing.mp3", S[12] + 0.3, .14), ("impact-bass-1.mp3", t("tudo") - 0.05, .2), ("click-soft.mp3", S[12] + 0.6, .24)]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for k, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{k}" class="clip" src="assets/audio/sfx/{a}" data-start="{at:.3f}" data-duration="0.37" data-track-index="{30 + k}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {w}; font-style: normal; }}\n      ' for n, a, w in [
    ("Inter", "Inter-Medium.ttf", 500), ("Inter", "Inter-SemiBold.ttf", 600), ("Inter", "Inter-Bold.ttf", 700), ("Inter", "Inter-ExtraBold.ttf", 800),
    ("Plex Mono", "IBMPlexMono-SemiBold.ttf", 600), ("Anton", "Anton-Regular.ttf", 400)])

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
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
{CORPO}
        {AUD}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{JS}
      tl.set({{}}, {{}}, {END:.3f});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(s, 2) for s in S])
