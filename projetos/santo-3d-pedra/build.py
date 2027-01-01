"""Santo Burger Atibaia (SP): "Atibaia tem a Pedra Grande" · anúncio de animação 3D com copy agressiva (01/01/2027).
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
END = round((T["final"]["inicio"] + T["final"]["quadros"]) / FPS, 4)
DUR_V = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", A("audio", "narracao.wav")], capture_output=True, text=True).stdout)
FUNDO = (238, 240, 241)
VIRA = round(s(101) * FPS) - 1 - T["final"]["inicio"]      # quadro do fecho em que o claro volta ("Ou continua no aperitivo, né?")
CIRCULO = {"pequeno": 1060, "caixa": 900, "dois": 1000, "coracao": 950}      # cena clara que abre em círculo -> altura do centro
ABRE = 9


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
            claro = np.full((1920, 1080, 3), FUNDO, np.uint8)
            y = np.linspace(0, 1, 1920, dtype=np.float32)
            veu = (1 - np.interp(y, [.42, .62, 1], [0, .78, .92]))[:, None, None]      # escurece a base do quadro para o texto
            v = [(f * veu).astype(np.uint8) for f in quadros(os.path.join(HERE, "..", "santo-salada-narrado", "takes", "montagem.mp4"), VIRA, 10.9)] + [claro] * (n - VIRA)
        else:
            v = quadros(A("footage", c + ".mp4"), n)
        for i, f in enumerate(v):
            j = i - VIRA if c == "final" else i
            if i == (VIRA if c == "final" else 0) and i + (c != "final"):
                velho = ant
            if (c in CIRCULO or c == "final") and 0 <= j < ABRE:
                f = circulo(f, j, CIRCULO.get(c, 1000), velho)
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
# 1. ATIBAIA (letras 3D) + pergunta, depois a pedra
frase(1210, 62, w(1, 4), s(7) - .02, "l")
frase(1284, 96, w(5, 6, **{"6": "pergunta."}), s(7) - .02)
frase(330, 66, w(7, 11), f("atibaia"), "l")
frase(404, 138, w(12, 13, **{"13": "Grande."}), f("atibaia"))
# 2. pequeno
frase(470, 62, w(14, 19), f("pequeno"), "l", "p")
frase(545, 128, w(20, 20), f("pequeno"), "b", "p")
frase(700, 62, w(21, 21), f("pequeno"), "l", "p")
# 3. monumento
frase(300, 62, w(22, 24, **{"22": "Porque,", "24": "só:"}), s(28) - .05, "l")
frase(300, 62, [("na", s(28)), ("foto,", s(29)), ("é", s(32)), ("um", s(33))], f("monumento"), "l")
frase(374, 150, [("monumento.", s(34))], f("monumento"))
# 4. caixa
frase(1340, 62, w(35, 39, **{"39": "caixa..."}), f("caixa"), "l", "p")
frase(1412, 138, [("aperitivo.", s(43))], f("caixa"), "b", "p")
# 5. Santo Burger entra, e a cor também
frase(300, 62, w(44, 45, **{"44": "Agora,"}), f("balanca"), "l")
frase(374, 138, w(46, 47), f("balanca"), "b", "a")
frase(1375, 62, w(48, 50), f("balanca"), "l")
H.append('<div class="f b w" id="peso" style="top:1436px;left:290px;width:500px;font-size:154px"><span id="g">0</span>&nbsp;g</div>')
js.append(f'tl.set("#peso", {{ opacity: 1 }}, {s(51) - 0.03:.3f}); tl.set("#peso", {{ opacity: 0 }}, {f("balanca") - .03:.3f});')
js.append(f'const g = {{ v: 0 }}, gi = document.getElementById("g"); tl.to(g, {{ v: 160, duration: {s(53) + .1 - s(51):.3f}, ease: "power2.out", onUpdate: () => {{ gi.textContent = Math.round(g.v); }} }}, {s(51) - .02:.3f});')
# 6. montagem: um ingrediente por vez
ing = [("Queijo derretido", 55, 57), ("Tomate", 57, 58), ("Cebola roxa", 58, 60), ("Alface", 60, 62)]
for txt, a, b in ing:
    ps = txt.split(" ")
    frase(1428, 122 if len(ps) > 1 else 132, [(p, s(a + k)) for k, p in enumerate(ps)], s(b) - .02 if b != 62 else s(61))
frase(1412, 62, [("Pão selado na", s(62))], f("monta"), "l")
frase(1478, 100, [("manteiga", s(65))], f("monta"))
# 7. dois + batata
frase(360, 62, w(66, 67), f("dois"), "l", "p")
frase(432, 190, [("dois.", s(68))], f("dois"), "b", "p")
frase(1400, 110, w(69, 70, **{"70": "batata."}), f("dois"), "b", "p")
# 8. preço
frase(390, 74, w(71, 72, **{"71": "Separado,"}), s(78) - .04, "l")
frase(300, 74, [("No", s(78))], f("preco"), "l")
frase(370, 160, [("combo", s(79))], f("preco"))
frase(1390, 62, [("2 Burger Salada", s(80) + .1)], f("preco"), "b")
frase(1464, 62, [("+ batata M", s(82))], f("preco"), "l")
# 9. coração
frase(360, 62, w(85, 86), s(92) - .05, "l", "p")
frase(434, 132, w(87, 89), s(92) - .05, "b", "p")
frase(590, 62, w(90, 91, **{"91": "vídeo."}), s(92) - .05, "l", "p")
frase(270, 62, w(92, 93), f("coracao"), "l", "p")
frase(342, 180, w(94, 95, **{"95": "vai."}), f("coracao"), "b", "p")
# 10. fecho: lanche de verdade, botão e a volta do aperitivo
V2 = INI["final"] + VIRA / FPS
frase(1080, 150, w(96, 97), V2 + .02)
frase(1245, 84, w(98, 100, **{"100": "Burger"}), V2 + .02, "b", "a")
frase(430, 70, w(101, 103), END, "l", "p", sai=False)
frase(508, 150, [("aperitivo,", s(104))], END, "b", "p", sai=False)
frase(680, 70, [("né?", s(105))], END, "l", "p", sai=False)
H.append('<img id="mini" src="assets/img/mini.png" alt="" /><div id="sombra" data-livre></div>')
js.append(f'tl.fromTo("#mini", {{ x: 760, rotation: 540, opacity: 1 }}, {{ x: 0, rotation: 0, duration: 0.85, ease: "power2.out" }}, {V2 + .08:.3f});')
js.append(f'tl.fromTo("#sombra", {{ x: 760, opacity: 1 }}, {{ x: 0, duration: 0.85, ease: "power2.out" }}, {V2 + .08:.3f});')
js.append(f'tl.to("#mini", {{ rotation: -9, duration: 0.14, ease: "sine.out" }}, {V2 + .93:.3f}); tl.to("#mini", {{ rotation: 0, duration: 0.2, ease: "sine.inOut" }}, {V2 + 1.07:.3f});')
H.append('<div class="ig"><div class="ig-c"><div class="ig-r"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="ig-h">@santoburgeratibaia</div><div class="ig-s">Pede agora pelo botão</div></div></div></div>')
js.append(f'tl.fromTo(".ig-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {s(99):.3f});')

M = lambda c, k: INI[c] + T[c]["marcas"][k]
sfx += [("riser.mp3", M("atibaia", "pedra") - .62, .16), ("impact-bass-1.mp3", M("atibaia", "pedra") - .02, .14), ("whoosh-short.mp3", INI["pequeno"] - .2, .15), ("pop.mp3", M("pequeno", "pequeno") - .05, .4),
        ("impact-bass-2.mp3", INI["monumento"] + .1, .22), ("whoosh-short.mp3", INI["caixa"] - .2, .15), ("pop.mp3", M("caixa", "aperitivo"), .4), ("impact-bass-1.mp3", M("balanca", "cai"), .24)]
sfx += [("click-soft.mp3", s(51) + x, .22) for x in (0, .1, .2, .32)]
sfx += [("pop.mp3", M("monta", k), .3) for k in ("queijo", "tomate", "cebola", "alface")] + [("impact-bass-2.mp3", M("monta", "topo"), .2), ("whoosh-short.mp3", INI["dois"] - .2, .15), ("pop.mp3", M("dois", "dois") + .1, .35),
        ("pop.mp3", M("dois", "batata"), .35), ("click.mp3", INI["preco"] + .2, .3), ("impact-bass-1.mp3", M("preco", "combo"), .28), ("whoosh-short.mp3", INI["coracao"] - .2, .15),
        ("impact-bass-2.mp3", M("coracao", "curtir") + .3, .2), ("sparkle.mp3", M("coracao", "fome"), .28), ("whoosh-short.mp3", V2 - .2, .15), ("click.mp3", s(99), .3), ("pop.mp3", s(104), .3)]

CSS = """
      .f { position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; z-index: 4; line-height: 1.1; letter-spacing: -0.05em; }
      .f .w { display: inline-block; opacity: 0; } #peso { opacity: 0; font-variant-numeric: tabular-nums; }
      .b { font-weight: 800; } .l { font-weight: 400; letter-spacing: -0.04em; } .w { color: inherit; } .f.w { color: #fff; } .f.p { color: #0d0d0f; } .f.a { color: #ffc21a; }
      #mini { position: absolute; left: 430px; top: 1010px; width: 220px; z-index: 3; opacity: 0; }
      #sombra { position: absolute; left: 440px; top: 1192px; width: 200px; height: 22px; border-radius: 50%; background: radial-gradient(closest-side, rgba(0,0,0,.34), rgba(0,0,0,0)); z-index: 2; opacity: 0; }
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
print("duração", END, "fecho claro em", round(V2, 2))
