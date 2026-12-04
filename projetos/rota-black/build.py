"""Rota da Pizza (Luís Eduardo Magalhães, BA): Black Friday SÓ HOJE (27/11/2026), 10% de desconto + frete grátis, no estilo 19
"Anúncio de evento" (referência: Black da Tia Penha; modelo cozinha479-evento). Cenas de cartaz no tempo da voz:
SE LIGA → BLACK FRIDAY → cartão da data → contador 0-10% + carimbo FRETE GRÁTIS → polaroides M/G/GG sobre fundo com letreiro
→ detalhes (feita na hora, borda recheada, saindo do forno) → "você ouviu" → passos no visor → "ESSA BLACK VAI SER DE PIZZA"
→ fecho com a oferta e o card do Instagram. A oferta (10% + frete) ocupa o lugar do valor: nenhum preço em reais.
Cor do logo: vermelho + preto. Voz ElevenLabs Lucas (7lu3ze7orhWaNeSPowWx), eleven_v3, [excited], "Feita na hora" emendado.
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import unicodedata
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TK = {
    **{n: os.path.join(HERE, "..", "rota-pizza", "takes", n + ".mp4") for n in ("RD1", "RD2", "RD3", "RD4")},
    **{n: os.path.join(HERE, "takes", n + ".mp4") for n in ("BORDA", "MONTA", "FORNO")},
}
FPS = 30
with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as f:
    VOZ = f.getnframes() / f.getframerate()
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def _n(s):
    return unicodedata.normalize("NFD", s.lower().strip(" .,:;!?")).encode("ascii", "ignore").decode()


def idx(palavra, depois=-1):
    """Índice da primeira ocorrência de `palavra` depois do índice `depois`."""
    alvo = _n(palavra)
    return next(i for i in range(depois + 1, len(W)) if _n(W[i]["w"]) == alvo)


def s(palavra, depois=-1):
    return W[idx(palavra, depois)]["s"]


FIM_FALA = W[-1]["e"]
END = round(FIM_FALA + 2.8, 2)
I_OUVIU = idx("ouviu")

T = {
    "seliga": 0.0, "rota": s("a"), "hoje": s("e", idx("friday")), "card": s("a", idx("hoje")),
    "dez": s("dez"), "frete": s("frete"), "escolhe": s("escolhe"), "media": s("media"), "grande": s("grande"),
    "gigante": s("a", idx("ou")), "feita": s("feita"), "com": s("com"), "saindo": s("e", idx("recheada")),
    "isso": s("e", idx("forno")), "ouviu": W[I_OUVIU]["s"], "dez2": s("dez", I_OUVIU), "frete2": s("frete", I_OUVIU),
    "pra": s("pra"), "escolher": s("escolher"), "pedir": s("pedir"), "chama": s("chama"),
    "porque": s("porque"), "pizza": W[-1]["s"], "fim": FIM_FALA + 0.25,
}

# base: (tipo, fonte, início no take, instante) — "escuro" = fundo desenhado no HTML
BASE = [
    ("v", "RD4", 11.0, T["seliga"]),     # SE LIGA: queijo puxando da fatia
    ("v", "RD3", 0.3, T["rota"]),        # BLACK FRIDAY: câmera passeia na pizza na tábua
    ("v", "RD1", 0.5, T["card"]),        # cartão da data: pizza no forno de chama azul
    ("v", "RD2", 3.0, T["dez"]),         # contador 10% + FRETE GRÁTIS: forno mais perto
    ("escuro", None, 0, T["escolhe"]),   # polaroides M / G / GG
    ("v", "MONTA", 85.0, T["feita"]),    # FEITA NA HORA: calabresa sendo posta
    ("v", "BORDA", 9.0, T["com"]),       # BORDA RECHEADA: cheddar na borda
    ("v", "FORNO", 11.6, T["saindo"]),   # SAINDO DO FORNO
    ("escuro", None, 0, T["isso"]),      # você ouviu: 10% OFF + frete grátis
    ("v", "MONTA", 10.0, T["pra"]),      # passos no visor: molho sendo espalhado
    ("v", "RD4", 4.4, T["porque"]),      # ESSA BLACK VAI SER DE PIZZA: pizza inteira na tábua
    ("v", "RD3", 8.0, T["fim"]),         # fecho + card
]
CUTS = [b[3] for b in BASE]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (tipo, fonte, ss, t0) in enumerate(BASE):
        t1 = END if i == len(BASE) - 1 else BASE[i + 1][3]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if tipo == "escuro":
            entrada, vf = ["-f", "lavfi", "-i", f"color=c=0x0b0505:s=1080x1920:r={FPS}"], "format=yuv420p"
        else:
            src = TK[fonte]
            if ss + fr / FPS > dur(src):
                print(f"AVISO: {fonte} passa do fim ({ss + fr / FPS:.2f}>{dur(src):.2f}), congela")
            entrada = ["-ss", f"{ss:.3f}", "-i", src]
            vf = "fps=30,tpad=stop_mode=clone:stop_duration=6,setsar=1,format=yuv420p"   # take como foi gravado
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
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

LETREIRO = " · ".join(["BLACK FRIDAY", "ROTA DA PIZZA", "10% OFF", "FRETE GRÁTIS"] * 3)
TICK = "&#10003;"
CHECK = f'<b class="ck">{TICK}</b>'
POL = [("M", "Pizza <em>Média</em>", "pizza média · 6 fatias", "6", ["até 2 sabores", "frete grátis hoje"]),
       ("G", "Pizza <em>Grande</em>", "pizza grande · 8 fatias", "8", ["até 2 sabores", "frete grátis hoje"]),
       ("GG", "Pizza <em>Gigante</em>", "pizza gigante · 12 fatias", "12", ["até 3 sabores", "frete grátis hoje"])]

H = []
H.append(f'<div id="fundo"><div class="let" id="letA"><span>{LETREIRO}</span><span>{LETREIRO}</span></div>'
         f'<div class="let" id="letB"><span>{LETREIRO}</span><span>{LETREIRO}</span></div></div>')
H.append('<div id="somT"></div><div id="somB"></div>')
H.append('<div class="cab" id="cA"><div class="rot">LUÍS EDUARDO MAGALHÃES · BA</div><div class="big">SE LIGA,</div></div>')
H.append('<div class="cab" id="cB"><div class="rot">ROTA DA PIZZA · LUÍS EDUARDO</div><div class="big">BLACK <em>FRIDAY</em></div>'
         '<div class="ser" id="cBs">e é só hoje</div></div>')
H.append('<div id="card"><div class="rot">HOJE · SEXTA</div><div class="num">27</div><div class="mes">NOVEMBRO</div>'
         '<div class="pil">a partir das 18h</div></div>')
H.append('<div class="cab" id="cnt"><div class="rot">SÓ HOJE</div><div class="num"><span id="cn">0</span>%</div><div class="mes">DE DESCONTO</div></div>')
H.append('<div id="carimbo">+ FRETE GRÁTIS</div>')
for k, (nome, tit, leg, fat, chips) in enumerate(POL):
    chs = "".join(f'<span class="chip" id="ch{k}{j}">{CHECK}{c}</span>' for j, c in enumerate(chips))
    H.append(f'<div class="pol" id="p{k}"><div class="foto"><img src="assets/img/pol_{nome}.jpg" alt="" /><div class="leg">{leg}</div>'
             f'<div class="selo">{fat}<small>FATIAS</small></div></div><div class="nome">{tit}</div><div class="chips">{chs}</div></div>')
H.append('<div class="rot top" id="polrot">ESCOLHE A SUA</div>')
for k, (r, b) in enumerate([("FEITA", "NA <em>HORA</em>"), ("COM BORDA", "<em>RECHEADA</em>"), ("SAINDO DO", "<em>FORNO</em>")]):
    H.append(f'<div class="cab" id="d{k}"><div class="rot">{r}</div><div class="big">{b}</div></div>')
H.append('<div id="ouv"><div class="mini">' + "".join(f'<img id="m{k}" src="assets/img/pol_{n}.jpg" alt="" />' for k, (n, *_) in enumerate(POL))
         + '</div><div class="ser">só hoje</div><div class="val">10% OFF</div><div class="ser" id="ouvf">+ frete grátis</div>'
         '<div id="stk">VOCÊ OUVIU!</div></div>')
H.append('<div class="faixa" id="fx1">SÓ HOJE · 27/11 · A PARTIR DAS 18H</div>')
H.append('<div id="visor"><i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i><i class="foco"></i>'
         '<div class="hud"><b></b>FOTO · 1/125 · ISO 400</div></div>')
H.append('<div class="cab" id="pas"><div class="rot">PRA GARANTIR A SUA</div><div class="passos">'
         + "".join(f'<div class="ps" id="ps{k}"><b>{k + 1}</b>{t}</div>' for k, t in enumerate(["escolhe os sabores", "pede pelo link", "chama a galera"]))
         + '</div></div>')
H.append('<div class="cab" id="fim1"><div class="big b2">ESSA BLACK VAI SER DE</div><div class="big acc" id="piz">PIZZA</div></div>')
H.append('<div class="cab" id="fe"><div class="rot">ROTA DA PIZZA · LUÍS EDUARDO</div><div class="big">BLACK <em>FRIDAY</em></div>'
         '<div class="mono">10% OFF + FRETE GRÁTIS</div><div class="mono">SÓ HOJE · A PARTIR DAS 18H</div></div>')
H.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.png" alt="" /></div>'
         '<div><div class="bib-ig-handle">@rotadapizzalem</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
H.append('<div id="flash"></div>')
CORPO = "\n        ".join(H)

CSS = """
      :root { --acc: #ff2a1f; --cre: #f6e7c8; --esc: #0b0505; }
      #fundo { position: absolute; inset: 0; z-index: 1; opacity: 0; overflow: hidden;
               background: radial-gradient(120% 70% at 50% 45%, #3a0d09 0%, #160606 55%, #070303 100%); }
      .let { position: absolute; left: 0; white-space: nowrap; font-family: "Anton", sans-serif; font-size: 120px; line-height: 1;
             color: rgba(255,255,255,.06); letter-spacing: 0.02em; }
      .let span { padding-right: 60px; }
      #letA { top: 40px; } #letB { bottom: 40px; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 820px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.66), rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.6) 8%, rgba(0,0,0,0)); }
      .cab { position: absolute; left: 0; right: 0; top: 200px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; text-align: center; }
      .rot { font-family: "IBM Plex Mono", monospace; font-weight: 600; font-size: 30px; letter-spacing: 0.42em; color: rgba(255,255,255,.88);
             text-shadow: 0 2px 10px rgba(0,0,0,.6); white-space: nowrap; margin-bottom: 14px; }
      .big { font-family: "Anton", sans-serif; font-size: 170px; line-height: 0.98; color: #fff; text-shadow: 0 8px 34px rgba(0,0,0,.6); white-space: nowrap; }
      .big em, .nome em, #fe em { font-style: normal; color: var(--acc); }
      #cB .big, #fe .big { font-size: 160px; }
      .big.b2 { font-size: 100px; }
      .big.acc { font-size: 270px; color: var(--acc); }
      .ser { font-family: "Instrument Serif", serif; font-style: italic; font-size: 92px; color: var(--cre); text-shadow: 0 4px 24px rgba(0,0,0,.7); white-space: nowrap; }
      #cBs { opacity: 0; margin-top: 6px; }
      #card { position: absolute; left: 50%; top: 190px; width: 600px; margin-left: -300px; z-index: 5; opacity: 0; text-align: center;
              padding: 34px 30px 40px; border-radius: 34px; background: rgba(11,5,5,.88); border: 2px solid rgba(255,42,31,.6);
              box-shadow: 0 24px 70px rgba(0,0,0,.5); }
      #card .rot { margin-bottom: 4px; }
      #card .num { font-family: "Anton", sans-serif; font-size: 230px; line-height: 1; color: #fff; white-space: nowrap; }
      #card .mes { font-family: "Anton", sans-serif; font-size: 84px; line-height: 1.05; color: var(--acc); margin-top: 2px; white-space: nowrap; }
      #card .pil { display: inline-block; margin-top: 18px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; color: #0b0505;
                   background: var(--cre); padding: 9px 26px; border-radius: 999px; }
      #cnt .num { font-family: "Anton", sans-serif; font-size: 330px; line-height: 0.95; color: #fff; text-shadow: 0 10px 40px rgba(0,0,0,.6); }
      #cnt .mes { font-family: "Anton", sans-serif; font-size: 100px; line-height: 1; color: var(--cre); text-shadow: 0 8px 30px rgba(0,0,0,.55); }
      #carimbo { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 720px; z-index: 6; opacity: 0;
                 font-family: "Anton", sans-serif; font-size: 80px; color: #fff; background: var(--acc); padding: 8px 30px 12px; border-radius: 14px;
                 box-shadow: 0 14px 40px rgba(0,0,0,.45); }
      .pol { position: absolute; left: 0; right: 0; top: 330px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; }
      .pol .foto { position: relative; width: 620px; padding: 26px 26px 0; background: #f7f3ea; border-radius: 6px; transform: rotate(-3deg);
                   box-shadow: 0 30px 70px rgba(0,0,0,.6); }
      .pol .foto img { display: block; width: 568px; height: 568px; object-fit: cover; }
      .pol .leg { font-family: "Instrument Serif", serif; font-style: italic; font-size: 44px; color: #2b2320; text-align: center; padding: 18px 0 24px; }
      .pol .selo { position: absolute; right: -54px; top: -50px; width: 170px; height: 170px; border-radius: 50%; background: var(--acc);
                   border: 6px solid #f7f3ea; display: flex; flex-direction: column; align-items: center; justify-content: center; transform: rotate(10deg);
                   font-family: "Anton", sans-serif; font-size: 72px; line-height: 0.9; color: #fff; box-shadow: 0 12px 30px rgba(0,0,0,.4); }
      .pol .selo small { font-family: "Inter", sans-serif; font-weight: 800; font-size: 18px; letter-spacing: 0.12em; margin-top: 6px; }
      .pol .nome { font-family: "Anton", sans-serif; font-size: 136px; line-height: 1; color: #fff; margin-top: 60px; white-space: nowrap; text-transform: uppercase; }
      .pol .chips { display: flex; gap: 18px; margin-top: 26px; }
      .chip { display: flex; align-items: center; gap: 10px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; color: #1a0e0c;
              background: #fff; padding: 10px 24px 10px 12px; border-radius: 999px; opacity: 0; white-space: nowrap; }
      .chip .ck { display: inline-flex; width: 40px; height: 40px; border-radius: 50%; background: var(--acc); color: #fff; font-size: 26px;
                  align-items: center; justify-content: center; }
      .rot.top { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 5; opacity: 0; }
      #ouv { position: absolute; left: 0; right: 0; top: 260px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; }
      #ouv .mini { position: relative; width: 700px; height: 330px; }
      #ouv .mini img { position: absolute; top: 20px; width: 260px; height: 260px; object-fit: cover; border: 14px solid #f7f3ea; border-bottom-width: 40px;
                       box-shadow: 0 20px 50px rgba(0,0,0,.55); }
      #m0 { left: 10px; transform: rotate(-9deg); } #m1 { left: 220px; transform: rotate(2deg); z-index: 2; } #m2 { left: 430px; transform: rotate(10deg); }
      #ouv .ser { margin-top: 40px; font-size: 100px; }
      #ouv .val { font-family: "Anton", sans-serif; font-size: 250px; line-height: 0.95; color: #fff; text-shadow: 0 12px 40px rgba(0,0,0,.5); white-space: nowrap; }
      #ouvf { margin-top: 10px !important; color: var(--cre); opacity: 0; }
      #stk { position: absolute; left: 700px; top: 300px; font-family: "Inter", sans-serif; font-weight: 900; font-size: 42px; color: #fff;
             background: var(--acc); padding: 10px 22px; border-radius: 10px; transform: rotate(-8deg); opacity: 0; box-shadow: 0 10px 30px rgba(0,0,0,.45); }
      .faixa, .mono { font-family: "IBM Plex Mono", monospace; font-weight: 600; font-size: 28px; letter-spacing: 0.22em; color: rgba(255,255,255,.78); white-space: nowrap; }
      .faixa { position: absolute; left: 0; right: 0; top: 1560px; text-align: center; z-index: 5; opacity: 0; }
      #visor { position: absolute; left: 90px; top: 560px; width: 900px; height: 900px; z-index: 4; opacity: 0; }
      #visor .c { position: absolute; width: 90px; height: 90px; border: 0 solid rgba(255,255,255,.92); }
      #visor .tl { left: 0; top: 0; border-left-width: 6px; border-top-width: 6px; }
      #visor .tr { right: 0; top: 0; border-right-width: 6px; border-top-width: 6px; }
      #visor .bl { left: 0; bottom: 0; border-left-width: 6px; border-bottom-width: 6px; }
      #visor .br { right: 0; bottom: 0; border-right-width: 6px; border-bottom-width: 6px; }
      #visor .foco { position: absolute; left: 400px; top: 400px; width: 100px; height: 100px; border: 4px solid var(--acc); }
      #visor .hud { position: absolute; left: 0; bottom: -64px; font-family: "IBM Plex Mono", monospace; font-weight: 600; font-size: 26px; letter-spacing: 0.16em;
                    color: rgba(255,255,255,.85); display: flex; align-items: center; gap: 12px; }
      #visor .hud b { width: 16px; height: 16px; border-radius: 50%; background: #ff3b30; display: inline-block; }
      #pas { top: 180px; }
      .passos { display: flex; flex-direction: column; align-items: flex-start; gap: 16px; margin-top: 10px; }
      .ps { display: flex; align-items: center; gap: 16px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: #fff;
            background: rgba(8,4,4,.8); padding: 10px 30px 10px 12px; border-radius: 999px; opacity: 0; white-space: nowrap; }
      .ps b { display: inline-flex; width: 56px; height: 56px; border-radius: 50%; background: var(--acc); align-items: center; justify-content: center; font-size: 34px; }
      #fim1 { top: 190px; }
      #fe { top: 210px; }
      #fe .mono { margin-top: 14px; }
      #fe .mono + .mono { margin-top: 6px; }
      #flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 9; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1500px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 36px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.72); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

js, sfx = [], []


def entra(sel, at, de="{ opacity: 0, y: 30 }", para="opacity: 1, y: 0, duration: 0.32, ease: \"expo.out\"", som=None, vol=0.2):
    js.append(f'tl.fromTo("{sel}", {de}, {{ {para}, immediateRender: false }}, {at:.3f});')
    if som:
        sfx.append((som, at, vol))


def sai(sel, at):
    js.append(f'tl.to("{sel}", {{ opacity: 0, duration: 0.14, ease: "power2.in" }}, {at - 0.14:.3f});')


def mostra(sel, a, b):
    js.append(f'tl.set("{sel}", {{ opacity: 1 }}, {a:.3f});')
    js.append(f'tl.set("{sel}", {{ opacity: 0 }}, {b:.3f});')


# A: SE LIGA
entra("#cA", 0.05, "{ opacity: 0, scale: 1.4 }", 'opacity: 1, scale: 1, duration: 0.3, ease: "expo.out"', "pop.mp3", 0.22)
sai("#cA", T["rota"])
# B: BLACK FRIDAY / e é só hoje
entra("#cB", T["rota"], "{ opacity: 0, scale: 1.3 }", 'opacity: 1, scale: 1, duration: 0.28, ease: "expo.out"', "whoosh-short.mp3", 0.14)
js.append(f'tl.fromTo("#cB .big", {{ scale: 1.14 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {s("black") - 0.04:.3f});')
sfx.append(("impact-bass-1.mp3", s("black") - 0.04, 0.18))
entra("#cBs", T["hoje"], "{ opacity: 0, y: 20 }")
sai("#cB", T["card"])
# C: cartão da data
entra("#card", T["card"], "{ opacity: 0, y: 60, scale: 0.9 }", 'opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)"', "pop.mp3", 0.2)
sai("#card", T["dez"])
# D: contador 0 → 10% + carimbo FRETE GRÁTIS
entra("#cnt", T["dez"], "{ opacity: 0, scale: 1.3 }", 'opacity: 1, scale: 1, duration: 0.25, ease: "expo.out"', "whoosh-short.mp3", 0.14)
for k, n in enumerate([2, 4, 6, 8, 10]):
    at = T["dez"] + 0.07 * (k + 1)
    js.append(f'tl.set("#cn", {{ textContent: "{n}" }}, {at:.3f});')
    sfx.append(("click.mp3", at, 0.14))
entra("#carimbo", T["frete"], "{ opacity: 0, scale: 2.2, rotation: -20 }", 'opacity: 1, scale: 1, rotation: -6, duration: 0.24, ease: "back.out(2)"', "impact-bass-1.mp3", 0.2)
sai("#cnt", T["escolhe"])
sai("#carimbo", T["escolhe"])
# E: polaroides M / G / GG
mostra("#fundo", T["escolhe"], T["feita"])
mostra("#fundo", T["isso"], T["pra"])
for a, op in ((T["escolhe"], 0), (T["feita"], 1), (T["isso"], 0), (T["pra"], 1)):
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: {op} }}, {a:.3f});')
for sel in ("#letA", "#letB"):
    d = -1 if sel == "#letA" else 1
    js.append(f'tl.fromTo("{sel}", {{ x: {0 if d < 0 else -1400} }}, {{ x: {-1400 if d < 0 else 0}, duration: {END:.2f}, ease: "none", immediateRender: false }}, 0);')
