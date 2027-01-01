"""Santo Burger Atibaia (SP): "Você tem costume" · anúncio de animação 3D só de copy, sem citar lanche (01/01/2027).
Cenas 3D: blender/cenas.py (render3d.sh). Tempos: tempos.py, a partir da voz. Aqui: junta as cenas, abre em círculo nas viradas para o claro e escreve a tipografia.
Mundo dos outros em preto e branco; a cor entra com o Santo Burger. Uso: python build.py base | python build.py"""
import json
import os
import subprocess
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(HERE, "assets", *p)
FPS = 30
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
T = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
s = lambda i: W[i]["s"]
ORDEM = list(T)
INI = {k: T[k]["inicio"] / FPS for k in T}
END = round((T[ORDEM[-1]]["inicio"] + T[ORDEM[-1]]["quadros"]) / FPS, 4)
DUR_V = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", A("audio", "narracao.wav")], capture_output=True, text=True).stdout)
FUNDO = (238, 240, 241)
CIRCULO = {"pilha": 1000, "bumerangue": 1000, "fecho": 1000}      # cena clara que abre em círculo -> altura do centro
ABRE = 9
F_ = lambda n: os.path.join(HERE, "..", "santo-nao-assista", "assets", "footage", f"shot_{n}.mp4")
TAKES = {"fogo": [(F_("01"), .1, .8), (F_("02"), 0, None)], "cliente": [(F_("00"), 0, 1.5), (F_("03"), 0, 1.2), (F_("04"), 0, None)], "pede": [(F_("06"), 0, None)]}      # cena: [(arquivo, início, duração)]


def quadros(arq, n, ini=0.0):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ini:.3f}", "-i", arq, "-frames:v", str(n), "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(b, np.uint8).reshape(-1, 1920, 1080, 3)
    assert len(v) == n, (arq, len(v), n)
    return v


def base():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "13",
                          "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart", A("footage", "base.mp4")], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
    ant = None

    def circulo(f, i, cy, ant):
        u = (i + 1) / ABRE
        r = 60 + 1540 * u * u * (3 - 2 * u)
        m = np.clip(r - np.hypot(xx - 540, yy - cy), 0, 1)[..., None]
        return (f * m + ant * (1 - m)).astype(np.uint8)
    for c in ORDEM:
        n = T[c]["quadros"]
        if c in TAKES:
            y = np.linspace(0, 1, 1920, dtype=np.float32)
            veu = (1 - np.interp(y, [0, .42, .62, 1], [.10, .05, .74, .90]))[:, None, None]      # escurece a base do quadro para o texto
            v, falta = [], n
            for arq, ini, d in TAKES[c]:
                k = falta if d is None else min(falta, round(d * FPS))
                v += [(f * veu).astype(np.uint8) for f in quadros(arq, k, ini)]
                falta -= k
        else:
            v = quadros(A("footage", c + ".mp4"), n)
        if c in ("azar", "promessa", "quebra", "nota", "desconto"):      # tira o reflexo claro das luzes nos cantos de baixo do chão
            canto = 1 - .9 * np.clip((np.abs(xx - 540) - 300) / 200, 0, 1) * np.clip((yy - 1230) / 220, 0, 1)
            v = [(f * canto[..., None]).astype(np.uint8) for f in v]
        velho = ant
        for i, f in enumerate(v):
            if c in CIRCULO and i < ABRE and velho is not None:
                f = circulo(f, i, CIRCULO[c], velho)
            p.stdin.write(f.tobytes())
            ant = f
    p.stdin.close()
    assert p.wait() == 0
    print("base.mp4", END)


if "base" in sys.argv:
    base()

# ---------- tipografia ----------
H, js, sfx = [], [], []
LIM = {k: (INI[k], INI[ORDEM[i + 1]] if i + 1 < len(ORDEM) else END) for i, k in enumerate(ORDEM)}


