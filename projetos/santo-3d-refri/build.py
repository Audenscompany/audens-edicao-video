"""Santo Burger Atibaia (SP): "Deixa o refri do lado" · anúncio de animação 3D sobre a má experiência do delivery (01/01/2027).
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
CIRCULO = {"motinho": 1000, "refri": 1050, "estrelas": 1050, "dois": 1000, "moeda": 1000, "fecho": 1000}      # cena clara que abre em círculo -> altura do centro
ABRE = 9
TAKE = (os.path.join(HERE, "..", "santo-salada-narrado", "takes", "montagem.mp4"), 7.9)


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
        if c == "final":
            y = np.linspace(0, 1, 1920, dtype=np.float32)
            veu = (1 - np.interp(y, [.42, .62, 1], [0, .78, .92]))[:, None, None]      # escurece a base do quadro para o texto
            v = [(f * veu).astype(np.uint8) for f in quadros(TAKE[0], n, TAKE[1])]
        else:
            v = quadros(A("footage", c + ".mp4"), n)
        if c in ("espera", "seco", "pagou", "monta"):      # tira o reflexo claro das luzes nos cantos de baixo do chão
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
# 1. o relógio
frase(300, 150, w(0, 0, **{"0": "Atibaia,"}), s(1) - .03)
frase(300, 66, w(1, 3), f("espera"), "l")
frase(376, 132, w(4, 4), f("espera"))
frase(1385, 160, w(5, 6, **{"6": "espera."}), s(7) - .04)
frase(1332, 210, w(7, 7, **{"7": "Espera."}), f("espera"))
# 2. a motinho que não anda
frase(350, 140, w(8, 9), s(13) - .03, "b", "p")
frase(510, 74, w(10, 12, **{"12": "pouco."}), s(13) - .03, "l", "p")
frase(350, 150, w(13, 14), f("motinho"), "b", "p")
frase(520, 74, w(15, 15, **{"15": "depois..."}), f("motinho"), "l", "p")
# 3. frio, seco, sola de chinelo
frase(330, 190, w(16, 16, **{"16": "chega."}), s(17) - .03)
frase(330, 190, w(17, 17, **{"17": "Frio."}), s(18) - .03)
frase(330, 190, w(18, 18, **{"18": "Seco."}), s(19) - .03)
frase(1376, 66, w(19, 21), f("seco"), "l")
frase(1448, 118, w(22, 24, **{"24": "chinelo!"}), f("seco"))
# 4. a mordida e o refri
frase(330, 66, w(25, 28), s(30) - .02, "l", "p")
frase(404, 180, w(29, 29), s(30) - .02, "b", "p")
frase(330, 66, w(30, 35), f("refri"), "l", "p")
frase(404, 190, w(36, 36), f("refri"), "b", "p")
frase(620, 66, w(37, 38, **{"38": "descer."}), f("refri"), "l", "p")
# 5. caro
frase(300, 66, w(39, 41), s(43) - .03, "l")
frase(374, 190, w(42, 42, **{"42": "pagou."}), s(43) - .03)
frase(300, 150, w(43, 45, **{"44": "raiva,", "45": "né?"}), f("pagou"))
# 6. cinco estrelas
frase(400, 170, w(46, 46), s(47) - .03, "b", "p")
frase(400, 170, w(47, 47, **{"47": "Seco"}), s(48) - .03, "b", "p")
frase(400, 170, [("e", s(48)), ("caro.", s(49))], s(50) - .03, "b", "p")
frase(340, 66, w(50, 53), f("estrelas"), "l", "p")
frase(414, 138, w(54, 55, **{"54": "5", "55": "estrelas?"}), f("estrelas"), "b", "p")
# 7. Santo Burger entra, e a cor também
frase(300, 66, w(56, 58, **{"56": "Agora,"}), s(61) - .03, "l")
frase(374, 138, w(59, 60), s(61) - .03, "b", "a")
frase(1520, 66, [("de", s(65)), ("carne", s(66))], s(67) - .03, "l")
H.append('<div class="f b w" id="peso" style="top:1338px;left:240px;width:600px;font-size:170px"><span id="g">0</span>&nbsp;g</div>')
js.append(f'tl.set("#peso", {{ opacity: 1 }}, {s(61) - 0.03:.3f}); tl.set("#peso", {{ opacity: 0 }}, {s(67) - .05:.3f});')
js.append(f'const g = {{ v: 0 }}, gi = document.getElementById("g"); tl.to(g, {{ v: 160, duration: {s(63) + .1 - s(61):.3f}, ease: "power2.out", onUpdate: () => {{ gi.textContent = Math.round(g.v); }} }}, {s(61) - .02:.3f});')
frase(1424, 108, [("Queijo", s(67)), ("derretendo", s(68))], s(69) - .02)
frase(1420, 136, [("Maionese", s(69))], s(70) - .02)
frase(1420, 136, [("Tomate", s(70))], s(71) - .02)
frase(1378, 66, [("e pão selado na", s(71))], f("monta"), "l")
frase(1448, 124, [("manteiga.", s(75))], f("monta"))
# 8. dois + batata
frase(360, 66, w(76, 76), f("dois"), "l", "p")
frase(432, 190, w(77, 77, **{"77": "dois!"}), f("dois"), "b", "p")
frase(1400, 110, w(78, 79, **{"79": "batata."}), f("dois"), "b", "p")
# 9. preço
frase(390, 74, w(80, 80, **{"80": "Separado,"}), s(86) - .04, "l")
frase(300, 74, w(86, 86), f("preco"), "l")
frase(370, 160, w(87, 87), f("preco"))
frase(1390, 66, [("2 Burger Salada", s(88) + .1)], f("preco"), "b")
frase(1468, 66, [("+ batata M", s(90))], f("preco"), "l")
# 10. o dinheiro machucado
frase(330, 66, w(93, 94), f("moeda"), "l", "p")
frase(404, 116, w(95, 97), f("moeda"), "b", "p")
frase(560, 66, w(98, 101, **{"101": "outros."}), f("moeda"), "l", "p")
# 11. lanche de verdade, botão, e a piada volta
frase(1080, 150, w(102, 102), f("final"))
frase(1245, 84, w(103, 105, **{"105": "Burger"}), f("final"), "b", "a")
frase(330, 66, w(106, 110, **{"110": "novo."}), s(111) - .03, "l", "p")
frase(330, 66, w(111, 114), END, "l", "p", sai=False)
frase(404, 150, w(115, 117, **{"117": "lado."}), END, "b", "p", sai=False)
H.append('<div class="ig"><div class="ig-c"><div class="ig-r"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="ig-h">@santoburgeratibaia</div><div class="ig-s">Pede agora pelo botão</div></div></div></div>')
js.append(f'tl.fromTo(".ig-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {s(104):.3f});')

M = lambda c, k: INI[c] + T[c]["marcas"][k]
VIR = lambda c: ("whoosh-short.mp3", INI[c] - .2, .15)
sfx += [("click-soft.mp3", s(6) + x, .24) for x in (0, .12, .24, .36)] + [("click-soft.mp3", s(7) + x, .24) for x in (0, .09, .18, .27, .36, .45)]
sfx += [VIR("motinho"), ("impact-bass-1.mp3", M("seco", "chega"), .24), ("pop.mp3", M("seco", "sola"), .3), VIR("refri"), ("click.mp3", M("refri", "mordida"), .3), ("pop.mp3", M("refri", "refri"), .35),
        ("impact-bass-2.mp3", M("pagou", "pagou"), .24), VIR("estrelas")]
sfx += [("pop.mp3", M("estrelas", k) + .24, .28) for k in ("demorado", "seco", "caro", "cinco")]
sfx += [("sparkle.mp3", INI["monta"] + .1, .2), ("impact-bass-1.mp3", M("monta", "carne"), .24)] + [("click-soft.mp3", s(61) + x, .22) for x in (0, .1, .2, .32)] + [("pop.mp3", M("monta", k), .3) for k in ("queijo", "maionese", "tomate")]
sfx += [("impact-bass-2.mp3", M("monta", "pao") + .17, .2), VIR("dois"), ("pop.mp3", M("dois", "dois") + .1, .35), ("pop.mp3", M("dois", "batata"), .35), ("click.mp3", INI["preco"] + .2, .3), ("impact-bass-1.mp3", M("preco", "combo"), .28),
        VIR("moeda"), ("pop.mp3", M("moeda", "outros") + .2, .28), ("click.mp3", s(104), .3), VIR("fecho"), ("pop.mp3", M("fecho", "refri"), .35)]

CSS = """
      .f { position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; z-index: 4; line-height: 1.1; letter-spacing: -0.05em; }
      .f .w { display: inline-block; opacity: 0; } #peso { opacity: 0; font-variant-numeric: tabular-nums; }
      .b { font-weight: 800; } .l { font-weight: 400; letter-spacing: -0.04em; } .w { color: inherit; } .f.w { color: #fff; } .f.p { color: #0d0d0f; } .f.a { color: #ffc21a; }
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
