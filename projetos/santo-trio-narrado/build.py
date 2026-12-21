"""Santo Burger Atibaia (SP): "Me arrependi" · Santo Trio narrado com caixinha (piloto, 21/12/2026).
Voz clonada do Arthur, copy do modelo Arrependimento. Caixinha dupla no alto (linha pequena +
palavra forte) e legenda de 1 a 3 palavras em ~63% da altura, com o ingrediente em amarelo.
Só imagens do Santo Trio de verdade. Vídeo entra sem zoom; só foto tem avanço (a 4x). Uso: python build.py base | python build.py"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(HERE, "..", "santo-atibaia", "takes")
MEU = os.path.join(HERE, "takes")
FPS, VA = 30, 0.0
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
limpo = lambda s: s.strip(" .,!?").lower()


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def t(palavra, n=1):
    return round(VA + [w for w in W if limpo(w["w"]) == palavra][n - 1]["s"], 3)


def q(x):
    return round(round(x * FPS) / FPS - 0.004, 4)      # 4 ms antes do quadro: texto e imagem trocam no mesmo quadro


DUR_V = dur(os.path.join(HERE, "assets", "audio", "narracao.wav"))
END = round(round((VA + DUR_V + 1.3) * FPS) / FPS, 4)
C = {"gancho": 0.0, "atibaia": q(t("aqui") - 0.04), "antes": q(t("me", 2) - 0.04), "moro": q(t("eu", 2) - 0.04), "cansado": q(t("já") - 0.06),
     "santo": q(t("aí") - 0.04), "trio": q(t("no") - 0.04), "salada": q(t("salada") - 0.14), "onion": q(t("anéis") - 0.2), "bbq": q(t("com", 2) - 0.04),
     "bacon": q(t("bacon") - 0.22), "mini": q(t("mini") - 0.3), "preco": q(t("de", 4) - 0.03), "menu": q(t("abro") - 0.1), "sacola": q(t("eles") - 0.04), "fim": q(t("clica") - 0.04)}

# cortes extras dentro da mesma caixinha (só imagem)
D = {**C, "marca": q(t("santo") - 0.04), "alface": q(t("alface") - 0.12), "tomate": q(t("tomate") - 0.06), "maio": q(t("maionese") - 0.1),
     "tres": C["preco"], "preco": q(t("os") - 0.02), "trio2": q(t("pede") - 0.04)}
f = lambda n: os.path.join(FOTOS, n + ".jpg")
v = lambda n: os.path.join(MEU, n + ".mp4")
# v2: vídeo sempre que existe (recortar.sh: 4K da montagem, sem as comandas); foto só onde precisa ver os três juntos
F = [("gancho", "F59", (1.0, 1.05, 0.5, 0.6)), ("trio", "F21", (1.0, 1.05, 0.5, 0.7)), ("preco", "F59", (1.08, 1.03, 0.55, 0.45)), ("trio2", "T19", (1.0, 1.05, 0.5, 0.6))]
V = [("atibaia", "fecho", 0), ("antes", "salada_mao", 0.1), ("moro", "embala", 0.1), ("cansado", "cansado", 0), ("santo", "santo", 0.15), ("marca", "marca", 0.05),
     ("salada", "pronto", 0.25), ("alface", "alface", 0.05), ("tomate", "tomate", 0), ("maio", "maionese", 0.1), ("onion", "aneis", 0), ("bbq", "barbecue", 0),
     ("bacon", "bacon", 0), ("mini", "mini", 0.05), ("tres", "tres", 0), ("menu", "salada_mao", 0), ("sacola", "sacola", 0), ("fim", "fecho", 2.3)]
BASE = sorted([("f", f(n), z, k) for k, n, z in F] + [("v", v(n), a, k) for k, n, a in V], key=lambda b: D[b[3]])


def foto(z0, z1, cx, cy, n):
    z = f"({z0}+({z1}-{z0})*on/{max(n - 1, 1)})"
    return (f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,"
            f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))'"
            f":d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p")


def plano(i):
    tipo, src, ini, chave = BASE[i]
    t1 = END if i == len(BASE) - 1 else D[BASE[i + 1][3]]
    fr = round(t1 * FPS) - round(D[chave] * FPS)
    o = os.path.join(HERE, "assets", "footage", f"shot_{i:02d}.mp4")
    if tipo == "f":
        ent, vf = ["-loop", "1", "-framerate", str(FPS), "-i", src], foto(*ini, fr)
    else:
        if ini + fr / FPS > dur(src):
            print("AVISO: passa do fim", chave)
        ent, vf = ["-ss", f"{ini:.3f}", "-i", src], "setsar=1,format=yuv420p"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ent, "-an", "-vf", vf, "-frames:v", str(fr), "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
    return o


def base():
    foot = os.path.join(HERE, "assets", "footage")
    with ThreadPoolExecutor(4) as ex:
        paths = list(ex.map(plano, range(len(BASE))))
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as h:
        h.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "de", END)


if "base" in sys.argv:
    base()

# ---------------------------------------------------------------- grafismo
js, sfx, H = [], [], []


def caixa(id_, peq, forte, a, z, bate=None, cls="", som=("pop.mp3", 0.2), nota=""):
    """caixinha dupla: a linha pequena entra no começo da frase, a forte bate na palavra"""
    bate = a if bate is None else bate
    H.append(f'<div class="cx {cls}" id="{id_}"><span class="p">{peq}</span><span class="f">{forte}</span>{nota}</div>')
    js.append(f'tl.set("#{id_}", {{ opacity: 1 }}, {a:.3f});')
    if a > 0:
        js.append(f'tl.fromTo("#{id_} .p", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out", immediateRender: false }}, {a:.3f});')
        js.append(f'tl.fromTo("#{id_} .f", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.4)" }}, {bate:.3f});')
        sfx.append((som[0], bate, som[1]))
    else:
        js.append(f'tl.fromTo("#{id_} .f", {{ scale: 0.92 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)" }}, 0);')
    js.append(f'tl.set("#{id_}", {{ opacity: 0 }}, {z:.3f});')


caixa("k0", "eu pedi o trio que", "TODO MUNDO FALA", 0.0, C["atibaia"])
caixa("k1", "aqui em Atibaia...", "E ME ARREPENDI", C["atibaia"], C["antes"], t("me") - 0.03, som=("impact-bass-1.mp3", 0.24))
caixa("k2", "me arrependi...", "DE NÃO TER<br>PEDIDO ANTES", C["antes"], C["moro"], t("não") - 0.04, "m")
caixa("k3a", "eu moro", "AQUI NA REGIÃO", C["moro"], C["cansado"], t("aqui", 2) - 0.04)
caixa("k3", "cansado de pedir lanche", "E ME FRUSTRAR", C["cansado"], C["santo"], t("me", 3) - 0.08)
caixa("k4", "aí conheci o", "SANTO BURGER", C["santo"], C["trio"], t("santo") - 0.05, som=("sparkle.mp3", 0.16))
caixa("k5", "no Santo Trio vêm", "3 LANCHES", C["trio"], C["salada"], t("três") - 0.04)
caixa("k6", "1 de 3", "SALADA", C["salada"], C["onion"], C["salada"] + 0.06)
caixa("k7", "2 de 3", "ONION", C["onion"], C["bacon"], C["onion"] + 0.06)
caixa("k8", "3 de 3", "BACON", C["bacon"], C["mini"], C["bacon"] + 0.06)
caixa("k9", "olha o tamanho disso", "NÃO É MINI!", C["mini"], C["preco"], t("mini") - 0.04, som=("impact-bass-2.mp3", 0.22))
caixa("k10", "de segunda a quinta, os 3 por", "R$ 59,90", C["preco"], C["menu"], t("cinquenta") - 0.05, "g", ("sparkle.mp3", 0.2),
      '<span class="n">a partir das 18h · terça fechado</span>')
js.append(f'tl.fromTo("#k10 .n", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {t("noventa"):.3f});')

# print real do produto no cardápio, em tela cheia, com o toque no botão
H.append('<div id="menu"><img src="assets/img/menu_c.png" alt="" /><i id="dedo" data-livre></i></div>')
js.append(f'tl.fromTo("#menu", {{ y: 1920 }}, {{ y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {C["menu"]:.3f});')
js.append(f'tl.fromTo("#dedo", {{ opacity: 0, scale: 1.7 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power3.out" }}, {t("peço") - 0.12:.3f});')
js.append(f'tl.fromTo("#dedo", {{ scale: 1 }}, {{ scale: 0.72, duration: 0.09, yoyo: true, repeat: 1, immediateRender: false }}, {t("peço") + 0.12:.3f});')
js.append(f'tl.set("#menu", {{ opacity: 0 }}, {C["sacola"]:.3f});')
sfx += [("whoosh-short.mp3", C["menu"], 0.24), ("click.mp3", t("peço") + 0.12, 0.34)]
caixa("k11", "abro o cardápio", "PEÇO E PRONTO", C["menu"] + 0.16, C["sacola"], t("peço") - 0.04, "baixa")
caixa("k12", "eles entregam aqui", "OU RETIRA LÁ", C["sacola"], C["fim"], t("ou") - 0.04)
caixa("k13", "clica no botão abaixo", "PEDE O SEU TRIO", C["fim"], END + 1, t("pede") - 0.04, som=("impact-bass-1.mp3", 0.22))
H.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
         '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">seg a qui, das 18h · terça fechado</div></div></div></div>')
js.append(f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out" }}, {t("pede") + 0.25:.3f});')
sfx.append(("click-soft.mp3", t("pede") + 0.25, 0.22))

# legenda: 1 a 3 palavras, quebra na pontuação; some no preço e no cardápio (a caixinha já diz) e no fecho
AMAR = {"alface", "tomate", "maionese", "cebola", "barbecue", "bacon", "cheddar"}
MUDA = [(C["preco"], C["sacola"]), (t("pede") + 0.2, END)]
g, grupos = [], []
CORTES = sorted(C.values())
plano_de = lambda x: sum(1 for c in CORTES if c <= x + 0.16)
for w in W:
    if g and (len(g) == 3 or len(" ".join(x["w"] for x in g)) + len(w["w"]) > 15 or g[-1]["w"][-1] in ".,!?" or plano_de(g[0]["s"]) != plano_de(w["s"])):
        grupos.append(g)
        g = []
    g.append(w)
grupos.append(g)
ini_lg = lambda g: next((c for c in CORTES if -0.1 < g[0]["s"] - c < 0.2), VA + g[0]["s"] - 0.02)     # troca junto com o corte
for i, g in enumerate(grupos):
    a = ini_lg(g)
    z = ini_lg(grupos[i + 1]) if i + 1 < len(grupos) else END
    if any(m0 - 0.05 <= a < m1 - 0.05 for m0, m1 in MUDA):
        continue
    for m0, m1 in MUDA:
        if a < m0 < z:
            z = m0
    tx = " ".join(f'<b class="am">{limpo(x["w"]).upper()}</b>' if limpo(x["w"]) in AMAR else limpo(x["w"]).upper() for x in g)
    H.append(f'<div class="lg" id="l{i}"><span>{tx}</span></div>')
    js.append(f'tl.set("#l{i}", {{ opacity: 1 }}, {max(a, 0):.3f});')
    js.append(f'tl.fromTo("#l{i} span", {{ scale: 0.86 }}, {{ scale: 1, duration: 0.14, ease: "back.out(2)", immediateRender: false }}, {max(a, 0):.3f});')
    js.append(f'tl.set("#l{i}", {{ opacity: 0 }}, {z:.3f});')

CSS = """
      #root { font-family: "Montserrat", sans-serif; }
      .cx { position: absolute; left: 0; right: 0; top: 262px; z-index: 5; opacity: 0; display: flex; flex-direction: column; align-items: center; }
      .cx .p { position: relative; z-index: 2; display: inline-block; background: #fff; color: #14110c; font-weight: 700; font-size: 46px; line-height: 1; letter-spacing: -0.01em; padding: 17px 30px 19px; border-radius: 16px; white-space: nowrap; }
      .cx .f { position: relative; z-index: 1; margin-top: -8px; display: inline-block; background: #f7c23a; color: #14110c; font-family: "Anton", sans-serif; font-size: 116px; line-height: 1.04; text-align: center; padding: 22px 36px 27px; border-radius: 22px; white-space: nowrap; box-shadow: 0 16px 44px rgba(0,0,0,.28); }
      .m .f { font-size: 108px; } .g .f { font-size: 180px; padding: 24px 50px 32px; }
      .baixa { top: 1120px; } .baixa .f { padding-bottom: 46px; } .baixa .p { background: #14110c; color: #fff; }
      .n { margin-top: 18px; background: rgba(20,17,12,.86); color: #fff; font-weight: 600; font-size: 38px; line-height: 1; padding: 16px 28px 18px; border-radius: 14px; white-space: nowrap; }
      .lg { position: absolute; left: 96px; right: 96px; top: 1190px; z-index: 4; opacity: 0; text-align: center; font-weight: 800; font-size: 64px; line-height: 1.1; color: #fff; white-space: nowrap;
            text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 10px rgba(0,0,0,.75), 0 6px 26px rgba(0,0,0,.55); }
      .lg span { display: inline-block; } .lg .am { font-weight: 900; color: #ffd34d; }
      #menu { position: absolute; inset: 0; z-index: 3; background: #fff; transform: translateY(1920px); overflow: hidden; } #menu img { width: 1080px; display: block; }
      #dedo { position: absolute; left: 700px; top: 1740px; width: 130px; height: 130px; border-radius: 50%; opacity: 0; background: rgba(255,255,255,.42); border: 6px solid rgba(255,255,255,.95); box-sizing: border-box; box-shadow: 0 6px 24px rgba(0,0,0,.35); }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1400px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0; background: #fff; color: #14110c; box-shadow: 0 24px 60px rgba(8,12,20,.4); }
      .bib-ig-ring { width: 118px; height: 118px; box-sizing: border-box; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; box-sizing: border-box; width: 108px; height: 108px; border-radius: 50%; border: 4px solid #fff; object-fit: cover; }
      .bib-ig-handle { font-weight: 800; font-size: 42px; letter-spacing: -0.02em; white-space: nowrap; } .bib-ig-sub { font-weight: 500; font-size: 32px; color: #4b4740; margin-top: 4px; white-space: nowrap; }
"""
AUD = "\n        ".join(
    [f'<audio id="voz" class="clip" src="assets/audio/narracao.wav" data-start="{VA}" data-duration="{DUR_V:.3f}" data-track-index="10" data-volume="1"></audio>']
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
      @font-face {{ font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf"); font-weight: 400; font-style: normal; }}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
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
print("duração", END, C)
print(" | ".join(" ".join(x["w"] for x in g) for g in grupos))
