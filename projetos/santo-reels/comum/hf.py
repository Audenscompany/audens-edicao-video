"""HTML comum dos stories da Tia Penha (base: doguito-stories): fontes, card do Instagram (biblioteca 01), áudio e legendas."""
import html as _h
import os

from pipeline import RAIZ

FONTES = """
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-Medium.ttf"); font-weight: 500; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-SemiBold.ttf"); font-weight: 600; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-Bold.ttf"); font-weight: 700; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-ExtraBold.ttf"); font-weight: 800; }
      @font-face { font-family: "Plex Mono"; src: url("assets/fonts/IBMPlexMono-Medium.ttf"); font-weight: 500; }
      @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf"); }
      @font-face { font-family: "Instrument Serif"; src: url("assets/fonts/InstrumentSerif-Italic.ttf"); font-style: italic; }
"""

# Card do Instagram da biblioteca, em 1370 px (abaixo da legenda, que desceu para 1240; termina antes de 1540): em story pago a faixa de baixo é do botão do anúncio.
CARD_CSS = """
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1370px; display: flex; justify-content: center; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); opacity: 0; }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px;
                     background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #fff; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 46px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

CARD_HTML = """<div class="bib-ig-row"><div class="bib-ig">
          <div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div>
          <div><div class="bib-ig-handle">@tiapenhaburger</div><div class="bib-ig-sub">peça no link abaixo</div></div>
        </div></div>"""

CARD_JS = """
      function igEntra(at) {
        tl.fromTo(".bib-ig", { opacity: 0, y: 30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out" }, at);
        tl.fromTo(".bib-ig-ring", { rotation: -90 }, { rotation: 0, duration: 0.8, ease: "expo.out" }, at);
      }
"""


def audios(fim, voz_ini, voz_dur, sfx, leito=None):
    """sfx: (arquivo, instante, duração, volume). leito: (arquivo, volume) tocado o vídeo inteiro."""
    linhas = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="{voz_ini:.3f}" data-duration="{voz_dur:.3f}" data-track-index="10" data-volume="1"></audio>']
    if leito:
        linhas.append(f'<audio id="leito" class="clip" src="assets/audio/{leito[0]}" data-start="0" data-duration="{fim:.3f}" data-track-index="11" data-volume="{leito[1]}"></audio>')
    for i, (arq, t, d, v) in enumerate(sfx):
        linhas.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{arq}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{30 + i}" data-volume="{v}"></audio>')
    return "\n      ".join(linhas)


def pagina(ad, fim, css, corpo, audio, js):
    doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{FONTES}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
{CARD_CSS}{css}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{fim:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{fim:.3f}" data-track-index="0" muted playsinline></video>
{corpo}
      {audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{CARD_JS}{js}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    with open(os.path.join(RAIZ, ad, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)


def esc(t):
    return _h.escape(t)
