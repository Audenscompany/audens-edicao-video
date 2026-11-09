"""Story 2 · Concorrência, edição média. Voz @sampadicas.
Tela dividida: em cima o "dog comum" é um desenho cinza (não mostra produto de ninguém), embaixo a Doguito de verdade.
O placar sobe a cada rodada; no preço o painel sobe e a Doguito toma a tela inteira.
Uso: python build.py [--sem-base]
"""
import os
import sys
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comum"))
from hf import CARD_HTML, audios, pagina  # noqa: E402
from pipeline import BRUTOS, RAIZ, Tempos, montar_base  # noqa: E402

AD = "conc"
T = Tempos(AD)
s, e = T.start, T.end
L = 0.06
with wave.open(os.path.join(RAIZ, AD, "assets", "audio", "narracao.wav")) as w:
    VOZ = w.getnframes() / w.getframerate()
FIM = round(VOZ + 1.1, 2)
SPLIT = 720  # altura do painel de cima


def metade(y=380):
    """Recorta a faixa de baixo do quadro 9:16 sem zoom e encosta na parte inferior da tela."""
    return f"crop=1080:{1920 - SPLIT}:0:{y},pad=1080:1920:0:{SPLIT}"


B9265 = "IMG_9265"  # takes/IMG_9265.mp4 (pasta MATERIAIS DOGUITO no Drive; materiais_brutos foi esvaziada)
r1, d1 = s("no", 1), s("na", 1)
r2, d2 = s("no", 2), s("na", 3)   # "na" 2 é "na primeira mordida"
r3, d3 = s("no", 3), s("na", 4)
t_preco = s("tradicional") - 0.12
t_marca = s("doguito", 5)
t_cta = s("clica")

PLANOS = [
    dict(take="IMG_3096", ini=34.8, t=0.0, vf=metade(560)),
    dict(take="IMG_3064", ini=2.2, t=d1 - L, vf=metade(120)),            # duas salsichas saindo da panela
    dict(take="IMG_3068", ini=0.0, t=d2 - L, vel=0.75, vf=metade(620)),            # vinagrete, milho, ervilha
    dict(take=B9265, ini=0.6, t=s("muita") - L, vf=metade(300)),         # batata palha
    dict(take="IMG_3068", ini=7.0, t=s("alcatra") - L, vf=metade(400)),  # alcatra
    dict(take="IMG_3084", ini=2.0, t=s("bacon") - L, vf=metade(480)),    # bacon
    dict(take="IMG_3079", ini=1.0, t=s("coração") - L, vf=metade(300)),  # coração
    dict(take="IMG_3060", ini=3.0, t=s("tudo") - L, vf=metade(380)),     # chapa
    dict(take=B9265, ini=3.15, t=t_preco - L),                            # tradicional pronto, tela cheia
    dict(take="IMG_3094", ini=26.4, t=t_marca - L),                      # dog aberto até o fim
]

DESENHO = """<svg id="dg" viewBox="40 76 560 200">
  <g id="s1" fill="none" stroke="#55534e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M70 150c0-40 40-62 120-62h260c80 0 120 22 120 62" fill="#cfcbc2"/>
    <rect x="52" y="146" width="536" height="46" rx="23" fill="#a9a59b"/>
    <path d="M70 196c0 34 40 52 120 52h260c80 0 120-18 120-52z" fill="#cfcbc2"/>
  </g>
  <g id="s2" fill="none" stroke="#55534e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M70 150c0-40 40-62 120-62h170l24 30 34-34 30 24 26-20c60 2 96 24 96 62" fill="#cfcbc2"/>
    <rect x="52" y="146" width="330" height="46" rx="23" fill="#a9a59b"/>
    <path d="M70 196c0 34 40 52 120 52h170l20-26 30 24 34-30 24 24c52-4 102-22 102-44z" fill="#cfcbc2"/>
    <path d="M470 120l10 10M520 262l8 8M430 276l6 6"/>
  </g>
  <g id="s3" fill="none" stroke="#55534e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M90 190h460l-40 62H130z" fill="#cfcbc2"/>
    <path d="M250 176l8 8M330 170l6 6M392 180l8 8"/>
  </g>
</svg>"""

