"""Santo Burger Atibaia (SP): Santo Trio na promoção de segunda a quinta, R$ 59,90, no estilo 19 "Anúncio de evento"
(modelo rota-black / cozinha479-evento, referência Tia Penha). Pedido do Arthur em 03/12/2026: "santo trio versão 19".
Cenas de cartaz no tempo da voz: SE LIGA → SANTO TRIO de segunda a quinta → cartão 18H SEG A QUI → contador 0-3 BURGERS
→ polaroides Salada / Onion / Bacon sobre fundo com letreiro → brioche, maionese da casa, pra dividir (ou não)
→ "você ouviu" com R$ 59,90 → passos no visor → "ESSA SEMANA VAI SER SANTA" → fecho com a oferta e o card do Instagram.
Um preço só (R$ 59,90): o R$ 75 riscado do cardápio não entra. Só fotos do Santo Trio de verdade (lição da trio v2).
Voz ElevenLabs Malu (fhtZMBwha5du5OxuvexO), eleven_v3, 1 geração, guarda "[pause] Beijo!" cortada, colada em 1 passada.
Uso: python build.py [base]"""
import json
import os
import subprocess
import sys
import unicodedata
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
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
    "seliga": 0.0, "trio": s("o"), "segunda": s("segunda"), "card": s("a", idx("quinta")),
    "sao": s("sao"), "burgers": s("burgers"), "salada": s("o", idx("voce")), "onion": s("o", idx("salada")),
    "bacon": s("e", idx("barbecue")), "tudo": s("tudo"), "maionese": s("com", idx("brioche")), "pra": s("pra", idx("casa")),
    "ounao": s("ou", idx("ama")), "isso": s("e", idx("nao")), "ouviu": W[I_OUVIU]["s"], "preco": s("cinquenta"),
    "garantir": s("pra", I_OUVIU), "abrir": s("abrir"), "pedir": s("pedir"), "chama": s("chama"),
    "porque": s("porque"), "santa": W[-1]["s"], "fim": FIM_FALA + 0.25,
}

# base: (tipo, foto, zoom ini, zoom fim, centro x, centro y, instante) — "escuro" = fundo desenhado no HTML.
# Só fotos do Santo Trio (as 9 que o cliente mandou; ver ../santo-trio/ENTREGA.md v2). Foto com avanço suave a 4x.
BASE = [
    ("f", "F59", 1.0, 1.06, 0.5, 0.5, T["seliga"]),    # SE LIGA: Trio nas mãos
    ("f", "WZ4", 1.06, 1.0, 0.5, 0.5, T["trio"]),      # SANTO TRIO: o Trio na cesta
    ("f", "F23", 1.0, 1.05, 0.5, 0.5, T["card"]),      # cartão 18H: três cestas de cima
    ("f", "T67", 1.0, 1.06, 0.5, 0.5, T["sao"]),       # contador 3 BURGERS: Trios na bancada
    ("escuro", None, 0, 0, 0, 0, T["salada"]),         # polaroides Salada / Onion / Bacon
    ("f", "WZ5", 1.0, 1.06, 0.5, 0.5, T["tudo"]),      # NO PÃO BRIOCHE: os três empilhados na mão
    ("f", "T57", 1.75, 1.82, 0.55, 0.25, T["maionese"]),  # MAIONESE DA CASA: o Salada de perto (maionese aparece)
    ("f", "WZ1", 1.06, 1.0, 0.5, 0.5, T["pra"]),       # PRA DIVIDIR: três mãos, um lanche em cada
    ("f", "T19", 1.0, 1.05, 0.5, 0.5, T["ounao"]),     # (ou não): os três numa mão só
    ("escuro", None, 0, 0, 0, 0, T["isso"]),           # você ouviu: R$ 59,90
    ("f", "F21", 1.0, 1.06, 0.5, 0.5, T["garantir"]),  # passos no visor: os três nas mãos
    ("f", "T57", 1.0, 1.05, 0.5, 0.5, T["porque"]),    # ESSA SEMANA VAI SER SANTA: o Trio inteiro na cesta
    ("f", "F23", 1.05, 1.0, 0.5, 0.5, T["fim"]),       # fecho + card
]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def foto(z0, z1, cx, cy, quadros):
    """Foto parada com avanço suave a 4x (zoompan, passo de 1/4 de px), centrada em (cx, cy) sem sair da imagem."""
    n = max(quadros - 1, 1)
    z = f"({z0}+({z1}-{z0})*on/{n})"
    return (f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,"
            f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))'"
            f":d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p")


