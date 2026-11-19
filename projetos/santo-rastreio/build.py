"""Santo Burger Atibaia (SP), peça 2: estilo 17 "Rastreio do pedido" (loja só delivery).
POV de quem pede: rastreio no topo, sem fundo, acende Confirmado, Na grelha, Montando, A caminho e Entregue no tempo da fala
enquanto o vídeo mostra aquela etapa. Legenda Inter, sem preço, fecha com dias e horário + card do Instagram (bib. 01).
Voz padrão Malu (eleven_v3), 1 geração com sobra "[pause] Beijo!" cortada, colada em 1 passada.
Takes novos do Drive (13/11) em ../santo-atibaia/takes (mezz2.sh). Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final)
SHOTS = [
    ("T03", 6.0, 0, 1.06, 1.0),     # "Olha o que acontece quando você pede": torre de burgers na espátula, fumaça
    ("T04", 3.0, 7, 1.0, 1.05),     # "na Santo Burger aqui em Atibaia": torre de seis burgers na grelha
    ("G10", 0.5, 13, 1.05, 1.0),    # "Pedido confirmado": burgers crus na grelha, labareda
    ("G08", 4.0, 15, 1.0, 1.06),    # "e o burger já vai direto pra grelha": marcas da grelha de perto
    ("T03", 12.0, 23, 1.06, 1.0),   # "Cento e sessenta gramas": burgers empilhados de perto
    ("Q14", 1.5, 27, 1.0, 1.06),    # "queijo derretendo em cima": fatias de queijo nos burgers
    ("M38", 5.0, 31, 1.06, 1.0),    # "bacon crocante e fecha no pão brioche": bacon sobre o cheddar, fecha o pão (~7 s do take)
    ("B23", 7.5, 38, 1.0, 1.05),    # "A batata sai coberta de cheddar": cheddar caindo na batata
    ("B24", 2.0, 44, 1.05, 1.0),    # "com farofa de bacon": farofa por cima, embalagens
    ("B07", 9.3, 48, 1.0, 1.05),    # "Embala, fecha": mão fechando a embalagem
    ("P30", 8.0, 51, 1.05, 1.0),    # "e sai pra entrega": Piscina de Cheddar na caixa
    ("E21", 3.0, 54, 1.0, 1.04),    # "Quando você vê, chegou!": menino mordendo
    ("E22", 5.6, 58, 1.04, 1.0),    # "Só delivery": rapaz mordendo
    ("M39", 5.5, 60, 1.0, 1.05),    # "todo dia a partir das seis, menos terça": Salada duplo sendo fechado
    ("E20", 0.3, 68, 1.0, 1.04),    # "Pede pelo link!": menino sorrindo com o lanche e a batata + card do Instagram (v2: troca o E18)
]
CUTS = [w(s[2]) for s in SHOTS]
END = round(VOZ + 2.0, 2)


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
        src = os.path.join(TAKES, take + ".mp4")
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

# legenda: (palavra de entrada, texto). Fica até a próxima entrada.
LEG = [(0, "olha o que acontece"), (4, "quando você pede"), (7, "na Santo Burger"), (10, "aqui em Atibaia"),
       (13, "pedido confirmado"), (15, "e o burger já vai"), (20, "direto pra <b>grelha</b>"), (23, "160 gramas"),
       (27, "<b>queijo</b> derretendo"), (29, "em cima"), (31, "<b>bacon</b> crocante"), (33, "e fecha no pão brioche"),
       (38, "a batata sai coberta"), (42, "de <b>cheddar</b>"), (44, "com farofa de bacon"), (48, "embala, fecha"),
       (50, "e sai pra entrega"), (54, "quando você vê..."), (57, "<b>chegou!</b>"), (58, "só delivery"), (60, "todo dia"),
       (62, "a partir das 18h"), (66, "menos terça"), (68, "pede pelo link!")]
legs = []
for k, (i, txt) in enumerate(LEG):
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

# etapas do rastreio: (rótulo curto, frase de status, palavra que acende)
ICON = {
    "ok": '<path d="M5 12.5l4.2 4.2L19 7"/>',
    "fogo": '<path d="M12 3c.6 3.4 4.6 5.2 4.6 9.6A4.6 4.6 0 0 1 7.4 12.6c0-2.2 1.2-3.4 2.1-4.6.3 1.4 1 2.3 2 2.8C11.2 8.2 11.4 5.6 12 3z"/>',
    "burger": '<path d="M4.5 10.5a7.5 5 0 0 1 15 0z"/><path d="M4 13.5h16"/><path d="M5 16.5h14a1.5 1.5 0 0 1-1.5 2h-11A1.5 1.5 0 0 1 5 16.5z"/>',
    "moto": '<circle cx="6.5" cy="16.5" r="2.5"/><circle cx="17.5" cy="16.5" r="2.5"/><path d="M9 16.5h5.5l2-5h-4"/><path d="M4 11.5h5l1.5 2.5"/><path d="M15 7h2.5l1.5 4.5"/>',
    "casa": '<path d="M4 11l8-6.5 8 6.5"/><path d="M6 10v9h12v-9"/><path d="M10 19v-5h4v5"/>',
}
ETAPAS = [("ok", "Confirmado", "Pedido confirmado", 13), ("fogo", "Na grelha", "Seu burger está na grelha", 22),
          ("burger", "Montando", "Montando seu pedido", 27), ("moto", "A caminho", "Saiu pra entrega", 51),
          ("casa", "Entregue", "Pedido entregue!", 57)]
T_ETAPA = [w(e[3]) - 0.05 for e in ETAPAS]
CARD_IN = 0.15
IG = w(68)

passos = "".join(
    f'<div class="passo" id="p{k}"><div class="bola"><svg viewBox="0 0 24 24" width="52" height="52" fill="none" stroke="currentColor" '
    f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</svg></div><div class="rot">{rot}</div></div>'
    for k, (ic, rot, _, _) in enumerate(ETAPAS))
status = "".join(f'<div class="st" id="s{k}">{st}</div>' for k, (_, _, st, _) in enumerate(ETAPAS))

CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + [f'''        <div id="card">
          <div class="hd"><img src="assets/img/perfil.jpg" alt="" /><div class="nm"><div>Santo Burger</div><small>Burger + Batata Supreme · delivery</small></div><div class="ag">agora</div></div>
          <div class="trilho"><div class="linha"><i id="fill"></i></div>{passos}</div>
          <div class="sts">{status}</div>
        </div>''',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.6) 10%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 72px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.6); }
      .leg b { color: #ffcf1f; font-weight: 800; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 760px; z-index: 2;
              background: linear-gradient(180deg, rgba(0,0,0,.62) 0%, rgba(0,0,0,.38) 55%, rgba(0,0,0,0)); }
      #card { position: absolute; left: 50px; width: 980px; top: 110px; z-index: 5; box-sizing: border-box; opacity: 0; padding: 0 10px;
              text-shadow: 0 3px 14px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.6); }
      #card .hd { display: flex; align-items: center; gap: 22px; }
      #card .hd img { width: 84px; height: 84px; border-radius: 22px; background: #111; box-shadow: 0 6px 20px rgba(0,0,0,.45); }
      #card .nm { flex: 1; font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; color: #fff; line-height: 1.1; }
      #card .nm small { display: block; font-weight: 500; font-size: 28px; color: rgba(255,255,255,.85); margin-top: 4px; }
      #card .ag { font-family: "Inter", sans-serif; font-weight: 600; font-size: 28px; color: rgba(255,255,255,.8); align-self: flex-start; }
      #card .trilho { position: relative; display: flex; justify-content: space-between; margin-top: 30px; }
      #card .linha { position: absolute; left: 60px; right: 60px; top: 44px; height: 8px; border-radius: 4px; background: rgba(255,255,255,.32);
                     box-shadow: 0 2px 10px rgba(0,0,0,.35); }
      #card .linha i { display: block; height: 100%; width: 0%; border-radius: 4px; background: #ffcf1f; }
      #card .passo { position: relative; width: 150px; display: flex; flex-direction: column; align-items: center; }
      #card .bola { width: 96px; height: 96px; border-radius: 50%; background: rgba(20,20,20,.55); color: rgba(255,255,255,.75);
                    display: flex; align-items: center; justify-content: center; box-sizing: border-box; border: 3px solid rgba(255,255,255,.55);
                    box-shadow: 0 6px 20px rgba(0,0,0,.4); }
      #card .rot { font-family: "Inter", sans-serif; font-weight: 700; font-size: 27px; color: rgba(255,255,255,.75); margin-top: 12px; white-space: nowrap; }
      #card .sts { position: relative; height: 60px; margin-top: 26px; }
      #card .st { position: absolute; left: 0; right: 0; text-align: center; font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #fff; opacity: 0; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 50px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js = [f'tl.fromTo("#card", {{ y: -260, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.3)", immediateRender: false }}, {CARD_IN:.3f});']
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.88, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
for k, t in enumerate(T_ETAPA):
    js.append(f'tl.set("#p{k} .bola", {{ backgroundColor: "#ffcf1f", color: "#111111", borderColor: "#ffcf1f" }}, {t:.3f});')
    js.append(f'tl.set("#p{k} .rot", {{ color: "#ffffff" }}, {t:.3f});')
    js.append(f'tl.fromTo("#p{k} .bola", {{ scale: 0.6 }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.6)", immediateRender: false }}, {t:.3f});')
    js.append(f'tl.to("#fill", {{ width: "{25 * k}%", duration: 0.45, ease: "power2.out" }}, {t - 0.1:.3f});')
    if k:
        js.append(f'tl.to("#s{k - 1}", {{ opacity: 0, y: -16, duration: 0.15, ease: "power2.in" }}, {t - 0.05:.3f});')
    js.append(f'tl.fromTo("#s{k}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, {t + 0.08:.3f});')
js += [
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
]
JS = "\n      ".join(js)

SFX = [("pop.mp3", CARD_IN, 0.22), ("click-soft.mp3", IG, 0.24)]
SFX += [("ping.mp3" if k < 4 else "notification.mp3", t, 0.22 if k < 4 else 0.34) for k, t in enumerate(T_ETAPA)]
aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(SFX):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.9" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: normal; }}\n      ' for n, a, wt in [
    ("Inter", "Inter-Medium.ttf", 500), ("Inter", "Inter-SemiBold.ttf", 600), ("Inter", "Inter-Bold.ttf", 700), ("Inter", "Inter-ExtraBold.ttf", 800)])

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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| etapas", [round(t, 2) for t in T_ETAPA])
