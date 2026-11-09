"""Story 3 · Diferenciais, edição caprichada. Voz guia local (Curte BH). Rio do Sul fica fora de BH.
Fio condutor: o recheio passa pela chapa. Bacon, alcatra e coração em lockups, raio-x no corte do dog,
prensa, contador dos 11 especiais, marca e card. Tudo novo em relação aos anúncios de outubro.
Uso: python build.py [--sem-base]
"""
import json
import os
import sys
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comum"))
from hf import CARD_HTML, audios, pagina  # noqa: E402
from pipeline import RAIZ, Tempos, montar_base  # noqa: E402

AD = "dif"
T = Tempos(AD)
s, e = T.start, T.end
L = 0.06
with wave.open(os.path.join(RAIZ, AD, "assets", "audio", "narracao.wav")) as w:
    VOZ = w.getnframes() / w.getframerate()
FIM = round(VOZ + 1.1, 2)

c_chapa, c_pao, c_bacon = s("aqui") - L, s("antes") - L, s("bacon") - L
c_alc, c_cor, c_raio = s("alcatra") - L, s("coração") - L, s("por") - L
c_prensa, c_fecha, c_onze = s("aí") - L, s("e", 3) - L, s("são") - L
c_marca, c_cta = s("doguito", 2) - L, s("clica") - L

PLANOS = [
    dict(take="IMG_3095", ini=0.5, t=0.0),
    dict(take="IMG_3060", ini=3.0, t=c_chapa),
    dict(take="IMG_3068", ini=4.4, t=c_pao),
    dict(take="IMG_3085", ini=0.3, t=c_bacon),
    dict(take="IMG_3068", ini=7.0, t=c_alc),
    dict(take="IMG_3080", ini=1.2, t=c_cor),
    dict(take="IMG_3096", ini=35.2, t=c_raio, vel=0.85),
    dict(take="IMG_6227", ini=0.2, t=c_prensa),
    dict(take="IMG_6229", ini=0.3, t=c_fecha),
    dict(take="IMG_3094", ini=26.4, t=c_marca),
    dict(take="IMG_3089", ini=0.4, t=c_cta),
]

# raio-x: (rótulo, palavra, ocorrência, pílula x, y); os alvos vêm de rastrear.py
RAIO = [
    ("2 SALSICHAS", "duas", 1, 560, 1430),
    ("VINAGRETE", "vinagrete", 1, 70, 1120),
    ("MILHO", "milho", 1, 70, 700),
    ("ERVILHA", "ervilha", 1, 740, 560),
    ("BATATA PALHA", "batata", 1, 330, 470),
]
ESPECIAIS = ["ALCATRA", "BACON", "CORAÇÃO", "CALABRESA", "CHEDDAR", "REQUEIJÃO", "FRANGO", "OVO", "VEGETARIANO", "KIDS", "FRANGO C/ BACON"]