def frase(topo, tam, palavras, fim, peso="b", cor="w", sai=True):
    """Uma linha; cada palavra entra borrada na hora em que é falada. palavras: [(texto, tempo)]"""
    i = f"f{len(H)}"
    H.append(f'<div class="f {peso} {cor}" id="{i}" style="top:{topo}px;font-size:{tam}px">' + " ".join(f'<span class="w" id="{i}w{j}">{p}</span>' for j, (p, _) in enumerate(palavras)) + "</div>")
    for j, (_, a) in enumerate(palavras):
        js.append(f'tl.fromTo("#{i}w{j}", {{ opacity: 0, y: {tam * 0.34:.0f}, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.26, ease: "power3.out" }}, {max(a - 0.06, 0):.3f});')
    if sai:
        js.append(f'tl.to("#{i}", {{ opacity: 0, filter: "blur(12px)", duration: 0.1, ease: "power2.in" }}, {fim - 0.1:.3f});')
        js.append(f'tl.set("#{i}", {{ display: "none" }}, {fim:.3f});')
    return i


def w(a, b, **troca):
    return [(W[i]["w"].strip(".,:!") if str(i) not in troca else troca[str(i)], s(i)) for i in range(a, b + 1)]


f = lambda k: LIM[k][1]
# 1. azar x costume
frase(330, 76, w(0, 3, **{"0": "Atibaia,"}), s(7) - .03, "l")
frase(1390, 120, w(5, 6, **{"6": "delivery."}), s(7) - .03)
frase(330, 130, w(7, 8), f("azar"))
# 2. a torre
frase(1470, 74, w(10, 13, **{"10": "Pede,", "13": "hora..."}), s(14) - .03, "l", "p")
frase(1470, 74, w(14, 17), f("pilha"), "l", "p")
# 3. a promessa
frase(330, 92, w(22, 24, **{"24": "promete:"}), s(30) - .03, "b")
frase(1390, 120, w(27, 29, **{"29": "lá!"}), s(30) - .03)
frase(330, 130, w(30, 32, **{"32": "sexta..."}), f("promessa"))
frase(1410, 130, w(33, 35, **{"35": "novo."}), f("promessa"))
# 4. o bumerangue
frase(1310, 76, w(36, 37), s(39) - .03, "l", "p")
frase(1385, 170, w(38, 38, **{"38": "adora?"}), s(39) - .03, "b", "p")
frase(850, 330, w(39, 39, **{"39": "Eles."}), s(40) - .03, "b", "p")
frase(860, 84, w(40, 41), s(43) - .03, "l", "p")
frase(950, 180, w(42, 42, **{"42": "melhorar,"}), s(43) - .03, "b", "p")
frase(1310, 130, w(43, 45), f("bumerangue"), "b", "p")
frase(1460, 76, w(46, 48, **{"48": "jeito?"}), f("bumerangue"), "l", "p")
# 5. quebra
frase(330, 130, w(49, 50), f("quebra"))
frase(1390, 170, w(53, 53, **{"53": "hoje."}), f("quebra"))
# 6. a cor entra com o fogo
frase(1110, 92, w(54, 55), f("fogo"), "b")
frase(1215, 150, w(56, 57, **{"57": "Burger"}), f("fogo"), "b", "a")
# 7. a avaliação de verdade
frase(1180, 76, w(58, 62), s(64) - .05, "l")
frase(1262, 150, w(63, 63, **{"63": "escreveu:"}), s(64) - .05)
H.append('<div id="veu" data-livre></div><div id="card"><div class="c-t"><span class="est">★★★★★</span><span class="ver">Pedido verificado</span></div><div class="c-x">Amamos nosso pedido! <b id="m1">Chegou super rápido</b> <b id="m2">e estava quentinho!</b></div><div class="c-p">Avaliação no cardápio do Santo Burger</div></div>')
js.append(f'tl.fromTo("#veu", {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {s(64) - .12:.3f}); tl.set("#veu", {{ opacity: 0 }}, {f("cliente"):.3f});')
js.append(f'tl.fromTo("#card", {{ opacity: 0, y: 90, scale: .94 }}, {{ opacity: 1, y: 0, scale: 1, duration: .32, ease: "back.out(1.5)" }}, {s(64) - .12:.3f}); tl.set("#card", {{ opacity: 0 }}, {f("cliente"):.3f});')
js.append(f'tl.fromTo("#m1", {{ backgroundSize: "0% 100%" }}, {{ backgroundSize: "100% 100%", duration: {s(67) - s(64):.3f}, ease: "none" }}, {s(64):.3f});')
js.append(f'tl.fromTo("#m2", {{ backgroundSize: "0% 100%" }}, {{ backgroundSize: "100% 100%", duration: {s(70) - s(67) - .25:.3f}, ease: "none" }}, {s(67):.3f});')
# 8. a nota
frase(1410, 126, [("250", s(71)), ("avaliações", s(74))], f("nota"))
# 9. primeiro pedido
D = s(87) - .1      # a frase fica no centro até o 10% cair; depois sobra só o "1º pedido" em cima
frase(700, 84, w(79, 81), D, "l")
frase(795, 180, [("1º", s(82)), ("pedido", s(83))], D)
frase(1005, 84, w(84, 86), D, "l")
frase(400, 130, [("no", s(87)), ("1º", s(87) + .05), ("pedido", s(87) + .1)], f("desconto"))
frase(1300, 120, w(90, 91, **{"91": "desconto"}), f("desconto"), "b", "a")
H.append('<div id="cup"><span>cupom <b>PRIMEIRACOMPRA10</b></span><small>Não vale para produtos em promoção</small></div>')
js.append(f'tl.fromTo("#cup", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .25, ease: "power3.out" }}, {s(87) + .25:.3f}); tl.set("#cup", {{ opacity: 0 }}, {f("desconto"):.3f});')
# 10. pede agora, e a ameaça
frase(1190, 160, w(92, 93, **{"93": "agora."}), f("pede"))
frase(330, 76, w(94, 94), s(99) - .03, "l", "p")
frase(410, 118, w(95, 98, **{"98": "novo."}), s(99) - .03, "b", "p")
frase(330, 76, w(99, 101), END, "l", "p", sai=False)
frase(410, 106, w(102, 104, **{"104": "conversa."}), END, "b", "p", sai=False)
H.append('<div class="ig"><div class="ig-c"><div class="ig-r"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="ig-h">@santoburgeratibaia</div><div class="ig-s">Pede agora pelo botão</div></div></div></div>')
js.append(f'tl.fromTo(".ig-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {s(93):.3f});')

