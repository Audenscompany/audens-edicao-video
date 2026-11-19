"""Dan's Burger (Piracicaba, SP), peça 5: formato novo "Qual é o seu time?" (candidato a estilo 18).
Grade 2x2 com quatro burgers do cardápio (um por "time"). Quando a voz chama o time, o quadrado dele acende na grade e
abre em tela cheia com o nome e os ingredientes; no fim a grade inteira com "comenta o seu time", dias e horário e o card
do Instagram (bib. 01). Sem preço. Voz padrão Malu (eleven_v3), 1 geração com sobra "[pause] Beijo!" cortada, colada em
1 passada. Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "takes")
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


END = round(VOZ + 1.8, 2)
# quadrados da grade: (take, início, duração útil) — tocam a 0,5x e congelam no último quadro
TILES = [("T80", 18.4, 2.5), ("T86", 15.8, 1.4), ("A10", 29.9, 2.1), ("T91", 24.0, 2.0)]
TIMES = [("TIME CLÁSSICO", "Cheese Salad"), ("TIME BACON", "Duplo Bacon"), ("TIME QUEIJO FORTE", "BaconZola"),
         ("TIME DIFERENTÃO", "Pancetta")]

# segmentos: ("grade", destaque ou None, palavra de início) | ("cheio", take, início no take, palavra de início, zoom0, zoom1)
SEG = [
    ("grade", None, 0),                       # "Me fala qual é o seu time no Dan's!"
    ("grade", 0, 9),                          # "Time clássico"
    ("cheio", "T80", 18.6, 11, 1.06, 1.0),    # "Cheese Salad, com Angus, cheddar": herói
    ("cheio", "T80", 6.2, 16, 1.0, 1.05),     # "alface, tomate e cebola roxa": montagem
    ("grade", 1, 21),                         # "Time bacon"
    ("cheio", "T86", 15.9, 23, 1.06, 1.0),    # "Duplo Bacon": o duplo pronto
    ("cheio", "T12", 13.0, 25, 1.0, 1.05),    # "com duas carnes Angus": carnes na chapa
    ("cheio", "T12", 6.0, 29, 1.05, 1.0),     # "queijo e bacon": bacon na chapa
    ("grade", 2, 32),                         # "Time queijo forte"
    ("cheio", "A10", 5.5, 34, 1.0, 1.05),     # "forte!": fatia de gorgonzola
    ("cheio", "A10", 11.0, 35, 1.05, 1.0),    # "BaconZola, com gorgonzola": derretido
    ("cheio", "A10", 13.3, 38, 1.0, 1.05),    # "e bacon": bacon por cima
    ("grade", 3, 40),                         # "E o time diferentão"
    ("cheio", "T91", 23.5, 44, 1.06, 1.0),    # "Pancetta, com parmesão": fechando
    ("cheio", "T91", 6.5, 47, 1.0, 1.05),     # "panceta": panceta de rolo frita
    ("cheio", "T91", 21.0, 49, 1.05, 1.0),    # "e geleia de pimenta": geleia
    ("grade", None, 52),                      # "Comenta aqui qual é o seu!" + horário + card
]
T0 = [0.0 if s[0] == "grade" and s[2] == 0 else w(s[2] if s[0] == "grade" else s[3]) for s in SEG]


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
            for k, (take, ss, d) in enumerate(TILES):
                ins += ["-ss", f"{ss:.3f}", "-t", f"{d:.3f}", "-i", os.path.join(TAKES, take + ".mp4")]
                fc.append(f"[{k}:v]setpts=2*PTS,fps={FPS},scale=540:960:flags=bicubic,tpad=stop_mode=clone:stop_duration=30,setsar=1[t{k}]")
            fc.append("[t0][t1][t2][t3]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0,format=yuv420p[v]")
            run([*ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-frames:v", str(fr), "-r", str(FPS),
                 "-c:v", "libx264", "-preset", "fast", "-crf", "14", o])
        else:
            _, take, ss, _, z0, z1 = s
            d = fr / FPS
            src = os.path.join(TAKES, take + ".mp4")
            if ss + d > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f})")
            z = f"{min(z0, z1)}"   # 19/11/2026: sem zoom animado (o zoom por quadro andava em degraus e tremia); enquadramento fixo, o mais aberto dos dois
            run(["-ss", f"{ss:.3f}", "-i", src, "-an", "-vf",
                 f"tpad=stop_mode=clone:stop_duration=6,scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,format=yuv420p",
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

# janelas de cada segmento
JAN = [(T0[i], END if i == len(SEG) - 1 else T0[i + 1]) for i in range(len(SEG))]
GRADES = [(i, s[1]) for i, s in enumerate(SEG) if s[0] == "grade"]
# blocos de tela cheia por time: (time, início, fim)
CHEIO = []
for k in range(4):
    idx = [i for i, s in enumerate(SEG) if s[0] == "cheio" and i > GRADES[k + 1][0] - 1 and (k == 3 or i < GRADES[k + 2][0])]
    CHEIO.append((k, JAN[idx[0]][0], JAN[idx[-1]][1]))

# legenda (só nas telas cheias e no fim): (palavra de entrada, texto)
LEG = [(13, "com Angus, cheddar"), (16, "alface, tomate"), (18, "e cebola roxa"), (25, "duas carnes Angus"), (29, "queijo e bacon"),
       (36, "com gorgonzola"), (38, "e bacon"), (45, "com parmesão"), (47, "panceta"), (48, "e geleia de pimenta"),
       (58, "todo dia menos quarta"), (62, "a partir das 18h"), (66, "pede pelo link!")]
legs = []
for k, (i, txt) in enumerate(LEG):
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    for corte in (w(21), w(32), w(40), w(52)):          # some quando volta a grade
        if w(i) < corte < fim:
            fim = corte
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

QX = [(0, 0), (540, 0), (0, 960), (540, 960)]
corpo = []
for k, (x, y) in enumerate(QX):
    time_, nome = TIMES[k]
    baixo = y == 0
    pos = f"top:{y + 960 - 190}px" if baixo else f"top:{y + 60}px"
    corpo.append(f'<div class="tl" id="tl{k}" style="left:{x}px;{pos}"><div class="chip">{time_}</div><div class="nm">{nome}</div></div>')
    corpo.append(f'<div class="dim" id="dm{k}" style="left:{x}px;top:{y}px"></div>')
    corpo.append(f'<div class="hl" id="hl{k}" style="left:{x}px;top:{y}px"></div>')
for k, (time_, nome) in enumerate(TIMES):
    corpo.append(f'<div class="cab" id="cb{k}"><div class="chip">{time_}</div><div class="big">{nome}</div></div>')
corpo.append('<div class="titulo" id="tt0"><span>QUAL É O SEU TIME?</span></div>')
corpo.append('<div class="titulo" id="tt1"><span>COMENTA O SEU TIME</span></div>')
corpo += [f'<div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
corpo.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div>'
             '<div><div class="bib-ig-handle">@dansburgerpira</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
CORPO = "\n        ".join(corpo)

CSS = """
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.55) 10%, rgba(0,0,0,0)); opacity: 0; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 700px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0)); opacity: 0; }
      .tl { position: absolute; width: 540px; z-index: 4; display: flex; flex-direction: column; align-items: center; opacity: 0;
            text-shadow: 0 3px 14px rgba(0,0,0,.8); }
      .chip { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 30px; letter-spacing: 0.04em; color: #111; background: #ffcf1f;
              padding: 9px 20px; border-radius: 12px; transform: rotate(-2deg); box-shadow: 0 8px 24px rgba(0,0,0,.35); text-shadow: none; white-space: nowrap; }
      .tl .nm { font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #fff; margin-top: 12px; white-space: nowrap; }
      .dim { position: absolute; width: 540px; height: 960px; background: rgba(0,0,0,.74); z-index: 3; opacity: 0; }
      .hl { position: absolute; width: 540px; height: 960px; box-sizing: border-box; border: 10px solid #ffcf1f; z-index: 5; opacity: 0; }
      .cab { position: absolute; left: 0; right: 0; top: 210px; z-index: 4; display: flex; flex-direction: column; align-items: center; opacity: 0;
             text-shadow: 0 6px 30px rgba(0,0,0,.65); }
      .cab .chip { font-size: 40px; padding: 12px 26px; }
      .cab .big { font-family: "Anton", sans-serif; font-size: 170px; line-height: 1; color: #fff; margin-top: 18px; white-space: nowrap; }
      .titulo { position: absolute; left: 0; right: 0; top: 330px; z-index: 6; display: flex; justify-content: center; opacity: 0; }
      .titulo span { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 62px; letter-spacing: 0.02em; color: #111; background: #ffcf1f;
                     padding: 22px 40px; border-radius: 22px; transform: rotate(-2deg); box-shadow: 0 14px 40px rgba(0,0,0,.45); white-space: nowrap; }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 72px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.8), 0 1px 3px rgba(0,0,0,.6); }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.72); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js, sfx = [], []
