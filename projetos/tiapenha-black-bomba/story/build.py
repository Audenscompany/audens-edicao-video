"""Tia Penha · Black da Tia Penha "É BOMBA!" (story 9:16, 24/11/2026).

Estrutura da peça "BLACK TIA PENHA.mp4" (Drive, 24/11/2026): polaroide do Smash Angus em fundo escuro com faixas
"TIA PENHA · BLACK", R$ 1 gigante, passos numerados com moldura de câmera e fechamento "SMASH R$ 1" + card do Instagram
(biblioteca 01). v2 (feedback na v1: "os elementos ficaram meio fora do lugar", "não gostei da fonte", "quero algo bem
agressivo"): títulos em Montserrat Black Italic com sombra dura, rótulo em tarja vermelha inclinada, frase de apoio em
tarja branca; tudo empilhado num bloco centralizado que começa em 290 px (área segura do story 270-1540; a v1 usava 200).
Tamanho de cada título medido com a própria fonte para caber em 940 px.
Áudio: o enviado no 2º pedido (8fc39c52-1124_11.mp4), com o fade do "É BOMBA!" já feito pelo time; entra sem tratamento.
Uso: python story/build.py [--sem-base]
"""
import html as _h
import json
import os
import sys

from PIL import ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comum"))
from hf import CARD_HTML, audios, pagina  # noqa: E402
from pipeline import RAIZ, Tempos, montar_base  # noqa: E402

AD = "story"
T = Tempos(AD)
s, e = T.start, T.end
LEAD = 0.06
VOZ = json.load(open(os.path.join(RAIZ, AD, "_audio_meta.json")))["dur"]
FIM = round(VOZ + 0.9, 2)

# Cortes nos tempos das palavras. Takes 4:3 entram inteiros (1440 px) e o recorte 9:16 fica no lanche (cx).
def q(*pts):
    return (1.0, [(f, cx, 0.5) for f, cx in pts])


C = {
    "neon": s("a", 1) - LEAD,                 # "A Black da Tia Penha é hoje"
    "polaroide": s("hambúrguer", 1) - LEAD,   # fundo escuro: lanche da Black + R$ 1 + "É isso mesmo"
    "balcao": s("os", 1) - LEAD,              # "Os primeiros cem clientes…"
    "salao": s("mas", 1) - LEAD,              # "Mas atenção, é somente um por pessoa…"
    "batata": s("só", 1) - LEAD,              # "Só lembrando que não acompanha a batata"
    "pegar": s("e", 2) - LEAD,                # "E pra pegar o seu por um real"
    "camera": s("tem", 1) - LEAD,             # "tem que postar e marcar…"
    "hoje": s("começa", 1) - LEAD,            # "Começa hoje às seis da tarde"
    "galera": s("então", 1) - LEAD,           # "Então já chama quem vai com você"
    "fim": s("chega", 1) - LEAD,              # "e chega cedo porque é só pros cem primeiros"
}

PLANOS = [
    dict(take="IMG_8971w", ini=0.3, t=0.0, quadro=q((0, 0.55))),            # lanche na mão: "É BOMBA!"
    dict(take="IMG_201700", ini=4.5, t=C["neon"]),                          # neon da fachada (como na peça Black; o 8914 é HDR)
    dict(take="PRETO", ini=0.0, t=C["polaroide"], estab=0),                 # fundo escuro do polaroide
    dict(take="IMG_202038", ini=0.0, t=C["balcao"]),                        # salão: "Os primeiros cem clientes vão ter direito"
    dict(take="IMG_8974w", ini=6.0, t=s("hambúrguer", 2) - LEAD, quadro=q((0, 0.42))),  # "a um hambúrguer quase de graça"
    dict(take="IMG_201700", ini=0.0, t=C["salao"]),                         # gente entrando na loja: "só um por pessoa"
    dict(take="IMG_8986w", ini=0.5, t=s("e", 1) - LEAD, quadro=q((0, 0.55))),  # amigos comendo: "pra comer aqui na loja"
    dict(take="IMG_0377w", ini=1.5, t=C["batata"], quadro=q((0, 0.5))),      # lanche sozinho no prato
    dict(take="IMG_8964w", ini=5.0, t=C["pegar"], quadro=q((0, 0.45), (1, 0.47))),
    dict(take="IMG_8971w", ini=3.2, t=C["camera"], quadro=q((0, 0.55))),     # moldura de câmera: "postar e marcar"
    dict(take="IMG_8974w", ini=1.04, t=C["hoje"], quadro=q((0, 0.42))),
    dict(take="IMG_8988w", ini=0.4, t=C["galera"], quadro=q((0, 0.5))),     # amigos com os lanches
    dict(take="IMG_8965w", ini=3.0, t=C["fim"], quadro=q((0, 0.44), (1, 0.5))),
]

