"""Dan's Burger (Piracicaba, SP): promo 2 burgers por R$ 69,99, versão 2 "pra dividir".
Estilo 11 "TikTok nativo": caixas brancas arredondadas com marca-texto amarelo (legenda), selo de gancho (bib. 04),
a oferta chega como notificação do celular (bib. 03), card do Instagram no fim (bib. 01), cor natural dos takes.
Voz padrão ElevenLabs Mariana (eleven_v3, [excited]), 1 geração + a última frase regerada e emendada (emendar_fim.py,
a geração cortou o "link"), colada em 1 passada. Takes: mezaninos de ../dans-promo/takes. Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "dans-promo", "takes")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final). Zoom leve: cara de celular.
SHOTS = [
    ("T87", 18.0, 0, 1.06, 1.0),    # "Me fala quem você": os dois comendo juntos e rindo
    ("T85", 11.6, 4, 1.0, 1.05),    # "chamaria pra dividir isso aqui": os dois burgers na tábua
    ("T87", 2.0, 9, 1.0, 1.04),     # "Hoje no Dan's": letreiro neon do Dan's
    ("T85", 16.0, 13, 1.05, 1.0),   # "tem dois burgers no precinho": os dois, mais aberto
    ("T12", 26.0, 17, 1.0, 1.05),   # "Um Duplo Bacon": bacon caindo no queijo
    ("T86", 14.5, 20, 1.05, 1.0),   # "pra você": o Duplo Bacon pronto
    ("T89", 21.6, 22, 1.0, 1.05),   # "e um Cheese Salad": montagem na cozinha
    ("T89", 24.2, 26, 1.05, 1.0),   # "pra essa pessoa": carne com cheddar sobre alface e tomate
    ("T87", 13.2, 29, 1.0, 1.04),   # "E os dois saem por 69,99": mordida · notificação com o preço
    ("T16", 0.0, 41, 1.04, 1.0),    # "Mas é só hoje, viu?": tomate e alface no Cheese Salad
    ("T87", 0.0, 46, 1.0, 1.04),    # "Manda esse vídeo pra ela": os dois comendo na mesa de fora
    ("T87", 21.0, 51, 1.04, 1.0),   # "e pede pelo link": os dois comendo + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]
END = round(CUTS[-1] + 3.17, 2)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (take, ss, _, z0, z1) in enumerate(SHOTS):
        t0 = CUTS[i]
        t1 = END if i == len(SHOTS) - 1 else CUTS[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)
        d = fr / FPS
        src = os.path.join(TAKES, take + ".mp4")
        if ss + d > dur(src):
            print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
        z = f"{min(z0, z1)}"   # 19/11/2026: sem zoom animado (o zoom por quadro andava em degraus e tremia); enquadramento fixo, o mais aberto dos dois
        vf = (f"tpad=stop_mode=clone:stop_duration=6,scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,"
              f"crop=1080:1920,setsar=1,format=yuv420p")
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()

# legenda em caixa branca: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "me fala quem você <mark>chamaria</mark>"), (5, "pra <mark>dividir</mark> isso aqui?"), (9, "hoje no Dan's tem"),
       (13, "<mark>2 burgers</mark> no precinho"), (17, "um <mark>Duplo Bacon</mark> pra você"), (22, "e um <mark>Cheese Salad</mark>"),
       (26, "pra essa pessoa"), (29, "e os dois saem por"), (34, None), (41, "mas é <mark>só hoje</mark>, viu?"),
       (46, "manda esse vídeo pra ela"), (51, "e <mark>pede pelo link!</mark>")]
legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

N_IN, N_OUT = w(34) - 0.25, w(41) - 0.12     # notificação com o preço (o único lugar onde ele aparece)
G_IN, G_OUT = 0.12, CUTS[1] - 0.1             # selo do gancho
IG = w(51)

CORPO = "\n".join(
    [f'        <div class="cap" id="{a}"><div class="box"><span class="t">{t}</span></div></div>' for a, t, _, _ in legs]
    + ['        <div class="bib-gancho-row"><div class="bib-gancho">SÓ HOJE NO DAN\'S</div></div>',
       '        <div class="bib-notif"><div class="bib-notif-app"><img src="assets/img/logo.png" alt="" /></div><div style="flex:1">'
       '<div class="bib-notif-hd"><span>DAN\'S BURGER</span><span>agora</span></div>'
       '<div class="bib-notif-tt">2 burgers por <b>R$ 69,99</b></div>'
       '<div class="bib-notif-tx">Duplo Bacon + Cheese Salad · só hoje</div></div></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div>'
       '<div><div class="bib-ig-handle">@dansburgerpira</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      .cap { position: absolute; inset: 0; z-index: 4; opacity: 0; pointer-events: none; }
      .cap .box { position: absolute; left: 0; width: 1080px; top: 1250px; display: flex; justify-content: center; }
      .cap .box span.t { display: inline-block; max-width: 980px; text-align: center; background: #fff; color: #111; white-space: nowrap;
                         font-family: "Inter", sans-serif; font-weight: 700; font-size: 54px; line-height: 1.22; padding: 16px 30px 18px;
                         border-radius: 22px; box-shadow: 0 10px 30px rgba(0,0,0,.25); }
      .cap mark { background: linear-gradient(180deg, transparent 52%, #ffe45c 52%, #ffe45c 92%, transparent 92%); color: inherit; padding: 0 4px; }
      .bib-gancho-row { position: absolute; left: 0; width: 1080px; top: 200px; display: flex; justify-content: center; z-index: 5; }
      .bib-gancho { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 46px; letter-spacing: 0.02em; color: #111; opacity: 0;
                    background: #ffe45c; padding: 14px 30px; border-radius: 16px; transform: rotate(-2deg); box-shadow: 0 10px 30px rgba(0,0,0,.3); }
      .bib-notif { position: absolute; left: 50px; width: 980px; top: 110px; display: flex; gap: 24px; align-items: center; z-index: 5; opacity: 0;
                   background: rgba(250,250,250,.97); border-radius: 40px; padding: 26px 30px; box-shadow: 0 18px 50px rgba(0,0,0,.35); box-sizing: border-box; }
      .bib-notif-app { flex: none; width: 104px; height: 104px; border-radius: 26px; overflow: hidden; background: #111; }
      .bib-notif-app img { width: 104px; height: 104px; display: block; }
      .bib-notif-hd { display: flex; justify-content: space-between; font-family: "Inter", sans-serif; font-weight: 600; font-size: 30px; color: #6b6b6b; }
      .bib-notif-tt { font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #111; margin-top: 4px; }
      .bib-notif-tt b { background: linear-gradient(180deg, transparent 50%, #ffe45c 50%, #ffe45c 92%, transparent 92%); padding: 0 4px; }
      .bib-notif-tx { font-family: "Inter", sans-serif; font-weight: 500; font-size: 34px; color: #333; margin-top: 2px; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js = []
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
js += [
    f'tl.fromTo(".bib-gancho", {{ scale: 0.4, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: -2, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }}, {G_IN:.3f});',
    f'tl.to(".bib-gancho", {{ opacity: 0, y: -20, duration: 0.16, ease: "power2.in" }}, {G_OUT:.3f});',
    f'tl.fromTo(".bib-notif", {{ y: -320, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, {N_IN:.3f});',
    f'tl.to(".bib-notif", {{ y: -320, opacity: 0, duration: 0.3, ease: "power3.in" }}, {N_OUT:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
]
JS = "\n      ".join(js)

SFX = [("pop.mp3", G_IN, 0.26), ("notification.mp3", N_IN, 0.34), ("click-soft.mp3", IG, 0.24)]
SFX += [("click-soft.mp3", t0, 0.12) for _, _, t0, _ in legs[:-1]]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.9" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: normal; }}\n      ' for n, a, wt in [
    ("Inter", "Inter-Medium.ttf", 500), ("Inter", "Inter-SemiBold.ttf", 600), ("Inter", "Inter-Bold.ttf", 700),
    ("Inter", "Inter-ExtraBold.ttf", 800), ("Montserrat", "Montserrat-Black.ttf", 900)])

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {FONTES}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
{CORPO}
        {AUD}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {JS}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(c, 2) for c in CUTS])