CSS = f"""
      :root {{ --y: #ffc61a; --r: #c9090f; --cinza: #e2dfd8; --tinta: #3f3d39; }}
      #painel {{ position: absolute; left: 0; top: 0; width: 1080px; height: {SPLIT}px; background: var(--cinza); }}
      #painel .rot {{ position: absolute; left: 0; right: 0; top: 238px; text-align: center; font-family: "Anton", sans-serif; font-size: 58px; letter-spacing: .04em; color: var(--tinta); }}
      #painel svg {{ position: absolute; left: 180px; top: 306px; width: 720px; height: 257px; }}
      #painel svg g {{ opacity: 0; }}
      .fr {{ position: absolute; left: 0; right: 0; top: 556px; text-align: center; font-family: "Anton", sans-serif; font-size: 80px; color: var(--tinta); text-transform: uppercase; opacity: 0; }}
      #escuro {{ position: absolute; left: 0; top: {SPLIT}px; width: 1080px; height: {1920 - SPLIT}px; background: #000; opacity: 0; }}
      #vela {{ position: absolute; left: 0; top: 0; width: 1080px; height: {SPLIT}px; background: rgba(226,223,216,.72); opacity: 0; }}
      #placar {{ position: absolute; left: 0; right: 0; top: {SPLIT - 62}px; display: flex; justify-content: center; }}
      #placar .pl {{ display: flex; align-items: center; gap: 20px; padding: 12px 36px; border-radius: 18px; background: #111; box-shadow: 0 12px 30px rgba(0,0,0,.35); font-family: "Anton", sans-serif; font-size: 50px; color: #fff; }}
      #placar .pl span.c {{ color: #9b9890; }}
      #placar .dg {{ position: relative; width: 56px; height: 84px; overflow: hidden; }}
      #placar .dg b {{ position: absolute; inset: 0; text-align: center; font-weight: 400; font-size: 76px; line-height: 84px; color: var(--y); opacity: 0; }}
      #placar .zero {{ font-size: 76px; color: #9b9890; width: 50px; text-align: center; }}
      .gr {{ position: absolute; left: 60px; right: 60px; top: 1120px; text-align: center; }}
      .gr .an {{ display: inline-block; padding: 6px 30px 12px; border-radius: 16px; background: rgba(17,17,17,.9); font-family: "Anton", sans-serif; text-transform: uppercase; color: var(--y); font-size: 124px; line-height: 1.08; }}
      .tags {{ position: absolute; left: 0; right: 0; top: 1130px; display: flex; flex-wrap: wrap; justify-content: center; gap: 16px 18px; padding: 0 70px; }}
      .tag {{ display: flex; align-items: center; gap: 12px; padding: 12px 26px; border-radius: 14px; background: var(--y); color: #111; font-family: "Anton", sans-serif; font-size: 58px; text-transform: uppercase; opacity: 0; box-shadow: 0 10px 24px rgba(0,0,0,.35); }}
      #preco {{ position: absolute; left: 0; right: 0; top: 300px; display: flex; flex-direction: column; align-items: center; }}
      #preco .lb {{ font-family: "Plex Mono", monospace; font-size: 38px; letter-spacing: .14em; color: #fff; background: #111; padding: 10px 22px; }}
      #preco .vl {{ margin-top: 14px; padding: 6px 44px 14px; background: var(--r); border: 8px solid var(--y); border-radius: 22px; font-family: "Anton", sans-serif; font-size: 190px; color: #fff; line-height: 1.08; transform-origin: 50% 50%; }}
      #fim3 {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; }}
      #fim3 .pl3 {{ display: inline-block; padding: 16px 44px; border-radius: 20px; background: #111; font-family: "Anton", sans-serif; font-size: 66px; color: #fff; }}
      #fim3 .pl3 b {{ font-weight: 400; color: var(--y); }}
      #fim3 .lc {{ margin-top: 20px; font-family: "Instrument Serif", serif; font-style: italic; font-size: 88px; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      #topof {{ position: absolute; left: 0; right: 0; top: 0; height: 760px; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,.35) 60%, rgba(0,0,0,0)); }}
"""


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    c, js, sfx = [], [], []
    add = js.append

    # painel de cima e seus estados
    frases = [("f1", "Uma salsicha", r1 + .1, d1 - .02), ("f2", "O recheio some", r2 + .1, d2 - .02), ("f3", "Acabou aí", r3 + .1, d3 - .02)]
    fr_html = "".join(f'<div id="{i}" class="fr">{t}</div>' for i, t, _, _ in frases)
    c.append(f'      <div id="escuro" class="clip" data-start="0" data-duration="{t_preco:.3f}" data-track-index="2"></div>')
    c.append(f'      <div id="painelbox" class="clip" data-start="0" data-duration="{t_preco + .4:.3f}" data-track-index="3" data-layout-allow-overflow style="position:absolute;inset:0">'
             f'<div id="painel"><div class="rot">DOG COMUM</div>{DESENHO}{fr_html}<div id="vela"></div></div></div>')
    add('      tl.set("#s1", { opacity: 1 }, 0);')
    for g0, g1, t in (("#s1", "#s2", r2), ("#s2", "#s3", r3)):
        add(f'      tl.set("{g0}", {{ opacity: 0 }}, {t:.3f});')
        add(f'      tl.set("{g1}", {{ opacity: 1 }}, {t:.3f});')
        add(f'      tl.fromTo("#dg", {{ x: -8 }}, {{ x: 0, duration: .22, ease: "elastic.out(1,.35)" }}, {t:.3f});')
    for i, _, t0, t1 in frases:
        add(f'      tl.fromTo("#{i}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: .18, ease: "power2.out" }}, {t0:.3f});')
        add(f'      tl.to("#{i}", {{ opacity: 0, duration: .1 }}, {t1:.3f});')
        sfx.append(("click.mp3", t0, 0.2, 0.14))
    # foco: quem fala fica aceso, o outro apaga
    for t in (r1, r2, r3):
        add(f'      tl.to("#escuro", {{ opacity: .62, duration: .14 }}, {t - .04:.3f});')
        add(f'      tl.to("#vela", {{ opacity: 0, duration: .14 }}, {t - .04:.3f});')
    for t in (d1, d2, d3):
        add(f'      tl.to("#escuro", {{ opacity: 0, duration: .12 }}, {t - .06:.3f});')
        add(f'      tl.to("#vela", {{ opacity: 1, duration: .12 }}, {t - .06:.3f});')
    add(f'      tl.to("#painel", {{ y: -{SPLIT + 40}, duration: .4, ease: "power3.in" }}, {t_preco - .1:.3f});')
    sfx.append(("whoosh-short.mp3", t_preco - .1, 0.5, 0.22))

    # gancho, já na tela no primeiro quadro
    c.append(f'      <div id="g0" class="clip gr" data-start="0" data-duration="{r1:.3f}" data-track-index="4"><div class="an" style="font-size:150px">ou Doguito?</div></div>')

    # o que a Doguito tem, em cada rodada
    c.append(f'      <div id="g1" class="clip gr" data-start="{d1:.3f}" data-duration="{r2 - d1:.3f}" data-track-index="4"><div class="an">Duas salsichas</div></div>')
    add(f'      tl.fromTo("#g1 .an", {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .24, ease: "power4.out" }}, {d1 + .1:.3f});')
    tags = [("Vinagrete", "vinagrete", 1), ("Milho", "milho", 1), ("Ervilha", "ervilha", 1), ("Batata palha", "batata", 1)]
    h = "".join(f'<div id="tg{i}" class="tag">{t}</div>' for i, (t, _, _) in enumerate(tags))
    c.append(f'      <div id="g2" class="clip tags" data-start="{d2:.3f}" data-duration="{r3 - d2:.3f}" data-track-index="4">{h}</div>')
    for i, (_, w_, n) in enumerate(tags):
        t = s(w_, n) - .04
        add(f'      tl.fromTo("#tg{i}", {{ scale: .6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .22, ease: "back.out(2.2)" }}, {t:.3f});')
        sfx.append(("pop.mp3", t, 0.3, 0.18))
    tags = [("Alcatra", "alcatra", 1), ("Bacon", "bacon", 1), ("Coração", "coração", 1), ("Na chapa", "chapa", 1)]
    h = "".join(f'<div id="th{i}" class="tag">{t}</div>' for i, (t, _, _) in enumerate(tags))
    c.append(f'      <div id="g3" class="clip tags" data-start="{d3:.3f}" data-duration="{t_preco - d3:.3f}" data-track-index="4">{h}</div>')
    for i, (_, w_, n) in enumerate(tags):
        t = s(w_, n) - .04
        add(f'      tl.fromTo("#th{i}", {{ scale: .6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .22, ease: "back.out(2.2)" }}, {t:.3f});')
        sfx.append(("pop.mp3", t, 0.3, 0.18))

    # placar
    pontos = [(1, s("duas")), (2, s("palha") - .05), (3, s("chapa"))]
    digs = "".join(f'<b id="p{k}">{k}</b>' for k, _ in pontos)
    c.append(f'      <div id="placar" class="clip" data-start="0" data-duration="{t_preco - .12:.3f}" data-track-index="6" style="position:absolute;left:0;right:0;top:{SPLIT - 62}px;display:flex;justify-content:center"><div class="pl">'
             f'<span class="c">COMUM</span><span class="zero">0</span><span class="c">×</span><div class="dg"><b id="p0">0</b>{digs}</div><span>DOGUITO</span></div></div>')
    add('      tl.set("#p0", { opacity: 1 }, 0);')
    add('      tl.fromTo("#placar .pl", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .3, ease: "back.out(2)" }, 0.5);')
    for k, t in pontos:
        add(f'      tl.fromTo("#p{k - 1}", {{ yPercent: 0, opacity: 1 }}, {{ yPercent: -100, opacity: 0, duration: .2, ease: "power2.in", immediateRender: false }}, {t:.3f});')
        add(f'      tl.fromTo("#p{k}", {{ yPercent: 100, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: .24, ease: "back.out(2)", immediateRender: false }}, {t + .12:.3f});')
        sfx.append(("sparkle.mp3", t + .1, 0.6, 0.13))

    # preço
    t_vl = s("27") - .1
    c.append(f'      <div id="topof" class="clip" data-start="{t_preco:.3f}" data-duration="{FIM - t_preco:.3f}" data-track-index="2"></div>')
    c.append(f'      <div id="preco" class="clip" data-start="{t_preco:.3f}" data-duration="{t_marca - .1 - t_preco:.3f}" data-track-index="5"><div class="lb">DOG TRADICIONAL</div><div class="vl">R$ 27</div></div>')
    add(f'      tl.fromTo("#preco .lb", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .24, ease: "power3.out" }}, {t_preco + .18:.3f});')
    add(f'      tl.fromTo("#preco .vl", {{ scale: 1.6, opacity: 0, rotation: -5 }}, {{ scale: 1, opacity: 1, rotation: -2, duration: .28, ease: "power4.out" }}, {t_vl:.3f});')
    sfx.append(("impact-bass-1.mp3", t_vl, 0.8, 0.22))

    # placar final e fechamento
    c.append(f'      <div id="fim3" class="clip" data-start="{t_marca - .1:.3f}" data-duration="{FIM - t_marca + .1:.3f}" data-track-index="5"><div class="pl3">COMUM 0 × <b>3 DOGUITO</b></div><div class="lc">no Taboão, em Rio do Sul</div></div>')
    add(f'      tl.fromTo("#fim3 .pl3", {{ scale: .7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .3, ease: "back.out(2)" }}, {t_marca - .08:.3f});')
    add(f'      tl.fromTo("#fim3 .lc", {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .26, ease: "power3.out" }}, {s("no", 4) - .02:.3f});')
    c.append(f'      <div id="card" class="clip" data-start="{t_cta - .05:.3f}" data-duration="{FIM - t_cta + .05:.3f}" data-track-index="7">{CARD_HTML}</div>')
    add(f"      igEntra({t_cta - .03:.3f});")
    sfx += [("pop.mp3", t_marca - .08, 0.3, 0.22), ("click-soft.mp3", t_cta - .03, 0.37, 0.3)]

    pagina(AD, FIM, CSS, "\n".join(c), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("conc ok", FIM)


if __name__ == "__main__":
    main()
