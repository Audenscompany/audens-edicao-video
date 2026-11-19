"""Rubi'n Burguer (Padre Bernardo, GO): vídeo inicial de diferenciais. A montagem do Rubi'n Grill na chapa vira uma
ficha de qualidade (biblioteca 08, na cor laranja do logo) e fecha com o card do Instagram (biblioteca 01).
Voz ElevenLabs "Isabel" (6hkkfs8V3kXPsN2SsF3W), eleven_v3, [excited], uma geração (v3). Takes com cor original (mezz.sh spline). Sem som dos takes; trilha ElevenLabs Music.
Uso: python build.py [base]   ("base" remonta o vídeo de fundo a partir dos takes)."""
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


def t(palavra, n=1):
    """Início da n-ésima ocorrência da palavra (sem pontuação) na narração."""
    k = 0
    for w in W:
        if w["w"].strip(".,!?").lower() == palavra.lower():
            k += 1
            if k == n:
                return w["s"]
    raise KeyError(palavra)


END = round(VOZ + 2.6, 2)

# (take, início no take, instante do corte). Velocidade normal, corte seco, cada plano mostra o que a voz diz.
SHOTS = [
    ("IMG_5502", 0.3, 0.0),                   # "Em Padre Bernardo, tem hambúrguer artesanal": o Rubi'n Grill pronto
    ("IMG_5485", 0.5, t("montado")),           # "montado na hora direto na chapa": pinça pondo o bacon na chapa
    ("IMG_5487", 2.0, t("A")),                 # "A carne é artesanal, 120 gramas": câmera chega na carne crua
    ("IMG_5488", 4.6, t("selada")),            # "selada na chapa quente": carne virada, selada
    ("IMG_5488", 11.0, t("O")),                # "O bacon tostando do lado": bacon tostando
    ("IMG_5491", 1.2, t("Cheddar")),           # "Cheddar derretendo em cima da carne": fatia sobre a carne
    ("IMG_5497", 0.3, t("O", 2)),              # "O pão brioche vai pra chapa também": pães na chapa
    ("IMG_5498", 5.5, t("Maionese")),          # "Maionese grill": maionese no pão selado
    ("IMG_5499", 4.0, t("picles")),            # "picles": picles já no pão
    ("IMG_5500", 6.6, t("fecha")),             # "e fecha. Esse é o": tampa descendo
    ("IMG_5508", 2.0, t("Rubin")),             # "Rubin Grill, por 22,99": corte com o cheddar escorrendo
    ("foto_WA0242", 0.0, t("Todo")),           # "Todo dia, a partir das 6 da tarde": letreiro neon da loja à noite
    ("IMG_5509", 1.2, t("com")),               # "com entrega em Padre Bernardo": metades no papel com a marca
    ("IMG_5510", 0.5, t("Clica")),             # "Clica no link e pede o seu": na mão + card do Instagram
]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    paths = []
    for i, (take, ss, t0) in enumerate(SHOTS):
        t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][2]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if take.startswith("foto_"):
            src = os.path.join(HERE, "takes", take + ".jpg")
            d = fr / FPS
            # foto 3:4 -> 9:16 com aproximação lenta de 6 %
            # 19/11/2026: avanço de 6 % feito a 4x (zoompan); o scale por quadro andava em degraus e tremia
            vf = f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,zoompan=z='1.0+(1.06-1.0)*on/{max(fr - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", src, "-vf", vf,
                   "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o]
        else:
            src = os.path.join(HERE, "takes", take + ".mp4")
            if ss + (t1 - t0) > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + t1 - t0:.2f}>{dur(src):.2f})")
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", "tpad=stop_mode=clone:stop_duration=6,format=yuv420p",
                   "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o]
        subprocess.run(cmd, check=True)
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
PIN = '<svg viewBox="0 0 24 24"><path fill="#e3261c" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2Z"/></svg>'
RELOGIO = '<svg viewBox="0 0 24 24" fill="none" stroke="#e3261c" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/></svg>'


def item(id_, num, rot, ttl, it, etiq=None):
    e = f'<div class="bib-ficha-etiquetas"><div class="bib-ficha-etiqueta">{CK}{etiq}</div></div>' if etiq else ""
    n = (f'<span class="bib-ficha-mono">{num}</span><i class="bib-ficha-traco"></i>' if num else '<i class="bib-ficha-traco"></i>')
    return (f'<div class="bloco" id="{id_}"><div class="bib-ficha-item"><div class="bib-ficha-num">{n}<span class="bib-ficha-mono">{rot}</span></div>'
            f'<div class="bib-ficha-mask"><span class="bib-ficha-ttl">{ttl}</span></div>'
            f'<div class="bib-ficha-mask"><span class="bib-ficha-it">{it}</span></div>{e}</div></div>')


