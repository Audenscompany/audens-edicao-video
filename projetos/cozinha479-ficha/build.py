"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): anúncio de fim de semana, sem a promoção. Estilo 08 "Ficha de qualidade"
(biblioteca 08, modelo rubin): os diferenciais do xis gaúcho viram itens numerados de uma ficha, na cor do logo (#e2652c),
e fecha com dias e horário + card do Instagram (bib. 01). Sem preço.
Voz ElevenLabs Ana Alice (ORgG8rwdAiMYRug8RJwR), eleven_v3, 1 geração com sobra "[pause] Beijo!" cortada, colada
(comum/colar_junto.py). Takes em ../cozinha479/takes (sem zoom), fotos em ../cozinha479/fotos (avanço suave a 4x).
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


def t(palavra, n=1):
    """Início da n-ésima ocorrência da palavra (sem pontuação) na narração."""
    k = 0
    for w in W:
        if w["w"].strip(".,!?:").lower() == palavra.lower():
            k += 1
            if k == n:
                return w["s"]
    raise KeyError(palavra)


END = round(VOZ + 2.4, 2)

# (take, início no take, instante do corte[, foto: x do recorte 0..1, zoom inicial, zoom final]). Corte seco, velocidade normal.
SHOTS = [
    ("T00", 111.2, 0.0),                           # 0 "O que faz o xis da": o dono abre o xis pra câmera
    ("F19", 0, t("cozinha"), 0.5, 1.0, 1.05),      # 1 "Cozinha 479 ser diferente?": xis empilhado (foto)
    ("T24", 2.0, t("primeiro")),                   # 2 "Primeiro, o pão doce": pão com a marca da chapa
    ("T25", 5.2, t("tostado")),                    # 3 "tostado na chapa": o xis fechado, pão marcado
    ("T22", 1.0, t("segundo")),                    # 4 "Segundo, cento e cinquenta gramas de recheio": a chapa
    ("T29", 0.0, t("hambúrguer")),                 # 5 "hambúrguer": hambúrguer e queijo de perto
    ("T23", 0.4, t("frango")),                     # 6 "frango": iscas na chapa
    ("F07", 0, t("calabresa"), 0.0, 1.05, 1.0),    # 7 "ou calabresa": o xis calabresa aberto na mão (foto)
    ("T26", 41.0, t("terceiro")),                  # 8 "Terceiro, ovo, queijo": xis aberto com luva
    ("F09", 0, t("milho"), 0.0, 1.0, 1.05),        # 9 "milho e ervilha em todo xis": recheio com milho e ervilha (foto)
    ("T28", 1.5, t("quarto")),                     # 10 "Quarto, a maionese é caseira": pote de maionese com batata
    ("T00", 95.2, t("e", 3)),                      # 11 "E quinto, vem recheado até a borda": xis aberto pra câmera
    ("F18", 0, t("jeito"), 0.5, 1.05, 1.0),        # 12 "do jeito gaúcho": xis empilhado (foto)
    ("T27", 8.5, t("todo", 2)),                    # 13 "Todo dia, das onze às três...": dois xis, batata e latas
    ("T10", 18.0, t("pede")),                      # 14 "Pede pelo link!": o dono comendo + card do Instagram
]
S = [s[2] for s in SHOTS]  # instantes de corte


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
        take, ss, t0 = s[0], s[1], s[2]
        t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][2]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if take.startswith("F"):
            entrada = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(FOTOS, take + ".jpg")]
            vf = foto(s[3], s[4], s[5], fr)
        else:
            src = os.path.join(TAKES, take + ".mp4")
            if ss + fr / FPS > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + fr / FPS:.2f}>{dur(src):.2f}), congela o último quadro")
            entrada = ["-ss", f"{ss:.3f}", "-i", src]
            vf = "tpad=stop_mode=clone:stop_duration=6,fps=30,setsar=1,format=yuv420p"   # take como foi gravado: sem zoom, sem filtro
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "s")


if len(sys.argv) > 1 and sys.argv[1] == "base":
    base()

CK = ('<span class="bib-ficha-ck"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#120d08" stroke-width="3.4" '
      'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>')
RELOGIO = '<svg viewBox="0 0 24 24" fill="none" stroke="#e2652c" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/></svg>'