CSS = """
      :root { --y: #ffc61a; --r: #c9090f; }
      #topo { position: absolute; left: 0; right: 0; top: 0; height: 800px; background: linear-gradient(180deg, rgba(0,0,0,.6), rgba(0,0,0,.42) 55%, rgba(0,0,0,0)); }
      .lk { position: absolute; left: 70px; right: 70px; top: 290px; }
      .lb { font-family: "Plex Mono", monospace; font-weight: 500; font-size: 36px; letter-spacing: .16em; color: var(--y); text-transform: uppercase; }
      .an { font-family: "Anton", sans-serif; color: #fff; text-transform: uppercase; line-height: 1.02; letter-spacing: .005em; text-shadow: 0 6px 30px rgba(0,0,0,.45); }
      .it { font-family: "Instrument Serif", serif; font-style: italic; color: #fff; line-height: 1; text-shadow: 0 4px 22px rgba(0,0,0,.6); }
      .am { color: var(--y); }
      .selo { position: absolute; right: 70px; top: 660px; width: 196px; height: 196px; border-radius: 50%; background: var(--r); border: 6px solid var(--y);
              display: flex; flex-direction: column; align-items: center; justify-content: center; box-shadow: 0 14px 34px rgba(0,0,0,.4); }
      .selo i { font-family: "Plex Mono", monospace; font-style: normal; font-size: 22px; letter-spacing: .08em; color: #fff; }
      .selo b { font-family: "Anton", sans-serif; font-weight: 400; font-size: 66px; color: var(--y); line-height: 1.05; }
      #raio svg { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      #raio line { stroke: var(--y); stroke-width: 4; }
      #raio circle { fill: var(--y); stroke: #111; stroke-width: 3; }
      .pl { position: absolute; padding: 12px 24px; border-radius: 12px; background: #111; color: #fff; border: 3px solid var(--y); white-space: nowrap;
            font-family: "Anton", sans-serif; font-size: 50px; letter-spacing: .02em; box-shadow: 0 10px 26px rgba(0,0,0,.4); }
      #onze { position: absolute; inset: 0; background: var(--r); overflow: hidden; }
      #onze .fx { position: absolute; left: -60px; right: -60px; top: 150px; font-family: "Anton", sans-serif; font-size: 118px; line-height: 1.18; color: rgba(255,255,255,.13); white-space: nowrap; }
      #onze .num { position: absolute; left: 0; right: 0; top: 430px; height: 640px; text-align: center; }
      #onze .num span { position: absolute; left: 0; right: 0; font-family: "Anton", sans-serif; font-size: 620px; line-height: 1; color: var(--y); opacity: 0; text-shadow: 0 16px 0 rgba(0,0,0,.2); }
      #onze .sub { position: absolute; left: 0; right: 0; top: 1130px; text-align: center; font-family: "Anton", sans-serif; font-size: 140px; color: #fff; text-transform: uppercase; }
      #marca .logo { position: absolute; left: 415px; top: 300px; width: 250px; height: 250px; border-radius: 50%; border: 8px solid #fff; box-shadow: 0 16px 40px rgba(0,0,0,.45); background: #fff; }
      .pil { position: absolute; left: 0; right: 0; display: flex; justify-content: center; }
      .pil div { padding: 14px 34px; border-radius: 999px; background: #111; color: #fff; font-family: "Anton", sans-serif; font-size: 58px; letter-spacing: .02em; }
      .pil div.y { background: var(--y); color: #111; }
      #wipe { position: absolute; left: 0; top: -100px; width: 1500px; height: 2120px; background: linear-gradient(90deg, var(--r) 0 62%, var(--y) 62% 100%); }
"""


