"""Santo Burger Atibaia (SP): peça 1, desejo "duvido você ver isso e não pedir hoje".
Estilo 01 "fome" (biblioteca 10) SEM preço: fecha com dias e horário + card do Instagram (biblioteca 01).
Voz ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], uma geração, colada (comum/colar_junto.py, 1 passada).
Takes do Drive do cliente (mezz.sh): 2 vídeos HLG convertidos com libplacebo e fotos JPG. Uso: python build.py [base]"""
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
END = round(VOZ + 2.0, 2)   # segura o card do Instagram ~2 s depois da última palavra
# figurinha "0%/100%" queimada no take da montagem: some com delogo e fica sob a legenda
DELOGO = "delogo=x=370:y=1205:w=360:h=150,"


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final)
SHOTS = [
    ("V_montagem", 8.0, 0, 1.0, 1.08),   # "Duvido você ver isso": Salada sendo erguido para a câmera
    ("F42", 0, 5, 1.08, 1.0),            # "e não pedir hoje!": burger com bacon e cheddar na mão
    ("V_grelha", 1.8, 8, 1.0, 1.08),     # "Burger de cento e sessenta gramas": burgers na grelha de perto · 160G
    ("V_grelha", 0.3, 14, 1.08, 1.0),    # "direto na grelha": grelha cheia, plano aberto
    ("V_grelha", 4.8, 17, 1.0, 1.08),    # "bacon estalando": bacon na chapa · BACON
    ("V_montagem", 0.4, 19, 1.06, 1.0),  # "e pão brioche": pão com o burger e o queijo no balcão
    ("F03", 0, 22, 1.0, 1.08),           # "selado na manteiga": brioche dourado de perto
    ("F16", 0, 25, 1.08, 1.0),           # "E olha essa Piscina de Cheddar": piscina de cima · CHEDDAR
    ("F07", 0, 31, 1.0, 1.08),           # "mergulhada no cheddar": piscina no prato
    ("F56", 0, 35, 1.08, 1.0),           # "com farofa de bacon": piscina de perto, farofa por cima
    ("F27", 0, 38, 1.0, 1.08),           # "Ainda tem o Salada": Salada na mão
    ("F44", 0, 42, 1.08, 1.0),           # "o Bacon e muito mais": Bacon com batata
    ("F59", 0, 47, 1.08, 1.0),           # "É a Santo Burger aqui em Atibaia": três burgers nas mãos
    ("V_montagem", 10.6, 54, 1.0, 1.06), # "escolhe o seu e pede pelo link": Salada pronto na mão (13,2-14,2 s do take tem clarão)
    ("F39", 0, 61, 1.06, 1.0),           # "Abre todo dia": bandeja com burgers e batata · bloco de horário
    ("F53", 0, 65, 1.0, 1.07),           # "às seis da tarde, menos na terça" + card do Instagram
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
        z = f"{min(z0, z1)}"   # 19/11/2026: sem zoom animado (o zoom por quadro andava em degraus e tremia); enquadramento fixo, o mais aberto dos dois
        zoom = (f"scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,format=yuv420p")
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if take.startswith("F"):
            entrada = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(HERE, "takes", take + ".jpg")]
            # foto: avanço suave feito a 4x (zoompan), sem degrau
            vf = (
                f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,zoompan=z='{z0}+({z1}-{z0})*on/{max(fr - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p")
        else:
            src = os.path.join(HERE, "takes", take + ".mp4")
            if ss + d > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
            entrada = ["-ss", f"{ss:.3f}", "-i", src]
            vf = (DELOGO if take == "V_montagem" else "") + "tpad=stop_mode=clone:stop_duration=6," + zoom
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()

# legenda pequena: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "duvido você ver isso"), (4, "e não pedir <em>hoje</em>"), (8, "burger de 160 g"), (14, "direto na grelha"),
       (17, "bacon <em>estalando</em>"), (19, "e pão brioche"), (22, "selado na manteiga"), (25, "e olha essa"),
       (28, "piscina de cheddar"), (31, "mergulhada no cheddar"), (34, "com farofa de bacon"), (38, "ainda tem o Salada"),
       (42, "o Bacon"), (44, "e muito mais"), (47, "é a Santo Burger"), (51, "aqui em Atibaia"), (54, "escolhe o seu"),
       (57, "e pede pelo link"), (61, None)]
# palavra gigante: (id, texto, entra, sai)
GIG = [("g1", "160G", w(10) - 0.04, w(14) - 0.02), ("g2", "BACON", w(17) - 0.04, w(19) - 0.02),
       ("g3", "CHEDDAR", w(30) - 0.04, w(31) - 0.02)]

legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, w(i) - 0.03, fim - 0.02))

CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + [f'        <div class="gig" id="{a}"><span>{t}</span></div>' for a, t, _, _ in GIG]
    + ['        <div id="preco"><div class="nome">aberto</div><div class="valor">TODO DIA</div><div class="rot">A PARTIR DAS 18H · MENOS TERÇA</div></div>',
       '        <div id="flash"></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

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
      .gig span { font-family: "Anton", sans-serif; font-size: 300px; line-height: 1; color: #ffd400; letter-spacing: 0.01em; white-space: nowrap;
                  text-shadow: 0 10px 40px rgba(0,0,0,.55); -webkit-text-stroke: 3px rgba(255,255,255,.0); }
      #g3 span { font-size: 240px; }
      #preco { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 4; }
      #preco .nome { font-family: "Instrument Serif", serif; font-style: italic; font-size: 170px; line-height: 1; color: #f3e6c4; opacity: 0;
                     text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      #preco .valor { font-family: "Anton", sans-serif; font-size: 270px; line-height: 1; color: #ffd400; opacity: 0; margin-top: -6px;
                      text-shadow: 0 10px 40px rgba(0,0,0,.55); }
      #preco .valor small { font-size: 110px; margin-right: 14px; vertical-align: 0.9em; color: #fff; }
      #preco .rot { font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: 0.16em; color: #fff; opacity: 0; margin-top: 6px;
                    text-shadow: 0 3px 14px rgba(0,0,0,.7); }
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
    f'tl.fromTo("#preco .nome", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {w(61) - 0.04:.3f});',
    f'tl.fromTo("#preco .valor", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out", immediateRender: false }}, {w(62) - 0.05:.3f});',
    f'tl.fromTo("#preco .rot", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "expo.out", immediateRender: false }}, {w(65) - 0.04:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {w(68):.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {w(68):.3f});',
]
for at in (CUTS[3], CUTS[7], CUTS[12]):
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {at:.3f});')
JS = "\n      ".join(js)

SFX = [("whoosh-short.mp3", CUTS[3] - 0.1, 0.14), ("whoosh-short.mp3", CUTS[7] - 0.1, 0.14), ("pop.mp3", GIG[0][2], 0.22),
       ("pop.mp3", GIG[1][2], 0.2), ("pop.mp3", GIG[2][2], 0.2), ("whoosh-short.mp3", CUTS[12] - 0.1, 0.14),
       ("impact-bass-1.mp3", w(62) - 0.05, 0.2), ("click-soft.mp3", w(68), 0.24)]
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