def item(id_, num, rot, ttl, it, etiq=None):
    e = f'<div class="bib-ficha-etiquetas"><div class="bib-ficha-etiqueta">{CK}{etiq}</div></div>' if etiq else ""
    n = (f'<span class="bib-ficha-mono">{num}</span><i class="bib-ficha-traco"></i>' if num else '<i class="bib-ficha-traco"></i>')
    return (f'<div class="bloco" id="{id_}"><div class="bib-ficha-item"><div class="bib-ficha-num">{n}<span class="bib-ficha-mono">{rot}</span></div>'
            f'<div class="bib-ficha-mask"><span class="bib-ficha-ttl">{ttl}</span></div>'
            f'<div class="bib-ficha-mask"><span class="bib-ficha-it">{it}</span></div>{e}</div></div>')


CSS = """
      :root { --bib-ficha-cor: #e2652c; --bib-ficha-texto: #fbf3e4; --bib-ficha-tinta: #120d08; }
      .bloco { position: absolute; inset: 0; z-index: 3; }
      .bib-ficha-sombra { z-index: 2; opacity: 0; height: 1000px;
                          background: linear-gradient(180deg, rgba(12,9,6,.86) 0%, rgba(12,9,6,.66) 46%, rgba(12,9,6,0) 100%); }
      .bib-ficha-mono { font-family: "Plex Mono", monospace; font-weight: 600; font-size: 34px; letter-spacing: 0.2em; color: var(--bib-ficha-cor);
                        text-transform: uppercase; white-space: nowrap; text-shadow: 0 2px 10px rgba(0,0,0,.6); }
      .bib-ficha-faixa { position: absolute; left: 70px; top: 150px; width: 940px; display: flex; align-items: center; gap: 22px; z-index: 3; opacity: 0; }
      .bib-ficha-faixa .bib-ficha-mono { font-size: 28px; letter-spacing: 0.26em; color: rgba(251,243,228,.88); }
      .bib-ficha-marcas { flex: 1; display: flex; gap: 10px; }
      .bib-ficha-marcas i { position: relative; flex: 1; height: 6px; border-radius: 3px; background: rgba(251,243,228,.24); overflow: hidden; }
      .bib-ficha-marcas b { position: absolute; inset: 0; background: var(--bib-ficha-cor); transform-origin: 0 50%; }
      .bib-ficha-item { position: absolute; left: 70px; top: 232px; }
      .bib-ficha-num { display: flex; align-items: center; gap: 18px; margin-bottom: 18px; }
      .bib-ficha-num .bib-ficha-mono { opacity: 0; }
      .bib-ficha-traco { display: block; width: 90px; height: 3px; background: var(--bib-ficha-cor); transform-origin: 0 50%; }
      .bib-ficha-mask { overflow: hidden; padding: 0 12px 14px 0; }
      .bib-ficha-mask > * { display: block; }
      .bib-ficha-ttl { font-family: "Playfair Display", serif; font-weight: 900; font-size: 132px; line-height: 0.92; color: var(--bib-ficha-texto);
                       letter-spacing: -0.012em; white-space: nowrap; font-variant-numeric: lining-nums; text-shadow: 0 6px 30px rgba(0,0,0,.5); }
      .bib-ficha-it { font-family: "Instrument Serif", serif; font-style: italic; font-size: 104px; line-height: 0.9; color: #ff9a5c;
                      white-space: nowrap; text-shadow: 0 3px 6px rgba(0,0,0,.55), 0 4px 26px rgba(0,0,0,.8); }
      .bib-ficha-mask + .bib-ficha-mask .bib-ficha-it { margin-top: -10px; }
      .bib-ficha-etiquetas { display: flex; flex-direction: column; align-items: flex-start; gap: 14px; margin-top: 30px; }
      .bib-ficha-etiqueta { display: flex; align-items: center; gap: 16px; padding: 12px 30px 12px 12px; border-radius: 999px; opacity: 0;
                            background: rgba(251,243,228,.95); box-shadow: 0 14px 40px rgba(0,0,0,.35);
                            font-family: "Plex Mono", monospace; font-weight: 600; font-size: 34px; letter-spacing: 0.02em; color: var(--bib-ficha-tinta); white-space: nowrap; }
      .bib-ficha-ck { width: 54px; height: 54px; border-radius: 50%; background: var(--bib-ficha-cor); display: flex; align-items: center; justify-content: center; }

      .pilula { position: absolute; left: 0; right: 0; top: 170px; display: flex; justify-content: center; z-index: 3; opacity: 0; }
      .pilula span { display: flex; align-items: center; gap: 16px; background: #fbf3e4; color: #120d08; font-family: "Inter", sans-serif; font-weight: 800;
                     font-size: 44px; padding: 18px 36px 18px 26px; border-radius: 999px; box-shadow: 0 16px 40px rgba(0,0,0,.45); white-space: nowrap; }
      .pilula svg { width: 46px; height: 46px; }

      #fadeB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; opacity: 0;
               background: linear-gradient(0deg, rgba(10,8,6,.85) 30%, rgba(10,8,6,0)); }
      #casa { position: absolute; left: 0; right: 0; top: 190px; text-align: center; z-index: 3; }
      #casa small { display: block; opacity: 0; font-size: 30px; letter-spacing: .3em; color: #fbf3e4; }
      #casa .nome { display: block; font-family: "Instrument Serif", serif; font-style: italic; font-size: 150px; line-height: 1; color: var(--bib-ficha-cor);
                    text-shadow: 0 6px 30px rgba(0,0,0,.6); }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 3; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 44px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

CORPO = f"""
        <div class="bib-ficha-sombra" id="sombra" style="position:absolute;left:0;top:0;width:1080px"></div>
        {item("hook", "", "Cozinha 479 · Tramandaí", "Xis gaúcho", "diferente?")}
        <div class="bib-ficha-faixa" id="faixa">
          <span class="bib-ficha-mono">Ficha do xis</span>
          <span class="bib-ficha-marcas"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></span>
        </div>
        {item("s1", "01", "Pão", "Pão doce", "tostado na chapa")}
        {item("s2", "02", "Recheio", "150 g", "de recheio", "hambúrguer · frango · calabresa")}
        {item("s3", "03", "Completo", "Ovo e queijo", "milho e ervilha")}
        {item("s4", "04", "Molho", "Maionese", "caseira")}
        {item("s5", "05", "Tamanho", "Até a borda", "do jeito gaúcho")}
        <div class="pilula" id="p1"><span>{RELOGIO}Todo dia · 11h às 15h e 18h às 23h59</span></div>
        <div id="fadeB"></div>
        <div id="casa"><small class="bib-ficha-mono">Delivery em Tramandaí</small><div class="bib-ficha-mask" style="padding:0 0 14px"><span class="nome">Cozinha 479</span></div></div>
        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@cozinha479xisartesanais</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
