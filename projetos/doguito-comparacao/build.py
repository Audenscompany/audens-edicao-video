"""Doguito (Rio do Sul, SC) · concorrência refeita do zero (11/11/2026): "criador comparando" (UGC).
O Arthur não gostou de nada da tela dividida (v5-v7) e pediu tudo novo: roteiro, voz, takes, música e design.
Linguagem de criador de conteúdo: voz Malu (eleven_v3, 1 geração, sobra "Beijo!" cortada, colada em 1 passada),
cortes de ~1 s com zoom lento, legenda palavra a palavra em Inter com a palavra-chave em amarelo, e um cartão
branco de anotações (estilo bloco de notas do celular) no topo: primeiro o "dog comum" com ✗, depois a Doguito com ✓.
Enquanto a voz fala do comum, a tela mostra só a chapa desfocada e escura (nunca o produto da loja como o ruim).
Um preço (Dog Tradicional R$ 27, cardápio de 11/11/2026), fecha com o card do Instagram (bib. 01).
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "takes")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


# (take, início no take, índice da palavra do corte, zoom inicial, zoom final, filtro extra)
ESCONDE = "boxblur=22:3,eq=brightness=-0.16:saturation=0.6"
SHOTS = [
    ("IMG_3090", 13.4, 0, 1.08, 1.0, ""),       # "Fiz o teste ... lá no Taboão": a atendente mostrando o dog no prato
    ("IMG_3062", 0.2, 13, 1.0, 1.06, ESCONDE),  # "No comum vem uma salsicha ... primeira mordida": só a chapa, desfocada
    ("IMG_3066", 1.0, 25, 1.08, 1.0, ""),       # "Na Doguito vêm duas": as duas salsichas no pão
    ("IMG_3077", 0.4, 29, 1.0, 1.07, ""),       # "com vinagrete, milho, ervilha": dog montado
    ("IMG_3077", 3.4, 33, 1.12, 1.02, ""),      # "e muita batata palha": batata palha por cima
    ("IMG_6233", 1.4, 37, 1.0, 1.06, ""),       # "até a ponta do pão": dog cortado ao meio, recheio na ponta
    ("IMG_3063", 2.0, 42, 1.06, 1.0, ""),       # "E ainda tem de bacon": bacon na chapa
    ("IMG_3058", 1.0, 47, 1.0, 1.06, ""),       # "de coração": coração na chapa
    ("IMG_3095", 0.6, 50, 1.08, 1.0, ""),       # "e de alcatra, tudo na chapa": corte do dog de alcatra
    ("IMG_6229", 0.6, 55, 1.0, 1.06, ""),       # "O tradicional sai vinte e sete reais": dog prensado na tábua
    ("IMG_3352", 4.4, 62, 1.06, 1.0, ""),       # "Pede no link e tira a prova você também": cliente mordendo
]
CUTS = [w(s[2]) for s in SHOTS]
END = round(VOZ + 2.0, 2)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (take, ss, _, z0, z1, extra) in enumerate(SHOTS):
        t0 = CUTS[i]
        t1 = END if i == len(SHOTS) - 1 else CUTS[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)
        d = fr / FPS
        src = os.path.join(TAKES, take + ".mp4")
        if ss + d > dur(src):
            print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
        z = f"{min(z0, z1)}"   # 19/11/2026: sem zoom animado (o zoom por quadro andava em degraus e tremia); enquadramento fixo, o mais aberto dos dois
        vf = (f"tpad=stop_mode=clone:stop_duration=6,scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,"
              f"crop=1080:1920,setsar=1,eq=saturation=1.06:contrast=1.03" + (f",{extra}" if extra else "") + ",format=yuv420p")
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
LEG = [(0, "fiz o teste"), (3, "cachorro-quente comum"), (6, "contra o da <b>Doguito</b>"), (10, "lá no Taboão"),
       (13, "no comum vem"), (16, "uma salsicha"), (18, "e o recheio some"), (22, "na primeira mordida"),
       (25, "na Doguito vêm <b>duas</b>"), (29, "com <b>vinagrete</b>"), (31, "milho, ervilha"), (33, "e muita <b>batata palha</b>"),
       (37, "até a ponta do pão"), (42, "e ainda tem de <b>bacon</b>"), (47, "de <b>coração</b>"), (49, "e de <b>alcatra</b>"),
       (52, "tudo na chapa"), (55, "o tradicional sai"), (58, "<b>vinte e sete reais</b>"), (62, "pede no link"),
       (65, "e tira a prova você também!")]
legs = []
for k, (i, txt) in enumerate(LEG):
    fim = END if k == len(LEG) - 1 else w(LEG[k + 1][0])
    legs.append((f"l{k}", txt, max(w(i) - 0.03, 0), fim - 0.02))

X = '<svg viewBox="0 0 24 24"><path d="M7 7l10 10M17 7L7 17"/></svg>'
V = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'
# cartão de anotações: (id, texto, palavra que faz o item entrar)
COMUM = [("a0", "1 salsicha", 17), ("a1", "o recheio some", 21)]
DOG = [("b0", "2 salsichas", 28), ("b1", "vinagrete, milho e ervilha", 31), ("b2", "batata palha até a ponta", 35),
       ("b3", "de bacon, coração ou alcatra", 46)]
T_HOOK, T_COMUM, T_DOG, T_PRECO, IG = 0.1, w(13) - 0.05, w(25) - 0.05, w(55) - 0.05, w(62)

itens_c = "".join(f'<li id="{i}"><span class="mk x">{X}</span>{t}</li>' for i, t, _ in COMUM)
itens_d = "".join(f'<li id="{i}"><span class="mk v">{V}</span>{t}</li>' for i, t, _ in DOG)
CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + ['        <div id="gancho" class="nota"><div class="tt">o teste</div><div class="vs"><s>dog comum</s><span>×</span><b>Doguito</b></div></div>',
       f'        <div id="nc" class="nota"><div class="tt">dog comum</div><ul>{itens_c}</ul></div>',
       f'        <div id="nd" class="nota"><div class="tt"><img src="assets/img/logo.png" alt="" />Doguito</div><ul>{itens_d}</ul></div>',
       '        <div id="preco" class="nota"><div class="tt">dog tradicional</div><div class="vl"><small>R$</small>27</div></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/logo.png" alt="" /></div>'
       '<div><div class="bib-ig-handle">@doguitohotdogxis</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      :root { --y: #ffc61a; --r: #e0262b; --tinta: #151412; --cinza: #8b8780; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 700px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.42), rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.6) 10%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 72px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.6); }
      .leg b { color: var(--y); font-weight: 800; }
      .nota { position: absolute; left: 70px; width: 940px; top: 230px; z-index: 5; box-sizing: border-box; padding: 30px 40px 32px;
              border-radius: 34px; background: #fbfaf7; box-shadow: 0 24px 60px rgba(0,0,0,.38); opacity: 0; transform-origin: 50% 0; }
      .nota .tt { display: flex; align-items: center; gap: 16px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px;
                  letter-spacing: .08em; text-transform: uppercase; color: var(--cinza); }
      .nota .tt img { width: 56px; height: 56px; border-radius: 50%; }
      #nd .tt { color: var(--tinta); }
      .nota ul { list-style: none; margin: 18px 0 0; padding: 0; }
      .nota li { display: flex; align-items: center; gap: 20px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 54px;
                 letter-spacing: -0.015em; color: var(--tinta); padding: 10px 0; opacity: 0; }
      #nc li { color: #5c5852; }
      .mk { flex: none; width: 58px; height: 58px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; }
      .mk svg { width: 34px; height: 34px; }
      .mk svg path { fill: none; stroke-width: 3.4; stroke-linecap: round; stroke-linejoin: round; }
      .mk.x { background: #fde3e3; } .mk.x svg path { stroke: var(--r); }
      .mk.v { background: var(--y); } .mk.v svg path { stroke: var(--tinta); }
      #gancho .vs { display: flex; align-items: baseline; gap: 22px; margin-top: 12px; font-family: "Inter", sans-serif; font-weight: 800;
                    font-size: 76px; letter-spacing: -0.02em; color: var(--tinta); }
      #gancho .vs s { color: var(--cinza); text-decoration-color: var(--r); text-decoration-thickness: 7px; }
      #gancho .vs span { font-size: 54px; color: var(--cinza); }
      #gancho .vs b { position: relative; z-index: 0; }
      #gancho .vs b::after { content: ""; position: absolute; left: -6px; right: -6px; bottom: 8px; height: 26px; background: var(--y); z-index: -1; border-radius: 6px; }
      #preco { width: auto; left: 50%; transform: translateX(-50%); padding: 26px 56px 22px; text-align: center; }
      #preco .tt { justify-content: center; color: var(--tinta); }
      #preco .vl { font-family: "Inter", sans-serif; font-weight: 800; font-size: 170px; line-height: 1; letter-spacing: -0.04em; color: var(--tinta); margin-top: 6px; }
      #preco .vl small { font-size: 64px; letter-spacing: 0; margin-right: 10px; vertical-align: .95em; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1470px; display: flex; justify-content: center; z-index: 4; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.62); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #fff; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 48px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""


def entra(sel, t):
    return f'tl.fromTo("{sel}", {{ opacity: 0, y: -24, scale: .96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.6)", immediateRender: false }}, {t:.3f});'


def sai(sel, t):
    return f'tl.to("{sel}", {{ opacity: 0, y: -18, duration: 0.16, ease: "power2.in" }}, {t - 0.16:.3f});'


js = []
for a, _, t0, t1 in legs:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, scale: 0.88, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.2)", immediateRender: false }}, {t0:.3f});')
    js.append(f'tl.set("#{a}", {{ opacity: 0 }}, {t1:.3f});')
js += [entra("#gancho", T_HOOK), sai("#gancho", T_COMUM), entra("#nc", T_COMUM), sai("#nc", T_DOG), entra("#nd", T_DOG), sai("#nd", T_PRECO)]
SFX = [("pop.mp3", T_HOOK, 0.22), ("whoosh-short.mp3", T_COMUM - 0.1, 0.14), ("whoosh-short.mp3", T_DOG - 0.1, 0.14)]
for i, _, k in COMUM + DOG:
    t = w(k) - 0.04
    js.append(f'tl.fromTo("#{i}", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out", immediateRender: false }}, {t:.3f});')
    js.append(f'tl.fromTo("#{i} .mk", {{ scale: 0.4 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }}, {t + 0.06:.3f});')
    SFX.append(("click-soft.mp3", t + 0.06, 0.24))
js += [f'tl.fromTo("#preco", {{ opacity: 0, scale: 1.25, xPercent: -50 }}, {{ opacity: 1, scale: 1, xPercent: -50, duration: 0.3, ease: "power4.out", immediateRender: false }}, {w(58) - 0.05:.3f});',
       f'tl.to("#preco", {{ opacity: 0, duration: 0.15 }}, {IG - 0.15:.3f});',
       f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {IG:.3f});',
       f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG:.3f});']
SFX += [("impact-bass-1.mp3", w(58) - 0.05, 0.2), ("click-soft.mp3", IG, 0.26)]
JS = "\n      ".join(js)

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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cortes", [round(c, 2) for c in CUTS])