CSS = """
      :root { --bib-ficha-cor: #f28a1a; --bib-ficha-texto: #fbf3e4; --bib-ficha-tinta: #120d08; }
      .bloco { position: absolute; inset: 0; z-index: 3; }
      .bib-ficha-sombra { z-index: 2; opacity: 0; height: 1000px;
                          background: linear-gradient(180deg, rgba(12,9,6,.80) 0%, rgba(12,9,6,.50) 42%, rgba(12,9,6,0) 100%); }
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
      .bib-ficha-it { font-family: "Instrument Serif", serif; font-style: italic; font-size: 104px; line-height: 0.9; color: var(--bib-ficha-cor);
                      white-space: nowrap; text-shadow: 0 4px 22px rgba(0,0,0,.65); }
      .bib-ficha-mask + .bib-ficha-mask .bib-ficha-it { margin-top: -10px; }
      .bib-ficha-etiquetas { display: flex; flex-direction: column; align-items: flex-start; gap: 14px; margin-top: 30px; }
      .bib-ficha-etiqueta { display: flex; align-items: center; gap: 16px; padding: 12px 30px 12px 12px; border-radius: 999px; opacity: 0;
                            background: rgba(251,243,228,.95); box-shadow: 0 14px 40px rgba(0,0,0,.35);
                            font-family: "Plex Mono", monospace; font-weight: 600; font-size: 36px; letter-spacing: 0.02em; color: var(--bib-ficha-tinta); white-space: nowrap; }
      .bib-ficha-ck { width: 54px; height: 54px; border-radius: 50%; background: var(--bib-ficha-cor); display: flex; align-items: center; justify-content: center; }
      .bib-ficha-grande { display: flex; align-items: flex-end; gap: 22px; margin-top: 22px; opacity: 0; }
      .bib-ficha-grande .bib-ficha-n { font-family: "Playfair Display", serif; font-weight: 900; font-size: 230px; line-height: 0.8; color: var(--bib-ficha-cor);
                                       font-variant-numeric: lining-nums; text-shadow: 0 8px 36px rgba(0,0,0,.55); }
      .bib-ficha-grande .bib-ficha-mono { font-size: 44px; margin-bottom: 16px; color: var(--bib-ficha-texto); }

      .pilula { position: absolute; left: 0; right: 0; top: 170px; display: flex; justify-content: center; z-index: 3; opacity: 0; }
      .pilula span { display: flex; align-items: center; gap: 16px; background: #fbf3e4; color: #120d08; font-family: "Inter", sans-serif; font-weight: 800;
                     font-size: 46px; padding: 18px 36px 18px 26px; border-radius: 999px; box-shadow: 0 16px 40px rgba(0,0,0,.45); white-space: nowrap; }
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
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

CORPO = f"""
        <div class="bib-ficha-sombra" id="sombra" style="position:absolute;left:0;top:0;width:1080px"></div>
        {item("hook", "", "Padre Bernardo · GO", "Hambúrguer", "artesanal", "na hora, direto na chapa")}
        <div class="bib-ficha-faixa" id="faixa">
          <span class="bib-ficha-mono">Ficha de qualidade</span>
          <span class="bib-ficha-marcas"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></span>
        </div>
        {item("s1", "01", "Carne", "Artesanal", "120 gramas", "selada na chapa quente")}
        {item("s2", "02", "Bacon", "Bacon", "tostando do lado")}
        {item("s3", "03", "Cheddar", "Cheddar", "derretendo na carne")}
        {item("s4", "04", "Pão", "Brioche", "selado na chapa")}
        {item("s5", "05", "Molho", "Maionese", "grill e picles")}
        <div class="bloco" id="s6"><div class="bib-ficha-item">
          <div class="bib-ficha-num"><i class="bib-ficha-traco"></i><span class="bib-ficha-mono">Esse é o</span></div>
          <div class="bib-ficha-mask"><span class="bib-ficha-ttl">Rubi'n Grill</span></div>
          <div class="bib-ficha-grande"><span class="bib-ficha-mono">R$</span><span class="bib-ficha-n">22,99</span></div>
        </div></div>
        <div class="pilula" id="p1"><span>{RELOGIO}Todo dia, a partir das 18h</span></div>
        <div class="pilula" id="p2"><span>{PIN}Entrega em Padre Bernardo</span></div>
        <div id="fadeB"></div>
        <div id="casa"><small class="bib-ficha-mono">Delivery em Padre Bernardo</small><div class="bib-ficha-mask" style="padding:0 0 14px"><span class="nome">Rubi'n Burguer</span></div></div>
        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div><div><div class="bib-ig-handle">@rubinburguer</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>
