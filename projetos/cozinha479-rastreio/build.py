"""Cozinha 479 | Xis Artesanal (Tramandaí, RS): anúncio de fim de semana, sem a promoção. Estilo 17 "Rastreio do pedido"
(modelo dans-rastreio v6): POV de quem pede, o rastreio no topo acende uma etapa por vez (Confirmado, Na chapa, Montando,
A caminho, Entregue) enquanto o vídeo mostra aquela etapa. Elementos direto sobre o vídeo (sem fundo), cor do logo (#e2652c).
Sem preço, fecha com dias e horário + card do Instagram (bib. 01). Voz ElevenLabs Malu (fhtZMBwha5du5OxuvexO), eleven_v3,
1 geração com sobra "[pause] Beijo!" cortada, colada (comum/colar_junto.py). Takes em ../cozinha479/takes, sem zoom.
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "cozinha479", "takes")
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def w(i):
    return W[i]["s"]


def t(palavra, n=1):
    """Índice da n-ésima ocorrência da palavra (sem pontuação) na narração."""
    k = 0
    for i, x in enumerate(W):
        if x["w"].strip(".,!?:").lower() == palavra.lower():
            k += 1
            if k == n:
                return i
    raise KeyError(palavra)


# (take, início no take, índice da palavra do corte). Take como foi gravado: sem zoom.
SHOTS = [
    ("T25", 2.0, 0),                  # "Sábado em casa? Olha o que acontece": xis frango em pé
    ("T24", 0.5, t("quando")),        # "quando você pede na Cozinha 479": xis com o pão marcado da chapa
    ("T22", 0.3, t("pedido")),        # "Pedido confirmado": a chapa com o ovo
    ("T23", 0.4, t("recheio")),       # "e o recheio já vai direto pra chapa": iscas na chapa
    ("T22", 4.0, t("junto")),         # "junto com o ovo": ovo na chapa
    ("T24", 3.4, t("pão")),           # "Pão doce tostado": pão com a marca da chapa
    ("T25", 0.3, t("alface")),        # "alface, maionese caseira": alface e iscas
    ("T25", 5.0, t("fecha")),         # "e fecha o xis": o xis fechado
    ("T00", 76.0, t("embala")),       # "Embala bem quentinho": o xis embrulhado saindo da sacola
    ("T00", 0.6, t("sai")),           # "e sai pra entrega": a sacola fechada na mesa
    ("T00", 8.0, t("quando", 2)),     # "Quando você vê, chegou!": abre a sacola "VOCÊ PEDIU, CHEGOU!"
    ("T00", 84.0, t("abre")),         # "Abre o papel": desembrulha no prato
    ("T00", 111.4, t("recheado")),    # "e é xis gaúcho recheado até a borda": o xis aberto pra câmera
    ("T11", 61.0, t("todo")),         # "Todo dia, das onze às três...": o dono com o xis na mão
    ("T10", 18.0, t("pede", 2)),         # "Pede pelo link!": o dono comendo + card do Instagram
]
CUTS = [w(s[2]) for s in SHOTS]
END = round(VOZ + 2.0, 2)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (take, ss, _) in enumerate(SHOTS):
        t0 = CUTS[i]
        t1 = END if i == len(SHOTS) - 1 else CUTS[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)
        d = fr / FPS
        src = os.path.join(TAKES, take + ".mp4")
        if ss + d > dur(src):
            print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
        vf = "tpad=stop_mode=clone:stop_duration=6,fps=30,setsar=1,format=yuv420p"   # take como foi gravado: sem zoom, sem filtro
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

# legenda: (palavra de entrada, texto). Fica até a próxima entrada; None esconde.
LEG = [(0, "sábado em casa?"), (t("olha"), "olha o que acontece"), (t("quando"), "quando você pede"), (t("na"), "na <b>Cozinha 479</b>"),
       (t("pedido"), "pedido confirmado"), (t("recheio"), "o recheio vai direto"), (t("pra"), "pra <b>chapa</b>"), (t("junto"), "junto com o ovo"),
       (t("pão"), "pão doce tostado"), (t("alface"), "alface, maionese caseira"), (t("fecha"), "e fecha o xis"),
       (t("embala"), "embala bem quentinho"), (t("sai"), "e sai pra entrega"), (t("quando", 2), "quando você vê..."), (t("chegou"), "<b>chegou!</b>"),
       (t("abre"), "abre o papel"), (t("xis", 2), "xis gaúcho"), (t("recheado"), "recheado até a <b>borda</b>"),
       (t("todo"), None), (t("pede", 2), "pede pelo link!")]
legs = []
for k, (i, txt) in enumerate(LEG):
    if txt is None:
        continue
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
ETAPAS = [("ok", "Confirmado", "Pedido confirmado", t("pedido")), ("fogo", "Na chapa", "Seu xis está na chapa", t("chapa")),
          ("burger", "Montando", "Montando seu xis", t("pão")), ("moto", "A caminho", "Saiu pra entrega", t("sai")),
          ("casa", "Entregue", "Pedido entregue!", t("chegou"))]
T_ETAPA = [w(e[3]) - 0.05 for e in ETAPAS]
CARD_IN = 0.15
IG = w(t("pede", 2))
HORA = w(t("todo"))
ONZE = w(t("onze"))

passos = "".join(
    f'<div class="passo" id="p{k}"><div class="bola"><svg viewBox="0 0 24 24" width="52" height="52" fill="none" stroke="currentColor" '
    f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</svg></div><div class="rot">{rot}</div></div>'
    for k, (ic, rot, _, _) in enumerate(ETAPAS))
status = "".join(f'<div class="st" id="s{k}">{st}</div>' for k, (_, _, st, _) in enumerate(ETAPAS))

CORPO = "\n".join(
    [f'        <div class="leg" id="{a}"><span>{t}</span></div>' for a, t, _, _ in legs]
    + [f'''        <div id="card">
          <div class="hd"><img src="assets/img/perfil.jpg" alt="" /><div class="nm"><div>Cozinha 479</div><small>Xis Artesanal · delivery</small></div><div class="ag">agora</div></div>
          <div class="trilho"><div class="linha"><i id="fill"></i></div>{passos}</div>
          <div class="sts">{status}</div>
        </div>''',
       '        <div id="hora"><div class="d">todo dia</div><div class="h">11H ÀS 15H · 18H ÀS 23H59</div></div>',
       '        <div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
       '<div><div class="bib-ig-handle">@cozinha479xisartesanais</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'])

CSS = """
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.6) 10%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 0; right: 0; top: 1250px; display: flex; justify-content: center; z-index: 4; opacity: 0; }
      .leg span { font-family: "Inter", sans-serif; font-weight: 800; font-size: 72px; color: #fff; letter-spacing: -0.015em; white-space: nowrap;
                  text-shadow: 0 4px 18px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.6); }
      .leg b { color: #ff9a5c; font-weight: 800; }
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
      #card .linha i { display: block; height: 100%; width: 0%; border-radius: 4px; background: #e2652c; }
      #card .passo { position: relative; width: 150px; display: flex; flex-direction: column; align-items: center; }
      #card .bola { width: 96px; height: 96px; border-radius: 50%; background: rgba(20,20,20,.55); color: rgba(255,255,255,.75);
                    display: flex; align-items: center; justify-content: center; box-sizing: border-box; border: 3px solid rgba(255,255,255,.55);
                    box-shadow: 0 6px 20px rgba(0,0,0,.4); }
      #card .rot { font-family: "Inter", sans-serif; font-weight: 700; font-size: 27px; color: rgba(255,255,255,.75); margin-top: 12px; white-space: nowrap; }
      #card .sts { position: relative; height: 60px; margin-top: 26px; }
      #card .st { position: absolute; left: 0; right: 0; text-align: center; font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #fff; opacity: 0; }
      #hora { position: absolute; left: 0; right: 0; top: 1180px; text-align: center; z-index: 4; text-shadow: 0 4px 18px rgba(0,0,0,.75); }
      #hora .d { font-family: "Instrument Serif", serif; font-style: italic; font-size: 110px; line-height: 1; color: #f6e7c8; opacity: 0; }
      #hora .h { font-family: "Inter", sans-serif; font-weight: 800; font-size: 56px; color: #fff; letter-spacing: 0.02em; margin-top: 10px; opacity: 0; }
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
    js.append(f'tl.set("#p{k} .bola", {{ backgroundColor: "#e2652c", color: "#111111", borderColor: "#e2652c" }}, {t:.3f});')
    js.append(f'tl.set("#p{k} .rot", {{ color: "#ffffff" }}, {t:.3f});')
    js.append(f'tl.fromTo("#p{k} .bola", {{ scale: 0.6 }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.6)", immediateRender: false }}, {t:.3f});')
    js.append(f'tl.to("#fill", {{ width: "{25 * k}%", duration: 0.45, ease: "power2.out" }}, {t - 0.1:.3f});')
    if k:
        js.append(f'tl.to("#s{k - 1}", {{ opacity: 0, y: -16, duration: 0.15, ease: "power2.in" }}, {t - 0.05:.3f});')
    js.append(f'tl.fromTo("#s{k}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, {t + 0.08:.3f});')
js += [
    f'tl.fromTo("#hora .d", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {HORA - 0.04:.3f});',
    f'tl.fromTo("#hora .h", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {ONZE - 0.04:.3f});',
    f'tl.to("#hora", {{ opacity: 0, y: -16, duration: 0.16, ease: "power2.in" }}, {IG - 0.16:.3f});',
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
FONTES += '@font-face { font-family: "Instrument Serif"; src: url("assets/fonts/InstrumentSerif-Italic.ttf"); font-weight: 400; font-style: italic; }\n      '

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
