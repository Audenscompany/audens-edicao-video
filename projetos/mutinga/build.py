"""Pizzaria Mutinga, criativo "a conta": um cupom de pizzaria imprime na tela o preço do aplicativo contra o do
cardápio próprio. Voz ElevenLabs Will (paulista). Uso: python build.py [base]  (com "base" remonta o vídeo)."""
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
END = 31.0

# (take, início no take, instante do corte). Velocidade normal, corte seco. Tempos vêm de narracao_palavras.json.
SHOTS = [
    ("T003", 36.2, 0.00),   # "Essa pizza tá mais barata": mussarela puxando
    ("T006", 23.6, 2.36),   # "A calabresa grande da Mutinga": calabresa no forno
    ("T006", 46.0, 4.74),   # "custa 64 no aplicativo": calabresa na caixa
    ("T006", 36.4, 7.38),   # "Direto no nosso cardápio": calabresa cortada na caixa
    ("T006", 16.6, 10.78),  # "Mesma pizza. Mesma cozinha": entrando no forno
    ("T005", 47.0, 13.46),  # "na Avenida Mutinga, em Pirituba": caixa com o endereço
    ("T008", 2.6, 14.86),   # "Massa artesanal preparada no dia": abrindo a massa
    ("T01", 39.6, 16.66),   # "e queijo que puxa assim"
    ("T005", 37.2, 18.42),  # "Pra dois, o Combo Casal: pizza": mussarela na caixa
    ("Tbroto", 0.2, 20.58), # "broto doce e Guaraná": broto de chocolate (foto)
    ("T003", 26.0, 22.06),  # "por 79,90": pizza inteira
    ("T004", 29.4, 23.52),  # "E 5% do pedido volta": marguerita
    ("T002", 35.6, 26.84),  # "Clica no botão": fatia subindo + card
]


def base():
    foot = os.path.join(HERE, "assets", "footage")
    paths = []
    for i, (take, ss, t0) in enumerate(SHOTS):
        t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][2]
        fr = round(t1 * FPS) - round(t0 * FPS)
        src = os.path.join(HERE, "takes", take + ".mp4")
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
        if ss + t1 - t0 > d:
            print(f"AVISO: {take} passa do fim ({ss + t1 - t0:.2f}>{d:.2f})")
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", "tpad=stop_mode=clone:stop_duration=6,format=yuv420p",
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base pronta")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()


def serra(n=26, dente=16):
    """clip-path do papel com a borda de baixo picotada."""
    pts = ["0 0", "100% 0"]
    for i in range(n, -1, -1):
        x = 100 * i / n
        pts.append(f"{x:.2f}% calc(100% - {dente if i % 2 else 0}px)")
    return "polygon(" + ",".join(pts) + ")"


