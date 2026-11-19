"""Artesanato da Pizza (BH), peça 3: estilo novo "Convite" (candidato ao nº 19). Confraternização de fim de ano no salão.
Um convite de papel creme com borda dourada abre a peça ("Local: ?" → "Artesanato da Pizza"), sai para o salão e a comida
aparecerem com legendas em serifa itálica, e volta no fim sendo preenchido no tempo da voz: a ocasião troca
(aniversário → formatura → confraternização), Reservas (WhatsApp da Karla) e Quando (quarta a domingo, a partir das 18h).
O número de reserva é o argumento da peça (como o preço numa oferta); sem preço.
v2 (19/11/2026, pedido da cliente): voz trocada para a Malu (fhtZMBwha5du5OxuvexO, a mesma do editorial; a Mariana soou "muito IA"),
eleven_v3 sem tag, 1 geração com guarda "[pause] Beijo!" cortada, colada em 1 passada. Legendas viraram etiquetas de papel (sem a faixa
escura que sujava a imagem), presas aos cortes; limpeza leve + nitidez nos takes e zoom menor (mais qualidade no 1080p).
Takes em ../artesanato/takes (mezz.sh, HLG com libplacebo, cor original). Uso: python build.py [base]"""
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
END = round(VOZ + 2.4, 2)


def w(i):
    return W[i]["s"]


# (take, início no take, entra em, zoom inicial, zoom final)
SHOTS = [
    ("SF3", 0, 0.0, 1.0, 1.04),        # gancho + convite: pizza no salão com as luzes
    ("S2", 0.3, w(16), 1.0, 1.03),     # "salão novo, amplo": parede "Tudo aqui foi um sonho..."
    ("S1", 0.8, w(20), 1.03, 1.0),     # "aconchegante pra reunir": mesa xadrez com flores
    ("S3", 0.5, w(23), 1.0, 1.03),     # "a turma do trabalho, a família e os amigos": mural de fotos de clientes
    ("S4", 0.4, w(32), 1.03, 1.0),     # "Mesa posta, pizza artesanal": azeites e vinhos no aparador
    ("F3", 0.3, w(34) if w(34) - w(32) >= 1.0 else w(36), 1.0, 1.03),     # "saindo do forno": pizza saindo dourada
    ("V1", 3.6, w(39), 1.03, 1.0),     # "vinho pra brindar"
    ("P1", 1.4, w(43), 1.0, 1.03),     # "pizza doce de brigadeiro": morango sobre o brigadeiro
    ("P2", 9.4, w(47), 1.03, 1.0),     # "com morango pra fechar a noite": pizza doce pronta
    ("S2", 4.6, w(53), 1.0, 1.04),     # convite volta: árvore florida do salão
    ("SF2", 0, w(67), 1.0, 1.04),      # "A gente abre de quarta a domingo" + card do Instagram: pizza de milho e bacon no salão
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

# ---- tempos ----
A_IN, LOCAL_IN, A_OUT = 0.12, w(12), w(16) - 0.25          # convite do gancho
C_IN = w(53) - 0.2                                           # convite volta
OCAS = [("o1", "Aniversário", w(53)), ("o2", "Formatura", w(54)), ("o3", "Confraternização", w(56))]
RES_IN, QUANDO_IN = w(59), w(71)
IG_IN = w(79) + 0.35
# legendas do miolo: (id, texto, entra, sai)
CUT = [s[2] for s in SHOTS]
# uma etiqueta por plano, dizendo o que o plano mostra: (id, texto, entra, sai)
LEG = [("l1", "salão novo, amplo", CUT[1], CUT[2]), ("l2", "e aconchegante", CUT[2], CUT[3]),
       ("l3", "pra turma do trabalho", CUT[3], w(27)), ("l4", "a família e os amigos", w(27), CUT[4]),
       ("l5", "mesa posta", CUT[4], CUT[5]), ("l6", "pizza saindo do forno", CUT[5], CUT[6]),
       ("l7", "vinho pra brindar", CUT[6], CUT[7]), ("l8", "pizza doce de brigadeiro", CUT[7], CUT[8]),
       ("l9", "com morango", CUT[8], C_IN)]

WHATS = ('<svg width="40" height="40" viewBox="0 0 24 24"><path fill="#25d366" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/>'
         '<path fill="#fff" d="M8.6 7.3c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.4.6-.3.4c-.1.1-.2.3 0 .6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.8.9c.3.1.4.2.5.3.1.2.1.8-.2 1.5-.3.7-1.6 1.4-2.2 1.4-.6.1-1.2.3-4-.8-3.3-1.4-5.4-4.8-5.6-5-.2-.2-1.3-1.8-1.3-3.4 0-1.6.8-2.4 1.1-2.7z"/></svg>')

CARD_A = f"""      <div class="card" id="cardA"><div class="frame"></div>
        <div class="lab">— convite —</div>
        <div class="tit">Confraternização</div><div class="sub">de fim de ano</div>
        <div class="rule"></div>
        <div class="row"><span class="k">Local</span><span class="v"><span class="q">?</span><span class="fill" id="localA">Artesanato da Pizza</span></span></div>
      </div>"""
CARD_C = f"""      <div class="card" id="cardC"><div class="frame"></div>
        <div class="lab">— convite —</div>
        <div class="titbox">{''.join(f'<div class="tit oc" id="{a}">{t}</div>' for a, t, _ in OCAS)}</div><div class="sub">no salão novo</div>
        <div class="rule"></div>
        <div class="row"><span class="k">Local</span><span class="v">Artesanato da Pizza · Alípio de Melo</span></div>
        <div class="row"><span class="k">Quando</span><span class="v"><span class="fill" id="quando">quarta a domingo, a partir das 18h</span></span></div>
        <div class="row"><span class="k">Reservas</span><span class="v"><span class="fill" id="reserva">{WHATS}(31) 99797-0005 · Karla</span></span></div>
      </div>"""

js = [
    # convite do gancho: sobe girando de leve e assenta
    f'tl.fromTo("#scrimA", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {A_IN:.3f});',
    f'tl.fromTo("#cardA", {{ y: 900, rotation: -7, opacity: 1 }}, {{ y: 0, rotation: -2, duration: 0.75, ease: "expo.out", immediateRender: false }}, {A_IN:.3f});',
    f'tl.fromTo("#cardA .q", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }}, {w(8):.3f});',
    f'tl.to("#cardA .q", {{ opacity: 0, duration: 0.1 }}, {LOCAL_IN - 0.05:.3f});',
    f'tl.fromTo("#localA", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.55, ease: "power2.out", immediateRender: false }}, {LOCAL_IN:.3f});',
    f'tl.to("#cardA", {{ y: -1300, rotation: 4, duration: 0.45, ease: "power3.in" }}, {A_OUT - 0.2:.3f});',
    f'tl.to("#scrimA", {{ opacity: 0, duration: 0.3 }}, {A_OUT:.3f});',
    # convite volta
    f'tl.fromTo("#scrimC", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {C_IN:.3f});',
    f'tl.fromTo("#cardC", {{ y: 1000, rotation: 6, opacity: 1 }}, {{ y: 0, rotation: 1.5, duration: 0.7, ease: "expo.out", immediateRender: false }}, {C_IN:.3f});',
]
for k, (a, _, t) in enumerate(OCAS):
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, y: 40, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }}, {t:.3f});')
    if k < len(OCAS) - 1:
        js.append(f'tl.to("#{a}", {{ opacity: 0, y: -40, filter: "blur(10px)", duration: 0.18, ease: "power2.in" }}, {OCAS[k + 1][2] - 0.12:.3f});')