"""

S = [s[2] for s in SHOTS]  # instantes de corte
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
      tl.fromTo("#hook .bib-ficha-it", {{ yPercent: 130 }}, {{ yPercent: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {t("artesanal") - 0.04:.2f});
      tl.fromTo("#hook .bib-ficha-etiqueta", {{ opacity: 0, x: -60, scale: 0.92 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {t("montado") + 0.1:.2f});
      sai("#hook", {S[2] - 0.18:.2f});

      // ficha: um item por diferencial, sempre no mesmo lugar
      tl.fromTo("#faixa", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {S[2]:.2f});
      marca(1, {S[2]:.2f}); item("#s1", {S[2]:.2f}, [{t("artesanal", 2) - 0.04:.2f}, {t("cento") - 0.04:.2f}], {t("selada") - 0.04:.2f}); sai("#s1", {S[4] - 0.18:.2f});
      marca(2, {S[4]:.2f}); item("#s2", {S[4]:.2f}, [{t("bacon") - 0.04:.2f}, {t("tostando") - 0.04:.2f}]); sai("#s2", {S[5] - 0.18:.2f});
      marca(3, {S[5]:.2f}); item("#s3", {S[5]:.2f}, [{S[5]:.2f}, {t("derretendo") - 0.04:.2f}]); sai("#s3", {S[6] - 0.18:.2f});
      marca(4, {S[6]:.2f}); item("#s4", {S[6]:.2f}, [{S[6]:.2f}, {t("brioche") - 0.04:.2f}]); sai("#s4", {S[7] - 0.18:.2f});
      marca(5, {S[7]:.2f}); item("#s5", {S[7]:.2f}, [{t("Maionese") - 0.04:.2f}, {t("picles") - 0.04:.2f}]); sai("#s5", {S[10] - 0.18:.2f});
      sai("#faixa", {S[10] - 0.18:.2f});

      // nome e preço no corte do lanche
      item("#s6", {S[10]:.2f}, [{S[10]:.2f}]);
      tl.fromTo("#s6 .bib-ficha-grande", {{ opacity: 0, y: 40, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.7)", immediateRender: false, transformOrigin: "0 100%" }}, {t("vinte", 2) - 0.06:.2f});
      sai("#s6", {S[11] - 0.16:.2f}); tl.to("#sombra", {{ opacity: 0.55, duration: 0.2 }}, {S[11] - 0.16:.2f});

      // horário (letreiro) e entrega
      for (const [p, a, b] of [["#p1", {S[11]:.2f}, {S[12] - 0.16:.2f}], ["#p2", {S[12]:.2f}, {S[13] - 0.16:.2f}]]) {{
        tl.fromTo(p, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, immediateRender: false }}, a);
        tl.fromTo(p + " span", {{ scale: 0.8 }}, {{ scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, a);
        tl.to(p, {{ opacity: 0, duration: 0.16, ease: "power2.in" }}, b);
      }}

      // fechamento: nome da casa em cima, card do Instagram embaixo
      tl.to("#sombra", {{ opacity: 1, duration: 0.2 }}, {S[13]:.2f});
      tl.to("#fadeB", {{ opacity: 1, duration: 0.3 }}, {S[13]:.2f});
      tl.fromTo("#casa small", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out", immediateRender: false }}, {S[13]:.2f});
      tl.fromTo("#casa .nome", {{ yPercent: 130 }}, {{ yPercent: 0, duration: 0.55, ease: "expo.out", immediateRender: false }}, {S[13] + 0.08:.2f});
      tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {S[13]:.2f});
      tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {S[13]:.2f});
"""

SFX = [("click-soft.mp3", t("montado") + 0.1, 0.2), ("whoosh-short.mp3", S[2] - 0.12, 0.12), ("click-soft.mp3", S[2], 0.26), ("click-soft.mp3", t("selada"), 0.2),
       ("click-soft.mp3", S[4], 0.26), ("click-soft.mp3", S[5], 0.26), ("click-soft.mp3", S[6], 0.26), ("click-soft.mp3", S[7], 0.26),
       ("whoosh-short.mp3", S[10] - 0.12, 0.12), ("impact-bass-1.mp3", t("vinte", 2) - 0.06, 0.2), ("pop.mp3", S[11], 0.18), ("pop.mp3", S[12], 0.18),
       ("click-soft.mp3", S[13], 0.24)]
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
