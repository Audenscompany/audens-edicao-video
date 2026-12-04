"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): promo "leve 3, pague 2" de segunda a quinta (Xis Salada, Frango e Calabresa).
Estilo 01 "fome" (biblioteca 10), SEM preço: o argumento é a oferta. Fecha com o bloco da oferta + card do Instagram (bib. 01).
Voz ElevenLabs Mariana (tZ2oxQJXfOrGrN7iKnta), eleven_v3, [excited], 1 geração com guarda "Valeu" cortada, colada (comum/colar_junto.py).
Takes em ../cozinha479/takes (mezz.sh, sem áudio), fotos em ../cozinha479/fotos. Vídeo sem zoom; foto com avanço suave a 4x.
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "cozinha479", "takes")
FOTOS = os.path.join(HERE, "..", "cozinha479", "fotos")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
END = round(W[-1]["e"] + 2.4, 2)


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte[, foto: x do recorte 0..1, zoom inicial, zoom final])
SHOTS = [
    ("T26", 47.0, 0),               # "De segunda a quinta": xis salada cortado no prato, aberto
    ("T00", 93.4, 4),               # "o xis da Cozinha 479": o dono abre o xis calabresa pra câmera
    ("T28", 6.2, 9),                # "é leve 3 e pague 2!": dois xis, batata e latas vistos de cima · LEVE 3 PAGUE 2
    ("T26", 38.2, 15),              # "Xis Salada": o xis abrindo ao meio
    ("T29", 0.0, 17),               # "com hambúrguer de 150 gramas": hambúrguer e queijo de perto
    ("T25", 2.2, 22),               # "Xis Frango": xis frango em pé
    ("T23", 0.4, 24),               # "com iscas de frango": iscas na chapa
    ("T22", 1.0, 28),               # "feitas na chapa": ovo e iscas na chapa
    ("F06", 0, 31, 0.0, 1.0, 1.06), # "E Xis Calabresa": o dono segura o xis aberto (foto)
    ("T00", 111.0, 34),             # "recheado até a borda": xis aberto pra câmera
    ("T24", 3.4, 38),               # "Tudo no pão doce": pão com a marca da chapa
    ("T28", 1.5, 42),               # "com maionese caseira": pote de maionese
    ("F09", 0, 45, 0.0, 1.06, 1.0), # "milho, ervilha": recheio com milho e ervilha (foto)
    ("T22", 5.5, 47),               # "ovo e queijo": ovo na chapa
    ("T27", 8.5, 50),               # "Leva 3 e paga 2": dois xis, batata e latas · bloco da oferta
    ("T10", 18.0, 55),              # "só de segunda a quinta": o dono comendo
    ("T26", 52.0, 60),              # "Pede pelo link!": xis cortado + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def foto(x, z0, z1, fr):
    # recorte 9:16 da foto 3:4 (x = posição do recorte), ampliada 4x e zoompan para 1080x1920: passo de 1/4 px, sem degrau
    return (f"crop=ih*9/16:ih:(iw-ih*9/16)*{x}:0,scale=4320:7680:flags=lanczos,"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{max(fr - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
            f"setsar=1,format=yuv420p")


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, s in enumerate(SHOTS):
        take, ss = s[0], s[1]
        t0 = CUTS[i]
        t1 = END if i == len(SHOTS) - 1 else CUTS[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)
        d = fr / FPS
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if take.startswith("F"):
            entrada = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(FOTOS, take + ".jpg")]
            vf = foto(s[3], s[4], s[5], fr)
        else:
            src = os.path.join(TAKES, take + ".mp4")
            if ss + d > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
            entrada = ["-ss", f"{ss:.3f}", "-i", src]
            vf = "tpad=stop_mode=clone:stop_duration=6,fps=30,setsar=1,format=yuv420p"   # take como foi gravado: sem zoom, sem filtro
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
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

# legenda pequena: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "de segunda"), (2, "a quinta"), (4, "o xis da"), (7, "<em>Cozinha 479</em>"), (9, None),
       (15, "Xis Salada"), (17, "com hambúrguer"), (19, "de <em>150 g</em>"), (22, "Xis Frango"), (24, "iscas de frango"),
       (28, "feitas na <em>chapa</em>"), (31, "e Xis Calabresa"), (34, None), (38, "no pão doce"), (42, "maionese <em>caseira</em>"),
       (45, "milho, ervilha"), (47, "ovo e queijo"), (50, None), (60, "pede pelo link!")]
# palavra gigante: (id, html, entra, sai)
GIG = [("g1", "LEVE 3<br>PAGUE 2", w(10) - 0.04, w(15) - 0.02), ("g2", "CHAPA", w(29) - 0.04, w(31) - 0.02),
       ("g3", "ATÉ A<br>BORDA", w(35) - 0.04, w(38) - 0.02)]

legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, w(i) - 0.03, fim - 0.02))

CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + [f'        <div class="gig" id="{a}"><span>{t}</span></div>' for a, t, _, _ in GIG]
    + ['        <div id="oferta"><div class="nome">de segunda a quinta</div><div class="valor">LEVE 3<br>PAGUE 2</div>'
       '<div class="rot">XIS SALADA · FRANGO · CALABRESA</div></div>',
       '        <div id="flash"></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@cozinha479xisartesanais</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 820px; z-index: 2;
              background: linear-gradient(180deg, rgba(0,0,0,.6), rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 1000px; z-index: 2;
              background: linear-gradient(0deg, rgba(0,0,0,.6) 10%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 74px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.7), 0 1px 3px rgba(0,0,0,.6); }
      .leg em { font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; font-size: 1.45em; color: #f3e6c4; letter-spacing: 0; line-height: 0.6; }
      .gig { position: absolute; left: 0; right: 0; top: 230px; display: flex; justify-content: center; z-index: 4; opacity: 0; text-align: center; }
      .gig span { font-family: "Anton", sans-serif; font-size: 300px; line-height: 0.95; color: #ffd400; letter-spacing: 0.01em; white-space: nowrap;
                  text-shadow: 0 10px 40px rgba(0,0,0,.55); }
      #g1 span, #g3 span { font-size: 215px; }
      #oferta { position: absolute; left: 0; right: 0; top: 220px; text-align: center; z-index: 4; }
      #oferta .nome { font-family: "Instrument Serif", serif; font-style: italic; font-size: 120px; line-height: 1; color: #f3e6c4; opacity: 0;
                      text-shadow: 0 6px 30px rgba(0,0,0,.6); white-space: nowrap; }
      #oferta .valor { font-family: "Anton", sans-serif; font-size: 215px; line-height: 0.95; color: #ffd400; opacity: 0; margin-top: 6px;
                       text-shadow: 0 10px 40px rgba(0,0,0,.55); }
      #oferta .rot { font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: 0.14em; color: #fff; opacity: 0; margin-top: 14px;
                     text-shadow: 0 3px 14px rgba(0,0,0,.7); }
      #flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 6; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1500px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 36px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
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
    f'tl.fromTo("#oferta .valor", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "expo.out", immediateRender: false }}, {w(50) - 0.05:.3f});',
    f'tl.fromTo("#oferta .nome", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {w(55) - 0.04:.3f});',
    f'tl.fromTo("#oferta .rot", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "expo.out", immediateRender: false }}, {w(57):.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {w(60):.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {w(60):.3f});',
]
for at in (CUTS[2], CUTS[8], CUTS[14]):
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {at:.3f});')
JS = "\n      ".join(js)

SFX = [("whoosh-short.mp3", CUTS[2] - 0.1, 0.14), ("pop.mp3", GIG[0][2], 0.22), ("pop.mp3", GIG[1][2], 0.2),
       ("whoosh-short.mp3", CUTS[8] - 0.1, 0.14), ("pop.mp3", GIG[2][2], 0.2), ("whoosh-short.mp3", CUTS[14] - 0.1, 0.14),
       ("impact-bass-1.mp3", w(50) - 0.05, 0.2), ("click-soft.mp3", w(60), 0.24)]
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