M = lambda c, k: INI[c] + T[c]["marcas"][k]
VIR = lambda c: ("whoosh-short.mp3", INI[c] - .2, .15)
sfx += [("impact-bass-1.mp3", M("azar", "azar"), .18), ("impact-bass-1.mp3", M("azar", "costume"), .24), VIR("pilha")] + [("pop.mp3", M("pilha", k), .3) for k in ("pede", "espera", "frio", "seco", "caro")]
sfx += [("impact-bass-2.mp3", M("promessa", "nunca"), .2), ("impact-bass-1.mp3", M("promessa", "sexta"), .24), ("click-soft.mp3", M("promessa", "novo"), .25), VIR("bumerangue"), ("whoosh-short.mp3", M("bumerangue", "volta") - .25, .16),
        ("glitch-1.mp3", M("quebra", "quebra"), .12), ("impact-bass-1.mp3", M("quebra", "quebra"), .24), ("whoosh-short.mp3", INI["fogo"] - .12, .15), ("pop.mp3", s(64) - .1, .32)]
sfx += [("click-soft.mp3", INI["nota"] + .1 + .1 * i, .22) for i in range(5)] + [("impact-bass-1.mp3", M("nota", "nota"), .24), ("impact-bass-1.mp3", M("desconto", "dez"), .26), ("sparkle.mp3", M("desconto", "dez") + .1, .2),
        ("click.mp3", s(93), .3), VIR("fecho"), ("pop.mp3", M("fecho", "novo"), .35), ("click-soft.mp3", M("fecho", "conversa"), .25)]

