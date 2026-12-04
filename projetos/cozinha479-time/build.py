"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): promo "leve 3, pague 2" de segunda a quinta, no formato do estilo 18
"Qual é o seu time?" adaptado para os três xis da promo (Salada, Frango, Calabresa): grade de 3 faixas em vez de 2x2.
Quando a voz chama o time, a faixa dele acende e abre em tela cheia; no fim as três acendem juntas ("nem precisa escolher"),
entra o bloco da oferta, "COMENTA O SEU TIME" e o card do Instagram (bib. 01). Sem preço.
Voz ElevenLabs Ana Alice (ORgG8rwdAiMYRug8RJwR), eleven_v3, 1 geração com sobra "Beijo!" cortada, colada.
Takes em ../cozinha479/takes (sem zoom), foto com avanço suave a 4x. Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "cozinha479", "takes")
FOTOS = os.path.join(HERE, "..", "cozinha479", "fotos")
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


END = round(W[-1]["e"] + 2.4, 2)
ROW = 640
# faixas da grade: (take, início, duração útil, y do recorte 1080x640 no take 1080x1920) — tocam a 0,5x e congelam no fim
TILES = [("T26", 47.5, 3.4, 980), ("T25", 2.0, 2.0, 700), ("T00", 111.6, 3.0, 1030)]
TIMES = [("TIME SALADA", "Xis Salada"), ("TIME FRANGO", "Xis Frango"), ("TIME CALABRESA", "Xis Calabresa")]

# ("grade", destaque | None | "todos", palavra) | ("cheio", take, início, palavra) | ("foto", foto, x, z0, z1, palavra)
SEG = [
    ("grade", None, 0),                  # "Qual é o seu xis na Cozinha 479?"
    ("grade", 0, 8),                     # "Time salada"
    ("cheio", "T26", 38.2, 10),          # "Hambúrguer de 150 gramas": o xis abrindo ao meio
    ("cheio", "T29", 0.0, 14),           # "com ovo e queijo": hambúrguer e queijo de perto
    ("grade", 1, 18),                    # "Time frango"
    ("cheio", "T23", 0.4, 20),           # "Iscas de frango": iscas na chapa
    ("cheio", "T22", 1.0, 23),           # "feitas na chapa": ovo e iscas na chapa
    ("grade", 2, 26),                    # "Time calabresa"
    ("cheio", "T00", 93.4, 28),          # "Calabresa fatiada": o dono abre o xis
    ("foto", "F09", 0.0, 1.0, 1.06, 30), # "com milho e ervilha": recheio de perto
    ("grade", "todos", 34),              # "E de segunda a quinta nem precisa escolher: leva três e paga dois. Comenta..." + card
]
T0 = [0.0 if i == 0 else w(s[-1]) for i, s in enumerate(SEG)]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def run(args):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], check=True)