def base():
    foot = os.path.join(HERE, "assets", "footage")
    os.makedirs(foot, exist_ok=True)
    paths = []
    for i, (tipo, fonte, z0, z1, cx, cy, t0) in enumerate(BASE):
        t1 = END if i == len(BASE) - 1 else BASE[i + 1][6]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if tipo == "escuro":
            entrada, vf = ["-f", "lavfi", "-i", f"color=c=0x0d0a06:s=1080x1920:r={FPS}"], "format=yuv420p"
        else:
            entrada, vf = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(TAKES, fonte + ".jpg")], foto(z0, z1, cx, cy, fr)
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

LETREIRO = " · ".join(["SANTO TRIO", "SANTO BURGER", "R$ 59,90", "SEG A QUI"] * 3)
TICK = "&#10003;"
CHECK = f'<b class="ck">{TICK}</b>'
# (arquivo, título, legenda, chips) — ingredientes do cardápio de 03/12/2026
POL = [("salada", "<em>Salada</em>", "salada · burger de 80g", ["queijo prato", "alface e tomate"]),
       ("onion", "<em>Onion</em>", "onion · burger de 80g", ["anéis de cebola", "barbecue"]),
       ("bacon", "<em>Bacon</em>", "bacon · burger de 80g", ["cheddar", "bacon"])]

H = []
H.append(f'<div id="fundo"><div class="let" id="letA"><span>{LETREIRO}</span><span>{LETREIRO}</span></div>'
         f'<div class="let" id="letB"><span>{LETREIRO}</span><span>{LETREIRO}</span></div></div>')
H.append('<div id="somT"></div><div id="somB"></div>')
H.append('<div class="cab" id="cA"><div class="rot">ATIBAIA · SP</div><div class="big">SE LIGA,</div></div>')
H.append('<div class="cab" id="cB"><div class="rot">SANTO BURGER · ATIBAIA</div><div class="big">SANTO <em>TRIO</em></div>'
         '<div class="ser" id="cBs">de segunda a quinta</div></div>')
H.append('<div id="card"><div class="rot">A PARTIR DAS</div><div class="num">18H</div><div class="mes">SEG A QUI</div>'
         '<div class="pil">terça a gente fecha</div></div>')
H.append('<div class="cab" id="cnt"><div class="rot">SÃO</div><div class="num"><span id="cn">0</span></div><div class="mes">BURGERS</div></div>')
H.append('<div id="carimbo">PRA VOCÊ!</div>')
for k, (arq, tit, leg, chips) in enumerate(POL):
    chs = "".join(f'<span class="chip" id="ch{k}{j}">{CHECK}{c}</span>' for j, c in enumerate(chips))
    H.append(f'<div class="pol" id="p{k}"><div class="foto"><img src="assets/img/pol_{arq}.jpg" alt="" /><div class="leg">{leg}</div>'
             f'<div class="selo">{k + 1}<small>DE 3</small></div></div><div class="nome">{tit}</div><div class="chips">{chs}</div></div>')
H.append('<div class="rot top" id="polrot">NO SANTO TRIO VEM</div>')
for k, (r, b, extra) in enumerate([("NO PÃO", "<em>BRIOCHE</em>", ""), ("COM A MAIONESE", "DA <em>CASA</em>", ""),
                                   ("PRA DIVIDIR", "COM <em>QUEM</em> AMA", '<div class="ser" id="ounao">ou não</div>')]):
    H.append(f'<div class="cab" id="d{k}"><div class="rot">{r}</div><div class="big">{b}</div>{extra}</div>')