js += [
    f'tl.fromTo("#reserva", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.7, ease: "power2.out", immediateRender: false }}, {RES_IN:.3f});',
    f'tl.fromTo("#quando", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.8, ease: "power2.out", immediateRender: false }}, {QUANDO_IN:.3f});',
    f'tl.to("#cardC", {{ y: -150, scale: 0.92, duration: 0.6, ease: "power3.inOut" }}, {IG_IN - 0.35:.3f});',
    f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
    f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {IG_IN:.3f});',
]
for a, _, t0, t1 in LEG:
    js.append(f'tl.fromTo("#{a}", {{ opacity: 0, y: 40, rotation: -4 }}, {{ opacity: 1, y: 0, rotation: -1.5, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, {t0 + 0.04:.3f});')
    js.append(f'tl.to("#{a}", {{ opacity: 0, y: -20, duration: 0.12, ease: "power2.in" }}, {t1 - 0.12:.3f});')

SFX = [("whoosh-short.mp3", A_IN, 0.22), ("pop.mp3", w(8), 0.2), ("typing.mp3", LOCAL_IN, 0.18), ("whoosh-short.mp3", A_OUT - 0.2, 0.18),
       ("whoosh-short.mp3", C_IN, 0.22)] + [("click-soft.mp3", t, 0.22) for _, _, t in OCAS] + [
       ("typing.mp3", RES_IN, 0.18), ("typing.mp3", QUANDO_IN, 0.18), ("click-soft.mp3", IG_IN + 0.05, 0.3)]
audios = [f'      <audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for k, (arq, t, vol) in enumerate(SFX):
    audios.append(f'      <audio id="sx{k}" class="clip" src="assets/audio/sfx/{arq}" data-start="{t:.3f}" data-duration="0.37" data-track-index="{11 + k}" data-volume="{vol}"></audio>')

fontes = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {s}; }}\n      ' for n, a, wt, s in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-SemiBold.ttf", 600, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"),
    ("Playfair Black", "PlayfairDisplay-Black.ttf", 900, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])
