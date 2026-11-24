"""Tia Penha · Black da Tia Penha "É BOMBA!" (story 9:16, 24/11/2026).

Mesmo estilo da peça "BLACK TIA PENHA.mp4" (Drive, 24/11/2026): Anton creme + vermelho, rótulo IBM Plex Mono espaçado,
itálico Instrument Serif, polaroide do Smash Angus em fundo escuro com faixas "TIA PENHA · BLACK", R$ 1 gigante, passos
numerados com moldura de câmera e fechamento "SMASH R$ 1" + card do Instagram (biblioteca 01).
Áudio: o enviado no pedido (vídeo de tela preta), com a emenda do "É BOMBA!" amenizada em comum/preparar_audio.py.
Uso: python story/build.py [--sem-base]
"""
import json
import os
import sys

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
      :root { --creme: #F9F1DA; --verm: #E5203A; --vinho: #AE0925; }
      .txt { position: absolute; left: 0; width: 1080px; text-align: center; }
      .rot { font-family: "Plex Mono", monospace; font-weight: 500; font-size: 30px; letter-spacing: .42em; color: var(--creme);
             text-transform: uppercase; text-shadow: 0 2px 12px rgba(0,0,0,.6); }
      .tit { font-family: "Anton", sans-serif; text-transform: uppercase; color: var(--creme); line-height: .95;
             text-shadow: 0 6px 30px rgba(0,0,0,.45); }
      .verm { color: var(--verm); text-shadow: 0 0 3px rgba(0,0,0,.85), 0 6px 30px rgba(0,0,0,.6); }
      .tit span { display: inline-block; }
      .ita { font-family: "Instrument Serif", serif; font-style: italic; color: var(--creme); text-shadow: 0 3px 18px rgba(0,0,0,.6); }
      .topo { position: absolute; left: 0; right: 0; top: 0; height: 900px;
              background: linear-gradient(180deg, rgba(0,0,0,.72), rgba(0,0,0,.5) 50%, rgba(0,0,0,0)); }
      .pill { display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 12px 14px; border-radius: 999px;
              background: rgba(14,10,9,.82); border: 2px solid rgba(255,255,255,.14); font-family: "Inter", sans-serif;
              font-weight: 700; font-size: 40px; color: #fff; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
      .num { width: 50px; height: 50px; border-radius: 50%; background: var(--verm); color: #fff; display: flex;
             align-items: center; justify-content: center; font-size: 30px; font-weight: 800; }
      .passos { position: absolute; left: 80px; top: 330px; display: flex; flex-direction: column; align-items: flex-start; gap: 18px; }
      .arroba { color: #ff7d8d; }
      /* fundo escuro do polaroide */
      #escuro { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 55%, #3a0d12 0%, #160709 55%, #0b0506 100%); }
      .faixa { position: absolute; left: 0; white-space: nowrap; font-family: "Anton", sans-serif; font-size: 150px; color: rgba(249,241,218,.06); }
      #pola { position: absolute; left: 290px; top: 300px; width: 500px; padding: 26px 26px 0; background: #f6efe0;
              box-shadow: 0 30px 70px rgba(0,0,0,.6); transform-origin: 50% 0; }
      #pola img { display: block; width: 448px; height: 400px; object-fit: cover; }
      #pola .leg { font-family: "Instrument Serif", serif; font-style: italic; font-size: 44px; color: #3b2a22; text-align: center; padding: 14px 0 20px; }
      #selo { position: absolute; left: 745px; top: 250px; width: 170px; height: 170px; border-radius: 50%; background: var(--verm);
              border: 6px solid #fff; display: flex; flex-direction: column; align-items: center; justify-content: center;
              color: #fff; box-shadow: 0 12px 30px rgba(0,0,0,.45); }
      #selo b { font-family: "Anton", sans-serif; font-size: 70px; line-height: .9; font-weight: 400; }
      #selo i { font-family: "Plex Mono", monospace; font-style: normal; font-size: 22px; letter-spacing: .25em; }
      .chips { position: absolute; left: 0; width: 1080px; top: 1060px; display: flex; justify-content: center; gap: 16px; }
      .chip { display: inline-flex; align-items: center; gap: 10px; padding: 10px 22px 10px 12px; border-radius: 999px; background: #fff;
              font-family: "Inter", sans-serif; font-weight: 700; font-size: 32px; color: #1a1010; }
      .chip span { width: 30px; height: 30px; border-radius: 50%; background: var(--verm); display: inline-block; }
      #preco { position: absolute; left: 0; width: 1080px; top: 1010px; display: flex; justify-content: center; align-items: flex-start;
               font-family: "Anton", sans-serif; color: var(--creme); }
      #preco .rs { font-size: 130px; margin-top: 60px; margin-right: 10px; text-shadow: 8px 8px 0 var(--vinho); }
      #preco .um { font-size: 400px; line-height: 1; text-shadow: 12px 12px 0 var(--vinho); }
      #isso { position: absolute; left: 640px; top: 1060px; padding: 10px 22px; background: var(--verm); color: #fff;
              font-family: "Anton", sans-serif; font-size: 48px; letter-spacing: .02em; box-shadow: 0 10px 24px rgba(0,0,0,.4); }
      .rodape { position: absolute; left: 0; width: 1080px; top: 1560px; text-align: center; font-size: 22px !important; letter-spacing: .28em !important; opacity: .8; white-space: nowrap; }
      /* risco do "batata" */
      #risco { position: absolute; left: 270px; top: 545px; width: 540px; height: 18px; background: var(--verm); transform-origin: 0 50%; box-shadow: 0 4px 14px rgba(0,0,0,.4); }
      /* moldura de câmera */
      .canto { position: absolute; width: 90px; height: 90px; border: 0 solid #fff; }
      #foco { position: absolute; left: 470px; top: 1110px; width: 140px; height: 140px; border: 3px solid #ffcc33; }
      #exif { position: absolute; left: 110px; top: 1600px; font-family: "Plex Mono", monospace; font-size: 26px; letter-spacing: .25em; color: #fff; }
      #exif b { display: inline-block; width: 16px; height: 16px; border-radius: 50%; background: var(--verm); margin-right: 10px; }
      /* card do dia */
      #dia { position: absolute; left: 190px; top: 260px; width: 700px; padding: 34px 0 40px; border-radius: 36px; text-align: center;
             background: rgba(16,10,10,.86); border: 3px solid var(--vinho); box-shadow: 0 20px 60px rgba(0,0,0,.5); }
      #dia .pill { background: #fff; color: #111; font-size: 36px; padding: 10px 30px; border: 0; }
      .endereco { display: inline-flex; align-items: center; gap: 14px; padding: 14px 30px 14px 18px; border-radius: 999px; background: #fff;
                  font-family: "Inter", sans-serif; font-weight: 700; font-size: 38px; color: #111; box-shadow: 0 10px 30px rgba(0,0,0,.3); }
      .endereco svg { width: 40px; height: 40px; fill: var(--verm); }
      .endereco small { font-weight: 500; font-size: 26px; color: #666; }
      .bib-ig-row { top: 1380px !important; }
      .bib-ig { padding: 10px 34px 10px 10px !important; gap: 20px !important; }
      .bib-ig-ring { width: 100px !important; height: 100px !important; padding: 4px !important; }
      .bib-ig-ring img { width: 92px !important; height: 92px !important; border-width: 3px !important; }
      .bib-ig-handle { font-size: 40px !important; }
      .bib-ig-sub { font-size: 27px !important; }
"""

PINO = '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'

corpo, js, sfx = [], [], []
_n = [0]


def clip(t0, t1, inner, trk=3, extra=""):
    _n[0] += 1
    i = f"c{_n[0]}"
    corpo.append(f'      <div id="{i}" class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{trk}"{extra}>{inner}</div>')
    return f"#{i}"


def entra(sel, at, de="{ opacity: 0, y: 30 }", dur=0.35, ease="expo.out"):
    js.append(f'      tl.fromTo("{sel}", {de}, {{ opacity: 1, y: 0, x: 0, scale: 1, duration: {dur}, ease: "{ease}" }}, {at:.3f});')


def slam(sel, at):
    js.append(f'      tl.fromTo("{sel}", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.2)" }}, {at:.3f});')


def topo(t0, t1):
    clip(t0, t1, "", trk=1, extra=' style="position:absolute;inset:0"')
    corpo[-1] = corpo[-1].replace("></div>", '><div class="topo"></div></div>')


def montar():
    # 1) "É BOMBA!"
    t0, t1 = 0.0, C["neon"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Belo Horizonte · 24/11</div>'
                     '<div class="txt tit" style="top:268px;font-size:210px"><span class="e1">É</span> <span class="e2 verm">BOMBA!</span></div>')
    entra(f"{c} .rot", 0.05)
    slam(f"{c} .e1", 0.03)
    slam(f"{c} .e2", s("bomba") - 0.04)
    js.append(f'      tl.fromTo("{c} .tit", {{ x: -10 }}, {{ x: 0, duration: 0.3, ease: "elastic.out(1.2,0.3)" }}, {s("bomba") + 0.2:.3f});')
    sfx.append(("whoosh-short.mp3", C["neon"] - 0.22, 0.57, 0.35))  # passa por cima da emenda da voz

    # 2) "A Black da Tia Penha é hoje"
    t0, t1 = C["neon"], C["polaroide"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Belo Horizonte · 24/11</div>'
                     '<div class="txt tit b1" style="top:240px;font-size:250px;color:transparent;-webkit-text-stroke:4px var(--verm)">BLACK</div>'
                     '<div class="txt tit b2 verm" style="top:240px;font-size:250px;opacity:0">BLACK</div>'
                     '<div class="txt tit b3" style="top:490px;font-size:110px">DA TIA PENHA</div>'
                     '<div class="txt ita b4" style="top:610px;font-size:96px">é hoje!</div>')
    entra(f"{c} .rot", t0 + 0.02)
    entra(f"{c} .b1", s("black") - 0.05, "{ opacity: 0, scale: 1.25 }", 0.3)
    js.append(f'      tl.to("{c} .b2", {{ opacity: 1, duration: 0.2 }}, {s("black") + 0.25:.3f});')
    entra(f"{c} .b3", s("da") - 0.03)
    entra(f"{c} .b4", s("é", 2) - 0.03, "{ opacity: 0, y: 20 }")

    # 3) polaroide: "Hambúrguer artesanal de cem gramas por apenas um real! É isso mesmo!"
    t0, t1 = C["polaroide"], C["balcao"]
    c = clip(t0, t1, '<div id="escuro"></div>'
                     '<div class="faixa f1" style="top:20px">' + "TIA PENHA · BLACK · " * 8 + '</div>'
                     '<div class="faixa f2" style="top:1660px">' + "BLACK · TIA PENHA · " * 8 + '</div>'
                     '<div class="txt rot" style="top:230px">O lanche da Black</div>'
                     '<div id="pola"><img src="assets/img/smash_angus.jpg" alt="" /><div class="leg">smash angus · 100 g</div></div>'
                     '<div id="selo"><b>100G</b><i>ANGUS</i></div>'
                     '<div class="txt tit nome" style="top:880px;font-size:130px">SMASH <span class="verm">ANGUS</span></div>'
                     '<div class="chips"><div class="chip ch1"><span></span>queijo prato</div><div class="chip ch2"><span></span>molho da casa</div></div>'
                     '<div class="txt ita apenas" style="top:900px;font-size:92px;opacity:0">por apenas</div>'
                     '<div id="preco" style="opacity:0"><span class="rs">R$</span><span class="um">1</span></div>'
                     '<div id="isso" style="opacity:0">É ISSO MESMO!</div>'
                     '<div class="rodape rot">100 primeiros · 24/11 · a partir das 18h</div>', trk=2)
    d = t1 - t0
    js.append(f'      tl.fromTo("{c} .f1", {{ x: 0 }}, {{ x: -900, duration: {d:.3f}, ease: "none" }}, {t0:.3f});')
    js.append(f'      tl.fromTo("{c} .f2", {{ x: -900 }}, {{ x: 0, duration: {d:.3f}, ease: "none" }}, {t0:.3f});')
    entra(f"{c} .rot:not(.rodape)", t0 + 0.02)
    js.append(f'      tl.fromTo("{c} #pola", {{ opacity: 0, y: 80, rotation: -9 }}, {{ opacity: 1, y: 0, rotation: -3, duration: 0.55, ease: "expo.out" }}, {t0 + 0.02:.3f});')
    entra(f"{c} .nome", s("artesanal") - 0.05)
    entra(f"{c} .ch1", s("artesanal") + 0.15, "{ opacity: 0, scale: .7 }", 0.3, "back.out(2)")
    entra(f"{c} .ch2", s("de", 1) - 0.02, "{ opacity: 0, scale: .7 }", 0.3, "back.out(2)")
    js.append(f'      tl.fromTo("{c} #selo", {{ opacity: 0, scale: 0, rotation: -40 }}, {{ opacity: 1, scale: 1, rotation: 10, duration: 0.4, ease: "back.out(2.5)" }}, {s("100", 1) - 0.05:.3f});')
    sfx.append(("pop.mp3", s("100", 1) - 0.05, 0.72, 0.25))
    tp = s("por", 1) - 0.05
    js.append(f'      tl.to("{c} .nome, {c} .chips", {{ opacity: 0, y: -20, duration: 0.2 }}, {tp:.3f});')
    js.append(f'      tl.to("{c} #pola", {{ scale: .72, y: 15, rotation: -5, duration: 0.45, ease: "expo.inOut" }}, {tp:.3f});')
    js.append(f'      tl.to("{c} #selo", {{ scale: .75, x: -80, y: 30, duration: 0.45, ease: "expo.inOut" }}, {tp:.3f});')
    js.append(f'      tl.fromTo("{c} .apenas", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: -60, duration: 0.35, ease: "expo.out" }}, {tp + 0.1:.3f});')
    js.append(f'      tl.fromTo("{c} #preco", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {s("1", 1) - 0.05:.3f});')
    sfx.append(("whoosh-short.mp3", s("1", 1) - 0.2, 0.57, 0.3))
    js.append(f'      tl.fromTo("{c} #isso", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: -8, duration: 0.35, ease: "back.out(2.5)" }}, {s("é", 3) - 0.03:.3f});')
    sfx.append(("pop.mp3", s("é", 3) - 0.03, 0.72, 0.25))

    # 4) "Os primeiros cem clientes vão ter direito a um hambúrguer quase de graça"
    t0, t1 = C["balcao"], C["salao"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Os primeiros</div>'
                     '<div class="txt tit cem" style="top:240px;font-size:300px">0</div>'
                     '<div class="txt tit verm cli" style="top:540px;font-size:120px">CLIENTES</div>'
                     '<div class="txt ita gra" style="top:680px;font-size:84px">quase de graça</div>')
    entra(f"{c} .rot", t0 + 0.02)
    tc = s("primeiros") - 0.05
    js.append(f'      tl.fromTo("{c} .cem", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {tc:.3f});')
    js.append(f'      const cont = {{ v: 0 }}; tl.fromTo(cont, {{ v: 0 }}, {{ v: 100, duration: {s("100", 2) + 0.15 - tc:.3f}, ease: "power2.out", '
              f'onUpdate: () => {{ document.querySelector("{c} .cem").textContent = Math.round(cont.v); }} }}, {tc:.3f});')
    entra(f"{c} .cli", s("clientes") - 0.03, "{ opacity: 0, scale: 1.3 }", 0.3)
    entra(f"{c} .gra", s("quase") - 0.03, "{ opacity: 0, y: 20 }")

    # 5) "Mas atenção, é somente um por pessoa e é pra comer aqui na loja, hein?"
    t0, t1 = C["salao"], C["batata"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:190px">Mas</div>'
                     '<div class="txt tit verm at" style="top:275px;font-size:200px">ATENÇÃO</div>'
                     '<div class="passos" style="top:530px;left:0;width:1080px;align-items:center">'
                     '<div class="pill p1"><div class="num">1</div>só um por pessoa</div>'
                     '<div class="pill p2"><div class="num">2</div>pra comer aqui na loja</div></div>')
    entra(f"{c} .rot", t0 + 0.02)
    slam(f"{c} .at", s("atenção") - 0.03)
    entra(f"{c} .p1", s("somente") - 0.05, "{ opacity: 0, x: -60 }")
    entra(f"{c} .p2", s("comer") - 0.12, "{ opacity: 0, x: -60 }")
    sfx.extend([("click-soft.mp3", s("somente") - 0.05, 0.37, 0.3), ("click-soft.mp3", s("comer") - 0.12, 0.37, 0.3)])

    # 6) "Só lembrando que não acompanha a batata"
    t0, t1 = C["batata"], C["pegar"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Só lembrando</div>'
                     '<div class="txt tit na" style="top:250px;font-size:120px">NÃO ACOMPANHA</div>'
                     '<div class="txt tit bt" style="top:395px;font-size:220px">BATATA</div><div id="risco"></div>')
    entra(f"{c} .rot", t0 + 0.02)
    entra(f"{c} .na", s("não") - 0.05)
    entra(f"{c} .bt", s("batata") - 0.15, "{ opacity: 0, scale: 1.3 }", 0.3)
    js.append(f'      tl.fromTo("{c} #risco", {{ rotation: -4, scaleX: 0 }}, {{ rotation: -4, scaleX: 1, duration: 0.25, ease: "power3.out" }}, {s("batata") + 0.2:.3f});')
    sfx.append(("whoosh-short.mp3", s("batata") + 0.1, 0.57, 0.25))

    # 7) "E pra pegar o seu por um real, tem que postar e marcar a Tia Penha Burger no Instagram"
    t0, t1 = C["pegar"], C["hoje"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Pra pegar o seu</div>'
                     '<div class="txt tit pr" style="top:245px;font-size:130px">POR <span class="verm">R$ 1</span></div>'
                     '<div class="passos" style="top:420px">'
                     '<div class="pill p1"><div class="num">1</div>poste uma foto do lanche</div>'
                     '<div class="pill p2"><div class="num">2</div>marque <span class="arroba">@tiapenhaburger</span></div></div>')
    entra(f"{c} .rot", t0 + 0.02)
    entra(f"{c} .pr", s("por", 3) - 0.05, "{ opacity: 0, scale: 1.3 }", 0.3)
    entra(f"{c} .p1", s("postar") - 0.05, "{ opacity: 0, x: -60 }")
    entra(f"{c} .p2", s("marcar") - 0.05, "{ opacity: 0, x: -60 }")
    sfx.extend([("click-soft.mp3", s("postar") - 0.05, 0.37, 0.3), ("click-soft.mp3", s("marcar") - 0.05, 0.37, 0.3)])
    # moldura de câmera durante "postar e marcar"
    tc0 = C["camera"]
    cantos = "".join(f'<div class="canto" style="{p}"></div>' for p in [
        "left:90px;top:640px;border-top-width:5px;border-left-width:5px", "right:90px;top:640px;border-top-width:5px;border-right-width:5px",
        "left:90px;top:1480px;border-bottom-width:5px;border-left-width:5px", "right:90px;top:1480px;border-bottom-width:5px;border-right-width:5px"])
    c2 = clip(tc0, t1, cantos + '<div id="foco"></div><div id="exif"><b></b>FOTO · 1/125 · ISO 400</div>', trk=4)
    js.append(f'      tl.fromTo("{c2} .canto", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "expo.out" }}, {tc0 + 0.05:.3f});')
    js.append(f'      tl.fromTo("{c2} #foco", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power3.out" }}, {tc0 + 0.25:.3f});')
    js.append(f'      tl.to("{c2} #foco", {{ opacity: 0.3, duration: 0.12, yoyo: true, repeat: 3 }}, {tc0 + 0.6:.3f});')
    entra(f"{c2} #exif", tc0 + 0.1, "{ opacity: 0 }")
    js.append(f'      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: .85, duration: 0.05, yoyo: true, repeat: 1 }}, {s("marcar") - 0.2:.3f});')
    clip(s("marcar") - 0.25, s("marcar") + 0.1, '<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>', trk=6)
    sfx.append(("click-soft.mp3", s("marcar") - 0.2, 0.37, 0.45))

    # 8) "Começa hoje às seis da tarde"
    t0, t1 = C["hoje"], C["galera"]
    c = clip(t0, t1, '<div id="dia"><div class="rot" style="text-shadow:none">Começa</div>'
                     '<div class="tit hj" style="font-size:200px;margin-top:6px">HOJE</div>'
                     '<div class="tit verm nv" style="font-size:84px;margin:6px 0 26px">24 DE NOVEMBRO</div>'
                     '<div class="pill hr">a partir das 18h</div></div>')
    entra(f"{c} #dia", t0 + 0.02, "{ opacity: 0, y: 40, scale: .92 }", 0.45)
    slam(f"{c} .hj", s("hoje", 2) - 0.03)
    entra(f"{c} .nv", s("hoje", 2) + 0.25)
    entra(f"{c} .hr", s("6") - 0.05, "{ opacity: 0, scale: .7 }", 0.3, "back.out(2)")
    sfx.append(("pop.mp3", s("6") - 0.05, 0.72, 0.22))

    # 9) "Então já chama quem vai com você"
    t0, t1 = C["galera"], C["fim"]
    topo(t0, t1)
    c = clip(t0, t1, '<div class="txt rot" style="top:200px">Então já</div>'
                     '<div class="txt tit l1" style="top:245px;font-size:150px">CHAMA QUEM VAI</div>'
                     '<div class="txt tit verm l2" style="top:400px;font-size:150px">COM VOCÊ</div>')
    entra(f"{c} .rot", t0 + 0.02)
    entra(f"{c} .l1", s("chama") - 0.05)
    entra(f"{c} .l2", s("com", 1) - 0.05, "{ opacity: 0, scale: 1.3 }", 0.3)

    # 10) "e chega cedo porque é só pros cem primeiros" + fechamento
    t0, t1 = C["fim"], FIM
    tf = s("só", 2) - 0.05
    topo(t0, t1)
    c = clip(t0, tf + 0.25, '<div class="txt tit cc" style="top:250px;font-size:185px">CHEGA <span class="verm">CEDO</span></div>')
    slam(f"{c} .cc", s("chega") - 0.03)
    js.append(f'      tl.to("{c} .cc", {{ opacity: 0, y: -30, duration: 0.2 }}, {tf:.3f});')
    c = clip(tf, t1, '<div class="txt rot" style="top:200px">Black da Tia Penha</div>'
                     '<div class="txt tit sm" style="top:240px;font-size:190px">SMASH <span class="verm">R$ 1</span></div>'
                     '<div class="txt rot r2" style="top:445px;font-size:28px">24/11 · 18h · 100 primeiros</div>'
                     f'<div class="txt end" style="top:510px"><div class="endereco">{PINO}Av. Contagem, 1743 <small>Santa Inês · BH</small></div></div>')
    entra(f"{c} .rot:not(.r2)", tf + 0.05)
    slam(f"{c} .sm", tf + 0.08)
    entra(f"{c} .r2", s("100", 3) - 0.05)
    entra(f"{c} .end", s("100", 3) + 0.2, "{ opacity: 0, scale: .8 }", 0.35, "back.out(2)")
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