CSS = f"""
      :root {{ --tinta: #1b1714; --papel: #fbf6ea; --verm: #d7201f; --amar: #ffc914; }}
      .fx {{ position: absolute; left: 0; right: 0; opacity: 0; z-index: 1; }}
      #fadeT {{ top: 0; height: 900px; background: linear-gradient(180deg, rgba(0,0,0,.72), rgba(0,0,0,0)); }}
      #fadeB {{ bottom: 0; height: 1160px; background: linear-gradient(0deg, rgba(0,0,0,.86) 40%, rgba(0,0,0,0)); }}
      #fadeH {{ bottom: 0; height: 1120px; opacity: 1; background: linear-gradient(0deg, rgba(0,0,0,.8) 35%, rgba(0,0,0,0)); }}
      .anton {{ font-family: "Anton", sans-serif; text-transform: uppercase; line-height: 1.06; letter-spacing: .005em; }}
      .mono {{ font-family: "Plex Mono", monospace; font-weight: 500; }}
      .sombra {{ text-shadow: 0 4px 10px rgba(0,0,0,.55), 0 10px 40px rgba(0,0,0,.55); }}

      #hook {{ position: absolute; left: 0; right: 0; top: 1130px; text-align: center; z-index: 3; }}
      #hook small {{ display: block; color: #fff; font-size: 34px; letter-spacing: .2em; margin-bottom: 14px; }}
      #hook .a {{ font-size: 164px; color: #fff; }}
      #hook .b {{ font-size: 164px; color: var(--amar); }}

      .papel {{ position: absolute; left: 140px; width: 800px; box-sizing: border-box; background: var(--papel); color: var(--tinta); z-index: 3; opacity: 0;
                padding: 40px 48px 56px; clip-path: {serra()}; }}
      .sombrapapel {{ filter: drop-shadow(0 26px 40px rgba(0,0,0,.5)); position: absolute; inset: 0; z-index: 3; }}
      #rc {{ top: 280px; rotate: -1.2deg; height: 350px; overflow: hidden; }}
      .cab {{ text-align: center; font-size: 62px; }}
      .sub {{ text-align: center; font-size: 25px; letter-spacing: .08em; margin-top: 4px; }}
      .tr {{ border-top: 3px dashed rgba(27,23,20,.45); margin: 22px 0; }}
      .it {{ display: flex; justify-content: space-between; font-size: 38px; line-height: 1.5; opacity: 0; }}
      .lin {{ display: flex; justify-content: space-between; align-items: center; opacity: 0; }}
      .lin .r {{ font-size: 35px; letter-spacing: .02em; }}
      #lapp .v {{ position: relative; font-size: 58px; }}
      #risco {{ position: absolute; left: -10px; right: -10px; top: 50%; height: 9px; margin-top: -3px; background: var(--verm); transform-origin: left center; rotate: -2deg; }}
      #ldir {{ margin-top: 22px; }}
      #vdir {{ position: relative; font-size: 112px; line-height: 1.1; padding: 0 14px; isolation: isolate; }}
      #marca {{ position: absolute; inset: 8px -2px 6px -2px; background: var(--amar); transform-origin: left center; z-index: -1; }}
      .nota {{ text-align: center; font-size: 23px; margin-top: 20px; color: rgba(27,23,20,.78); }}
      #carimbo {{ position: absolute; right: 74px; top: 1010px; z-index: 4; opacity: 0; rotate: -7deg; background: var(--verm); color: #fff; font-size: 70px; padding: 10px 28px 12px; box-shadow: 0 14px 34px rgba(0,0,0,.45); }}

      #l3 {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; z-index: 3; }}
      #l3 div {{ font-size: 142px; opacity: 0; color: #fff; }}
      #l3 #l3b {{ color: var(--amar); }}
      #pin {{ position: absolute; left: 0; right: 0; top: 300px; display: flex; justify-content: center; z-index: 3; opacity: 0; }}
      #pin span {{ display: flex; align-items: center; gap: 16px; background: #fff; color: var(--tinta); font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; padding: 18px 34px; border-radius: 999px; box-shadow: 0 16px 40px rgba(0,0,0,.45); }}
      #pin svg {{ width: 44px; height: 44px; }}

      #l4 {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; z-index: 3; opacity: 0; }}
      #l4 .a {{ font-size: 132px; color: #fff; }}
      #l4 .b {{ font-family: "Instrument Serif", serif; font-style: italic; font-size: 104px; color: var(--amar); margin-top: -14px; }}
      #l4b {{ position: absolute; left: 0; right: 0; top: 1310px; text-align: center; z-index: 3; opacity: 0; font-family: "Instrument Serif", serif; font-style: italic; font-size: 104px; color: #fff; }}

      #cb {{ top: 280px; rotate: 1deg; height: 400px; overflow: hidden; }}
      .tk {{ display: flex; align-items: center; gap: 22px; font-size: 40px; line-height: 1.55; }}
      .tk i {{ display: inline-block; width: 38px; height: 38px; border: 4px solid var(--tinta); position: relative; flex: none; }}
      .tk i b {{ position: absolute; inset: -16px -14px -4px -2px; color: var(--verm); font-style: normal; font-family: "Inter", sans-serif; font-weight: 800; font-size: 62px; line-height: 1; opacity: 0; }}
      #cbp {{ display: flex; justify-content: space-between; align-items: center; margin-top: 8px; opacity: 0; }}
      #cbde {{ position: relative; font-size: 34px; }}
      #cbde u {{ position: absolute; left: -4px; right: -4px; top: 50%; height: 5px; background: var(--verm); }}
      #cbv {{ position: relative; font-size: 118px; line-height: 1.1; padding: 0 14px; isolation: isolate; }}
      #cbv u {{ position: absolute; inset: 8px -2px 6px -2px; background: var(--amar); z-index: -1; }}

      #cash {{ position: absolute; left: 240px; width: 600px; top: 290px; z-index: 3; opacity: 0; rotate: -2deg; box-sizing: border-box; background: var(--papel); color: var(--tinta); text-align: center; padding: 26px 30px 30px;
               -webkit-mask: radial-gradient(circle 26px at 0 50%, transparent 98%, #000) left / 51% 100% no-repeat, radial-gradient(circle 26px at 100% 50%, transparent 98%, #000) right / 51% 100% no-repeat; }}
      #cash small {{ display: block; font-size: 32px; letter-spacing: .1em; }}
      #cash b {{ display: block; font-size: 214px; line-height: 1.08; color: var(--verm); font-weight: 400; }}
      #cash em {{ display: block; font-style: normal; font-family: "Inter", sans-serif; font-weight: 700; font-size: 42px; }}

      #fim {{ position: absolute; left: 0; right: 0; top: 1050px; text-align: center; z-index: 3; opacity: 0; }}
      #fim div {{ font-size: 124px; color: #fff; }}
      #fim div + div {{ color: var(--amar); }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1336px; display: flex; justify-content: center; z-index: 3; }}
      .bib-ig {{ display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); opacity: 0; }}
      .bib-ig-ring {{ width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }}
      .bib-ig-ring img {{ display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }}
      .bib-ig-handle {{ font-family: "Inter", sans-serif; font-weight: 700; font-size: 46px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }}
      .bib-ig-sub {{ font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }}
"""

