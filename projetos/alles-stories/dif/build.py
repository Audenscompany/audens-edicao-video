"""Diferenciais caprichado da Alles Burguer: "anatomia do burger". Um plano herói onde cada camada falada ganha
ponto, fio dourado e etiqueta editorial que acompanham o movimento da câmera; depois o maçarico, o cardápio
correndo, o sistema de pontos e a assinatura. Voz guia local (Curte BH).
Uso: python build.py [base]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum.lib import CARD_HTML, Voz, base, card_js, pagina

HERE = os.path.dirname(os.path.abspath(__file__))
V = Voz("dif", vo_start=0.0, tail=2.0)
END = V.end_t
L = 0.06
s, e = V.s, V.e
t_pao = s("pão")
t_macarico = s("o", s("artesanal"))  # "O cheddar cremoso..."
t_dez = s("são")
t_real = s("e", t_dez)
t_alles = s("alice") - 0.1
t_clica = s("clica")
TAKE_IDA = 4.7  # IMG_3051_ida_volta: 0,1-4,8 s do IMG_3051 para frente e o mesmo trecho de volta (sem câmera lenta)

SHOTS = [  # v3 (09/11/2026): só burgers do cardápio de hoje; a anatomia é do Alles Salada
    ("IMG_3054", 0.2, 0.0),                # "Hambúrguer de verdade se explica em camadas": o Salada no prato
    ("IMG_3051_ida_volta", 0.0, t_pao - L),  # as cinco camadas num plano só (o Salada parado, a câmera chega perto e volta)
    ("IMG_0354", 1.0, t_macarico - L),     # maçarico
    ("FOTOS_carrossel", 0.0, t_dez - L),   # "São dez burgers no cardápio": as fotos de estúdio em sequência
    ("IMG_2979", 0.5, t_real - L),         # "e cada real vira ponto...": o Blumenau na mão, sobra o topo para os pontos
    ("IMG_3054", 11.0, t_alles - L),       # assinatura: o Salada no prato
]
if len(sys.argv) > 1 and sys.argv[1] == "base":
    base("dif", SHOTS, END)

corpo, js, sfx = [], [], []

# ---------- abertura: lockup editorial compacto
corpo.append('<div class="lock" id="abre"><small>ANATOMIA DE UM ALLES</small><b>Se explica</b><em>em camadas.</em></div>')
t0 = s("se")
js.append(f'      tl.fromTo("#abre small", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, 0.1);')
js.append(f'      tl.fromTo("#abre b", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {t0 - 0.08:.3f});')
js.append(f'      tl.fromTo("#abre em", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {s("camadas") - 0.25:.3f});')
js.append(f'      tl.to("#abre", {{ opacity: 0, duration: 0.15 }}, {t_pao - 0.2:.3f});')
sfx.append(("whoosh-short.mp3", t0 - 0.1, 0.5, 0.14))

# ---------- anatomia: (id, palavra, ponto em 1 s, ponto em 7 s, âncora da etiqueta, rótulo, título, itálico, lado)
hero0 = t_pao - L
# posição de cada camada no IMG_3051 em 0,5 s e 4,5 s do take (medidas na grade); entre e fora disso, reta
CAMADAS = [
    ("pao", "pão", (460, 600), (440, 640), (200, 462), "01 · PÃO", "Brioche", "macio", (50, 290)),
    ("carne", "carne", (460, 1180), (200, 1200), (235, 1525), "02 · CARNE", "150 g", "bovina", (50, 1535)),
    ("queijo", "queijo", (720, 1080), (500, 1200), (800, 1525), "03 · QUEIJO", "Derretendo", "", (650, 1535)),
    ("salada", "bacon", (680, 950), (520, 980), (880, 462), "04 · BACON", "Tomate e", "cebola roxa", (720, 290)),
    ("maio", "maionese", (600, 880), (440, 890), (540, 462), "05 · MAIONESE", "Artesanal", "no pão", (390, 290)),
]


def ponto(p0, p1, tt):
    """Posição da camada no instante tt do vídeo: o take vai 0,1→4,8 s e depois volta 4,8→0,1 s."""
    c = tt - hero0
    src = 0.1 + c if c <= TAKE_IDA else 0.1 + TAKE_IDA - (c - TAKE_IDA)
    k = (src - 0.5) / 4.0
    return p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k


fim_hero = t_macarico - 0.12
svg = []
t_volta = hero0 + TAKE_IDA
for cid, pal, p0, p1, ancora, rot, tit, ita, pos in CAMADAS:
    t = s(pal, t_pao - 0.1) - 0.05
    x_at, y_at = ponto(p0, p1, t)
    svg.append(f'<line id="l_{cid}" x1="{ancora[0]}" y1="{ancora[1]}" x2="{x_at:.0f}" y2="{y_at:.0f}" pathLength="1"/>'
               f'<circle id="d_{cid}" class="dot" cx="{x_at:.0f}" cy="{y_at:.0f}" r="11"/><circle id="r_{cid}" class="ring" cx="{x_at:.0f}" cy="{y_at:.0f}" r="11"/>')
    js.append(f'      tl.set("#l_{cid}, #d_{cid}", {{ opacity: 1 }}, {t:.3f});')
    js.append(f'      tl.fromTo("#l_{cid}", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: 0.32, ease: "power2.out", immediateRender: false }}, {t:.3f});')
    js.append(f'      tl.fromTo("#r_{cid}", {{ opacity: .9, attr: {{ r: 11 }} }}, {{ opacity: 0, attr: {{ r: 46 }}, duration: 0.6, ease: "power2.out", immediateRender: false }}, {t + 0.2:.3f});')
    # o ponto segue a camada: até a virada do take e depois de volta
    trechos = [(t, min(t_volta, fim_hero))] + ([(max(t, t_volta), fim_hero)] if fim_hero > t_volta else [])
    for a0, a1 in trechos:
        if a1 - a0 < 0.02:
            continue
        xf, yf = ponto(p0, p1, a1)
        js.append(f'      tl.to("#l_{cid}", {{ attr: {{ x2: {xf:.0f}, y2: {yf:.0f} }}, duration: {a1 - a0:.3f}, ease: "none" }}, {a0:.3f});')
        js.append(f'      tl.to("#d_{cid}, #r_{cid}", {{ attr: {{ cx: {xf:.0f}, cy: {yf:.0f} }}, duration: {a1 - a0:.3f}, ease: "none" }}, {a0:.3f});')
    sfx.append(("click-soft.mp3", t, 0.37, 0.2))
    corpo.append(f'<div class="tag" id="t_{cid}" style="left:{pos[0]}px;top:{pos[1]}px"><small>{rot}</small><b>{tit}</b>' + (f'<em>{ita}</em>' if ita else "") + '</div>')
    js.append(f'      tl.fromTo("#t_{cid}", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.36, ease: "expo.out", immediateRender: false }}, {t + 0.08:.3f});')
corpo.insert(1, '<svg id="fios" viewBox="0 0 1080 1920" width="1080" height="1920">' + "".join(svg) + '</svg>')
corpo.insert(1, '<div class="veu" id="veu"></div>')
js.append(f'      tl.fromTo("#veu", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {hero0:.3f});')
js.append(f'      tl.to("#veu, #fios, .tag", {{ opacity: 0, duration: 0.12 }}, {fim_hero:.3f});')

# ---------- maçarico
corpo.append('<div class="fadef" id="fadef"></div>')
corpo.append('<div class="fogo" id="fogo"><small>O TOQUE DA CASA</small><b>MAÇARICO</b><em>no cheddar cremoso</em></div>')
tm = s("maçarico", t_macarico)
js.append(f'      tl.fromTo("#fogo small, #fogo em", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {t_macarico:.3f});')
js.append(f'      tl.fromTo("#fogo b", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power4.out", immediateRender: false }}, {tm - 0.1:.3f});')
js.append(f'      tl.fromTo("#fadef", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, immediateRender: false }}, {t_macarico:.3f});')
js.append(f'      tl.to("#fogo, #fadef", {{ opacity: 0, duration: 0.12 }}, {t_dez - 0.14:.3f});')
sfx += [("impact-bass-1.mp3", tm - 0.1, 0.9, 0.2)]

# ---------- dez burgers: nomes correm numa coluna
NOMES = ["Alles Burguer", "Alles Salada", "Especial BBQ", "Alles Blumenau", "Combustão", "Supreme", "Chicken", "Chicken Especial", "Vegetariano", "Grillkäse"]
col = "".join(f"<li>{n}</li>" for n in NOMES)
corpo.append(f'<div class="menu" id="menu"><div class="num"><b>10</b><em>burgers no cardápio</em></div><div class="janela"><ul id="lista">{col}</ul></div></div>')
js.append(f'      tl.fromTo("#menu", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {t_dez:.3f});')
js.append(f'      tl.fromTo("#lista", {{ y: 0 }}, {{ y: -560, duration: {t_real - t_dez:.3f}, ease: "power1.inOut", immediateRender: false }}, {t_dez:.3f});')
js.append(f'      tl.to("#menu", {{ opacity: 0, duration: 0.12 }}, {t_real - 0.12:.3f});')
sfx.append(("whoosh-short.mp3", t_dez, 0.5, 0.14))

# ---------- pontos
corpo.append('<div class="pts" id="pts"><div class="regra"><span>R$ 1</span><i></i><span>1 ponto</span></div>'
             '<div class="chip" id="ch1">desconto</div><div class="chip" id="ch2">frete grátis</div><div class="chip ouro" id="ch3">hambúrguer de graça</div></div>')
js.append(f'      tl.fromTo("#pts .regra", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.34, ease: "expo.out", immediateRender: false }}, {t_real:.3f});')
for i, t in enumerate((s("trocar") - 0.15, s("trocar") + 0.15, s("hambúrguer", t_real) - 0.06)):
    js.append(f'      tl.fromTo("#ch{i + 1}", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "power4.out", immediateRender: false }}, {t:.3f});')
    sfx.append(("pop.mp3", t, 0.3, 0.18))
js.append(f'      tl.to("#pts", {{ opacity: 0, duration: 0.12 }}, {t_alles - 0.14:.3f});')

# ---------- assinatura
corpo.append('<div class="fade" id="fade"></div>')
corpo.append('<div class="lock" id="sig"><small>TABOÃO · RIO DO SUL</small><b>Alles Burguer</b><em>todo dia, das 17h30 às 23h</em></div>')
js.append(f'      tl.fromTo("#sig", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {t_alles:.3f});')
js.append(f'      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, immediateRender: false }}, {t_alles:.3f});')
corpo.append(CARD_HTML)
js.append(card_js(t_clica - 0.05))
sfx += [("whoosh-short.mp3", t_alles, 0.5, 0.14), ("click-soft.mp3", t_clica - 0.05, 0.37, 0.24)]

css = """
      @font-face { font-family: "Playfair"; src: url("assets/fonts/PlayfairDisplay-Black.ttf"); font-weight: 900; }
      @font-face { font-family: "Instrument"; src: url("assets/fonts/InstrumentSerif-Italic.ttf"); font-style: italic; }
      @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf"); }
      :root { --ouro: #f6b81c; --creme: #fff1d6; }
      .lock { position: absolute; left: 0; right: 0; top: 300px; text-align: center; color: #fff; z-index: 6; text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      .lock small, .lock b, .lock em { opacity: 0; }
      #sig { opacity: 0; } #sig small, #sig b, #sig em { opacity: 1; }
      .lock small { display: block; font-family: "Plex Mono", monospace; font-size: 30px; letter-spacing: .24em; color: #ffd24a; margin-bottom: 14px; text-shadow: 0 2px 10px rgba(0,0,0,.9); }
      .lock b { display: block; font-family: "Playfair", serif; font-weight: 900; font-size: 118px; line-height: 1.02; letter-spacing: -0.01em; }
      .lock em { display: block; font-family: "Instrument", serif; font-style: italic; font-size: 76px; line-height: 1; color: var(--creme); margin-top: 2px; }
      #sig { top: 300px; }
      #sig em { font-size: 58px; margin-top: 10px; }
      .veu { position: absolute; inset: 0; opacity: 0; z-index: 2;
             background: linear-gradient(180deg, rgba(0,0,0,.66) 0, rgba(0,0,0,.42) 26%, rgba(0,0,0,0) 36%, rgba(0,0,0,0) 74%, rgba(0,0,0,.72) 84%, rgba(0,0,0,.78) 100%); }
      #fios { position: absolute; left: 0; top: 0; z-index: 3; overflow: visible; }
      #fios line { stroke: var(--ouro); stroke-width: 3.5; stroke-dasharray: 1; stroke-dashoffset: 1; opacity: 0; }
      #fios .dot { fill: var(--ouro); stroke: #fff; stroke-width: 3; opacity: 0; }
      #fios .ring { fill: none; stroke: var(--ouro); stroke-width: 3; opacity: 0; }
      .tag { position: absolute; width: 340px; opacity: 0; color: #fff; z-index: 5; text-shadow: 0 3px 14px rgba(0,0,0,.6); }
      .tag small { display: block; font-family: "Plex Mono", monospace; font-size: 25px; letter-spacing: .08em; color: var(--ouro); margin-bottom: 6px; }
      .tag b { display: block; font-family: "Playfair", serif; font-weight: 900; font-size: 58px; line-height: 1.02; }
      .tag em { display: block; font-family: "Instrument", serif; font-style: italic; font-size: 46px; line-height: 1; color: var(--creme); }
      .fadef { position: absolute; left: 0; right: 0; top: 1180px; height: 560px; opacity: 0; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.62) 34%, rgba(0,0,0,.62) 72%, rgba(0,0,0,0)); }
      .fogo { position: absolute; left: 0; right: 0; top: 1270px; text-align: center; color: #fff; z-index: 6; text-shadow: 0 6px 30px rgba(0,0,0,.65); }
      .fogo small { display: block; font-family: "Plex Mono", monospace; font-size: 30px; letter-spacing: .24em; color: var(--ouro); opacity: 0; }
      .fogo b { display: block; font-family: "Anton", sans-serif; font-weight: 400; font-size: 176px; line-height: 1.1; letter-spacing: .01em; opacity: 0; }
      .fogo em { display: block; margin-top: 10px; font-family: "Instrument", serif; font-style: italic; font-size: 68px; line-height: 1; color: var(--creme); opacity: 0; }
      .menu { position: absolute; left: 70px; right: 70px; top: 300px; display: flex; align-items: flex-start; gap: 36px; opacity: 0; z-index: 6; color: #fff;
              padding: 34px 40px; border-radius: 30px; background: rgba(11,9,8,.72); border: 2px solid rgba(246,184,28,.55); }
      .menu .num b { display: block; font-family: "Playfair", serif; font-weight: 900; font-size: 170px; line-height: .95; color: var(--ouro); }
      .menu .num em { display: block; width: 200px; font-family: "Instrument", serif; font-style: italic; font-size: 46px; line-height: 1; color: var(--creme); }
      .janela { flex: 1; height: 268px; overflow: hidden; -webkit-mask-image: linear-gradient(180deg, transparent 0, #000 16%, #000 84%, transparent 100%); mask-image: linear-gradient(180deg, transparent 0, #000 16%, #000 84%, transparent 100%); }
      .janela ul { list-style: none; }
      .janela li { font-family: "Inter", sans-serif; font-weight: 700; font-size: 44px; line-height: 80px; white-space: nowrap; }
      .pts { position: absolute; left: 0; right: 0; top: 300px; text-align: center; z-index: 6; }
      .regra { display: inline-flex; align-items: center; gap: 22px; padding: 22px 40px; border-radius: 24px; background: var(--ouro); opacity: 0;
               font-family: "Anton", sans-serif; font-size: 74px; line-height: 1; color: #1a0f05; }
      .regra i { display: block; width: 58px; height: 6px; background: #1a0f05; }
      .chip { display: block; width: max-content; margin: 18px auto 0; padding: 14px 32px; border-radius: 999px; opacity: 0;
              background: rgba(11,9,8,.72); border: 2px solid rgba(255,255,255,.3); color: #fff;
              font-family: "Inter", sans-serif; font-weight: 700; font-size: 44px; }
      .chip.ouro { background: #a81e1e; border-color: var(--ouro); }
      .fade { position: absolute; left: 0; right: 0; top: 0; bottom: 0; opacity: 0; z-index: 1;
              background: linear-gradient(180deg, rgba(0,0,0,.6) 0, rgba(0,0,0,0) 36%, rgba(0,0,0,0) 66%, rgba(0,0,0,.65) 100%); }
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(
    pagina(css, "\n".join("        " + c for c in corpo), "\n".join(js), sfx, END, V.dur))
print("dif index.html | duração", END, "| voz", round(V.dur, 2))
