"""Artesanato da Pizza, lote 2 · anúncio 2 "Do jeito do Ronaldo": 4 coisas que ele não abre mão, numeradas (candidato a estilo novo,
"dono com opinião"). Sem zoom: cada trecho é a imagem e a voz originais do take (voz limpa pelo Demucs).
Legenda Inter palavra por palavra (a palavra dita acende em amarelo), sem faixa escura; etiquetas de papel creme nos pontos-chave;
nome dele no começo; fecha com dias e horário + card do Instagram. Uso: python build.py [base]"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "comum"))

# (take, início da 1ª palavra, fim da última) — falas do Ronaldo, só cortes, nenhuma palavra trocada
TRECHOS = [
    ("0769", 179.65, 187.05),          # 1 "Tem gente que gosta de... pizza com a mussarela por baixo. Eu prefiro ela por cima, pra ela não queimar."
    ("0769", 208.19, 210.19),          #   "E na hora que você come, tá tudo fresquinho."
    ("0769", 276.10, 278.98),          # 2 "Eu coloco o bacon cru por cima da pizza."
    ("0769", 279.94, 282.78, 282.80),  #   "Tem gente que prefere pré-assar ele. Eu não gosto," (o "porque" vem colado)
    ("0769", 290.62, 296.18),          #   "ele assa em cima da pizza e acaba soltando o sabor dele em cima da própria pizza, né?"
    ("0773", 23.79, 27.01),            # 3 "Outra coisa que a gente faz, eu também faço a minha carne seca, tá?"
    ("0773", 28.17, 33.95, 33.95),     #   "Eu gosto de comprar a carne, temperar ela, curtir ela, depois a gente cozinha ela."
    ("0773", 41.31, 45.19, 45.40),     #   "Uma coisa mais artesanal, que é a proposta que a gente tem aqui."
    ("0769", 54.80, 57.38, 57.38),     # 4 "Eu gosto sempre de comprar as mesmas marcas,"
    ("0769", 66.60, 68.80),            #   "na hora que ele voltar, ele vai sentir o mesmo sabor."
]
FINAL = ("0852", 6.4, 3.8)   # fecha na fatia com o queijo puxando, sem voz, com horário e card

if len(sys.argv) > 1 and sys.argv[1] == "base":
    from fala import montar
    montar(TRECHOS, HERE, final=FINAL)

W = json.load(open(os.path.join(HERE, "fala_palavras.json"), encoding="utf-8"))
import subprocess
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            os.path.join(HERE, "assets", "footage", "base.mp4")], capture_output=True, text=True).stdout)
FALA = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                             os.path.join(HERE, "assets", "audio", "fala.wav")], capture_output=True, text=True).stdout)
FIX = {"airada": "aerada", "airada,": "aerada,", "24": "24", "72": "72"}


def achar(txt, trecho=None, depois=0.0):
    for w in W:
        if w["w"].strip(".,?!").lower() == txt and w["s"] >= depois and (trecho is None or w["trecho"] == trecho):
            return w["s"]
    raise KeyError(txt)


# legenda: grupos de até 3 palavras, quebra em pontuação ou pausa
grupos, g = [], []
for i, w in enumerate(W):
    g.append(w)
    fim_frase = w["w"][-1:] in ".,?!" or (i + 1 < len(W) and W[i + 1]["s"] - w["e"] > 0.25) or i + 1 == len(W) or W[i + 1]["trecho"] != w["trecho"]
    if len(g) == 3 or fim_frase:
        grupos.append(g); g = []
leg_html, js = [], []
for k, g in enumerate(grupos):
    t0 = g[0]["s"]; t1 = grupos[k + 1][0]["s"] if k + 1 < len(grupos) else g[-1]["e"] + 0.25
    if g[0]["trecho"] != (grupos[k + 1][0]["trecho"] if k + 1 < len(grupos) else -1):
        t1 = min(t1, g[-1]["e"] + 0.3)
    spans = "".join(f'<span id="w{k}_{j}">{FIX.get(w["w"], w["w"]).rstrip(",")}</span> ' for j, w in enumerate(g))
    leg_html.append(f'      <div class="leg" id="g{k}">{spans.strip()}</div>')
    js.append(f'tl.set("#g{k}", {{ opacity: 1 }}, {t0 - 0.02:.3f}); tl.set("#g{k}", {{ opacity: 0 }}, {t1 - 0.06:.3f});')   # sai antes de a próxima entrar (t1 - 0,02): nunca duas legendas juntas
    for j, w in enumerate(g):
        js.append(f'tl.set("#w{k}_{j}", {{ color: "#f7c23a" }}, {w["s"]:.3f}); tl.set("#w{k}_{j}", {{ color: "#ffffff" }}, {w["e"] + 0.05:.3f});')

# itens numerados: (id, número, texto, trecho onde começa, trecho onde acaba)
ITENS = [("i1", "1", "mussarela <b>por cima</b>", 0, 1), ("i2", "2", "bacon <b>cru</b> por cima", 2, 4),
         ("i3", "3", "carne seca <b>feita aqui</b>", 5, 7), ("i4", "4", "sempre <b>as mesmas marcas</b>", 8, 9)]
ini = {t: min(w["s"] for w in W if w["trecho"] == t) for t in range(len(TRECHOS))}
fim = {t: max(w["e"] for w in W if w["trecho"] == t) for t in range(len(TRECHOS))}
etq_html = ['      <div id="gancho"><div class="g1">o que o Ronaldo</div><div class="g2">não abre mão</div></div>']
js += ['tl.fromTo("#gancho .g1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, 0.05);',
       'tl.fromTo("#gancho .g2", { opacity: 0, scale: 1.25, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }, 0.35);',
       f'tl.to("#gancho", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {ini[0] + 2.3:.3f});']
for k, (a, n, t, t0, t1) in enumerate(ITENS):
    entra = ini[t0] + (2.5 if k == 0 else -0.05); sai = fim[t1] + 0.2
    etq_html.append(f'      <div class="etq item" id="{a}"><span><i>{n}</i>{t}</span></div>')
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, y: -30, rotation: -5 }}, {{ opacity: 1, y: 0, rotation: -2, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, {entra:.3f});')
    js.append(f'tl.to("#{a}", {{ opacity: 0, y: -16, duration: 0.15, ease: "power2.in" }}, {sai:.3f});')

# nome dele (lower third) no 2º trecho, quando aparece de frente para a câmera
NOME_IN = ini[2] + 0.2   # quando ele aparece de frente (bacon)
js += [f'tl.fromTo("#nome", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, {NOME_IN:.3f});',
       f'tl.to("#nome", {{ opacity: 0, x: -30, duration: 0.2, ease: "power2.in" }}, {NOME_IN + 3.2:.3f});']
FIM = W[-1]["e"] + 0.35   # depois da última palavra dita
js += [f'tl.to("#somB", {{ opacity: 1, duration: 0.4 }}, {FIM - 0.2:.3f});',
       f'tl.fromTo("#dias", {{ opacity: 0, y: 26, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out", immediateRender: false }}, {FIM:.3f});',
       f'tl.fromTo("#hora", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, {FIM + 0.35:.3f});',
       f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {FIM + 0.7:.3f});',
       f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {FIM + 0.7:.3f});']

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
      :root {{ --paper: #f8f1e2; --ink: #2a1a12; --gold: #b8913f; --yellow: #f7c23a; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #120d0a; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #120d0a; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .leg {{ position: absolute; left: 60px; right: 60px; top: 1330px; text-align: center; z-index: 8; opacity: 0;
             font-family: "Inter", sans-serif; font-weight: 800; font-size: 70px; line-height: 1.1; color: #fff; letter-spacing: -0.015em;
             -webkit-text-stroke: 12px rgba(10,7,5,.9); paint-order: stroke fill;
             text-shadow: 0 4px 10px rgba(0,0,0,.45); }}
      .etq {{ position: absolute; left: 0; right: 0; top: 250px; z-index: 9; opacity: 0; display: flex; justify-content: center; }}
      .etq span {{ position: relative; padding: 18px 42px 20px; border-radius: 6px; font-family: "Instrument Serif", serif; font-style: italic;
                  font-size: 72px; line-height: 1; color: var(--ink); white-space: nowrap;
                  background: radial-gradient(ellipse at 30% 20%, #fffaf0 0%, var(--paper) 60%, #efe4cc 100%);
                  box-shadow: 0 14px 34px rgba(0,0,0,.4), 0 2px 6px rgba(0,0,0,.25); }}
      .etq span::after {{ content: ""; position: absolute; inset: 7px; border: 1.5px solid rgba(184,145,63,.8); border-radius: 3px; }}
      #gancho {{ position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 9; }}
      #gancho .g1 {{ font-family: "Instrument Serif", serif; font-style: italic; font-size: 96px; line-height: 1; color: #f6ead2; opacity: 0;
                    text-shadow: 0 4px 24px rgba(0,0,0,.75), 0 2px 4px rgba(0,0,0,.6); }}
      #gancho .g2 {{ font-family: "Playfair Black", serif; font-size: 132px; line-height: 1; color: #f7c23a; opacity: 0; margin-top: 4px;
                    -webkit-text-stroke: 10px rgba(10,7,5,.85); paint-order: stroke fill; text-shadow: 0 8px 30px rgba(0,0,0,.5); }}
      .item i {{ font-family: "Playfair Black", serif; font-style: normal; font-size: 1.1em; color: #9e2a22; margin-right: 22px; }}
      .etq b {{ font-family: "Playfair Black", serif; font-style: normal; font-weight: 900; font-size: 0.86em; color: #9e2a22; }}
      #nome {{ position: absolute; left: 56px; top: 1130px; z-index: 9; opacity: 0; padding: 18px 28px 20px; border-radius: 8px;
              background: rgba(248,241,226,.96); box-shadow: 0 12px 30px rgba(0,0,0,.35); border-left: 8px solid #9e2a22; }}
      #nome .n {{ font-family: "Playfair Black", serif; font-size: 58px; line-height: 1; color: var(--ink); }}
      #nome .c {{ font-family: "Inter", sans-serif; font-weight: 600; font-size: 26px; letter-spacing: 0.14em; text-transform: uppercase; color: #7a6348; margin-top: 8px; }}
      #somB {{ position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 7; opacity: 0;
               background: linear-gradient(0deg, rgba(12,9,7,.78) 25%, rgba(12,9,7,0)); }}
      #dias {{ position: absolute; left: 0; right: 0; top: 1160px; text-align: center; z-index: 9; opacity: 0; font-family: "Instrument Serif", serif;
               font-style: italic; font-size: 112px; line-height: 1; color: #f6ead2; white-space: nowrap; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #hora {{ position: absolute; left: 0; right: 0; top: 1310px; text-align: center; z-index: 9; opacity: 0; font-family: "Inter", sans-serif;
               font-weight: 600; font-size: 34px; letter-spacing: 0.16em; color: #fff; white-space: nowrap; }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 10; }}
      .bib-ig {{ display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.66); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }}
      .bib-ig-ring {{ width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }}
      .bib-ig-ring img {{ display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }}
      .bib-ig-handle {{ font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }}
      .bib-ig-sub {{ font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{DUR:.3f}" data-track-index="0" muted playsinline></video>
      <audio id="vo" class="clip" src="assets/audio/fala.wav" data-start="0" data-duration="{FALA:.3f}" data-track-index="10" data-volume="1"></audio>
      <div id="somB"></div>
{chr(10).join(leg_html)}
{chr(10).join(etq_html)}
      <div id="nome"><div class="n">Ronaldo</div><div class="c">pizzaiolo e dono · Artesanato da Pizza</div></div>
      <div id="dias">de quarta a domingo</div>
      <div id="hora">A PARTIR DAS 18H · ALÍPIO DE MELO</div>
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@artesanatodapizza</div><div class="bib-ig-sub">reserve ou peça pelo WhatsApp</div></div></div></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("anúncio 2 | duração", round(DUR, 2), "| fala", round(FALA, 2), "| grupos", len(grupos))
