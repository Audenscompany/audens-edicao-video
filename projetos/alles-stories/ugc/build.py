"""UGC clean da Alles Burguer: quase nada na tela. Takes inteiros, legenda branca que acende palavra por palavra,
um único selo (+50 pontos) e o card do Instagram no fim. Voz @sampadicas.
Uso: python build.py [base]   (com "base" remonta o vídeo; sem, só regenera o index.html)
"""
import html
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum.lib import CARD_HTML, Voz, base, card_js, pagina

HERE = os.path.dirname(os.path.abspath(__file__))
V = Voz("ugc", vo_start=0.0, tail=1.9)
END = V.end_t
L = 0.06
s = V.s

SHOTS = [  # v3 (09/11/2026): só burgers do cardápio de hoje (Salada, Supreme, Blumenau), takes de outubro
    ("IMG_3054", 0.3, 0.0),                               # "Você é de Rio do Sul?": Alles Salada no prato, a câmera chega perto
    ("IMG_0407", 3.0, s("anota") - L),                    # "Anota essa hamburgueria aqui no Taboão": a porta da casa
    ("IMG_3007", 0.0, s("é", s("taboão")) - L),           # "É a Alles Búrguer": Supreme na mão diante do logo
    ("IMG_3052", 0.4, s("olha") - L),                     # "Olha o capricho: pão brioche": o pão do Salada de perto
    ("IMG_2981", 2.0, s("maionese") - 0.26),              # "maionese artesanal": a maionese no Blumenau
    ("IMG_2969", 1.0, s("carne") - L),                    # "carne de 150 gramas": as carnes na chapa
    ("IMG_0354", 1.2, s("e", s("gramas")) - L),           # "E o cheddar ainda passa no maçarico"
    ("IMG_3053", 5.6, s("quem") - L),                     # "Quem nunca pediu já começa com 50 pontos": a câmera gira no Salada até a frente (v5: só hambúrguer)
    ("IMG_3051", 0.1, s("deixei") - L),                   # "Deixei o link aqui embaixo..." + card: o Salada inteiro
]
if len(sys.argv) > 1 and sys.argv[1] == "base":
    base("ugc", SHOTS, END)

# legenda: grupos de até 3 palavras, sem cruzar fim de frase; some antes do card
GRUPOS, g = [], []
t_card = s("deixei")
t50 = s("50") - 0.1  # o selo substitui a legenda (legenda nunca divide tela com lockup)
for w in V.w:
    if w["s"] >= t50:
        break
    g.append(w)
    prox = V.w[V.w.index(w) + 1]["w"].lower() if V.w.index(w) + 1 < len(V.w) else ""
    if prox.startswith(("burger", "gramas", "pontos")):
        continue
    if len(g) >= 3 or w["w"].endswith((".", ",", "?", ":", "!")):
        GRUPOS.append(g)
        g = []
if g:
    GRUPOS.append(g)

corpo, js = [], []
for i, grp in enumerate(GRUPOS):
    a = grp[0]["s"] + V.v0 - 0.04
    b = GRUPOS[i + 1][0]["s"] + V.v0 - 0.05 if i + 1 < len(GRUPOS) else t50 - 0.04
    pal = "".join(f'<span id="c{i}_{k}">{html.escape(x["w"].strip(",.:?!").replace("Alice", "Alles").replace("Burger", "Burguer"))}</span> ' for k, x in enumerate(grp))
    corpo.append(f'<div class="cap" id="c{i}">{pal}</div>')
    js.append(f'      tl.set("#c{i}", {{ opacity: 1 }}, {a:.3f}); tl.set("#c{i}", {{ opacity: 0 }}, {b:.3f});')
    for k, x in enumerate(grp):
        js.append(f'      tl.to("#c{i}_{k}", {{ opacity: 1, duration: 0.08, ease: "none" }}, {x["s"] + V.v0 - 0.02:.3f});')

# selo +50 pontos, a única figura do vídeo
corpo.append('<div class="faixa" id="faixa"></div>')  # fundo escuro suave: o plano do Salada é claro embaixo
corpo.append('<div class="selo" id="selo"><small>QUEM NUNCA PEDIU</small><b>+50</b><em>pontos</em></div>')
js.append(f'      tl.fromTo("#selo", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, {t50:.3f});')
js.append(f'      tl.to("#selo", {{ opacity: 0, duration: 0.2 }}, {t_card - 0.25:.3f});')
t_faixa = s("quem") - L
js.append(f'      tl.fromTo("#faixa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, {t_faixa:.3f});')
js.append(f'      tl.to("#faixa", {{ opacity: 0, duration: 0.2 }}, {t_card - 0.25:.3f});')
corpo.append('<div class="fade" id="fade"></div>')
corpo.append(CARD_HTML)
js.append(f'      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, immediateRender: false }}, {t_card - 0.1:.3f});')
js.append(card_js(t_card + 0.05))

css = """
      .cap { position: absolute; left: 70px; right: 70px; top: 1300px; text-align: center; opacity: 0; z-index: 3;
             font-family: "Inter", sans-serif; font-weight: 700; font-size: 66px; line-height: 1.16; letter-spacing: -0.015em; color: #fff;
             text-shadow: 0 2px 4px rgba(0,0,0,.65), 0 6px 26px rgba(0,0,0,.6); }
      .cap span { opacity: .55; }
      .selo { position: absolute; left: 0; right: 0; top: 1270px; text-align: center; opacity: 0; color: #fff; z-index: 3;
              text-shadow: 0 4px 24px rgba(0,0,0,.55); }
      .selo small { display: block; font-family: "Plex Mono", monospace; font-size: 30px; letter-spacing: .22em; }
      .selo b { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 190px; line-height: 1; letter-spacing: -0.04em; }
      .selo em { display: block; font-style: normal; font-family: "Inter", sans-serif; font-weight: 600; font-size: 52px; margin-top: -4px; }
      .faixa { position: absolute; left: 0; right: 0; top: 1130px; height: 600px; opacity: 0; z-index: 2;
               background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.5) 30%, rgba(0,0,0,.5) 70%, rgba(0,0,0,0)); }
      .fade { position: absolute; left: 0; right: 0; bottom: 0; height: 760px; opacity: 0; z-index: 1;
              background: linear-gradient(0deg, rgba(0,0,0,.62), rgba(0,0,0,0)); }
"""
sfx = [("whoosh-short.mp3", t_card, 0.5, 0.14), ("click-soft.mp3", t_card + 0.05, 0.37, 0.24), ("pop.mp3", t50, 0.3, 0.22)]
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(
    pagina(css, "\n".join("        " + c for c in corpo), "\n".join(js), sfx, END, V.dur))
print("ugc index.html | duração", END, "| voz", round(V.dur, 2))