H.append('<div id="ouv"><div class="mini">' + "".join(f'<img id="m{k}" src="assets/img/pol_{a}.jpg" alt="" />' for k, (a, *_) in enumerate(POL))
         + '</div><div class="ser" id="ouvp">o santo trio por</div><div class="val">R$ 59,90</div><div class="ser" id="ouvf">os três burgers</div>'
         '<div id="stk">VOCÊ OUVIU!</div></div>')
H.append('<div class="faixa" id="fx1">SEG A QUI · A PARTIR DAS 18H · TERÇA FECHADO</div>')
H.append('<div id="visor"><i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i><i class="foco"></i>'
         '<div class="hud"><b></b>FOTO · 1/125 · ISO 400</div></div>')
H.append('<div class="cab" id="pas"><div class="rot">PRA GARANTIR O SEU</div><div class="passos">'
         + "".join(f'<div class="ps" id="ps{k}"><b>{k + 1}</b>{t}</div>' for k, t in enumerate(["abre o link", "pede o santo trio", "chama a galera"]))
         + '</div></div>')
H.append('<div class="cab" id="fim1"><div class="big b2">ESSA SEMANA VAI SER</div><div class="big acc" id="san">SANTA</div></div>')
H.append('<div class="cab" id="fe"><div class="rot">SANTO BURGER · ATIBAIA</div><div class="big">SANTO <em>TRIO</em></div>'
         '<div class="mono">3 BURGERS · R$ 59,90</div><div class="mono">SEG A QUI · A PARTIR DAS 18H</div></div>')
H.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
         '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
H.append('<div id="flash"></div>')
CORPO = "\n        ".join(H)

