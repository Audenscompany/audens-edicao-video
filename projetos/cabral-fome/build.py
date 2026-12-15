"""Cabral Villa Gourmet (Cabral, Contagem/MG), estilo 01 "Edição fome" (15/12/2026).
Gancho de psicologia reversa ("Se você tá com fome, nem assiste esse vídeo. Tarde demais."), desejo narrado sem preço,
fecha com dias (quinta a domingo, à noite) + card do Instagram (biblioteca 01). Cortes de ~1 s no tempo da voz, take
original sem zoom, flash em 3 cortes. Legenda Inter branca, palavra gigante em Anton amarelo-dourado (FOME, QUEIJO,
BARBECUE), sensação em Instrument Serif creme. Voz ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited],
1 geração, preparada com colar.py. Base: projetos/rubin-fome/build.py.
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
END = round(VOZ + 1.6, 2)


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final). Zoom 1.0 = take original.
SHOTS = [
    ("20260523_212139", 1.0, 0, 1.0, 1.0),    # "Se você tá com FOME": queijo gratinado de perto
    ("20260509_230432", 0.5, 5, 1.0, 1.0),    # "nem assiste esse vídeo": pizza com manjericão de perto
    ("20260604_183328", 8.0, 9, 1.0, 1.0),    # "Tarde demais.": carretilha na pizza
    ("20260510_181833", 7.2, 11, 1.0, 1.0),   # "Olha essa pizza saindo": pizza saindo da esteira
    ("20260509_230358", 2.0, 16, 1.0, 1.0),   # "do forno,": pizza na pá na frente do forno
    ("20260523_212139", 5.0, 17, 1.0, 1.0),   # "o QUEIJO dourando,": gratinado
    ("20260509_230432", 6.0, 20, 1.0, 1.0),   # "borbulhando.": queijo dourado de perto
    ("20260613_184047", 0.5, 21, 1.0, 1.0),   # "Agora o BARBECUE": bisnaga desenhando a espiral
    ("20260830_203438", 3.0, 24, 1.0, 1.0),   # "defumado,": barbecue de perto
    ("20260620_200026", 1.0, 25, 1.0, 1.0),   # "desenhado em cima": espiral de barbecue
    ("20260510_220641", 0.5, 29, 1.0, 1.0),   # "da copa lombo": desfiado com barbecue
    ("20260510_220815", 0.5, 31, 1.0, 1.0),   # "desfiada.": desfiado com a caixa Cabral atrás
    ("20260815_202452", 1.0, 32, 1.0, 1.0),   # "Corta,": carretilha
    ("20260509_230420", 1.2, 33, 1.0, 1.0),   # "e o queijo vem junto, puxando.": queijo puxando
    ("20260523_215632", 6.2, 39, 1.0, 1.0),   # "Isso é Cabral Villa Gourmet": caixa com a marca
    ("20260919_203157", 8.6, 44, 1.0, 1.0),   # "lá no Cabral,": caixa "Sabor não tem igual!"
    ("20260905_213945", 0.2, 47, 1.0, 1.0),   # "em Contagem.": pizza na caixa, salão ao fundo
    ("20260604_183328", 1.5, 49, 1.0, 1.0),   # "De quinta a domingo, à noite.": corte na caixa
    ("20260919_194234", 3.3, 55, 1.0, 1.0),   # "Clica no link...": pizza inteira na caixa (plano aberto) + card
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

# legenda pequena: (palavra de entrada, texto). Fica até a próxima entrada. None = só a palavra gigante.
LEG = [(0, "se você tá com"), (5, "nem assiste"), (7, "esse vídeo"), (9, "tarde demais."), (11, "olha essa pizza"),
       (14, "saindo do forno"), (17, "o queijo"), (19, "<em class='so'>dourando</em>"), (20, "<em class='so'>borbulhando</em>"),
       (21, "agora o"), (24, "<em class='so'>defumado</em>"), (25, "desenhado em cima"), (28, "da copa lombo"), (31, "<em class='so'>desfiada</em>"),
       (32, "corta,"), (33, "e o queijo vem junto"), (38, "<em class='so'>puxando</em>"), (39, "isso é"),
       (41, "Cabral <em>Villa Gourmet</em>"), (44, "lá no Cabral"), (47, "em Contagem"), (49, "de quinta a domingo"),
       (53, "à <em>noite</em>"), (55, "clica no link"), (58, "e garante a tua"), (62, "pro <em>jantar!</em>")]
# palavra gigante: (id, texto, entra, sai)
GIG = [("g1", "FOME", w(4) - 0.04, w(5) - 0.02), ("g2", "QUEIJO", w(18) - 0.04, w(20) - 0.02),
       ("g3", "BARBECUE", w(23) - 0.04, w(25) - 0.02)]

legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    if i == 0:
        fim = w(5)  # "se você tá com" fica junto do FOME
    legs.append((f"l{k}", txt, w(i) - 0.03, fim - 0.02))

def clip(t0, t1, ti):
    t0 = max(t0, 0)
    return f'class="clip" data-start="{t0:.3f}" data-duration="{max(t1 - t0, 0.05):.3f}" data-track-index="{ti}"'


CARD0 = w(55) - 0.05
CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span id="{a}s" {clip(t0 - 0.01, t1 + 0.01, 2)}>{t}</span></div>' for a, t, t0, t1 in legs]
    + [f'        <div class="gig" id="{a}"><span id="{a}s" {clip(t0 - 0.01, t1 + 0.01, 3)}>{t}</span></div>' for a, t, t0, t1 in GIG]
    + [f'        <div id="flash" {clip(0, END, 6)}></div>',
       f'        <div id="card" {clip(CARD0, END, 5)}><div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@cabralvillagourmet</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div></div>'])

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
      .gig span { font-family: "Anton", sans-serif; font-size: 300px; line-height: 1; color: #f6b928; letter-spacing: 0.01em; white-space: nowrap;
                  text-shadow: 0 10px 40px rgba(0,0,0,.55); -webkit-text-stroke: 3px rgba(255,255,255,.0); }
      #g3 span { font-size: 245px; }
      #preco { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 4; }
      #preco .nome { font-family: "Instrument Serif", serif; font-style: italic; font-size: 170px; line-height: 1; color: #f3e6c4; opacity: 0;
                     text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      #preco .valor { font-family: "Anton", sans-serif; font-size: 270px; line-height: 1; color: #f6b928; opacity: 0; margin-top: -6px;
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
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {w(55):.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {w(55):.3f});',
]
for at in (CUTS[3], CUTS[7], CUTS[13]):
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {at:.3f});')
JS = "\n      ".join(js)

SFX = [("whoosh-short.mp3", CUTS[3] - 0.1, 0.14), ("whoosh-short.mp3", CUTS[7] - 0.1, 0.14), ("pop.mp3", GIG[0][2], 0.22),
       ("pop.mp3", GIG[1][2], 0.2), ("pop.mp3", GIG[2][2], 0.2), ("whoosh-short.mp3", CUTS[13] - 0.1, 0.14),
       ("impact-bass-1.mp3", w(41) - 0.05, 0.2), ("click-soft.mp3", w(55), 0.24)]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.35" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {s}; }}\n      ' for n, a, wt, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Anton", "Anton-Regular.ttf", 400, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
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
        <div id="somT" class="clip" data-start="0" data-duration="{END:.3f}" data-track-index="1"></div><div id="somB" class="clip" data-start="0" data-duration="{END:.3f}" data-track-index="1"></div>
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
