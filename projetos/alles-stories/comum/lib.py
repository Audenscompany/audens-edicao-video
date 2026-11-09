"""Peças comuns aos 3 stories: tempos da fala, montagem da base com ffmpeg e blocos reaproveitados."""
import json
import os
import subprocess
import wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEZZ = os.path.join(ROOT, "comum", "mezz")
FPS = 30


def _n(w):
    return w.strip().strip(".,:;!?").lower()


class Voz:
    def __init__(self, ad, vo_start=0.0, tail=1.8):
        self.ad = os.path.join(ROOT, ad)
        self.v0 = vo_start
        self.w = json.load(open(os.path.join(self.ad, "narracao_palavras.json"), encoding="utf-8"))
        with wave.open(os.path.join(self.ad, "assets", "audio", "narracao.wav")) as f:
            self.dur = f.getnframes() / f.getframerate()
        self.end_t = round(self.dur + vo_start + tail, 3)

    def find(self, w, after=0.0):
        return next(x for x in self.w if _n(x["w"]) == _n(w) and x["s"] + self.v0 >= after)

    def s(self, w, after=0.0):
        return self.find(w, after)["s"] + self.v0

    def e(self, w, after=0.0):
        return self.find(w, after)["e"] + self.v0


def base(ad, shots, end):
    """shots: (take, início no take, instante do corte[, filtro extra]). Velocidade normal, corte seco."""
    foot = os.path.join(ROOT, ad, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (take, ss, t0, *r) in enumerate(shots):
        vf = (r[0] + ",") if r and r[0] else ""
        t1 = end if i == len(shots) - 1 else shots[i + 1][2]
        fr = round(t1 * FPS) - round(t0 * FPS)
        src = os.path.join(MEZZ, take + ".mp4")
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                 capture_output=True, text=True).stdout)
        if ss + (t1 - t0) > d:
            print(f"AVISO: {take} passa do fim ({ss + t1 - t0:.2f}>{d:.2f}), congela")
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf",
                        f"{vf}tpad=stop_mode=clone:stop_duration=6,format=yuv420p", "-frames:v", str(fr), "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
        print(f"  {i:02d} {take} {t0:6.2f}-{t1:6.2f} ({t1 - t0:.2f}s)")
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    os.path.join(foot, "base.mp4")], check=True)
    print("base pronta", end)


FONTES = """
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-Medium.ttf"); font-weight: 500; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-SemiBold.ttf"); font-weight: 600; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-Bold.ttf"); font-weight: 700; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-ExtraBold.ttf"); font-weight: 800; }
      @font-face { font-family: "Plex Mono"; src: url("assets/fonts/IBMPlexMono-Medium.ttf"); font-weight: 500; }
"""
CARD_CSS = """
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1440px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px;
                     background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 42px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""
CARD_HTML = """<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil_150.jpg" alt="" /></div>
        <div><div class="bib-ig-handle">@allesburguer.hamburgueria</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>"""


def card_js(t):
    return (f'      tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {t:.3f});\n'
            f'      tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {t:.3f});')


def sfx_html(sfx, first=30):
    return "\n".join(f'      <audio id="sx{i}" class="clip" src="assets/audio/sfx/{f}" data-start="{t:.3f}" data-duration="{d}" '
                     f'data-track-index="{first + i}" data-volume="{v}"></audio>' for i, (f, t, d, v) in enumerate(sfx))


def pagina(css, corpo, js, sfx, dur, vo_dur, vo_start=0.0, extra_audio=""):
    return f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{FONTES}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 20; pointer-events: none; }}{CARD_CSS}{css}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{dur}" data-track-index="0" muted playsinline></video>
      <audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="{vo_start}" data-duration="{vo_dur:.3f}" data-track-index="10" data-volume="1"></audio>
{extra_audio}
{sfx_html(sfx)}
      <div id="ov" class="clip layer" data-start="0" data-duration="{dur}" data-track-index="20">
{corpo}
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{js}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
