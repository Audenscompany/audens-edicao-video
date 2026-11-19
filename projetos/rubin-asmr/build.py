"""Rubi'n Burguer (Padre Bernardo, GO), vídeo 4: ASMR sem voz e sem narração.
Só o som original de cada take (Demucs tirou a voz: assets/audio/sem_voz = bateria + baixo + outros), a montagem
inteira do Rubi'n Grill na chapa, texto mínimo: "som ligado" (biblioteca 02), duas frases sussurradas em serifa
itálica, dias de funcionamento + card do Instagram (biblioteca 01) no fim (v2: sem nome do lanche e sem preço, pedido do Arthur). Cor original dos takes (mezz.sh dos projetos rubin e rubin-fome).
Uso: python build.py base | audio | html   (sem argumento: html)"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = [os.path.join(HERE, "..", "rubin", "takes"), os.path.join(HERE, "..", "rubin-fome", "takes")]
FPS, SR = 30, 44100

# (take, início no take, duração, zoom inicial, zoom final, nível do som em dB)
SHOTS = [
    ("5492", 1.4, 2.0, 1.10, 1.0, -21),    # cheddar com vapor: o chiado mais forte abre o vídeo ("som ligado")
    ("5486", 0.0, 1.6, 1.0, 1.05, -23),    # pinça pondo o bacon do lado da carne
    ("5488", 4.4, 1.7, 1.05, 1.0, -22),    # carne virada, selada
    ("5489", 0.2, 1.5, 1.0, 1.06, -21),    # bacon chiando de perto
    ("5488", 11.0, 1.4, 1.06, 1.0, -22),   # bacon tostando
    ("5490", 3.0, 1.5, 1.0, 1.05, -22),    # fatia de cheddar indo pra carne
    ("5494", 3.0, 1.8, 1.05, 1.0, -21),    # bacon por cima do cheddar
    ("5497", 0.3, 1.7, 1.0, 1.05, -22),    # brioche na chapa, crepitando
    ("5498", 5.5, 1.3, 1.04, 1.0, -26),    # maionese grill no pão
    ("5500", 6.4, 1.4, 1.0, 1.04, -25),    # tampa fechando
    ("5508", 2.0, 2.4, 1.0, 1.06, -24),    # corte com o cheddar escorrendo
    ("5509", 1.2, 1.5, 1.05, 1.0, -24),    # metades no papel
    ("5504", 1.0, 3.2, 1.0, 1.06, -26),    # lanche girando: dias de funcionamento e Instagram
]
STARTS = [0.0]
for s in SHOTS:
    STARTS.append(round(STARTS[-1] + s[2], 3))
END = STARTS[-1]


def take_path(n):
    for d in TAKES:
        p = os.path.join(d, f"IMG_{n}.mp4")
        if os.path.exists(p):
            return p
    raise FileNotFoundError(n)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (n, ss, d, z0, z1, _) in enumerate(SHOTS):
        src = take_path(n)
        fr = round(STARTS[i + 1] * FPS) - round(STARTS[i] * FPS)
        if ss + d > dur(src):
            print(f"AVISO: {n} passa do fim ({ss + d:.2f}>{dur(src):.2f})")
        z = f"{min(z0, z1)}"   # 19/11/2026: sem zoom animado (o zoom por quadro andava em degraus e tremia); enquadramento fixo, o mais aberto dos dois
        vf = f"tpad=stop_mode=clone:stop_duration=4,scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,format=yuv420p"
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", vf, "-frames:v", str(fr), "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


def load(p):
    # passa-alta em 90 Hz: tira o ronco da coifa e deixa o chiado
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-af", "highpass=f=90:poles=2", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def audio():
    total = int(END * SR)
    mix = np.zeros((total, 2), np.float32)
    # leito baixo e contínuo de chapa (5483: chapa quente vazia), para não ter buraco entre os planos
    leito = load(os.path.join(HERE, "assets", "audio", "sem_voz", "5483.wav"))
    leito *= 10 ** ((-36 - rms_db(leito)) / 20)
    xf, pos = int(0.5 * SR), 0
    while pos < total:
        seg = leito.copy()
        seg[:xf] *= np.linspace(0, 1, xf)[:, None]
        seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
        n = min(len(seg), total - pos)
        mix[pos:pos + n] += seg[:n]
        pos += len(seg) - xf
    # som de cada plano, do próprio take, com 40 ms de cruzamento
    fade = int(0.04 * SR)
    for i, (n, ss, d, _, _, alvo) in enumerate(SHOTS):
        src = load(os.path.join(HERE, "assets", "audio", "sem_voz", f"{n}.wav"))
        clip = src[int(ss * SR):int((ss + d) * SR) + fade].copy()
        if len(clip) < int(d * SR):
            clip = np.concatenate([clip, np.zeros((int(d * SR) + fade - len(clip), 2), np.float32)])
        clip *= 10 ** ((alvo - rms_db(clip)) / 20)
        clip[:fade] *= np.linspace(0, 1, fade)[:, None]
        clip[-fade:] *= np.linspace(1, 0, fade)[:, None]
        p0 = max(int(STARTS[i] * SR) - fade // 2, 0)
        k = min(len(clip), total - p0)
        mix[p0:p0 + k] += clip[:k]
    mix[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))[:, None]
    mix[-int(1.0 * SR):] *= np.linspace(1, 0.0, int(1.0 * SR))[:, None]
    out = os.path.join(HERE, "assets", "audio", "asmr.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", out], input=mix.tobytes(), check=True)
    print("asmr.wav", round(END, 2), "s | por plano (dB):", [round(rms_db(mix[int(STARTS[i] * SR):int(STARTS[i + 1] * SR)])) for i in range(len(SHOTS))])


def html():
    S = STARTS
    wh = [("w1", "escuta esse bacon.", S[3] + 0.25, S[5] - 0.2), ("w2", "agora olha o cheddar.", S[10] + 0.3, S[11] - 0.12)]
    corpo = "\n".join(f'      <div class="wh" id="{a}">{t}</div>' for a, t, _, _ in wh)
    js = []
    for a, _, t0, t1 in wh:
        js.append(f'tl.fromTo("#{a}", {{ opacity: 0, y: 20, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }}, {t0:.3f});')
        js.append(f'tl.to("#{a}", {{ opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power2.in" }}, {t1:.3f});')
    fim = S[12]
    js += [
        'tl.fromTo(".bib-som", { opacity: 0, y: 24, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }, 0.15);',
        f'tl.to(".bib-som", {{ opacity: 0, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }}, {S[1] - 0.3:.3f});',
        f'tl.to("#somB", {{ opacity: 1, duration: 0.4 }}, {fim:.3f});',
        f'tl.fromTo("#nome", {{ opacity: 0, y: 26, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }}, {fim + 0.1:.3f});',
        f'tl.fromTo("#preco", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {fim + 0.55:.3f});',
        f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {fim + 0.9:.3f});',
        f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {fim + 0.9:.3f});',
    ]
    fontes = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {w}; font-style: {s}; }}\n      ' for n, a, w, s in [
        ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-SemiBold.ttf", 600, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
        ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])
    doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {fontes}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .bib-som-row {{ position: absolute; left: 0; width: 1080px; top: 900px; display: flex; justify-content: center; z-index: 4; }}
      .bib-som {{ display: flex; align-items: center; gap: 14px; padding: 14px 30px 14px 22px; border-radius: 999px; opacity: 0;
                 background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.35); font-family: "Inter", sans-serif;
                 font-weight: 600; font-size: 36px; letter-spacing: 0.04em; color: #fff; }}
      .wh {{ position: absolute; left: 0; right: 0; top: 1240px; text-align: center; z-index: 4; opacity: 0; font-family: "Instrument Serif", serif;
             font-style: italic; font-size: 92px; line-height: 1; color: #f3e6c4; text-shadow: 0 4px 26px rgba(0,0,0,.75), 0 0 60px rgba(0,0,0,.65), 0 2px 4px rgba(0,0,0,.6); }}
      #somB {{ position: absolute; left: 0; right: 0; bottom: 0; height: 1100px; z-index: 2; opacity: 0;
               background: linear-gradient(0deg, rgba(8,6,4,.85) 25%, rgba(8,6,4,0)); }}
      #nome {{ position: absolute; left: 0; right: 0; top: 1150px; text-align: center; z-index: 4; opacity: 0; font-family: "Instrument Serif", serif;
               font-style: italic; font-size: 124px; line-height: 1; color: #f3e6c4; white-space: nowrap; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
      #preco {{ position: absolute; left: 0; right: 0; top: 1320px; text-align: center; z-index: 4; opacity: 0; font-family: "Inter", sans-serif;
                font-weight: 600; font-size: 34px; letter-spacing: 0.16em; color: #fff; white-space: nowrap; }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 4; }}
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
      <audio id="asmr" class="clip" src="assets/audio/asmr.wav" data-start="0" data-duration="{END:.3f}" data-track-index="10" data-volume="1"></audio>
      <div id="somB"></div>
      <div class="bib-som-row"><div class="bib-som"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6"/><path d="M18 6.5a7.5 7.5 0 0 1 0 11"/></svg>som ligado</div></div>
{corpo}
      <div id="nome">aberto todos os dias</div>
      <div id="preco">DAS 18H ÀS 23H20</div>
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div><div><div class="bib-ig-handle">@rubinburguer</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js).strip()}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(doc)
    print("index.html | duração", END, "| cortes", STARTS)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "html"
    {"base": base, "audio": audio, "html": html}[arg]()
    if arg != "html":
        html()
