"""Rubi'n Burguer (Padre Bernardo, GO), vídeo 3: "Duvido você assistir até o final sem ficar com fome".
Ângulo de provocação/desejo (UGC), cortes rápidos de ~1 s com zoom, legenda palavra a palavra (Inter) +
palavra gigante em Anton vermelho + sensação em Instrument Serif itálico creme (guia de estilo, ref. 3 e 4).
Voz ElevenLabs "Mariana" (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], uma geração, colada (comum/colar_junto.py, 1 passada).
Takes ainda não usados da mesma sessão (mezz.sh, cor original). Os stories antigos do Drive ficaram fora: todos têm texto ou adesivo queimado.
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
END = round(VOZ + 1.9, 2)


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final)
SHOTS = [
    ("IMG_5503", 0.0, 0, 1.14, 1.0),    # "Duvido você assistir": Rubi'n Grill pronto
    ("IMG_5501", 2.85, 3, 1.0, 1.10),   # "esse vídeo até o": lanche fechado no papel
    ("IMG_5492", 0.0, 7, 1.10, 1.0),     # "final sem ficar com FOME": cheddar na carne
    ("IMG_5486", 0.0, 12, 1.0, 1.08),    # "Olha essa carne artesanal": pinça na chapa, carne crua
    ("IMG_5484", 2.0, 17, 1.08, 1.0),    # "chapa": carne e bacon na chapa
    ("IMG_5489", 0.0, 18, 1.0, 1.08),    # "O bacon estalando": bacon tostando
    ("IMG_5490", 0.5, 21, 1.08, 1.0),    # "do lado": carne virada e bacon
    ("IMG_5490", 3.0, 23, 1.0, 1.06),    # "E o cheddar derretendo em cima": fatia indo pra carne
    ("IMG_5493", 0.0, 29, 1.12, 1.0),    # "olha isso!": cheddar derretendo com fumaça
    ("IMG_5501", 0.0, 31, 1.0, 1.06),    # "Aí fecha com o pão brioche": mão fechando o pão
    ("IMG_5501", 2.0, 38, 1.06, 1.0),    # "pronto!": lanche no papel
    ("IMG_5494", 9.0, 39, 1.0, 1.08),    # "Ficou com fome, né?": bacon sobre o cheddar, fumaça
    ("IMG_5504", 0.5, 43, 1.0, 1.07),    # "Esse é o Rubin Grill, 22,99": lanche girando no papel
    ("IMG_5494", 3.0, 56, 1.06, 1.0),    # "Todo dia a partir das seis": pinça com bacon
    ("IMG_5492", 2.0, 64, 1.0, 1.08),    # "em Padre Bernardo": fumaça sobre o cheddar
    ("IMG_5504", 3.3, 67, 1.0, 1.06),   # "Clica no link e pede o seu": lanche girando + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]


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
        src = os.path.join(HERE, "takes", take + ".mp4")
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

# legenda pequena: (palavra de entrada, texto, estilo). Fica até a próxima entrada.
LEG = [(0, "duvido você"), (2, "assistir esse vídeo"), (5, "até o final"), (8, "sem ficar com"),
       (12, "olha essa"), (14, "carne <em>artesanal</em>"), (16, "na chapa"), (18, None),
       (20, "<em class='so'>estalando</em>"), (21, "do lado"), (23, None),
       (26, "<em class='so'>derretendo</em>"), (27, "em cima"), (29, "olha isso!"),
       (31, "aí fecha"), (33, "com o pão <em>brioche</em>"), (37, "e <em>pronto!</em>"), (39, "ficou com fome, né?"),
       (43, "esse é o"), (46, None), (56, "todo dia"), (58, "a partir das 18h"), (64, "em Padre Bernardo"),
       (67, "clica no link"), (70, "e pede o seu!")]
# palavra gigante: (id, texto, entra, sai)
GIG = [("g1", "FOME", w(11) - 0.04, w(12) - 0.02), ("g2", "BACON", w(19) - 0.04, w(23) - 0.02),
       ("g3", "CHEDDAR", w(25) - 0.04, w(31) - 0.02)]

legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    if i == 8:
        fim = w(12)  # "sem ficar com" fica junto do FOME
    legs.append((f"l{k}", txt, w(i) - 0.03, fim - 0.02))

CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + [f'        <div class="gig" id="{a}"><span>{t}</span></div>' for a, t, _, _ in GIG]
    + ['        <div id="preco"><div class="nome">Rubi\'n Grill</div><div class="valor"><small>R$</small>22,99</div></div>',
       '        <div id="flash"></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div>'
       '<div><div class="bib-ig-handle">@rubinburguer</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 760px; z-index: 2;
              background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 1000px; z-index: 2;
              background: linear-gradient(0deg, rgba(0,0,0,.6) 10%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 74px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.7), 0 1px 3px rgba(0,0,0,.6); }
      .leg em { font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; font-size: 1.45em; color: #f3e6c4; letter-spacing: 0; line-height: 0.6; }
      .leg em.so { font-size: 2.3em; }
      .gig { position: absolute; left: 0; right: 0; top: 230px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .gig span { font-family: "Anton", sans-serif; font-size: 300px; line-height: 1; color: #e3261c; letter-spacing: 0.01em; white-space: nowrap;
                  text-shadow: 0 10px 40px rgba(0,0,0,.55); -webkit-text-stroke: 3px rgba(255,255,255,.0); }
      #g3 span { font-size: 245px; }
      #preco { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 4; }
      #preco .nome { font-family: "Instrument Serif", serif; font-style: italic; font-size: 170px; line-height: 1; color: #f3e6c4; opacity: 0;
                     text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      #preco .valor { font-family: "Anton", sans-serif; font-size: 270px; line-height: 1; color: #e3261c; opacity: 0; margin-top: -6px;
                      text-shadow: 0 10px 40px rgba(0,0,0,.55); }
      #preco .valor small { font-size: 110px; margin-right: 14px; vertical-align: 0.9em; color: #fff; }
      #flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 6; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1500px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js = []
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.86, y: 18 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.2)", immediateRender: false }}, {max(t0, 0):.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
for a, _, t0, t1 in GIG:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 1.45 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "expo.out", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.to("#{a}", {{ opacity: 0, scale: 0.92, duration: 0.12, ease: "power2.in" }}, {t1 - 0.12:.3f});')
js += [
    f'tl.fromTo("#preco .nome", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {w(46) - 0.04:.3f});',
    f'tl.fromTo("#preco .valor", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out", immediateRender: false }}, {w(49) - 0.05:.3f});',
    f'tl.to("#preco", {{ opacity: 0, y: -20, duration: 0.14, ease: "power2.in" }}, {w(56) - 0.16:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {w(67):.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {w(67):.3f});',
]
for at in (CUTS[1], CUTS[2], CUTS[12]):
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {at:.3f});')
JS = "\n      ".join(js)

SFX = [("whoosh-short.mp3", CUTS[1] - 0.1, 0.14), ("whoosh-short.mp3", CUTS[2] - 0.1, 0.14), ("pop.mp3", GIG[0][2], 0.22),
       ("pop.mp3", GIG[1][2], 0.2), ("pop.mp3", GIG[2][2], 0.2), ("whoosh-short.mp3", CUTS[12] - 0.1, 0.14),
       ("impact-bass-1.mp3", w(49) - 0.05, 0.2), ("click-soft.mp3", w(67), 0.24)]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.6" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {s}; }}\n      ' for n, a, wt, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Anton", "Anton-Regular.ttf", 400, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(c, 2) for c in CUTS])
