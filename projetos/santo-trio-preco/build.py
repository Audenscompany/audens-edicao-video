"""Santo Burger Atibaia (SP): "O preço de três" · Santo Trio direto no preço (28/12/2026).
Voz clonada do Arthur. O preço abre o vídeo e fica fixo no alto; por baixo, vídeo de comida em tela cheia, sem ninguém no quadro (recortar.sh).
A câmera atravessa a foto do Trio contando 1, 2, 3. Foto anda por recorte com posição fracionada (sem tremer); vídeo entra sem zoom.
Uso: python build.py base | python build.py"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
FPS = 30
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
limpo = lambda s: s.strip(" .,!?:").lower()


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def t(palavra, n=1):
    return [w for w in W if limpo(w["w"]) == palavra][n - 1]["s"]


def q(x):
    return round(max(round(x * FPS) / FPS - 0.004, 0), 4)      # 4 ms antes do quadro: tudo troca no mesmo quadro


DUR_V = dur(os.path.join(HERE, "assets", "audio", "narracao.wav"))
END = round(round((DUR_V + 1.4) * FPS) / FPS, 4)
C = {k: q(v) for k, v in {"um": 0, "passa": t("é", 2) - 0.08, "trio": t("no") - 0.05, "salada": t("um", 2) - 0.04, "bacon": t("um", 3) - 0.04, "aneis": t("e", 3) - 0.04, "molho": t("barbecue") - 0.1, "cada": t("dá") - 0.04,
                          "dias": t("segunda") - 0.14, "hora": t("a", 2) - 0.04, "loja": t("no", 2) - 0.04, "cta": t("clica") - 0.05, "pede": t("pede") - 0.04}.items()}
P2, P3 = t("é", 2) + 0.02, t("três") - 0.12      # a câmera passa para o 2º e para o 3º lanche
# foto: chave -> (arquivo, [(tempo relativo, x, y, largura)]); vídeo: chave -> (arquivo, entrada)
# regra do Arthur (28/12): só take com ação acontecendo, enquadramento natural e cor viva. Foto só na passada 1, 2, 3.
Q2, Q3 = P2 - C["passa"], P3 - C["passa"]
FOTO = {"passa": ("F30", [(0, 55, 0, 546), (Q2, 58, 6, 540), (Q2 + 0.3, 655, 0, 546), (Q3, 658, 0, 546), (Q3 + 0.3, 1290, 0, 546), (9, 1300, 40, 510)])}
VID = {"um": ("salada", 8.45), "trio": ("G10", 4.72), "salada": ("salada", 6.42), "bacon": ("bacon", 0.05), "aneis": ("anel", 0.05), "molho": ("molho", 0.1), "cada": ("N13", 4.6),
       "dias": ("G29", 1.0), "hora": ("T04", 14.0), "loja": ("sacola", 0.0), "cta": ("mostra", 0.0), "pede": ("vem", 0.0)}
ORDEM = list(C)
quadros = lambda k: round((END if k == ORDEM[-1] else C[ORDEM[ORDEM.index(k) + 1]]) * FPS) - round(C[k] * FPS)


def ret(ks, x):
    if x <= ks[0][0]:
        return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if x <= b[0]:
            u = (x - a[0]) / (b[0] - a[0])
            u = u * u * (3 - 2 * u) if abs(b[1] - a[1]) > 300 or abs(b[2] - a[2]) > 300 else u
            return tuple(p + (r - p) * u for p, r in zip(a[1:], b[1:]))
    return ks[-1][1:]


def plano(k):
    fr = quadros(k)
    o = os.path.join(HERE, "assets", "footage", f"shot_{ORDEM.index(k):02d}.mp4")
    enc = ["-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", o]
    if k in VID:
        nome, ini = VID[k]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{fr / FPS + 0.2:.3f}", "-i", os.path.join(HERE if os.path.exists(os.path.join(HERE, "takes", nome + ".mp4")) else os.path.join(TAKES, ".."), "takes", nome + ".mp4"), "-an", "-vf", f"fps={FPS},setsar=1", *enc], check=True)
        return o
    nome, ks = FOTO[k]
    im = Image.open(os.path.join(TAKES, nome + ".jpg")).convert("RGB")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", *enc], stdin=subprocess.PIPE)

    def quadro(x):
        a, b, w = ret(ks, x)
        h = w * 16 / 9
        assert a >= 0 and b >= 0 and a + w <= im.width + .5 and b + h <= im.height + .5, (k, x, a, b, w)
        return im.resize((1080, 1920), Image.LANCZOS, box=(a, b, min(a + w, im.width), min(b + h, im.height)))
    for n in range(fr):
        x = n / FPS
        if abs(ret(ks, x + 0.5 / FPS)[0] - ret(ks, x)[0]) > 4:      # rastro só na passada rápida
            f = quadro(x)
            for j in range(1, 8):
                f = Image.blend(f, quadro(x + j / 16 / FPS), 1 / (j + 1))
        else:
            f = quadro(x)
        p.stdin.write(f.tobytes())
    p.stdin.close()
    assert p.wait() == 0
    return o


if "base" in sys.argv:
    foot = os.path.join(HERE, "assets", "footage")
    with ThreadPoolExecutor(3) as ex:
        paths = list(ex.map(plano, ORDEM))
    with open(os.path.join(foot, "lista.txt"), "w") as h:
        h.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(foot, "lista.txt"), "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "de", END)

# ---------- textos ----------
H, js, sfx = [], [], []


def el(texto, topo, tam, a, z=None, cls="", pulo=True, imediato=False):
    i = f"e{len(H)}"
    H.append(f'<div class="l {cls}" id="{i}" style="top:{topo}px;font-size:{tam}px"><span>{texto}</span></div>')
    if imediato:
        js.append(f'tl.set("#{i}", {{ opacity: 1 }}, 0);')
    elif pulo:
        js.append(f'tl.fromTo("#{i}", {{ opacity: 0, scale: 0.82 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(1.6)" }}, {a:.3f});')
    else:
        js.append(f'tl.set("#{i}", {{ opacity: 1 }}, {a:.3f});')
    if z:
        js.append(f'tl.set("#{i}", {{ opacity: 0 }}, {q(z):.4f});')
    return i


# preço: na tela desde o quadro 0; só sai para a conta do "cada um"
# na abertura o texto fica embaixo, na mesa vazia, para não cobrir o lanche; na passada ele sobe para o alto
el("R$ 59,90", 1240, 176, 0, C["passa"], "am", imediato=True)
el("não é o preço de", 1430, 62, t("não"), C["passa"])
u = el('1 hambúrguer<i class="risco"></i>', 1496, 98, t("um"), C["passa"])
pr = el("R$ 59,90", 190, 186, C["passa"], C["cada"], "am", pulo=False)
js.append(f'tl.fromTo("#{pr}", {{ y: 520 }}, {{ y: 0, duration: 0.24, ease: "power4.out" }}, {C["passa"]:.4f}); tl.set("#veu", {{ opacity: 0 }}, 0); tl.set("#veu", {{ opacity: 1 }}, {C["passa"]:.4f}); tl.set("#veuum", {{ opacity: 0 }}, {C["passa"]:.4f});')
js.append(f'tl.fromTo("#{u} .risco", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.2, ease: "power3.out" }}, {t("hambúrguer") + 0.26:.3f});')
el("é o preço de", 400, 66, P2, C["trio"], pulo=False)
el("2", 460, 190, P2 + 0.14, P3, "am")
el("3 hambúrgueres", 470, 104, P3 + 0.12, C["trio"])
js.append(f'tl.to("#{pr} span", {{ scale: 1.05, duration: 0.09, yoyo: true, repeat: 1, ease: "power2.out" }}, {t("três"):.3f});')
el("Santo Trio", 400, 92, t("santo"), C["cada"])
for a, z, txt, tam in ((t("salada"), C["bacon"], "1 Salada", 120), (t("bacon"), C["aneis"], "1 Bacon", 120)):
    el(txt, 1440, tam, a, z)
    sfx.append(("pop.mp3", a - 0.02, 0.2))
el("1 com anéis de cebola", 1432, 74, t("um", 4), C["cada"])
el("e barbecue", 1514, 92, t("barbecue") - 0.08, C["cada"])
sfx.append(("pop.mp3", t("anéis") - 0.02, 0.2))
el("menos de", 190, 80, C["cada"] + 0.04, C["dias"])
el("R$ 20", 275, 220, t("vinte") - 0.05, C["dias"], "am")
el("cada um", 520, 104, t("cada"), C["dias"])
el("R$ 59,90", 190, 186, C["dias"], None, "am", pulo=False)
el("de segunda a quinta", 400, 78, C["dias"] + 0.04, C["cta"])
el("a partir das 18h", 495, 78, C["hora"] + 0.04, C["cta"])
el("Santo Burger Atibaia", 610, 78, t("santo", 2), C["cta"])
el("Clica no botão", 400, 96, t("clica"))
el("e pede o seu", 505, 96, t("pede") - 0.04)
H.append('<div class="ig"><div class="ig-c"><div class="ig-r"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="ig-h">@santoburgeratibaia</div><div class="ig-s">seg a qui, das 18h · terça fechado</div></div></div></div>'
         '<svg class="seta" viewBox="0 0 120 110" data-livre><path d="M60 6V92M18 54l42 42 42-42" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>')
js.append(f'tl.fromTo(".ig-c", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {t("botão"):.3f});')
js.append(f'tl.fromTo(".seta", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.2 }}, {t("abaixo"):.3f}); tl.to(".seta", {{ y: 16, duration: 0.26, ease: "sine.inOut", yoyo: true, repeat: 7 }}, {t("abaixo") + 0.2:.3f});')
sfx += [("whoosh-short.mp3", P2, 0.2), ("whoosh-short.mp3", P3, 0.2), ("impact-bass-1.mp3", t("três"), 0.24), ("impact-bass-2.mp3", t("vinte") - 0.03, 0.22), ("click.mp3", t("botão"), 0.35)]

for k in ORDEM:      # escurece a base só quando tem texto embaixo
    js.append(f'tl.set("#veub", {{ opacity: {int(k in ("salada", "bacon", "aneis", "molho"))} }}, {C[k]:.4f});')

CSS = """
      #veu { position: absolute; inset: 0; z-index: 1; background: linear-gradient(180deg, rgba(8,4,2,.72) 0%, rgba(8,4,2,.5) 22%, rgba(8,4,2,0) 36%); }
      #veuum { position: absolute; inset: 0; z-index: 1; background: linear-gradient(180deg, rgba(8,4,2,0) 56%, rgba(8,4,2,.62) 70%, rgba(8,4,2,.72) 100%); }
      #veub { position: absolute; inset: 0; z-index: 1; opacity: 0; background: linear-gradient(180deg, rgba(8,4,2,0) 66%, rgba(8,4,2,.42) 80%, rgba(8,4,2,.42) 100%); }
      .l { position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; opacity: 0; z-index: 4; color: #fff; font-weight: 900; line-height: 1.12; letter-spacing: -0.035em;
           text-shadow: 0 4px 22px rgba(0,0,0,.6), 0 2px 5px rgba(0,0,0,.55); }
      .l span { display: inline-block; position: relative; } .am { color: #ffd21a; }
      .risco { position: absolute; left: -2%; top: 53%; width: 104%; height: 14px; border-radius: 8px; background: #ff2d20; transform-origin: 0 50%; transform: rotate(-2deg); }
      .ig { position: absolute; left: 0; width: 1080px; top: 640px; display: flex; justify-content: center; z-index: 8; }
      .ig-c { display: flex; align-items: center; gap: 22px; padding: 16px 40px 16px 16px; border-radius: 999px; background: #fff; color: #14110c; opacity: 0; box-shadow: 0 24px 50px rgba(0,0,0,.45); }
      .ig-r { width: 118px; height: 118px; box-sizing: border-box; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .ig-r img { display: block; box-sizing: border-box; width: 108px; height: 108px; border-radius: 50%; border: 4px solid #fff; object-fit: cover; }
      .ig-h { font-weight: 800; font-size: 42px; letter-spacing: -0.02em; white-space: nowrap; } .ig-s { font-weight: 600; font-size: 31px; color: #4b4740; margin-top: 4px; white-space: nowrap; }
      .seta { position: absolute; left: 495px; top: 1548px; width: 90px; height: 82px; z-index: 8; opacity: 0; }
"""
AUD = "\n        ".join(
    [f'<audio id="voz" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{DUR_V:.3f}" data-track-index="10" data-volume="1"></audio>']
    + [f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.7" data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (a, at, v) in enumerate(sfx)])
NL, NJ = "\n        ", "\n      "
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Montserrat"; src: url("assets/fonts/Montserrat.ttf"); font-weight: 100 900; font-style: normal; }}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: "Montserrat"; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 0; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
        <div id="veu"></div><div id="veub"></div><div id="veuum"></div>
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
print("duração", END, C, "passadas", round(P2, 2), round(P3, 2))