def base():
    os.makedirs(FOOT, exist_ok=True)
    paths = []
    for i, s in enumerate(SEG):
        t0, t1 = T0[i], (END if i == len(SEG) - 1 else T0[i + 1])
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(FOOT, f"seg_{i:02d}.mp4")
        if s[0] == "grade":
            ins, fc = [], []
            for k, (take, ss, d, y) in enumerate(TILES):
                ins += ["-ss", f"{ss:.3f}", "-t", f"{d:.3f}", "-i", os.path.join(TAKES, take + ".mp4")]
                fc.append(f"[{k}:v]setpts=2*PTS,fps={FPS},crop=1080:{ROW}:0:{y},tpad=stop_mode=clone:stop_duration=30,setsar=1[t{k}]")
            fc.append("[t0][t1][t2]vstack=inputs=3,format=yuv420p[v]")
            run([*ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-frames:v", str(fr), "-r", str(FPS),
                 "-c:v", "libx264", "-preset", "fast", "-crf", "14", o])
        elif s[0] == "cheio":
            _, take, ss, _ = s
            src = os.path.join(TAKES, take + ".mp4")
            if ss + fr / FPS > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + fr / FPS:.2f}>{dur(src):.2f})")
            run(["-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", "fps=30,tpad=stop_mode=clone:stop_duration=6,setsar=1,format=yuv420p",
                 "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o])
        else:
            _, foto, x, z0, z1, _ = s
            vf = (f"crop=ih*9/16:ih:(iw-ih*9/16)*{x}:0,scale=4320:7680:flags=lanczos,"
                  f"zoompan=z='{z0}+({z1}-{z0})*on/{max(fr - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
                  "setsar=1,format=yuv420p")
            run(["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(FOTOS, foto + ".jpg"), "-vf", vf,
                 "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o])
        paths.append(o)
    lst = os.path.join(FOOT, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    run(["-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "15",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base.mp4")])
    print("base.mp4", round(dur(os.path.join(FOOT, "base.mp4")), 2), "s")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()

JAN = [(T0[i], END if i == len(SEG) - 1 else T0[i + 1]) for i in range(len(SEG))]
GRADES = [(i, s[1]) for i, s in enumerate(SEG) if s[0] == "grade"]
CHEIO = []
for k in range(3):
    ini, fim = GRADES[k + 1][0], GRADES[k + 2][0]
    CHEIO.append((k, JAN[ini + 1][0], JAN[fim - 1][1]))

LEG = [(10, "hambúrguer de 150 g"), (14, "com ovo e queijo"), (20, "iscas de frango"), (23, "feitas na chapa"),
       (28, "calabresa fatiada"), (30, "com milho e ervilha")]
legs = []
for k, (i, txt) in enumerate(LEG):
    fim = w(LEG[k + 1][0]) if k + 1 < len(LEG) else w(34)
    for corte in (w(18), w(26), w(34)):
        if w(i) < corte < fim:
            fim = corte
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

corpo = []
for k in range(3):
    y = k * ROW
    corpo.append(f'<div class="tl" id="tl{k}" style="top:{y + 34}px"><div class="chip">{TIMES[k][0]}</div></div>')
    corpo.append(f'<div class="dim" id="dm{k}" style="top:{y}px"></div>')
    corpo.append(f'<div class="hl" id="hl{k}" style="top:{y}px"></div>')
for k, (time_, nome) in enumerate(TIMES):
    corpo.append(f'<div class="cab" id="cb{k}"><div class="chip">{time_}</div><div class="big">{nome}</div></div>')
corpo.append('<div class="titulo" id="tt0" style="top:450px"><span>QUAL É O SEU XIS?</span></div>')
corpo.append('<div class="titulo" id="tt1" style="top:150px"><span>COMENTA O SEU TIME</span></div>')
corpo.append('<div id="escuro"></div>')
corpo.append('<div id="oferta"><div class="chip" id="of1">DE SEGUNDA A QUINTA</div><div class="big" id="of2">LEVE 3<br>PAGUE 2</div></div>')
corpo += [f'<div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
corpo.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
             '<div><div class="bib-ig-handle">@cozinha479xisartesanais</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
CORPO = "\n        ".join(corpo)

CSS = """
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.55) 10%, rgba(0,0,0,0)); opacity: 0; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 700px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0)); opacity: 0; }
      .tl { position: absolute; left: 36px; z-index: 4; opacity: 0; }
      .chip { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 34px; letter-spacing: 0.04em; color: #111; background: #ffcf1f;
              padding: 10px 22px; border-radius: 12px; transform: rotate(-2deg); box-shadow: 0 8px 24px rgba(0,0,0,.35); white-space: nowrap; display: inline-block; }
      .dim { position: absolute; left: 0; width: 1080px; height: 640px; background: rgba(0,0,0,.74); z-index: 3; opacity: 0; }
      .hl { position: absolute; left: 0; width: 1080px; height: 640px; box-sizing: border-box; border: 10px solid #ffcf1f; z-index: 5; opacity: 0; }
      .cab { position: absolute; left: 0; right: 0; top: 210px; z-index: 4; display: flex; flex-direction: column; align-items: center; opacity: 0;
             text-shadow: 0 6px 30px rgba(0,0,0,.65); }
      .cab .chip { font-size: 40px; padding: 12px 26px; }
      .cab .big { font-family: "Anton", sans-serif; font-size: 150px; line-height: 1; color: #fff; margin-top: 18px; white-space: nowrap; }
      .titulo { position: absolute; left: 0; right: 0; top: 590px; z-index: 6; display: flex; justify-content: center; opacity: 0; }
      .titulo span { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 66px; letter-spacing: 0.02em; color: #111; background: #ffcf1f;
                     padding: 22px 40px; border-radius: 22px; transform: rotate(-2deg); box-shadow: 0 14px 40px rgba(0,0,0,.45); white-space: nowrap; }
      #escuro { position: absolute; inset: 0; background: rgba(0,0,0,.42); z-index: 5; opacity: 0; }
      #oferta { position: absolute; left: 0; right: 0; top: 650px; z-index: 6; display: flex; flex-direction: column; align-items: center; }
      #oferta .chip { font-size: 44px; padding: 14px 30px; opacity: 0; }
      #oferta .big { font-family: "Anton", sans-serif; font-size: 230px; line-height: 0.95; color: #ffcf1f; text-align: center; margin-top: 22px; opacity: 0;
                     text-shadow: 0 10px 40px rgba(0,0,0,.6); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 72px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.8), 0 1px 3px rgba(0,0,0,.6); }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1530px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 36px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.72); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js, sfx = [], []
for i, dest in GRADES:
    a, b = JAN[i]
    for k in range(3):
        js.append(f'tl.fromTo("#tl{k}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)", immediateRender: false }}, {a + 0.05 * k:.3f});')
        js.append(f'tl.set("#tl{k}", {{ opacity: 0 }}, {b:.3f});')
        if isinstance(dest, int) and k != dest:
            js.append(f'tl.fromTo("#dm{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.18, immediateRender: false }}, {a + 0.08:.3f});')
            js.append(f'tl.set("#dm{k}", {{ opacity: 0 }}, {b:.3f});')
    if isinstance(dest, int):
        js.append(f'tl.fromTo("#hl{dest}", {{ opacity: 0, scale: 1.04 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {a + 0.08:.3f});')
        js.append(f'tl.set("#hl{dest}", {{ opacity: 0 }}, {b:.3f});')
        sfx.append(("pop.mp3", a + 0.08, 0.24))
    elif dest is None:
        js.append(f'tl.fromTo("#tt0", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }}, {a + 0.15:.3f});')
        js.append(f'tl.to("#tt0", {{ opacity: 0, duration: 0.15 }}, {b - 0.15:.3f});')
        sfx.append(("pop.mp3", a + 0.15, 0.24))
    else:   # "todos": nem precisa escolher → as três acendem, oferta, comenta, card
        for k in range(3):
            at = w(39) + 0.16 * k
            js.append(f'tl.fromTo("#hl{k}", {{ opacity: 0, scale: 1.04 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)", immediateRender: false }}, {at:.3f});')
            sfx.append(("pop.mp3", at, 0.2))
        js.append(f'tl.to("#tl1", {{ opacity: 0, duration: 0.1 }}, {w(35) + 0.12:.3f});')   # o chip da oferta entra no lugar do TIME FRANGO
        js.append(f'tl.fromTo("#escuro", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, immediateRender: false }}, {w(35):.3f});')
        js.append(f'tl.fromTo("#of1", {{ opacity: 0, scale: 0.6, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }}, {w(35):.3f});')
        js.append(f'tl.fromTo("#of2", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out", immediateRender: false }}, {w(42) - 0.05:.3f});')
        sfx.append(("pop.mp3", w(35), 0.22))
        sfx.append(("impact-bass-1.mp3", w(42) - 0.05, 0.2))
        js.append(f'tl.fromTo("#tt1", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }}, {w(47):.3f});')
        sfx.append(("pop.mp3", w(47), 0.22))
        for k in range(3):
            js.append(f'tl.to("#tl{k}", {{ opacity: 0, duration: 0.15 }}, {w(47) - 0.15:.3f});')
for k, a, b in CHEIO:
    js.append(f'tl.fromTo("#cb{k}", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "expo.out", immediateRender: false }}, {a:.3f});')
    js.append(f'tl.set("#cb{k}", {{ opacity: 0 }}, {b:.3f});')
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: 1 }}, {a:.3f});')
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: 0 }}, {b:.3f});')
    sfx.append(("whoosh-short.mp3", a - 0.08, 0.16))
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.88, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
IG = w(51)
js += [f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
       f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG:.3f});']
sfx.append(("click-soft.mp3", IG, 0.24))
JS = "\n      ".join(js)

aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(sfx):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.9" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: normal; }}\n      ' for n, a, wt in [
    ("Inter", "Inter-Medium.ttf", 500), ("Inter", "Inter-ExtraBold.ttf", 800), ("Montserrat", "Montserrat-Black.ttf", 900), ("Anton", "Anton-Regular.ttf", 400)])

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
        <div id="somT"></div><div id="somB"></div>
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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| segmentos", [round(t, 2) for t in T0])
