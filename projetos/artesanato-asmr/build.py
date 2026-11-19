"""Artesanato da Pizza (BH), peça 2: estilo 03 ASMR sem voz (biblioteca 11), "do forno à mesa".
Só o som original de cada take (Demucs tirou a fala da equipe: assets/audio/sem_voz = bateria + baixo + outros), sem narração e sem música.
Massa aberta no ar, montagem, queijo, forno, cortador, queijo puxando no salão, vinho servido. Fecha com dias e horário + card do Instagram.
Takes: ../artesanato/takes (mezz.sh; HLG com libplacebo spline+perceptual, cor original).
Uso: python build.py base | audio | html   (sem argumento: html)"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "artesanato", "takes")
FPS, SR = 30, 44100

# (take, início no take, duração, zoom inicial, zoom final, nível do som em dB)
SHOTS = [
    ("D2", 4.6, 2.2, 1.05, 1.0, -22),   # massa girando no ar (v2: sem "som ligado", zoom menor para não amolecer o 1080p)
    ("D1", 24.6, 1.6, 1.0, 1.05, -25),  # mãos abrindo a massa na pá
    ("M1", 0.3, 1.5, 1.05, 1.0, -25),   # molho na massa, queijo ralado por cima
    ("M3", 3.2, 1.5, 1.0, 1.05, -25),   # pimentão sobre o tomate
    ("M4", 0.6, 1.4, 1.05, 1.0, -25),   # cebola em rodelas
    ("M5", 10.6, 1.5, 1.0, 1.05, -25),  # ovo e milho
    ("Q2", 1.0, 2.0, 1.05, 1.0, -23),   # queijo até a borda · sussurro 1
    ("F1", 4.6, 2.2, 1.0, 1.05, -22),   # pizza entrando no forno
    ("F3", 0.4, 1.5, 1.05, 1.0, -22),   # pizza saindo dourada
    ("C1", 0.6, 1.8, 1.0, 1.05, -22),   # cortador passando
    ("C2", 4.0, 2.6, 1.05, 1.0, -23),   # fatia levantando, queijo puxando, vinho ao fundo · sussurro 2
    ("V1", 3.6, 2.0, 1.0, 1.05, -23),   # vinho servido na taça
    ("C5", 4.6, 3.4, 1.0, 1.06, -25),   # fatia saindo da mesa xadrez: dias, horário e Instagram
]
STARTS = [0.0]
for s in SHOTS:
    STARTS.append(round(STARTS[-1] + s[2], 3))
END = STARTS[-1]
W1 = ("w1", "queijo até a borda.", STARTS[6] + 0.3, STARTS[7] - 0.15)
W2 = ("w2", "agora olha isso.", STARTS[10] + 0.3, STARTS[11] - 0.12)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (n, ss, d, z0, z1, _) in enumerate(SHOTS):
        src = os.path.join(TAKES, n + ".mp4")
        fr = round(STARTS[i + 1] * FPS) - round(STARTS[i] * FPS)
        if ss + d > dur(src):
            print(f"AVISO: {n} passa do fim ({ss + d:.2f}>{dur(src):.2f})")
        z = f"({z0}+({z1}-{z0})*min(t/{d:.3f},1))"
        # v3 (19/11/2026): Arthur viu os takes "tremidos". O zoom por quadro (scale com largura inteira) andava em degraus e tremia
        # 5 a 8x mais que o take (artesanato/medir_tremor.py). Vídeo agora entra original, sem zoom e sem filtro; só a foto tem zoom suave.
        vf = "tpad=stop_mode=clone:stop_duration=4,setsar=1,format=yuv420p"
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", vf, "-frames:v", str(fr), "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines("file '" + os.path.basename(p) + "'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


def audio():
    sys.path.insert(0, os.path.join(HERE, "..", "biblioteca", "11_asmr_sem_voz"))
    from som_asmr import mixar
    mixar(SHOTS, os.path.join(HERE, "assets", "audio", "sem_voz"), leito=LEITO, saida=os.path.join(HERE, "assets", "audio", "asmr.wav"), leito_db=-38)


# v2: limpeza leve de ruído + nitidez nos takes (a cliente achou a qualidade baixa); sem mexer na cor
LIMPA = "hqdn3d=2:2:5:5,unsharp=5:5:0.6:5:5:0,"
LEITO = "F2"   # forno aberto, sem fala: leito contínuo baixo


def html():
    S = STARTS
    wh = []   # v2 (19/11/2026): a cliente pediu sem textos durante o vídeo, só os do final
    corpo = "\n".join(f'      <div class="wh" id="{a}">{t}</div>' for a, t, _, _ in wh)
    js = []
    for a, _, t0, t1 in wh:
        js.append(f'tl.fromTo("#{a}", {{ opacity: 0, y: 20, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }}, {t0:.3f});')
        js.append(f'tl.to("#{a}", {{ opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power2.in" }}, {t1:.3f});')
    fim = S[len(SHOTS) - 1]
    js += [
        # v2: sem o selo "som ligado"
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
             font-style: italic; font-size: 96px; line-height: 1; color: #f3e6c4; text-shadow: 0 4px 26px rgba(0,0,0,.75), 0 0 60px rgba(0,0,0,.65), 0 2px 4px rgba(0,0,0,.6); }}
      #somB {{ position: absolute; left: 0; right: 0; bottom: 0; height: 1100px; z-index: 2; opacity: 0;
               background: linear-gradient(0deg, rgba(8,6,4,.85) 25%, rgba(8,6,4,0)); }}
      #nome {{ position: absolute; left: 0; right: 0; top: 1150px; text-align: center; z-index: 4; opacity: 0; font-family: "Instrument Serif", serif;
               font-style: italic; font-size: 112px; line-height: 1; color: #f3e6c4; white-space: nowrap; text-shadow: 0 6px 30px rgba(0,0,0,.6); }}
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
{corpo}
      <div id="nome">de quarta a domingo</div>
      <div id="preco">A PARTIR DAS 18H · ALÍPIO DE MELO</div>
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@artesanatodapizza</div><div class="bib-ig-sub">reserve ou peça pelo WhatsApp</div></div></div></div>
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