"""

JS = f"""
      gsap.set(".bib-ficha-marcas b, .bib-ficha-traco", {{ scaleX: 0 }});
      gsap.set(".bib-ficha-mask > *", {{ yPercent: 130 }});
      const sai = (s, at, d = 0.18) => tl.to(s, {{ opacity: 0, y: -24, duration: d, ease: "power2.in" }}, at);
      function item(esc, at, linhas, etiq) {{
        tl.fromTo(esc + " .bib-ficha-num .bib-ficha-mono", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out", stagger: 0.06, immediateRender: false }}, at);
        tl.fromTo(esc + " .bib-ficha-traco", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "expo.out", immediateRender: false }}, at);
        document.querySelectorAll(esc + " .bib-ficha-mask > *").forEach((el, k) =>
          tl.fromTo(el, {{ yPercent: 130 }}, {{ yPercent: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, linhas[k] ?? at));
        if (etiq !== undefined)
          tl.fromTo(esc + " .bib-ficha-etiqueta", {{ opacity: 0, x: -60, scale: 0.92 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, etiq);
      }}
      const marca = (k, at) => tl.to(`#faixa .bib-ficha-marcas i:nth-child(${{k}}) b`, {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, at);

      // gancho: já na tela no quadro 0
      tl.set("#sombra", {{ opacity: 1 }}, 0);
      tl.set("#hook .bib-ficha-num .bib-ficha-mono, #hook .bib-ficha-traco", {{ opacity: 1, scaleX: 1 }}, 0);
      tl.set("#hook .bib-ficha-ttl", {{ yPercent: 0 }}, 0);
      tl.fromTo("#hook .bib-ficha-ttl", {{ scale: 1.05 }}, {{ scale: 1, duration: 0.5, ease: "expo.out", transformOrigin: "0 50%" }}, 0);
      tl.fromTo("#hook .bib-ficha-it", {{ yPercent: 130 }}, {{ yPercent: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {t("diferente") - 0.04:.2f});
      sai("#hook", {S[2] - 0.18:.2f});

      // ficha: um item por diferencial, sempre no mesmo lugar
      tl.fromTo("#faixa", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {S[2]:.2f});
      marca(1, {S[2]:.2f}); item("#s1", {S[2]:.2f}, [{t("pão") - 0.04:.2f}, {t("tostado") - 0.04:.2f}]); sai("#s1", {S[4] - 0.18:.2f});
      marca(2, {S[4]:.2f}); item("#s2", {S[4]:.2f}, [{t("cento") - 0.04:.2f}, {t("recheio") - 0.04:.2f}], {t("hambúrguer") - 0.04:.2f}); sai("#s2", {S[8] - 0.18:.2f});
      marca(3, {S[8]:.2f}); item("#s3", {S[8]:.2f}, [{t("ovo") - 0.04:.2f}, {t("milho") - 0.04:.2f}]); sai("#s3", {S[10] - 0.18:.2f});
      marca(4, {S[10]:.2f}); item("#s4", {S[10]:.2f}, [{t("maionese") - 0.04:.2f}, {t("caseira") - 0.04:.2f}]); sai("#s4", {S[11] - 0.18:.2f});
      marca(5, {S[11]:.2f}); item("#s5", {S[11]:.2f}, [{t("recheado") - 0.04:.2f}, {t("jeito") - 0.04:.2f}]); sai("#s5", {S[13] - 0.18:.2f});
      sai("#faixa", {S[13] - 0.18:.2f});
      tl.to("#sombra", {{ opacity: 0.55, duration: 0.2 }}, {S[13] - 0.16:.2f});

      // horário
      tl.fromTo("#p1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, immediateRender: false }}, {S[13]:.2f});
      tl.fromTo("#p1 span", {{ scale: 0.8 }}, {{ scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, {S[13]:.2f});
      tl.to("#p1", {{ opacity: 0, duration: 0.16, ease: "power2.in" }}, {S[14] - 0.16:.2f});

      // fechamento: nome da casa em cima, card do Instagram embaixo
      tl.to("#sombra", {{ opacity: 1, duration: 0.2 }}, {S[14]:.2f});
      tl.to("#fadeB", {{ opacity: 1, duration: 0.3 }}, {S[14]:.2f});
      tl.fromTo("#casa small", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {S[14]:.2f});
      tl.fromTo("#casa .nome", {{ yPercent: 130 }}, {{ yPercent: 0, duration: 0.55, ease: "expo.out", immediateRender: false }}, {S[14] + 0.08:.2f});
      tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {S[14]:.2f});
      tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {S[14]:.2f});
"""

SFX = [("whoosh-short.mp3", S[2] - 0.12, 0.12), ("click-soft.mp3", S[2], 0.26), ("click-soft.mp3", S[4], 0.26),
       ("click-soft.mp3", t("hambúrguer"), 0.2), ("click-soft.mp3", S[8], 0.26), ("click-soft.mp3", S[10], 0.26), ("click-soft.mp3", S[11], 0.26),
       ("pop.mp3", S[13], 0.18), ("whoosh-short.mp3", S[14] - 0.12, 0.12), ("click-soft.mp3", S[14], 0.24)]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{at:.3f}" data-duration="0.6" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {w}; font-style: {s}; }}\n      ' for n, a, w, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-Bold.ttf", 700, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Plex Mono", "IBMPlexMono-Medium.ttf", 500, "normal"), ("Plex Mono", "IBMPlexMono-SemiBold.ttf", 600, "normal"),
    ("Playfair Display", "PlayfairDisplay-Black.ttf", 900, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])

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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(s, 2) for s in S])