CORPO = """
        <div class="fx" id="fadeH"></div><div class="fx" id="fadeT"></div><div class="fx" id="fadeB"></div>
        <div id="hook"><small class="mono sombra">PIZZARIA MUTINGA · PIRITUBA</small><div class="anton sombra a">Mais barata</div><div class="anton sombra b">fora do app</div></div>

        <div class="sombrapapel"><div class="papel" id="rc">
          <div class="anton cab">Pizzaria Mutinga</div>
          <div class="mono sub">SUA CONTA</div>
          <div class="tr"></div>
          <div class="mono it" id="i1"><span>1 CALABRESA GRANDE</span></div>
          <div class="mono it" id="i2"><span>1 GUARANÁ 1,5 L</span></div>
          <div class="tr"></div>
          <div class="lin" id="lapp"><span class="mono r">NO APLICATIVO</span><span class="mono v">R$ 64,00<u id="risco"></u></span></div>
          <div class="lin" id="ldir"><span class="mono r">DIRETO NO<br />CARDÁPIO</span><span class="anton" id="vdir"><u id="marca"></u>R$ 54,99</span></div>
          <div class="mono nota">preços de 06/11/2026, sem a taxa de entrega</div>
        </div></div>
        <div class="anton" id="carimbo">R$ 9,01 a menos</div>

        <div id="l3"><div class="anton sombra" id="l3a">Mesma pizza.</div><div class="anton sombra" id="l3b">Mesma cozinha.</div></div>
        <div id="pin"><span><svg viewBox="0 0 24 24"><path fill="#d7201f" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2Z"/></svg>Av. Mutinga, 2327 · Pirituba</span></div>

        <div id="l4"><div class="anton sombra a">Massa artesanal</div><div class="b sombra">preparada no dia</div></div>
        <div id="l4b" class="sombra">e queijo que puxa assim</div>

        <div class="sombrapapel"><div class="papel" id="cb">
          <div class="anton cab">Combo Casal</div>
          <div class="tr"></div>
          <div class="mono tk"><i><b id="k1">✓</b></i>PIZZA GRANDE</div>
          <div class="mono tk"><i><b id="k2">✓</b></i>BROTO DOCE</div>
          <div class="mono tk"><i><b id="k3">✓</b></i>GUARANÁ 1,5 L</div>
          <div class="tr"></div>
          <div id="cbp"><span class="mono" id="cbde">R$ 125,97<u></u></span><span class="anton" id="cbv"><u></u>R$ 79,90</span></div>
          <div class="mono nota">calabresa ou mussarela, broto de brigadeiro ou banana. Foto ilustrativa.</div>
        </div></div>

        <div id="cash"><small class="mono">VOLTA PRA VOCÊ</small><b class="anton">5%</b><em>no próximo pedido</em></div>

        <div id="fim"><div class="anton sombra">Pede direto</div><div class="anton sombra">no cardápio</div></div>
        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div><div><div class="bib-ig-handle">@pizzaria_mutinga</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
"""