for i, dest in GRADES:
    a, b = JAN[i]
    for k in range(4):
        js.append(f'tl.fromTo("#tl{k}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)", immediateRender: false }}, {a + 0.04 * k:.3f});')
        js.append(f'tl.set("#tl{k}", {{ opacity: 0 }}, {b:.3f});')
        if dest is not None and k != dest:
            js.append(f'tl.fromTo("#dm{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.18, immediateRender: false }}, {a + 0.08:.3f});')
            js.append(f'tl.set("#dm{k}", {{ opacity: 0 }}, {b:.3f});')
    if dest is not None:
        js.append(f'tl.fromTo("#hl{dest}", {{ opacity: 0, scale: 1.06 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {a + 0.08:.3f});')
        js.append(f'tl.set("#hl{dest}", {{ opacity: 0 }}, {b:.3f});')
        sfx.append(("pop.mp3", a + 0.08, 0.24))
    else:
        tid = "#tt0" if i == 0 else "#tt1"
        js.append(f'tl.fromTo("{tid}", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.4)", immediateRender: false }}, {a + 0.15:.3f});')
        js.append(f'tl.to("{tid}", {{ opacity: 0, duration: 0.15 }}, {(b if i == 0 else w(58)) - 0.15:.3f});')
        sfx.append(("pop.mp3", a + 0.15, 0.24))
for k, a, b in CHEIO:
    js.append(f'tl.fromTo("#cb{k}", {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "expo.out", immediateRender: false }}, {a:.3f});')
    js.append(f'tl.set("#cb{k}", {{ opacity: 0 }}, {b:.3f});')
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: 1 }}, {a:.3f});')
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: 0 }}, {b:.3f});')
    sfx.append(("whoosh-short.mp3", a - 0.08, 0.16))
js.append(f'tl.set("#somB", {{ opacity: 1 }}, {w(58) - 0.05:.3f});')
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.88, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
IG = w(66)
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