CSS = """
      :root { --acc: #f7c23a; --cre: #f6ead2; --esc: #0d0a06; --ink: #1a1206; }
      #fundo { position: absolute; inset: 0; z-index: 1; opacity: 0; overflow: hidden;
               background: radial-gradient(120% 70% at 50% 45%, #3a2a0c 0%, #161006 55%, #070503 100%); }
      .let { position: absolute; left: 0; white-space: nowrap; font-family: "Anton", sans-serif; font-size: 120px; line-height: 1;
             color: rgba(255,255,255,.06); letter-spacing: 0.02em; }
      .let span { padding-right: 60px; }
      #letA { top: 40px; } #letB { bottom: 40px; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 820px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.66), rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.6) 8%, rgba(0,0,0,0)); }
      .cab { position: absolute; left: 0; right: 0; top: 200px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; text-align: center; }
      .rot { font-family: "IBM Plex Mono", monospace; font-weight: 600; font-size: 30px; letter-spacing: 0.42em; color: rgba(255,255,255,.9);
             text-shadow: 0 2px 10px rgba(0,0,0,.7); white-space: nowrap; margin-bottom: 14px; }
      .big { font-family: "Anton", sans-serif; font-size: 170px; line-height: 0.98; color: #fff; text-shadow: 0 8px 34px rgba(0,0,0,.6); white-space: nowrap; }
      .big em, .nome em, #fe em { font-style: normal; color: var(--acc); }
      #cB .big, #fe .big { font-size: 180px; }
      #d1 .big, #d2 .big { font-size: 140px; }
      .big.b2 { font-size: 104px; }
      .big.acc { font-size: 290px; color: var(--acc); }
      .ser { font-family: "Instrument Serif", serif; font-style: italic; font-size: 92px; color: var(--cre); text-shadow: 0 4px 24px rgba(0,0,0,.75); white-space: nowrap; }
      #cBs, #ounao { opacity: 0; margin-top: 6px; }
      #card { position: absolute; left: 50%; top: 190px; width: 600px; margin-left: -300px; z-index: 5; opacity: 0; text-align: center;
              padding: 34px 30px 40px; border-radius: 34px; background: rgba(13,10,6,.88); border: 2px solid rgba(247,194,58,.6);
              box-shadow: 0 24px 70px rgba(0,0,0,.5); }
      #card .rot { margin-bottom: 4px; }
      #card .num { font-family: "Anton", sans-serif; font-size: 230px; line-height: 1; color: #fff; white-space: nowrap; }
      #card .mes { font-family: "Anton", sans-serif; font-size: 84px; line-height: 1.05; color: var(--acc); margin-top: 2px; white-space: nowrap; }
      #card .pil { display: inline-block; margin-top: 18px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; color: var(--ink);
                   background: var(--cre); padding: 9px 26px; border-radius: 999px; }
      #cnt .num { font-family: "Anton", sans-serif; font-size: 380px; line-height: 0.95; color: #fff; text-shadow: 0 10px 40px rgba(0,0,0,.6); }
      #cnt .mes { font-family: "Anton", sans-serif; font-size: 120px; line-height: 1; color: var(--acc); text-shadow: 0 8px 30px rgba(0,0,0,.55); }
      #carimbo { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 830px; z-index: 6; opacity: 0;
                 font-family: "Anton", sans-serif; font-size: 80px; color: var(--ink); background: var(--acc); padding: 8px 30px 12px; border-radius: 14px;
                 box-shadow: 0 14px 40px rgba(0,0,0,.45); }
      .pol { position: absolute; left: 0; right: 0; top: 330px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; }
      .pol .foto { position: relative; width: 620px; padding: 26px 26px 0; background: #f7f3ea; border-radius: 6px; transform: rotate(-3deg);
                   box-shadow: 0 30px 70px rgba(0,0,0,.6); }
      .pol .foto img { display: block; width: 568px; height: 568px; object-fit: cover; }
      .pol .leg { font-family: "Instrument Serif", serif; font-style: italic; font-size: 44px; color: #2b2320; text-align: center; padding: 18px 0 24px; }
      .pol .selo { position: absolute; right: -54px; top: -50px; width: 170px; height: 170px; border-radius: 50%; background: var(--acc);
                   border: 6px solid #f7f3ea; display: flex; flex-direction: column; align-items: center; justify-content: center; transform: rotate(10deg);
                   font-family: "Anton", sans-serif; font-size: 80px; line-height: 0.9; color: var(--ink); box-shadow: 0 12px 30px rgba(0,0,0,.4); }
      .pol .selo small { font-family: "Inter", sans-serif; font-weight: 800; font-size: 20px; letter-spacing: 0.12em; margin-top: 6px; }
      .pol .nome { font-family: "Anton", sans-serif; font-size: 150px; line-height: 1; color: #fff; margin-top: 60px; white-space: nowrap; text-transform: uppercase; }
      .pol .chips { display: flex; gap: 18px; margin-top: 26px; }
      .chip { display: flex; align-items: center; gap: 10px; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; color: var(--ink);
              background: #fff; padding: 10px 24px 10px 12px; border-radius: 999px; opacity: 0; white-space: nowrap; }
      .chip .ck { display: inline-flex; width: 40px; height: 40px; border-radius: 50%; background: var(--acc); color: var(--ink); font-size: 26px;
                  align-items: center; justify-content: center; }
      .rot.top { position: absolute; left: 0; right: 0; top: 230px; text-align: center; z-index: 5; opacity: 0; }
      #ouv { position: absolute; left: 0; right: 0; top: 260px; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; }
      #ouv .mini { position: relative; width: 700px; height: 330px; }
      #ouv .mini img { position: absolute; top: 20px; width: 260px; height: 260px; object-fit: cover; border: 14px solid #f7f3ea; border-bottom-width: 40px;
                       box-shadow: 0 20px 50px rgba(0,0,0,.55); }
      #m0 { left: 10px; transform: rotate(-9deg); } #m1 { left: 220px; transform: rotate(2deg); z-index: 2; } #m2 { left: 430px; transform: rotate(10deg); }
      #ouv .ser { margin-top: 40px; font-size: 96px; }
      #ouv .val { font-family: "Anton", sans-serif; font-size: 250px; line-height: 0.95; color: var(--acc); text-shadow: 0 12px 40px rgba(0,0,0,.5); white-space: nowrap; }
      #ouvf { margin-top: 10px !important; color: var(--cre); opacity: 0; }
      #stk { position: absolute; left: 700px; top: 300px; font-family: "Inter", sans-serif; font-weight: 900; font-size: 42px; color: var(--ink);
             background: var(--acc); padding: 10px 22px; border-radius: 10px; transform: rotate(-8deg); opacity: 0; box-shadow: 0 10px 30px rgba(0,0,0,.45); }
      .faixa, .mono { font-family: "IBM Plex Mono", monospace; font-weight: 600; font-size: 28px; letter-spacing: 0.2em; color: rgba(255,255,255,.82); white-space: nowrap; }
      .faixa { position: absolute; left: 0; right: 0; top: 1560px; text-align: center; z-index: 5; opacity: 0; font-size: 26px; }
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
            background: rgba(10,7,4,.82); padding: 10px 30px 10px 12px; border-radius: 999px; opacity: 0; white-space: nowrap; }
      .ps b { display: inline-flex; width: 56px; height: 56px; border-radius: 50%; background: var(--acc); color: var(--ink); align-items: center; justify-content: center; font-size: 34px; }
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
sai("#cA", T["trio"])
# B: SANTO TRIO / de segunda a quinta
entra("#cB", T["trio"], "{ opacity: 0, scale: 1.3 }", 'opacity: 1, scale: 1, duration: 0.28, ease: "expo.out"', "whoosh-short.mp3", 0.14)
js.append(f'tl.fromTo("#cB .big", {{ scale: 1.14 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {s("trio") - 0.04:.3f});')
sfx.append(("impact-bass-1.mp3", s("trio") - 0.04, 0.18))
entra("#cBs", T["segunda"] - 0.05, "{ opacity: 0, y: 20 }")
sai("#cB", T["card"])
# C: cartão 18H · SEG A QUI
entra("#card", T["card"], "{ opacity: 0, y: 60, scale: 0.9 }", 'opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)"', "pop.mp3", 0.2)
sai("#card", T["sao"])
# D: contador 0 → 3 BURGERS + carimbo PRA VOCÊ
entra("#cnt", T["sao"], "{ opacity: 0, scale: 1.3 }", 'opacity: 1, scale: 1, duration: 0.25, ease: "expo.out"', "whoosh-short.mp3", 0.14)
for k, n in enumerate([1, 2, 3]):
    at = T["sao"] + 0.1 * (k + 1)
    js.append(f'tl.set("#cn", {{ textContent: "{n}" }}, {at:.3f});')
    sfx.append(("click.mp3", at, 0.16))
entra("#carimbo", s("pra", idx("burgers")) - 0.04, "{ opacity: 0, scale: 2.2, rotation: -20 }",
      'opacity: 1, scale: 1, rotation: -6, duration: 0.24, ease: "back.out(2)"', "impact-bass-1.mp3", 0.2)
sai("#cnt", T["salada"])
sai("#carimbo", T["salada"])
# E: polaroides Salada / Onion / Bacon
mostra("#fundo", T["salada"], T["tudo"])
mostra("#fundo", T["isso"], T["garantir"])
for a, op in ((T["salada"], 0), (T["tudo"], 1), (T["isso"], 0), (T["garantir"], 1)):
    js.append(f'tl.set(["#somT", "#somB"], {{ opacity: {op} }}, {a:.3f});')
for sel in ("#letA", "#letB"):
    d = -1 if sel == "#letA" else 1
    js.append(f'tl.fromTo("{sel}", {{ x: {0 if d < 0 else -1400} }}, {{ x: {-1400 if d < 0 else 0}, duration: {END:.2f}, ease: "none", immediateRender: false }}, 0);')
entra("#polrot", T["salada"], "{ opacity: 0, y: -10 }")
sai("#polrot", T["tudo"])
pt = [T["salada"], T["onion"], T["bacon"], T["tudo"]]
for k in range(3):
    a, b = pt[k], pt[k + 1]
    entra(f"#p{k}", a, "{ opacity: 0, x: 420, rotation: 8 }", 'opacity: 1, x: 0, rotation: 0, duration: 0.38, ease: "expo.out"', "whoosh-short.mp3", 0.16)
    entra(f"#p{k} .selo", a + 0.22, "{ scale: 0 }", 'scale: 1, duration: 0.3, ease: "back.out(2.6)"', "pop.mp3", 0.18)
    gap = min(0.2, (b - a - 0.7) / 2) if b - a > 0.9 else 0.12
    for j in range(2):
        entra(f"#ch{k}{j}", a + 0.3 + gap * j, "{ opacity: 0, y: 16 }", 'opacity: 1, y: 0, duration: 0.2, ease: "back.out(2)"')
    if k < 2:
        js.append(f'tl.to("#p{k}", {{ opacity: 0, x: -420, rotation: -8, duration: 0.22, ease: "power2.in" }}, {b - 0.2:.3f});')
    else:
        sai(f"#p{k}", b)
# F: detalhes — brioche, maionese da casa, pra dividir (ou não)
dt = [T["tudo"], T["maionese"], T["pra"], T["isso"]]
for k in range(3):
    entra(f"#d{k}", dt[k], "{ opacity: 0, scale: 1.35 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "pop.mp3", 0.18)
    sai(f"#d{k}", dt[k + 1])
entra("#ounao", T["ounao"] - 0.04, "{ opacity: 0, scale: 1.5, rotation: -6 }", 'opacity: 1, scale: 1, rotation: -4, duration: 0.24, ease: "back.out(2.2)"', "whoosh-short.mp3", 0.16)
# G: você ouviu — R$ 59,90
entra("#ouv", T["isso"], "{ opacity: 0, y: 40 }")
for k in range(3):
    entra(f"#m{k}", T["isso"] + 0.08 * k, "{ opacity: 0, y: 80 }", 'opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.8)"')
js.append(f'tl.set("#ouv .val", {{ opacity: 0 }}, {T["isso"]:.3f});')
entra("#ouvp", T["isso"] + 0.12, "{ opacity: 0, y: 20 }")
entra("#stk", T["ouviu"], "{ opacity: 0, scale: 2 }", 'opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)"', "pop.mp3", 0.22)
entra("#ouv .val", T["preco"] - 0.04, "{ opacity: 0, scale: 1.6 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "impact-bass-1.mp3", 0.22)
entra("#ouvf", s("noventa") + 0.1, "{ opacity: 0, y: 20 }")
entra("#fx1", T["preco"], "{ opacity: 0 }", 'opacity: 1, duration: 0.3')
for sel in ("#ouv", "#stk", "#fx1"):
    sai(sel, T["garantir"])
# H: visor + passos
entra("#visor", T["garantir"], "{ opacity: 0, scale: 1.12 }", 'opacity: 1, scale: 1, duration: 0.3, ease: "expo.out"', "click-soft.mp3", 0.24)
entra("#pas", T["garantir"], "{ opacity: 0, y: -16 }")
for k, at in enumerate([T["abrir"], T["pedir"], T["chama"]]):
    entra(f"#ps{k}", at - 0.05, "{ opacity: 0, x: -30 }", 'opacity: 1, x: 0, duration: 0.25, ease: "back.out(2)"', "pop.mp3", 0.2)
js.append(f'tl.fromTo("#visor .foco", {{ scale: 1.4 }}, {{ scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, {T["garantir"] + 0.2:.3f});')
sai("#visor", T["porque"])
sai("#pas", T["porque"])
# I: ESSA SEMANA VAI SER SANTA
entra("#fim1", T["porque"], "{ opacity: 0, y: 30 }")
js.append(f'tl.set("#san", {{ opacity: 0 }}, {T["porque"]:.3f});')
entra("#san", T["santa"] - 0.04, "{ opacity: 0, scale: 1.8 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', "impact-bass-1.mp3", 0.24)
sai("#fim1", T["fim"])
js.append(f'tl.fromTo("#flash", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, {T["santa"] - 0.02:.3f});')
# J: fecho
entra("#fe", T["fim"], "{ opacity: 0, y: 30 }", 'opacity: 1, y: 0, duration: 0.35, ease: "expo.out"', "whoosh-short.mp3", 0.14)
entra(".bib-ig", T["fim"] + 0.25, "{ opacity: 0, y: 30, scale: 0.94 }", 'opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out"', "click-soft.mp3", 0.24)
js.append(f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {T["fim"] + 0.25:.3f});')
for at in (T["salada"], T["isso"]):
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