JS = """
      const sobe = (s, t, d = 0.34, y = 26) => tl.fromTo(s, { opacity: 0, y }, { opacity: 1, y: 0, duration: d, ease: "expo.out", immediateRender: false }, t);
      const sai = (s, t, d = 0.16) => tl.to(s, { opacity: 0, duration: d, ease: "power2.in" }, t);

      // gancho: já na tela no quadro 0
      tl.fromTo("#hook", { scale: 1.06 }, { scale: 1, duration: 0.5, ease: "expo.out" }, 0);
      sai("#hook", 2.22, 0.12); sai("#fadeH", 2.22, 0.12);

      // cupom: desce como papel saindo da impressora
      tl.set("#rc", { opacity: 1 }, 2.36);
      tl.fromTo("#rc", { y: -1000 }, { y: 0, duration: 0.5, ease: "power2.out", immediateRender: false }, 2.36);
      sobe("#i1", 2.72, 0.2, 10); sobe("#i2", 4.3, 0.2, 10);
      tl.to("#rc", { height: 460, duration: 0.2, ease: "power2.out" }, 5.3); sobe("#lapp", 5.3, 0.24, 12);
      tl.fromTo("#risco", { scaleX: 0 }, { scaleX: 1, duration: 0.26, ease: "power2.inOut" }, 7.42);
      tl.to("#rc", { height: 700, duration: 0.26, ease: "power2.out" }, 8.86); sobe("#ldir", 8.86, 0.24, 14);
      tl.fromTo("#marca", { scaleX: 0 }, { scaleX: 1, duration: 0.32, ease: "power2.out" }, 9.0);
      tl.fromTo("#carimbo", { opacity: 0, scale: 1.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.in", immediateRender: false }, 9.72);
      tl.to("#rc", { y: -1200, duration: 0.26, ease: "power3.in" }, 10.56);
      tl.to("#carimbo", { y: -1300, duration: 0.26, ease: "power3.in" }, 10.56);
      tl.set("#rc", { opacity: 0 }, 10.84); tl.set("#carimbo", { opacity: 0 }, 10.84);

      // mesma pizza, mesma cozinha
      tl.to("#fadeT", { opacity: 1, duration: 0.2 }, 10.72);
      sobe("#l3a", 10.84); sobe("#l3b", 11.86);
      sai("#l3", 13.3, 0.14); tl.to("#fadeT", { opacity: 0, duration: 0.14 }, 13.32); tl.to("#fadeT", { opacity: 1, duration: 0.14 }, 14.78); tl.to("#pin", { opacity: 1, duration: 0.01 }, 13.48);
      tl.fromTo("#pin span", { scale: 0.8 }, { scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, 13.48);
      sai("#pin", 14.72);

      // massa e queijo
      sobe("#l4", 14.9);
      sai("#l4", 16.54); sai("#fadeT", 16.54);
      tl.to("#fadeB", { opacity: 0.8, duration: 0.2 }, 16.62);
      sobe("#l4b", 16.72); sai("#l4b", 18.26); tl.to("#fadeB", { opacity: 0, duration: 0.16 }, 18.26);

      // combo casal
      tl.set("#cb", { opacity: 1 }, 18.46);
      tl.fromTo("#cb", { y: -1000 }, { y: 0, duration: 0.46, ease: "power2.out", immediateRender: false }, 18.46);
      for (const [id, t] of [["#k1", 20.08], ["#k2", 20.66], ["#k3", 21.42]])
        tl.fromTo(id, { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2)", immediateRender: false }, t);
      tl.to("#cb", { height: 670, duration: 0.24, ease: "power2.out" }, 22.1); sobe("#cbp", 22.1, 0.26, 14);
      tl.to("#cb", { y: -1200, duration: 0.24, ease: "power3.in" }, 23.3);
      tl.set("#cb", { opacity: 0 }, 23.56);

      // cashback
      tl.fromTo("#cash", { opacity: 0, y: -60, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.6)", immediateRender: false }, 23.62);
      sai("#cash", 26.68);

      // fechamento
      tl.to("#fadeB", { opacity: 1, duration: 0.3 }, 26.8);
      sobe("#fim", 26.88, 0.4, 30);
      tl.fromTo(".bib-ig", { opacity: 0, y: 30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }, 27.3);
      tl.fromTo(".bib-ig-ring", { rotation: -90 }, { rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }, 27.3);
"""

SFX = [("typing.mp3", 2.36, 0.5, 0.16), ("pop.mp3", 5.3, 0.3, 0.16), ("click.mp3", 7.42, 0.3, 0.24), ("impact-bass-1.mp3", 8.9, 0.8, 0.2), ("click.mp3", 9.92, 0.3, 0.3),
       ("whoosh-short.mp3", 10.56, 0.5, 0.16), ("click-soft.mp3", 13.48, 0.37, 0.24), ("typing.mp3", 18.46, 0.46, 0.14), ("pop.mp3", 20.08, 0.3, 0.18), ("pop.mp3", 20.66, 0.3, 0.18),
       ("pop.mp3", 21.42, 0.3, 0.18), ("impact-bass-1.mp3", 22.14, 0.8, 0.18), ("whoosh-short.mp3", 23.3, 0.5, 0.14), ("sparkle.mp3", 23.66, 0.8, 0.14),
       ("whoosh-short.mp3", 26.86, 0.5, 0.14), ("click-soft.mp3", 27.3, 0.37, 0.24)]

aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, t, d, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {w}; font-style: {s}; }}\n      ' for n, a, w, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-Bold.ttf", 700, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Plex Mono", "IBMPlexMono-Medium.ttf", 500, "normal"), ("Anton", "Anton-Regular.ttf", 400, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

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
print("index.html | duração", END, "| voz", round(VOZ, 2))