def lock(idc, ini, fim, html):
    return f'      <div id="{idc}" class="clip" data-start="{ini:.3f}" data-duration="{fim - ini:.3f}" data-track-index="3">{html}</div>'


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    c, js, sfx = [], [], []
    sobe = lambda sel, t, y=40, d=.32: js.append(f'      tl.fromTo("{sel}", {{ y: {y}, opacity: 0 }}, {{ y: 0, opacity: 1, duration: {d}, ease: "expo.out" }}, {t:.3f});')
    bate = lambda sel, t, sc=1.5: js.append(f'      tl.fromTo("{sel}", {{ scale: {sc}, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .26, ease: "power4.out" }}, {t:.3f});')
    selo = lambda sel, t: js.append(f'      tl.fromTo("{sel}", {{ scale: .3, rotation: -30, opacity: 0 }}, {{ scale: 1, rotation: 8, opacity: 1, duration: .36, ease: "back.out(2.2)" }}, {t:.3f});')

    c.append(f'      <div id="topo" class="clip" data-start="0" data-duration="{c_raio:.3f}" data-track-index="1"></div>')
    c.append(f'      <div id="topo2" class="clip" data-start="{c_prensa:.3f}" data-duration="{FIM - c_prensa:.3f}" data-track-index="1" style="position:absolute;left:0;right:0;top:0;height:800px;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,.42) 55%,rgba(0,0,0,0))"></div>')

    # gancho
    c.append(lock("a", 0, c_chapa, '<div class="lk"><div class="lb a1">Rio do Sul · SC</div><div class="it a2" style="font-size:132px;margin-top:14px">tem dog,</div>'
                                   '<div class="an am a3" style="font-size:172px;margin-top:6px">e tem Doguito</div></div>'))
    sobe("#a .a1", 0.0, 20, .2)
    sobe("#a .a2", 0.0, 30, .25)
    bate("#a .a3", s("e") - .03, 1.25)
    sfx.append(("impact-bass-1.mp3", s("e") - .03, 0.9, 0.22))

    # chapa
    c.append(lock("b", c_chapa, c_bacon, '<div class="lk"><div class="lb b1">Aqui o recheio</div><div class="an b2" style="font-size:112px;margin-top:10px">passa pela</div>'
                                         '<div class="an am b3" style="font-size:270px;margin-top:-6px">chapa</div><div class="it b4" style="font-size:96px;margin-top:-6px">antes de ir pro pão</div></div>'))
    sobe("#b .b1", c_chapa + .05, 20, .2)
    sobe("#b .b2", s("passa") - .05, 30, .24)
    bate("#b .b3", s("chapa") - .05)
    sobe("#b .b4", s("antes"), 26, .26)
    sfx += [("impact-bass-1.mp3", s("chapa") - .05, 0.8, 0.2)]

    # recheios (preços do anota.ai em 09/11/2026, validados pelo cliente)
    for i, (idc, t0, t1, nome, it, preco, tam, tit) in enumerate([
        ("c1", c_bacon, c_alc, "Bacon", "douradinho", "35", 260, 110),
        ("c2", c_alc, c_cor, "Alcatra", "picadinha", "44", 240, 110),
        ("c3", c_cor, c_raio, "Coração", "pra quem gosta de verdade", "45", 240, 84),
    ]):
        c.append(lock(idc, t0, t1, f'<div class="lk"><div class="lb x1">Recheio 0{i + 1}</div><div class="an x2" style="font-size:{tam}px;margin-top:{24 if nome == "Coração" else 4}px">{nome}</div>'
                                   f'<div class="it x3" style="font-size:{tit}px;margin-top:-8px">{it}</div></div>'
                                   f'<div class="selo"><i>DOG</i><b>R$ {preco}</b></div>'))
        bate(f"#{idc} .x2", t0 + .03, 1.3)
        sobe(f"#{idc} .x1", t0, 16, .18)
        sobe(f"#{idc} .x3", t0 + .22, 22, .22)
        selo(f"#{idc} .selo", t0 + .3)
        sfx += [("pop.mp3", t0 + .3, 0.3, 0.22)]

    # raio-x
    linhas, pilulas = [], []
    trilhas = json.load(open(os.path.join(RAIZ, AD, "raio_trilhas.json"), encoding="utf-8"))
    for i, (txt, w, n, px, py) in enumerate(RAIO):
        t = s(w, n) - .04
        tr = [p for p in trilhas[txt] if p[0] >= t - .1]
        tx, ty = tr[0][1], tr[0][2]
        linhas.append(f'<line id="ln{i}" x1="{tx}" y1="{ty}" x2="{px + 80}" y2="{py + 30}" /><circle id="pt{i}" cx="{tx}" cy="{ty}" r="13" />')
        pilulas.append(f'<div id="pl{i}" class="pl" style="left:{px}px;top:{py}px">{txt}</div>')
        js.append(f'      tl.fromTo("#pt{i}", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: .2, ease: "back.out(3)" }}, {t:.3f});')
        js.append(f'      tl.fromTo("#ln{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: .12 }}, {t:.3f});')
        js.append(f'      tl.fromTo("#pl{i}", {{ scale: .6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .24, ease: "back.out(2.4)" }}, {t + .04:.3f});')
        for (ta, xa, ya), (tb, xb, yb) in zip(tr, tr[1:]):
            js.append(f'      tl.to("#pt{i}", {{ attr: {{ cx: {xb}, cy: {yb} }}, duration: {tb - ta:.2f}, ease: "none" }}, {ta:.2f});')
            js.append(f'      tl.to("#ln{i}", {{ attr: {{ x1: {xb}, y1: {yb} }}, duration: {tb - ta:.2f}, ease: "none" }}, {ta:.2f});')
        sfx.append(("click.mp3", t, 0.2, 0.2))
    c.append(lock("raio", c_raio, c_prensa, f'<div class="lk" style="top:300px"><div class="lb r1" style="color:#fff;background:#111;display:inline-block;padding:8px 18px">Raio-x do dog</div></div>'
                                            f'<svg viewBox="0 0 1080 1920">{"".join(linhas)}</svg>{"".join(pilulas)}'))
    sobe("#raio .r1", c_raio + .08, 16, .2)

    # prensa
    c.append(lock("p", c_prensa, c_onze, '<div class="lk"><div class="lb p1">Aí o pão vai pra</div><div class="an am p2" style="font-size:250px;margin-top:2px">prensa</div>'
                                         '<div class="it p3" style="font-size:112px;margin-top:-4px">e fecha tudo</div></div>'))
    sobe("#p .p1", c_prensa + .05, 18, .2)
    bate("#p .p2", s("prensa") - .05)
    sobe("#p .p3", s("e", 3), 24, .24)
    sfx.append(("impact-bass-1.mp3", s("prensa") - .05, 0.7, 0.18))

    # 11 especiais
    linhas_fx = "<br>".join(" · ".join(ESPECIAIS[i:] + ESPECIAIS[:i]) for i in range(0, 11, 2))
    nums = "".join(f'<span id="n{k}">{k}</span>' for k in range(1, 12))
    c.append(lock("o", c_onze, c_marca, f'<div id="onze"><div class="fx">{linhas_fx}</div><div class="num">{nums}</div><div class="sub">dogs especiais</div></div>'))
    t_conta = c_onze + .02
    passo = 0.045
    for k in range(1, 12):
        t = t_conta + (k - 1) * passo
        js.append(f'      tl.set("#n{k}", {{ opacity: 1 }}, {t:.3f});')
        if k < 11:
            js.append(f'      tl.set("#n{k}", {{ opacity: 0 }}, {t + passo:.3f});')
    js.append(f'      tl.fromTo("#n11", {{ scale: 1.25 }}, {{ scale: 1, duration: .3, ease: "power4.out" }}, {t_conta + 10 * passo:.3f});')
    js.append(f'      tl.fromTo("#onze .fx", {{ x: -30 }}, {{ x: -210, duration: {c_marca - c_onze:.3f}, ease: "none" }}, {c_onze:.3f});')
    sobe("#onze .sub", s("dogs") - .05, 30, .24)
    sfx.append(("impact-bass-1.mp3", t_conta + 10 * passo, 0.8, 0.24))

    # marca
    c.append(lock("marca", c_marca, c_cta, '<img class="logo" src="assets/img/logo.png" alt="" /><div class="pil m1" style="top:590px"><div>Taboão · Rio do Sul</div></div>'
                                           '<div class="pil m2" style="top:700px"><div class="y">Todo dia</div></div>'))
    js.append(f'      tl.fromTo("#marca .logo", {{ scale: .4, rotation: -60, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: .45, ease: "back.out(1.8)" }}, {c_marca + .06:.3f});')
    sobe("#marca .m1", s("lá") - .04, 24, .24)
    sobe("#marca .m2", s("todo") - .04, 24, .24)
    sfx += [("sparkle.mp3", c_marca + .06, 0.8, 0.14), ("pop.mp3", s("todo") - .04, 0.3, 0.2)]

    # fechamento
    c.append(lock("cta", c_cta, FIM, f'<div class="lk" style="text-align:center"><div class="an t1" style="font-size:118px">escolhe o teu</div><div class="an am t2" style="font-size:236px;margin-top:-4px">recheio</div></div>{CARD_HTML}'))
    sobe("#cta .t1", s("escolhe") - .08, 26, .24)
    bate("#cta .t2", s("recheio") - .22)
    js.append(f"      igEntra({s('clica') - .02:.3f});")
    sfx.append(("click-soft.mp3", s("clica") - .02, 0.37, 0.3))

    # varredura vermelha e amarela nas viradas de bloco
    c.append(f'      <div id="wipes" class="clip" data-start="0" data-duration="{FIM:.3f}" data-track-index="8" data-layout-allow-overflow style="position:absolute;inset:0;overflow:hidden;pointer-events:none"><div id="wipe"></div></div>')
    js.append('      tl.set("#wipe", { x: -1800, skewX: -10 }, 0);')
    for t in (c_chapa, c_raio, c_prensa, c_onze, c_marca):
        js.append(f'      tl.fromTo("#wipe", {{ x: -1800, skewX: -10 }}, {{ x: 1400, skewX: -10, duration: .42, ease: "power2.inOut" }}, {t - .21:.3f});')
        sfx.append(("whoosh-short.mp3", t - .2, 0.5, 0.2))

    pagina(AD, FIM, CSS, "\n".join(c), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("dif ok", FIM)


if __name__ == "__main__":
    main()
