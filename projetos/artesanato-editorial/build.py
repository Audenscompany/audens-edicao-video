"""Artesanato da Pizza (BH), peça 1: estilo 05 Editorial serifado, "feita à mão". Sem preço.
Voz ElevenLabs Malu (fhtZMBwha5du5OxuvexO), eleven_v3, 1 geração com guarda "[pause] Beijo!" cortada no silêncio,
colada em 1 passada (comum/colar_junto.py). Takes em ../artesanato/takes (mezz.sh, HLG com libplacebo, cor original).
Bloco tipográfico: rótulo Inter espaçado + Playfair Display Black + Instrument Serif itálico encaixado, números em amarelo do logo.
Fecha com dias e horário + card do Instagram (biblioteca 01).
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "artesanato", "takes")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))
END = round(VOZ + 2.3, 2)   # segura o card do Instagram depois da última palavra


def w(i):
    return W[i]["s"]


# (take, início no take, entra em (s), zoom inicial, zoom final)
SHOTS = [
    ("D2", 4.4, 0.0, 1.06, 1.0),     # "Pizza artesanal de verdade começa assim": massa girando no ar
    ("D1", 2.0, w(6), 1.0, 1.05),    # "A massa é aberta na mão, uma por uma": massa esticada no ar
    ("M1", 0.2, w(15), 1.05, 1.0),   # "Molho,": molho espalhado na massa
    ("M3", 3.0, 6.0, 1.0, 1.05),     # "recheio caprichado de ponta a ponta": pimentão sobre tomate e calabresa
    ("Q2", 0.9, w(22), 1.05, 1.0),   # "e muito queijo por cima": queijo por cima
    ("F1", 4.3, w(27), 1.0, 1.05),   # "Aí vai pro forno até a borda dourar": pizza entrando no forno
    ("C4", 3.2, w(35), 1.05, 1.0),   # "E chega na mesa desse jeito": pizza servida na toalha xadrez
    ("C2", 4.2, w(41), 1.0, 1.05),   # "com o queijo puxando": fatia levantando, vinho ao fundo
    ("SF1", 0, w(45), 1.0, 1.07),    # "É a Artesanato da Pizza, no Alípio de Melo": pizza no salão, luzes
    ("V1", 3.4, w(54), 1.05, 1.0),   # "fazendo pizza artesanal desde 2015": vinho servido ao lado da pizza
    ("C5", 4.3, w(59), 1.0, 1.05),   # "São mais de 50 sabores te esperando": fatia puxando queijo
    ("C3", 3.6, w(66), 1.05, 1.0),   # "de quarta a domingo": fatia com queijo, taça ao fundo
    ("SF4", 0, w(72), 1.0, 1.06),    # "a partir das 6 da tarde" + card do Instagram: pizza no salão
]
CUTS = [s[2] for s in SHOTS]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (take, ss, t0, z0, z1) in enumerate(SHOTS):
        t1 = END if i == len(SHOTS) - 1 else CUTS[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)
        d = fr / FPS
        # v3 (19/11/2026): Arthur viu os takes "tremidos". O zoom por quadro (scale com largura inteira) andava em degraus e tremia
        # 5 a 8x mais que o take (artesanato/medir_tremor.py). Vídeo agora entra original, sem zoom e sem filtro; só a foto tem zoom suave.
        z = f"({z0}+({z1}-{z0})*min(t/{d:.3f},1))"
        zoom = f"scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,format=yuv420p"
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if take.startswith("SF"):
            # foto 3:4 (1200x1600): ocupa a altura e recorta o centro em 9:16
            entrada = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(TAKES, take + ".jpg")]
            vf = "scale=-2:7680:flags=lanczos,crop=4320:7680,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p".format(z0=z0, z1=z1, n=max(fr - 1, 1))
        else:
            src = os.path.join(TAKES, take + ".mp4")
            if ss + d > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
            entrada = ["-ss", f"{ss:.3f}", "-i", src]
            vf = "tpad=stop_mode=clone:stop_duration=6,setsar=1,format=yuv420p"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines("file '" + os.path.basename(p) + "'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()

# Blocos: (id, entra, sai, [(classe, texto, tamanho px, entra)]). Classes: lab (rótulo), big (Playfair), it (itálico), sub.
# "y" no fim da classe = amarelo do logo.
L = [
    ("b0", 0.10, w(6) - 0.12, [("lab", "pizza artesanal", 34, 0.10), ("big", "de verdade", 170, w(2)), ("it", "começa assim.", 140, w(4))]),
    ("b1", w(6), w(15) - 0.12, [("lab", "a massa", 34, w(7)), ("it", "aberta na mão", 150, w(9)), ("sub", "uma por uma", 46, w(12))]),
    ("b2", w(15), w(22) - 0.12, [("lab", "molho e recheio", 34, w(15)), ("big", "de ponta", 176, w(18)), ("it", "a ponta", 170, w(20))]),
    ("b3", w(22), w(27) - 0.12, [("lab", "e muito", 34, w(23)), ("it", "queijo", 250, w(24)), ("sub", "por cima", 46, w(25))]),
    ("b4", w(27), w(35) - 0.12, [("lab", "direto pro forno", 34, w(29)), ("big", "a borda", 190, w(32)), ("it", "dourando", 170, w(34))]),
    ("b5", w(35), w(45) - 0.12, [("lab", "chega na mesa", 34, w(36)), ("big", "desse jeito", 150, w(39)), ("it", "queijo puxando", 140, w(43))]),
    ("b6", w(45), w(54) - 0.12, [("lab", "alípio de melo · bh", 34, w(50)), ("big", "Artesanato", 150, w(47)), ("it", "da Pizza", 170, w(48))]),
    ("b7", w(54), w(59) - 0.12, [("lab", "pizza artesanal", 34, w(55)), ("it", "desde", 150, w(57)), ("bigy", "2015", 250, w(58))]),
    ("b8", w(59), w(66) - 0.12, [("lab", "são mais de", 34, w(59)), ("bigy", "50", 300, w(62)), ("it", "sabores", 170, w(63))]),
    ("b9", w(66), END, [("lab", "de quarta a domingo", 34, w(67)), ("it", "a partir das", 130, w(70)), ("bigy", "18h", 260, w(73))]),
]
IG_IN = w(75) + 0.25
SFX = []   # (arquivo, tempo, volume)
for bid, t0, _, parts in L:
    for cls, _, _, at in parts:
        if cls.startswith("big"):
            SFX.append(("pop.mp3", at, 0.22))
        elif cls == "it":
            SFX.append(("whoosh-short.mp3", max(at - 0.08, 0), 0.16))
SFX.append(("click-soft.mp3", IG_IN + 0.05, 0.3))

blocos = []
for bid, t0, t1, parts in L:
    linhas = "".join(f'<div class="{c}" style="font-size:{px}px">{t}</div>' for c, t, px, _ in parts)
    blocos.append(f'      <div class="lock" id="{bid}"><div class="scrim"></div><div class="inner">{linhas}</div></div>')

js = []
for bid, t0, t1, parts in L:
    js.append(f'tl.fromTo("#{bid} .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }}, {max(t0, 0):.3f});')
    for k, (c, _, _, at) in enumerate(parts):
        sel = f"#{bid} .inner > :nth-child({k + 1})"
        if c.startswith("big"):
            js.append(f'tl.fromTo("{sel}", {{ scale: 1.3, opacity: 0, filter: "blur(16px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.36, ease: "expo.out", immediateRender: false }}, {at:.3f});')
        elif c == "it":
            js.append(f'tl.fromTo("{sel}", {{ y: 50, opacity: 0, filter: "blur(12px)" }}, {{ y: 0, opacity: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {at:.3f});')
        else:
            js.append(f'tl.fromTo("{sel}", {{ y: 10, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: "power3.out", immediateRender: false }}, {at:.3f});')
    if t1 < END:
        js.append(f'tl.to("#{bid} .inner", {{ opacity: 0, y: -18, filter: "blur(8px)", duration: 0.16, ease: "power3.in" }}, {t1:.3f});')
        js.append(f'tl.to("#{bid} .scrim", {{ opacity: 0, duration: 0.16 }}, {t1:.3f});')
js += [
    f'tl.to("#somB", {{ opacity: 1, duration: 0.4 }}, {IG_IN - 0.2:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
]
audios = [f'      <audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for k, (arq, t, vol) in enumerate(SFX):
    audios.append(f'      <audio id="sx{k}" class="clip" src="assets/audio/sfx/{arq}" data-start="{t:.3f}" data-duration="0.6" data-track-index="{11 + k}" data-volume="{vol}"></audio>')

fontes = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {s}; }}\n      ' for n, a, wt, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-SemiBold.ttf", 600, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Playfair Black", "PlayfairDisplay-Black.ttf", 900, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {fontes}
      :root {{ --ink: #120d0a; --white: #fff; --cream: #f6ead2; --yellow: #f7c23a; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .lock {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 20; pointer-events: none; }}
      .scrim {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1000px; opacity: 0;
               background: linear-gradient(180deg, rgba(18,13,10,.76) 0%, rgba(18,13,10,.42) 58%, rgba(18,13,10,0) 100%); }}
      .inner {{ position: absolute; left: 0; top: 160px; width: 1080px; display: flex; flex-direction: column; align-items: center; }}
      .inner > * {{ opacity: 0; }}
      .lab {{ font-family: "Inter", sans-serif; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: var(--cream);
             text-shadow: 0 2px 12px rgba(0,0,0,.6); margin-bottom: 6px; }}
      .big, .bigy {{ font-family: "Playfair Black", serif; font-weight: 900; line-height: 0.92; letter-spacing: -0.02em; color: var(--white);
              text-shadow: 0 8px 40px rgba(0,0,0,.45); white-space: nowrap; font-variant-numeric: lining-nums; font-feature-settings: "lnum" 1; }}
      .bigy {{ color: var(--yellow); text-shadow: 0 0 36px rgba(0,0,0,.55), 0 8px 30px rgba(0,0,0,.5); }}
      .it {{ font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; line-height: 0.9; color: var(--cream);
            text-shadow: 0 4px 24px rgba(0,0,0,.55); white-space: nowrap; }}
      .big + .it, .bigy + .it {{ margin-top: -0.05em; }}
      .it + .big, .it + .bigy {{ margin-top: -0.04em; }}
      .sub {{ font-family: "Inter", sans-serif; font-weight: 600; color: var(--white); margin-top: 14px;
             text-shadow: 0 2px 6px rgba(0,0,0,.8), 0 0 20px rgba(0,0,0,.6); }}
      #somB {{ position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 18; opacity: 0;
               background: linear-gradient(0deg, rgba(12,9,7,.8) 20%, rgba(12,9,7,0)); }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 22; }}
      .bib-ig {{ display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }}
      .bib-ig-ring {{ width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }}
      .bib-ig-ring img {{ display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }}
      .bib-ig-handle {{ font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }}
      .bib-ig-sub {{ font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="0" muted playsinline></video>
{chr(10).join(audios)}
      <div id="somB"></div>
{chr(10).join(blocos)}
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@artesanatodapizza</div><div class="bib-ig-sub">reserve ou peça pelo WhatsApp</div></div></div></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      gsap.set(".big, .bigy, .it", {{ transformOrigin: "50% 60%" }});
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html | duração", END, "| cortes", [round(c, 2) for c in CUTS])