CSS = """
      .f { position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; z-index: 4; line-height: 1.1; letter-spacing: -0.05em; }
      .f .w { display: inline-block; opacity: 0; } #peso { opacity: 0; font-variant-numeric: tabular-nums; }
      .b { font-weight: 800; } .l { font-weight: 400; letter-spacing: -0.04em; } .w { color: inherit; } .f.w { color: #fff; } .f.p { color: #0d0d0f; } .f.a { color: #ffc21a; }
      #veu { position: absolute; inset: 0; background: rgba(0,0,0,.45); opacity: 0; z-index: 2; }
      #card { position: absolute; left: 100px; top: 590px; width: 880px; box-sizing: border-box; padding: 52px 56px 46px; border-radius: 44px; background: #fff; color: #111; opacity: 0; z-index: 5; }
      .c-t { display: flex; align-items: center; justify-content: space-between; } .est { color: #ffb300; font-size: 62px; letter-spacing: 2px; font-family: "Segoe UI Symbol", "Inter"; line-height: 1; } .ver { font-weight: 500; font-size: 33px; color: #0b7a3b; background: #e3f6ea; border-radius: 99px; padding: 10px 24px; letter-spacing: -0.02em; }
      .c-x { margin-top: 34px; font-weight: 400; font-size: 74px; line-height: 1.2; letter-spacing: -0.04em; } .c-x b { font-weight: 800; background: linear-gradient(#ffd24d, #ffd24d) no-repeat 0 0 / 0% 100%; }
      .c-p { margin-top: 32px; font-weight: 500; font-size: 33px; color: #6b6b70; letter-spacing: -0.02em; }
      #cup { position: absolute; left: 100px; width: 880px; top: 1446px; text-align: center; color: #fff; opacity: 0; z-index: 5; } #cup span { display: inline-block; border: 4px dashed #ffc21a; border-radius: 22px; padding: 14px 32px; font-size: 48px; font-weight: 400; letter-spacing: -0.03em; } #cup b { font-weight: 800; }
      #cup small { display: block; margin-top: 10px; font-size: 30px; font-weight: 500; color: #c9c9cc; letter-spacing: -0.01em; }
      .ig { position: absolute; left: 0; width: 1080px; top: 1420px; display: flex; justify-content: center; z-index: 8; }
      .ig-c { display: flex; align-items: center; gap: 22px; padding: 16px 42px 16px 16px; border-radius: 999px; background: #ffc21a; color: #14110c; opacity: 0; }
      .ig-r { width: 118px; height: 118px; border-radius: 50%; flex: none; overflow: hidden; } .ig-r img { display: block; width: 118px; height: 118px; object-fit: cover; }
      .ig-h { font-weight: 800; font-size: 44px; letter-spacing: -0.035em; white-space: nowrap; } .ig-s { font-weight: 500; font-size: 33px; letter-spacing: -0.02em; margin-top: 2px; white-space: nowrap; }
"""
AUD = "\n        ".join([f'<audio id="voz" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{DUR_V:.3f}" data-track-index="10" data-volume="1"></audio>']
                        + [f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.7" data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (a, at, v) in enumerate(sfx)])
NL, NJ = "\n        ", "\n      "
FF = "\n      ".join(f'@font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-{n}.ttf"); font-weight: {p}; }}' for n, p in (("Regular", 400), ("Medium", 500), ("ExtraBold", 800)))
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {FF}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: "Inter"; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 0; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
        {NL.join(H)}
        {AUD}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {NJ.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
print("duração", END)