entra("#polrot", T["escolhe"], "{ opacity: 0, y: -10 }")
sai("#polrot", T["feita"])
pt = [T["escolhe"], T["grande"], T["gigante"], T["feita"]]
for k in range(3):
    a, b = pt[k], pt[k + 1]
    entra(f"#p{k}", a, "{ opacity: 0, x: 420, rotation: 8 }", 'opacity: 1, x: 0, rotation: 0, duration: 0.38, ease: "expo.out"', "whoosh-short.mp3", 0.16)
    entra(f"#p{k} .selo", a + 0.25, "{ scale: 0 }", 'scale: 1, duration: 0.3, ease: "back.out(2.6)"', "pop.mp3", 0.18)
    for j in range(2):
        entra(f"#ch{k}{j}", a + 0.45 + 0.2 * j, "{ opacity: 0, y: 16 }", 'opacity: 1, y: 0, duration: 0.2, ease: "back.out(2)"')
    if k < 2:
        js.append(f'tl.to("#p{k}", {{ opacity: 0, x: -420, rotation: -8, duration: 0.24, ease: "power2.in" }}, {b - 0.2:.3f});')
    else:
        sai(f"#p{k}", b)
# F: detalhes
dt = [T["feita"], T["com"], T["saindo"], T["isso"]]
for k in range(3):
    entra(f"#d{k}", dt[k], "{ opacity: 0, scale: 1.35 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "pop.mp3", 0.18)
    sai(f"#d{k}", dt[k + 1])
# G: você ouviu — 10% OFF + frete grátis
entra("#ouv", T["isso"], "{ opacity: 0, y: 40 }")
for k in range(3):
    entra(f"#m{k}", T["isso"] + 0.08 * k, "{ opacity: 0, y: 80 }", 'opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.8)"')
entra("#ouv .ser", T["isso"] + 0.12, "{ opacity: 0, y: 20 }")
entra("#ouv .val", T["isso"] + 0.3, "{ opacity: 0, scale: 1.6 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "impact-bass-1.mp3", 0.2)
entra("#stk", T["ouviu"], "{ opacity: 0, scale: 2 }", 'opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)"', "pop.mp3", 0.22)
js.append(f'tl.fromTo("#ouv .val", {{ scale: 1.18 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {T["dez2"] - 0.04:.3f});')
sfx.append(("pop.mp3", T["dez2"] - 0.04, 0.2))
entra("#ouvf", T["frete2"] - 0.04, "{ opacity: 0, scale: 1.4 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)"', "pop.mp3", 0.2)
entra("#fx1", T["dez2"], "{ opacity: 0 }", 'opacity: 1, duration: 0.3')
for sel in ("#ouv", "#stk", "#fx1"):
    sai(sel, T["pra"])
# H: visor + passos
entra("#visor", T["pra"], "{ opacity: 0, scale: 1.12 }", 'opacity: 1, scale: 1, duration: 0.3, ease: "expo.out"', "click-soft.mp3", 0.24)
entra("#pas", T["pra"], "{ opacity: 0, y: -16 }")
for k, at in enumerate([T["escolher"], T["pedir"], T["chama"]]):
    entra(f"#ps{k}", at - 0.05, "{ opacity: 0, x: -30 }", 'opacity: 1, x: 0, duration: 0.25, ease: "back.out(2)"', "pop.mp3", 0.2)
js.append(f'tl.fromTo("#visor .foco", {{ scale: 1.4 }}, {{ scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, {T["pra"] + 0.2:.3f});')
sai("#visor", T["porque"])
sai("#pas", T["porque"])
# I: ESSA BLACK VAI SER DE PIZZA
entra("#fim1", T["porque"], "{ opacity: 0, y: 30 }")
js.append(f'tl.set("#piz", {{ opacity: 0 }}, {T["porque"]:.3f});')
entra("#piz", T["pizza"] - 0.04, "{ opacity: 0, scale: 1.8 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "impact-bass-1.mp3", 0.24)
sai("#fim1", T["fim"])
js.append(f'tl.fromTo("#flash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, {T["pizza"] - 0.02:.3f});')
# J: fecho
entra("#fe", T["fim"], "{ opacity: 0, y: 30 }", 'opacity: 1, y: 0, duration: 0.35, ease: "expo.out"', "whoosh-short.mp3", 0.14)
entra(".bib-ig", T["fim"] + 0.25, "{ opacity: 0, y: 30, scale: 0.94 }", 'opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out"', "click-soft.mp3", 0.24)
js.append(f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {T["fim"] + 0.25:.3f});')
for at in (T["escolhe"], T["isso"]):
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {at:.3f});')
JS = "\n      ".join(js)

aud = [f'<audio id="vo" class="clip" src="assets/audio/narracao.wav" data-start="0" data-duration="{VOZ:.3f}" data-track-index="10" data-volume="1"></audio>']
for i, (a, at, v) in enumerate(sfx):
    aud.append(f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.7" data-track-index="{30 + i}" data-volume="{v}"></audio>')
AUD = "\n        ".join(aud)

FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {st}; }}\n      ' for n, a, wt, st in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"), ("Inter", "Inter-ExtraBold.ttf", 900, "normal"),
    ("Anton", "Anton-Regular.ttf", 400, "normal"), ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic"),
    ("IBM Plex Mono", "IBMPlexMono-SemiBold.ttf", 600, "normal")])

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
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 0; }}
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
print("index.html | duração", END, "| voz", round(VOZ, 2), "| cenas", {k: round(v, 2) for k, v in T.items()})