CSS = """
      @font-face { font-family: "Mont"; src: url("assets/fonts/Montserrat-BlackItalic.ttf"); font-weight: 900; font-style: italic; }
      @font-face { font-family: "Mont"; src: url("assets/fonts/Montserrat-Black.ttf"); font-weight: 900; font-style: normal; }
      @font-face { font-family: "Mont"; src: url("assets/fonts/Montserrat-ExtraBold.ttf"); font-weight: 800; font-style: normal; }
      :root { --creme: #F9F1DA; --verm: #E5203A; --vinho: #AE0925; }
      .bloco { position: absolute; left: 0; width: 1080px; top: 290px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
      .bloco > div { text-align: center; }
      .tit { font-family: "Mont", sans-serif; font-weight: 900; font-style: italic; text-transform: uppercase; color: var(--creme);
             letter-spacing: -0.035em; line-height: .92; white-space: nowrap; padding: 0 12px 0 0;
             text-shadow: 7px 8px 0 #000, 0 12px 40px rgba(0,0,0,.55); }
      .verm { color: var(--verm); }
      .rot { margin-bottom: 8px; }
      .tag { display: inline-block; background: var(--verm); color: #fff; font-family: "Mont", sans-serif; font-weight: 900; font-style: italic;
             font-size: 34px; letter-spacing: .05em; text-transform: uppercase; padding: 6px 22px 7px; transform: skewX(-10deg);
             box-shadow: 6px 6px 0 #000; }
      .sub span { display: inline-block; background: #fff; color: #111; font-family: "Mont", sans-serif; font-weight: 900; font-style: italic;
                  font-size: 58px; letter-spacing: -0.02em; text-transform: uppercase; padding: 4px 22px 6px; transform: skewX(-10deg);
                  box-shadow: 7px 7px 0 #000; }
      .topo { position: absolute; left: 0; right: 0; top: 0; height: 1000px;
              background: linear-gradient(180deg, rgba(0,0,0,.72), rgba(0,0,0,.5) 50%, rgba(0,0,0,0)); }
      .pill { display: inline-flex; align-items: center; gap: 16px; padding: 12px 30px 12px 14px; border-radius: 14px;
              background: rgba(10,6,6,.88); border: 3px solid var(--verm); font-family: "Mont", sans-serif;
              font-weight: 800; font-size: 40px; color: #fff; box-shadow: 6px 6px 0 #000; }
      .num { width: 52px; height: 52px; border-radius: 10px; background: var(--verm); color: #fff; display: flex;
             align-items: center; justify-content: center; font-size: 32px; font-weight: 900; }
      .arroba { color: #ff7d8d; }
      .risco { position: absolute; left: -2%; width: 104%; top: 46%; height: 22px; background: var(--verm); transform-origin: 0 50%;
               box-shadow: 5px 5px 0 #000; }
      /* fundo escuro do polaroide */
      #escuro { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 55%, #3a0d12 0%, #160709 55%, #0b0506 100%); }
      .faixa { position: absolute; left: 0; white-space: nowrap; font-family: "Mont", sans-serif; font-weight: 900; font-style: italic;
               font-size: 140px; letter-spacing: -0.03em; color: rgba(249,241,218,.06); }
      #pola { position: absolute; left: 300px; top: 380px; width: 480px; padding: 24px 24px 0; background: #f6efe0;
              box-shadow: 14px 16px 0 #000; transform-origin: 50% 0; }
      #pola img { display: block; width: 432px; height: 380px; object-fit: cover; }
      #pola .leg { font-family: "Mont", sans-serif; font-weight: 900; font-style: italic; font-size: 32px; letter-spacing: .02em;
                   color: #2a1a14; text-align: center; padding: 16px 0 20px; }
      #selo { position: absolute; left: 720px; top: 330px; width: 180px; height: 180px; border-radius: 50%; background: var(--verm);
              border: 6px solid #fff; display: flex; flex-direction: column; align-items: center; justify-content: center;
              color: #fff; box-shadow: 8px 8px 0 #000; }
      #selo b { font-family: "Mont", sans-serif; font-style: italic; font-weight: 900; font-size: 62px; line-height: .9; letter-spacing: -0.04em; }
      #selo i { font-family: "Mont", sans-serif; font-style: normal; font-weight: 800; font-size: 22px; letter-spacing: .2em; }
      #nome { position: absolute; left: 0; width: 1080px; top: 980px; display: flex; flex-direction: column; align-items: center; gap: 22px; }
      .chips { display: flex; justify-content: center; gap: 16px; }
      .chip { display: inline-flex; align-items: center; gap: 10px; padding: 10px 24px 10px 12px; border-radius: 10px; background: #fff;
              font-family: "Mont", sans-serif; font-weight: 800; font-size: 32px; color: #1a1010; box-shadow: 5px 5px 0 #000; }
      .chip span { width: 26px; height: 26px; border-radius: 6px; background: var(--verm); display: inline-block; }
      #oferta { position: absolute; left: 0; width: 1080px; top: 790px; display: flex; flex-direction: column; align-items: center; gap: 0; }
      #preco { display: flex; align-items: flex-start; font-family: "Mont", sans-serif; font-weight: 900; font-style: italic; color: var(--creme); }
      #preco .rs { font-size: 140px; margin-top: 70px; margin-right: 6px; letter-spacing: -0.04em; text-shadow: 8px 9px 0 var(--vinho), 14px 16px 0 #000; }
      #preco .um { font-size: 430px; line-height: 1; letter-spacing: -0.05em; text-shadow: 12px 14px 0 var(--vinho), 22px 26px 0 #000; }
      #isso { display: inline-block; padding: 8px 26px; background: var(--verm); color: #fff; font-family: "Mont", sans-serif; font-weight: 900;
              font-style: italic; font-size: 52px; box-shadow: 7px 7px 0 #000; margin-top: -10px; }
      .rodape { position: absolute; left: 0; width: 1080px; top: 1490px; text-align: center; font-family: "Mont", sans-serif; font-weight: 800;
                font-size: 24px; letter-spacing: .22em; color: var(--creme); opacity: .75; white-space: nowrap; }
      /* moldura de câmera */
      .canto { position: absolute; width: 90px; height: 90px; border: 0 solid #fff; }
      #foco { position: absolute; left: 470px; top: 1020px; width: 140px; height: 140px; border: 4px solid #ffcc33; }
      #exif { position: absolute; left: 0; width: 1080px; text-align: center; top: 1400px; font-family: "Mont", sans-serif; font-weight: 800;
              font-size: 26px; letter-spacing: .2em; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,.7); }
      #exif b { display: inline-block; width: 16px; height: 16px; border-radius: 50%; background: var(--verm); margin-right: 10px; }
      /* card do dia */
      #dia { position: absolute; left: 170px; top: 330px; width: 740px; padding: 36px 0 44px; border-radius: 28px; text-align: center;
             background: rgba(12,8,8,.9); border: 5px solid var(--verm); box-shadow: 14px 14px 0 #000;
             display: flex; flex-direction: column; align-items: center; gap: 14px; }
      .info { font-family: "Mont", sans-serif; font-weight: 800; font-size: 30px; letter-spacing: .2em; color: var(--creme); text-shadow: 3px 3px 0 #000; }
      .endereco { display: inline-flex; align-items: center; gap: 14px; padding: 14px 30px 14px 18px; border-radius: 14px; background: #fff;
                  font-family: "Mont", sans-serif; font-weight: 800; font-size: 38px; color: #111; box-shadow: 6px 6px 0 #000; }
      .endereco svg { width: 40px; height: 40px; fill: var(--verm); }
      .endereco small { font-weight: 800; font-size: 24px; color: #777; }
      .bib-ig-row { top: 1380px !important; }
      .bib-ig { padding: 10px 34px 10px 10px !important; gap: 20px !important; }
      .bib-ig-ring { width: 100px !important; height: 100px !important; padding: 4px !important; }
      .bib-ig-ring img { width: 92px !important; height: 92px !important; border-width: 3px !important; }
      .bib-ig-handle { font-size: 40px !important; }
      .bib-ig-sub { font-size: 27px !important; }
"""