legs = "\n".join(f'      <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in LEG)

doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      {fontes}
      :root {{ --paper: #f8f1e2; --ink: #2a1a12; --gold: #b8913f; --red: #c8302b; --cream: #f6ead2; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #120d0a; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #120d0a; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .scrim {{ position: absolute; inset: 0; z-index: 5; opacity: 0; background: radial-gradient(ellipse at 50% 45%, rgba(10,7,5,.35), rgba(10,7,5,.78)); }}
      .card {{ position: absolute; left: 100px; width: 880px; top: 470px; z-index: 10; padding: 70px 70px 64px; opacity: 0;
              background: radial-gradient(ellipse at 30% 20%, #fffaf0 0%, var(--paper) 55%, #efe4cc 100%);
              border-radius: 10px; box-shadow: 0 40px 90px rgba(0,0,0,.55), 0 6px 18px rgba(0,0,0,.3); text-align: center; }}
      #cardC {{ top: 300px; }}
      .frame {{ position: absolute; inset: 22px; border: 2px solid var(--gold); border-radius: 4px; pointer-events: none; }}
      .frame::after {{ content: ""; position: absolute; inset: 8px; border: 1px solid rgba(184,145,63,.55); border-radius: 2px; }}
      .lab {{ font-family: "Inter", sans-serif; font-weight: 600; font-size: 30px; letter-spacing: 0.34em; text-transform: uppercase; color: var(--red); }}
      .tit {{ font-family: "Playfair Black", serif; font-weight: 900; font-size: 90px; line-height: 1; letter-spacing: -0.02em; color: var(--ink);
             margin-top: 26px; white-space: nowrap; }}
      .titbox {{ position: relative; height: 100px; margin-top: 26px; }}
      .titbox .tit {{ position: absolute; left: 0; right: 0; top: 0; margin: 0; opacity: 0; }}
      #o3 {{ font-size: 90px; }}
      .sub {{ font-family: "Instrument Serif", serif; font-style: italic; font-size: 76px; line-height: 1; color: #8f6d2a; margin-top: 4px; }}
      .rule {{ width: 120px; height: 2px; background: var(--gold); margin: 34px auto 18px; }}
      .row {{ text-align: left; padding: 16px 0 10px; border-bottom: 2px dotted rgba(184,145,63,.7); }}
      .k {{ display: block; font-family: "Inter", sans-serif; font-weight: 600; font-size: 24px; margin-bottom: 4px; letter-spacing: 0.22em; text-transform: uppercase; color: #7a6348; }}
      .v {{ position: relative; display: block; min-height: 58px; font-family: "Instrument Serif", serif; font-style: italic; font-size: 50px; line-height: 1.1; color: var(--ink); }}
      .v svg {{ vertical-align: -6px; margin-right: 12px; }}
      .q {{ position: absolute; left: 0; top: -6px; font-family: "Playfair Black", serif; font-style: normal; font-size: 64px; color: var(--red); opacity: 0; }}
      .fill {{ display: inline-block; white-space: nowrap; clip-path: inset(0 100% 0 0); }}
      .leg {{ position: absolute; left: 0; right: 0; top: 1330px; z-index: 8; opacity: 0; display: flex; justify-content: center; }}
      .leg span {{ position: relative; padding: 16px 40px 18px; border-radius: 6px; font-family: "Instrument Serif", serif; font-style: italic;
                  font-size: 70px; line-height: 1; color: var(--ink); white-space: nowrap;
                  background: radial-gradient(ellipse at 30% 20%, #fffaf0 0%, var(--paper) 60%, #efe4cc 100%);
                  box-shadow: 0 14px 34px rgba(0,0,0,.4), 0 2px 6px rgba(0,0,0,.25); }}
      .leg span::after {{ content: ""; position: absolute; inset: 7px; border: 1.5px solid rgba(184,145,63,.8); border-radius: 3px; }}
      .bib-ig-row {{ position: absolute; left: 0; width: 1080px; top: 1500px; display: flex; justify-content: center; z-index: 12; }}
      .bib-ig {{ display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.7); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }}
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
      <div class="scrim" id="scrimA"></div>
      <div class="scrim" id="scrimC"></div>
{legs}
{CARD_A}
{CARD_C}
      <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div><div><div class="bib-ig-handle">@artesanatodapizza</div><div class="bib-ig-sub">reservas só pelo WhatsApp</div></div></div></div>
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
print("index.html | duração", END, "| cortes", [round(c, 2) for c in CUTS])
