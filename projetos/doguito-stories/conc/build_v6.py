"""Story 2 · Concorrência, edição média. Voz @sampadicas.
Tela dividida: em cima a "ficha do comum", só tipografia (nada de desenho nem foto de produto de ninguém): a frase do
comum em cinza e um traço vermelho que a risca quando a Doguito responde; embaixo a Doguito de verdade.
v6 (11/11/2026): saiu o desenho do dog (o Arthur achou artificial); etiquetas escuras com check, placar em pílula e
preço sem cara de encarte. A v5 está em build_v5.py.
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

CSS = f"""
      :root {{ --y: #ffc61a; --r: #d4161b; --papel: #e9e6df; --tinta: #2b2a27; --apagado: #8e8a82; }}
      #painel {{ position: absolute; left: 0; top: 0; width: 1080px; height: {SPLIT}px; overflow: hidden;
                 background: radial-gradient(120% 90% at 50% 40%, #f1eee8 0%, var(--papel) 60%, #dcd8cf 100%); }}
      #grao {{ position: absolute; inset: 0; opacity: .32; mix-blend-mode: multiply; background-image: url("assets/img/grao.png"); }}
      #painel .topo {{ position: absolute; left: 90px; right: 90px; top: 236px; display: flex; justify-content: space-between; align-items: center;
                       font-family: "Plex Mono", monospace; font-size: 30px; letter-spacing: .18em; color: var(--tinta); text-transform: uppercase; }}
      #painel .topo .rd {{ position: relative; width: 300px; height: 40px; text-align: right; color: var(--apagado); }}
      #painel .topo .rd i {{ position: absolute; right: 0; top: 0; font-style: normal; opacity: 0; }}
      #painel .fio {{ position: absolute; left: 90px; right: 90px; top: 292px; height: 3px; background: var(--tinta); opacity: .85; transform-origin: 0 50%; }}
      .st {{ position: absolute; left: 0; right: 0; top: 330px; height: 300px; display: flex; flex-direction: column; align-items: center; justify-content: center; opacity: 0; }}
      .st span {{ position: relative; font-family: "Anton", sans-serif; font-size: 168px; line-height: 1; color: var(--apagado); text-transform: uppercase; letter-spacing: .005em; white-space: nowrap; }}
      .st svg {{ position: absolute; left: -40px; top: 50%; width: calc(100% + 80px); height: 90px; transform: translateY(-38%); overflow: visible; }}
      .st svg path {{ fill: none; stroke: var(--r); stroke-width: 15; stroke-linecap: round; }}
      #c0 span {{ color: var(--tinta); font-size: 190px; }}
      #c0 .vs {{ margin-top: 6px; font-family: "Instrument Serif", serif; font-style: italic; font-size: 64px; color: var(--apagado); }}
      #escuro {{ position: absolute; left: 0; top: {SPLIT}px; width: 1080px; height: {1920 - SPLIT}px; background: #000; opacity: 0; }}
      #vela {{ position: absolute; left: 0; top: 0; width: 1080px; height: {SPLIT}px; background: rgba(233,230,223,.55); opacity: 0; }}
      #placar .pl {{ display: flex; align-items: center; gap: 18px; padding: 10px 30px 10px 34px; border-radius: 999px; background: #121212;
                     border: 2px solid rgba(255,255,255,.12); box-shadow: 0 14px 34px rgba(0,0,0,.4); font-family: "Anton", sans-serif; font-size: 44px; color: #fff; letter-spacing: .02em; }}
      #placar .pl span.c {{ color: #8f8c86; }}
      #placar .dg {{ position: relative; width: 52px; height: 78px; overflow: hidden; }}
      #placar .dg b {{ position: absolute; inset: 0; text-align: center; font-weight: 400; font-size: 70px; line-height: 78px; color: var(--y); opacity: 0; }}
      #placar .zero {{ font-size: 70px; color: #8f8c86; width: 46px; text-align: center; }}
      #placar .x {{ color: #5d5a55; font-size: 34px; }}
      .gr {{ position: absolute; left: 60px; right: 60px; top: 1110px; text-align: center; }}
      .gr .an {{ display: inline-flex; align-items: center; gap: 22px; padding: 8px 36px 14px; border-radius: 22px; background: rgba(14,14,14,.86);
                 font-family: "Anton", sans-serif; text-transform: uppercase; color: var(--y); font-size: 118px; line-height: 1.06; box-shadow: 0 18px 40px rgba(0,0,0,.35); }}
      .ck {{ flex: none; display: inline-flex; align-items: center; justify-content: center; width: 64px; height: 64px; border-radius: 50%; background: var(--y); }}
      .ck svg {{ width: 38px; height: 38px; }}
      .ck svg path {{ fill: none; stroke: #121212; stroke-width: 3.2; stroke-linecap: round; stroke-linejoin: round; }}
      .tags {{ position: absolute; left: 0; right: 0; top: 1120px; display: flex; flex-wrap: wrap; justify-content: center; gap: 18px 18px; padding: 0 80px; }}
      .tag {{ display: flex; align-items: center; gap: 14px; padding: 10px 28px 10px 12px; border-radius: 999px; background: rgba(14,14,14,.86);
              color: #fff; font-family: "Anton", sans-serif; font-size: 54px; text-transform: uppercase; letter-spacing: .01em; opacity: 0; box-shadow: 0 12px 28px rgba(0,0,0,.35); }}
      .tag .ck {{ width: 52px; height: 52px; }}
      .tag .ck svg {{ width: 30px; height: 30px; }}
      #preco {{ position: absolute; left: 0; right: 0; top: 300px; display: flex; flex-direction: column; align-items: center; }}
      #preco .lb {{ font-family: "Plex Mono", monospace; font-size: 34px; letter-spacing: .18em; color: #fff; background: rgba(14,14,14,.86); padding: 10px 24px; border-radius: 10px; }}
      #preco .vl {{ position: relative; margin-top: 6px; font-family: "Anton", sans-serif; font-size: 230px; line-height: 1.04; color: #fff; text-shadow: 0 10px 40px rgba(0,0,0,.55); }}
      #preco .vl small {{ font-size: 96px; margin-right: 16px; vertical-align: .95em; color: var(--y); }}
      #preco .sub {{ position: absolute; left: 4%; right: 4%; bottom: 18px; height: 18px; border-radius: 9px; background: var(--y); transform-origin: 0 50%; z-index: -1; }}
      #fim3 {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; }}
      #fim3 .pl3 {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 40px; border-radius: 999px; background: #121212; border: 2px solid rgba(255,255,255,.12); font-family: "Anton", sans-serif; font-size: 64px; color: #fff; }}
      #fim3 .pl3 .c {{ color: #8f8c86; }}
      #fim3 .pl3 b {{ font-weight: 400; color: var(--y); }}
      #fim3 .lc {{ margin-top: 20px; font-family: "Instrument Serif", serif; font-style: italic; font-size: 88px; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,.7); }}
      #topof {{ position: absolute; left: 0; right: 0; top: 0; height: 760px; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,.35) 60%, rgba(0,0,0,0)); }}
"""
CK = '<span class="ck"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7"/></svg></span>'
RISCO = '<svg viewBox="0 0 1000 90" preserveAspectRatio="none"><path pathLength="1" d="M10 52 C 180 30, 330 64, 500 44 S 820 28, 990 46"/></svg>'


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    c, js, sfx = [], [], []
    add = js.append

    # painel de cima: ficha do comum, só tipografia
    frases = [("c1", "1 salsicha", r1, r2, d1), ("c2", "Recheio some", r2, r3, d2), ("c3", "Acabou aí", r3, t_preco, d3)]
    st = '<div id="c0" class="st"><span>Dog comum</span><div class="vs">ou…</div></div>'
    st += "".join(f'<div id="{i}" class="st"><span style="font-size:{148 if len(t) > 10 else 168}px">{t}{RISCO}</span></div>' for i, t, _, _, _ in frases)
    rd = "".join(f'<i id="rd{k}">rodada {k}/3</i>' for k in (1, 2, 3))
    c.append(f'      <div id="escuro" class="clip" data-start="0" data-duration="{t_preco:.3f}" data-track-index="2"></div>')
    c.append(f'      <div id="painelbox" class="clip" data-start="0" data-duration="{t_preco + .4:.3f}" data-track-index="3" data-layout-allow-overflow style="position:absolute;inset:0">'
             f'<div id="painel"><div id="grao"></div><div class="topo"><span>Dog comum</span><span class="rd">{rd}</span></div><div class="fio"></div><div id="vela"></div>{st}</div></div>')
    add('      tl.set("#c0", { opacity: 1 }, 0);')
    add('      tl.set("#painel .topo", { opacity: 0 }, 0);')
    add('      tl.set("#painel .fio", { scaleX: 0 }, 0);')
    add(f'      tl.to("#painel .topo", {{ opacity: 1, duration: .2 }}, {r1 - .02:.3f});')
    add(f'      tl.to("#painel .fio", {{ scaleX: 1, duration: .36, ease: "power3.out" }}, {r1 - .02:.3f});')
    add(f'      tl.to("#c0", {{ opacity: 0, y: -16, duration: .14 }}, {r1 - .06:.3f});')
    for k, (i, _, t0, t1, tr) in enumerate(frases, 1):
        add(f'      tl.set("#{i} path", {{ strokeDasharray: 1, strokeDashoffset: 1 }}, 0);')
        add(f'      tl.fromTo("#{i}", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: .22, ease: "power3.out" }}, {t0 + .02:.3f});')
        add(f'      tl.to("#{i} path", {{ strokeDashoffset: 0, duration: .32, ease: "power2.inOut" }}, {tr + .04:.3f});')
        add(f'      tl.to("#{i}", {{ opacity: 0, y: -16, duration: .12 }}, {t1 - .08:.3f});')
        add(f'      tl.set("#rd{k}", {{ opacity: 1 }}, {t0:.3f});')
        if k < 3:
            add(f'      tl.set("#rd{k}", {{ opacity: 0 }}, {t1:.3f});')
        sfx.append(("click.mp3", t0 + .02, 0.2, 0.14))
        sfx.append(("whoosh-short.mp3", tr + .04, 0.4, 0.1))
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
    c.append(f'      <div id="g1" class="clip gr" data-start="{d1:.3f}" data-duration="{r2 - d1:.3f}" data-track-index="4"><div class="an">{CK}Duas salsichas</div></div>')
    add(f'      tl.fromTo("#g1 .an", {{ scale: 1.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .24, ease: "power4.out" }}, {d1 + .1:.3f});')
    tags = [("Vinagrete", "vinagrete", 1), ("Milho", "milho", 1), ("Ervilha", "ervilha", 1), ("Batata palha", "batata", 1)]
    h = "".join(f'<div id="tg{i}" class="tag">{CK}{t}</div>' for i, (t, _, _) in enumerate(tags))
    c.append(f'      <div id="g2" class="clip tags" data-start="{d2:.3f}" data-duration="{r3 - d2:.3f}" data-track-index="4">{h}</div>')
    for i, (_, w_, n) in enumerate(tags):
        t = s(w_, n) - .04
        add(f'      tl.fromTo("#tg{i}", {{ scale: .6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .22, ease: "back.out(2.2)" }}, {t:.3f});')
        sfx.append(("pop.mp3", t, 0.3, 0.18))
    tags = [("Alcatra", "alcatra", 1), ("Bacon", "bacon", 1), ("Coração", "coração", 1), ("Na chapa", "chapa", 1)]
    h = "".join(f'<div id="th{i}" class="tag">{CK}{t}</div>' for i, (t, _, _) in enumerate(tags))
    c.append(f'      <div id="g3" class="clip tags" data-start="{d3:.3f}" data-duration="{t_preco - d3:.3f}" data-track-index="4">{h}</div>')
    for i, (_, w_, n) in enumerate(tags):
        t = s(w_, n) - .04
        add(f'      tl.fromTo("#th{i}", {{ scale: .6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .22, ease: "back.out(2.2)" }}, {t:.3f});')
        sfx.append(("pop.mp3", t, 0.3, 0.18))

    # placar
    pontos = [(1, s("duas")), (2, s("palha") - .05), (3, s("chapa"))]
    digs = "".join(f'<b id="p{k}">{k}</b>' for k, _ in pontos)
    c.append(f'      <div id="placar" class="clip" data-start="0" data-duration="{t_preco - .12:.3f}" data-track-index="6" style="position:absolute;left:0;right:0;top:{SPLIT - 62}px;display:flex;justify-content:center"><div class="pl">'
             f'<span class="c">COMUM</span><span class="zero">0</span><span class="x">×</span><div class="dg"><b id="p0">0</b>{digs}</div><span>DOGUITO</span></div></div>')
    add('      tl.set("#p0", { opacity: 1 }, 0);')
    add('      tl.fromTo("#placar .pl", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .3, ease: "back.out(2)" }, 0.5);')
    for k, t in pontos:
        add(f'      tl.fromTo("#p{k - 1}", {{ yPercent: 0, opacity: 1 }}, {{ yPercent: -100, opacity: 0, duration: .2, ease: "power2.in", immediateRender: false }}, {t:.3f});')
        add(f'      tl.fromTo("#p{k}", {{ yPercent: 100, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: .24, ease: "back.out(2)", immediateRender: false }}, {t + .12:.3f});')
        sfx.append(("sparkle.mp3", t + .1, 0.6, 0.13))

    # preço
    t_vl = s("27") - .1
    c.append(f'      <div id="topof" class="clip" data-start="{t_preco:.3f}" data-duration="{FIM - t_preco:.3f}" data-track-index="2"></div>')
    c.append(f'      <div id="preco" class="clip" data-start="{t_preco:.3f}" data-duration="{t_marca - .1 - t_preco:.3f}" data-track-index="5"><div class="lb">DOG TRADICIONAL</div><div class="vl"><small>R$</small>27<i class="sub"></i></div></div>')
    add(f'      tl.fromTo("#preco .lb", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .24, ease: "power3.out" }}, {t_preco + .18:.3f});')
    add(f'      tl.fromTo("#preco .vl", {{ scale: 1.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .28, ease: "power4.out" }}, {t_vl:.3f});')
    add(f'      tl.fromTo("#preco .sub", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .3, ease: "power3.out" }}, {t_vl + .16:.3f});')
    sfx.append(("impact-bass-1.mp3", t_vl, 0.8, 0.22))

    # placar final e fechamento
    c.append(f'      <div id="fim3" class="clip" data-start="{t_marca - .1:.3f}" data-duration="{FIM - t_marca + .1:.3f}" data-track-index="5"><div class="pl3"><span class="c">COMUM 0</span><span class="c">×</span><b>3 DOGUITO</b></div><div class="lc">no Taboão, em Rio do Sul</div></div>')
    add(f'      tl.fromTo("#fim3 .pl3", {{ scale: .7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .3, ease: "back.out(2)" }}, {t_marca - .08:.3f});')
    add(f'      tl.fromTo("#fim3 .lc", {{ y: 22, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .26, ease: "power3.out" }}, {s("no", 4) - .02:.3f});')
    c.append(f'      <div id="card" class="clip" data-start="{t_cta - .05:.3f}" data-duration="{FIM - t_cta + .05:.3f}" data-track-index="7">{CARD_HTML}</div>')
    add(f"      igEntra({t_cta - .03:.3f});")
    sfx += [("pop.mp3", t_marca - .08, 0.3, 0.22), ("click-soft.mp3", t_cta - .03, 0.37, 0.3)]

    pagina(AD, FIM, CSS, "\n".join(c), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("conc ok", FIM)


if __name__ == "__main__":
    main()