PINO = '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
FONTE = ImageFont.truetype(os.path.join(RAIZ, AD, "assets", "fonts", "Montserrat-BlackItalic.ttf"), 100)


def tam(texto, maximo, largura=940):
    """Maior corpo (px) em que o título cabe em `largura`, medido com a Montserrat Black Italic (tracking -0,035em)."""
    t = texto.upper()
    w100 = FONTE.getlength(t) - 3.5 * (len(t) - 1) + 7  # +7: sombra dura
    return int(min(maximo, largura * 100 / w100))


def tit(classe, html, maximo, largura=940):
    """Linha de título: o tamanho vem do texto sem as tags."""
    import re
    plano = _h.unescape(re.sub("<[^>]+>", "", html))
    return f'<div class="tit {classe}" style="font-size:{tam(plano, maximo, largura)}px">{html}</div>'


corpo, js, sfx = [], [], []
_n = [0]


def clip(t0, t1, inner, trk=3):
    _n[0] += 1
    i = f"c{_n[0]}"
    corpo.append(f'      <div id="{i}" class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{trk}">{inner}</div>')
    return f"#{i}"


def entra(sel, at, de="{ opacity: 0, y: 30 }", dur=0.3, ease="expo.out"):
    js.append(f'      tl.fromTo("{sel}", {de}, {{ opacity: 1, y: 0, x: 0, scale: 1, duration: {dur}, ease: "{ease}" }}, {at:.3f});')


def slam(sel, at, de=1.8):
    js.append(f'      tl.fromTo("{sel}", {{ opacity: 0, scale: {de} }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.6)" }}, {at:.3f});')


def treme(sel, at):
    js.append(f'      tl.fromTo("{sel}", {{ x: -14 }}, {{ x: 0, duration: 0.35, ease: "elastic.out(1.4,0.25)" }}, {at + 0.2:.3f});')


def tag(texto, classe="rot"):
    return f'<div class="{classe}"><span class="tag">{texto}</span></div>'


def topo(t0, t1):
    clip(t0, t1, '<div class="topo"></div>', trk=1)


def montar():
    # 1) "É BOMBA!"
    t0, t1 = 0.0, C["neon"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Belo Horizonte · 24/11") + tit("e1", "É", 230) +
             tit("e2 verm", "BOMBA!", 250) + '</div>')
    entra(f"{c} .rot", 0.05, "{ opacity: 0, x: -80 }")
    slam(f"{c} .e1", 0.03)
    slam(f"{c} .e2", s("bomba") - 0.04, 2.2)
    treme(f"{c} .bloco", s("bomba"))

    # 2) "A Black da Tia Penha é hoje"
    t0, t1 = C["neon"], C["polaroide"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Belo Horizonte · 24/11") + tit("b1 verm", "BLACK", 280) +
             tit("b2", "DA TIA PENHA", 150) + '<div class="sub b3"><span>É HOJE!</span></div></div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    slam(f"{c} .b1", s("black") - 0.05, 2.0)
    treme(f"{c} .bloco", s("black"))
    entra(f"{c} .b2", s("da") - 0.03, "{ opacity: 0, x: 120 }", 0.25)
    entra(f"{c} .b3", s("é", 2) - 0.03, "{ opacity: 0, scale: .5 }", 0.25, "back.out(2.5)")

    # 3) polaroide: "Hambúrguer artesanal de cem gramas por apenas um real! É isso mesmo!"
    t0, t1 = C["polaroide"], C["balcao"]
    c = clip(t0, t1, '<div id="escuro"></div>'
                     '<div class="faixa f1" style="top:40px">' + "TIA PENHA · BLACK · " * 8 + '</div>'
                     '<div class="faixa f2" style="top:1640px">' + "BLACK · TIA PENHA · " * 8 + '</div>'
                     '<div class="bloco">' + tag("O lanche da Black") + '</div>'
                     '<div id="pola"><img src="assets/img/smash_angus.jpg" alt="" /><div class="leg">SMASH ANGUS · 100 G</div></div>'
                     '<div id="selo"><b>100G</b><i>ANGUS</i></div>'
                     '<div id="nome">' + tit("nm", 'SMASH <span class="verm">ANGUS</span>', 150) +
                     '<div class="chips"><div class="chip ch1"><span></span>queijo prato</div><div class="chip ch2"><span></span>molho da casa</div></div></div>'
                     '<div id="oferta"><div class="sub apenas"><span>POR APENAS</span></div>'
                     '<div id="preco"><span class="rs">R$</span><span class="um">1</span></div>'
                     '<div><span id="isso">É ISSO MESMO!</span></div></div>'
                     '<div class="rodape">100 PRIMEIROS · 24/11 · A PARTIR DAS 18H</div>', trk=2)
    d = t1 - t0
    js.append(f'      tl.fromTo("{c} .f1", {{ x: 0 }}, {{ x: -900, duration: {d:.3f}, ease: "none" }}, {t0:.3f});')
    js.append(f'      tl.fromTo("{c} .f2", {{ x: -900 }}, {{ x: 0, duration: {d:.3f}, ease: "none" }}, {t0:.3f});')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    js.append(f'      tl.fromTo("{c} #pola", {{ opacity: 0, y: 90, rotation: -12 }}, {{ opacity: 1, y: 0, rotation: -3, duration: 0.45, ease: "back.out(1.6)" }}, {t0 + 0.02:.3f});')
    slam(f"{c} .nm", s("artesanal") - 0.05)
    entra(f"{c} .ch1", s("artesanal") + 0.15, "{ opacity: 0, scale: .6 }", 0.25, "back.out(2.5)")
    entra(f"{c} .ch2", s("de", 1) - 0.02, "{ opacity: 0, scale: .6 }", 0.25, "back.out(2.5)")
    js.append(f'      tl.fromTo("{c} #selo", {{ opacity: 0, scale: 0, rotation: -60 }}, {{ opacity: 1, scale: 1, rotation: 12, duration: 0.35, ease: "back.out(2.8)" }}, {s("100", 1) - 0.05:.3f});')
    sfx.append(("pop.mp3", s("100", 1) - 0.05, 0.72, 0.25))
    tp = s("por", 1) - 0.05
    js.append(f'      tl.to("{c} #nome", {{ opacity: 0, y: 40, duration: 0.18 }}, {tp:.3f});')
    js.append(f'      tl.to("{c} #pola", {{ scale: .66, y: -20, rotation: -6, duration: 0.4, ease: "expo.inOut" }}, {tp:.3f});')
    js.append(f'      tl.to("{c} #selo", {{ scale: .72, x: -95, y: 45, duration: 0.4, ease: "expo.inOut" }}, {tp:.3f});')
    entra(f"{c} .apenas", tp + 0.08, "{ opacity: 0, x: -120 }", 0.25)
    slam(f"{c} #preco", s("1", 1) - 0.05, 2.4)
    treme(f"{c} #oferta", s("1", 1))
    sfx.append(("whoosh-short.mp3", s("1", 1) - 0.2, 0.57, 0.3))
    js.append(f'      tl.fromTo("{c} #isso", {{ opacity: 0, scale: 0, rotation: -25 }}, {{ opacity: 1, scale: 1, rotation: -5, duration: 0.3, ease: "back.out(2.8)" }}, {s("é", 3) - 0.03:.3f});')
    sfx.append(("pop.mp3", s("é", 3) - 0.03, 0.72, 0.25))

    # 4) "Os primeiros cem clientes vão ter direito a um hambúrguer quase de graça"
    t0, t1 = C["balcao"], C["salao"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Os primeiros") +
             f'<div class="tit cem" style="font-size:300px">0</div>' + tit("cli verm", "CLIENTES", 175) +
             '<div class="sub gra"><span>QUASE DE GRAÇA</span></div></div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    tc = s("primeiros") - 0.05
    js.append(f'      tl.fromTo("{c} .cem", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, {tc:.3f});')
    js.append(f'      const cont = {{ v: 0 }}; tl.fromTo(cont, {{ v: 0 }}, {{ v: 100, duration: {s("100", 2) + 0.12 - tc:.3f}, ease: "power2.out", '
              f'onUpdate: () => {{ document.querySelector("{c} .cem").textContent = Math.round(cont.v); }} }}, {tc:.3f});')
    treme(f"{c} .cem", s("100", 2) + 0.1)
    slam(f"{c} .cli", s("clientes") - 0.03)
    entra(f"{c} .gra", s("quase") - 0.03, "{ opacity: 0, scale: .5 }", 0.25, "back.out(2.5)")

    # 5) "Mas atenção, é somente um por pessoa e é pra comer aqui na loja, hein?"
    t0, t1 = C["salao"], C["batata"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Mas") + tit("at verm", "ATENÇÃO", 220) +
             '<div class="pill p1"><div class="num">1</div>só um por pessoa</div>'
             '<div class="pill p2"><div class="num">2</div>pra comer aqui na loja</div></div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    slam(f"{c} .at", s("atenção") - 0.03, 2.2)
    treme(f"{c} .at", s("atenção"))
    entra(f"{c} .p1", s("somente") - 0.05, "{ opacity: 0, x: -140 }", 0.25)
    entra(f"{c} .p2", s("comer") - 0.12, "{ opacity: 0, x: 140 }", 0.25)
    sfx.extend([("click-soft.mp3", s("somente") - 0.05, 0.37, 0.3), ("click-soft.mp3", s("comer") - 0.12, 0.37, 0.3)])

    # 6) "Só lembrando que não acompanha a batata"
    t0, t1 = C["batata"], C["pegar"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Só lembrando") + tit("na", "NÃO ACOMPANHA", 150) +
             tit("bt", 'BATATA', 230).replace('">BATATA', '"><span style="position:relative">BATATA<i class="risco"></i></span>') + '</div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    entra(f"{c} .na", s("não") - 0.05, "{ opacity: 0, x: -120 }", 0.25)
    slam(f"{c} .bt", s("batata") - 0.15)
    js.append(f'      tl.fromTo("{c} .risco", {{ rotation: -5, scaleX: 0 }}, {{ rotation: -5, scaleX: 1, duration: 0.2, ease: "power3.out" }}, {s("batata") + 0.2:.3f});')
    sfx.append(("whoosh-short.mp3", s("batata") + 0.1, 0.57, 0.25))

    # 7) "E pra pegar o seu por um real, tem que postar e marcar a Tia Penha Burger no Instagram"
    t0, t1 = C["pegar"], C["hoje"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Pra pegar o seu") + tit("pr", 'POR <span class="verm">R$ 1</span>', 170) +
             '<div class="pill p1"><div class="num">1</div>poste uma foto do lanche</div>'
             '<div class="pill p2"><div class="num">2</div>marque <span class="arroba">@tiapenhaburger</span></div></div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    slam(f"{c} .pr", s("por", 3) - 0.05)
    entra(f"{c} .p1", s("postar") - 0.05, "{ opacity: 0, x: -140 }", 0.25)
    entra(f"{c} .p2", s("marcar") - 0.05, "{ opacity: 0, x: 140 }", 0.25)
    sfx.extend([("click-soft.mp3", s("postar") - 0.05, 0.37, 0.3), ("click-soft.mp3", s("marcar") - 0.05, 0.37, 0.3)])
    tc0 = C["camera"]
    cantos = "".join(f'<div class="canto" style="{p}"></div>' for p in [
        "left:100px;top:760px;border-top-width:6px;border-left-width:6px", "right:100px;top:760px;border-top-width:6px;border-right-width:6px",
        "left:100px;top:1290px;border-bottom-width:6px;border-left-width:6px", "right:100px;top:1290px;border-bottom-width:6px;border-right-width:6px"])
    c2 = clip(tc0, t1, cantos + '<div id="foco"></div><div id="exif"><b></b>FOTO · 1/125 · ISO 400</div>', trk=4)
    js.append(f'      tl.fromTo("{c2} .canto", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }}, {tc0 + 0.05:.3f});')
    js.append(f'      tl.fromTo("{c2} #foco", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power3.out" }}, {tc0 + 0.25:.3f});')
    js.append(f'      tl.to("{c2} #foco", {{ opacity: 0.3, duration: 0.12, yoyo: true, repeat: 3 }}, {tc0 + 0.6:.3f});')
    entra(f"{c2} #exif", tc0 + 0.1, "{ opacity: 0 }")
    clip(s("marcar") - 0.25, s("marcar") + 0.1, '<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>', trk=6)
    js.append(f'      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: .85, duration: 0.05, yoyo: true, repeat: 1 }}, {s("marcar") - 0.2:.3f});')
    sfx.append(("click-soft.mp3", s("marcar") - 0.2, 0.37, 0.45))

    # 8) "Começa hoje às seis da tarde"
    t0, t1 = C["hoje"], C["galera"]
    c = clip(t0, t1, '<div id="dia">' + tag("Começa") + tit("hj", "HOJE", 210, 660) + tit("nv verm", "24 DE NOVEMBRO", 90, 660) +
             '<div class="sub hr"><span>A PARTIR DAS 18H</span></div></div>')
    entra(f"{c} #dia", t0 + 0.02, "{ opacity: 0, y: 50, scale: .9 }", 0.35, "back.out(1.6)")
    slam(f"{c} .hj", s("hoje", 2) - 0.03, 2.2)
    treme(f"{c} #dia", s("hoje", 2))
    entra(f"{c} .nv", s("hoje", 2) + 0.25, "{ opacity: 0, x: -120 }", 0.25)
    entra(f"{c} .hr", s("6") - 0.05, "{ opacity: 0, scale: .5 }", 0.25, "back.out(2.5)")
    sfx.append(("pop.mp3", s("6") - 0.05, 0.72, 0.22))

    # 9) "Então já chama quem vai com você"
    t0, t1 = C["galera"], C["fim"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="bloco">' + tag("Então já") + tit("l1", "CHAMA QUEM VAI", 150) + tit("l2 verm", "COM VOCÊ", 200) + '</div>')
    entra(f"{c} .rot", t0 + 0.02, "{ opacity: 0, x: -80 }")
    entra(f"{c} .l1", s("chama") - 0.05, "{ opacity: 0, x: -140 }", 0.25)
    slam(f"{c} .l2", s("com", 1) - 0.05)

    # 10) "e chega cedo porque é só pros cem primeiros" + fechamento
    t0, t1 = C["fim"], FIM
    tf = s("só", 2) - 0.05
    topo(t0, t1)
    c = clip(t0, tf + 0.2, '<div class="bloco cc">' + tit("c1", "CHEGA", 250) + tit("c2 verm", "CEDO", 290) + '</div>')
    slam(f"{c} .c1", s("chega") - 0.03)
    slam(f"{c} .c2", s("cedo") - 0.03, 2.4)
    treme(f"{c} .cc", s("cedo"))
    js.append(f'      tl.to("{c} .cc", {{ opacity: 0, scale: .8, duration: 0.18 }}, {tf:.3f});')
    c = clip(tf, t1, '<div class="bloco">' + tag("Black da Tia Penha") + tit("sm", 'SMASH <span class="verm">R$ 1</span>', 200) +
             '<div class="info r2">24/11 · 18H · 100 PRIMEIROS</div>'
             f'<div class="end"><div class="endereco">{PINO}Av. Contagem, 1743 <small>Santa Inês · BH</small></div></div></div>')
    entra(f"{c} .rot", tf + 0.03, "{ opacity: 0, x: -80 }")
    slam(f"{c} .sm", tf + 0.06, 2.2)
    treme(f"{c} .sm", tf + 0.06)
    entra(f"{c} .r2", s("100", 3) - 0.05)
    entra(f"{c} .end", s("100", 3) + 0.2, "{ opacity: 0, scale: .7 }", 0.3, "back.out(2.2)")
    sfx.append(("whoosh-short.mp3", tf - 0.12, 0.57, 0.3))
    t_card = tf + 0.45
    card = CARD_HTML.replace("peça no link abaixo", "marque a gente na sua foto")
    clip(t_card, t1, "\n        " + card + "\n      ", trk=5)
    js.append(f"      igEntra({t_card:.3f});")
    sfx.append(("click-soft.mp3", t_card, 0.37, 0.3))


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    montar()
    pagina(AD, FIM, CSS, "\n".join(corpo), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("story ok", FIM)


if __name__ == "__main__":
    main()
