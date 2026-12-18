"""Santo Burger Atibaia (SP): "NÃO ASSISTA COM FOME" v1 (18/12/2026), piloto do modelo 10 do estudo de criativos fora do padrão.
Aviso na tela + voz (Malu) → food porn só com o som da chapa e um cronômetro → "ainda tá aí?" → oferta do fim de semana:
2 Burger Salada + Batata Frita + Refrigerante 600ml por R$ 84,99 (cardápio de 18/12/2026).
Takes de vídeo entram como gravados (sem zoom). A bandeja do combo é a foto F39, que mostra exatamente os itens da oferta.
Uso: python build.py base | python build.py som | python build.py"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
FPS, SR = 30, 48000
P = json.load(open(os.path.join(HERE, "palavras.json"), encoding="utf-8"))
A, B = P["a"], P["b"]
VA = 0.10                      # entrada do aviso


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


DUR_A = dur(os.path.join(HERE, "assets", "audio", "voz_a.wav"))
DUR_B = dur(os.path.join(HERE, "assets", "audio", "voz_b.wav"))
T_SERIO = round(VA + A[6]["s"] - 0.04, 3)   # "Tô falando sério!" entra na labareda
FOOD = round(VA + DUR_A + 0.05, 3)

# food porn: (take, início no take, duração, som, início do som, nível dB, etiqueta)
COMIDA = [
    ("G29", 1.00, 0.85, "G29", 1.00, -20, None),
    ("Q14", 1.35, 1.25, "K05", 1.20, -21, None),
    ("T04", 16.10, 0.95, "N12", 0.60, -20, None),
    ("R33", 1.20, 1.05, "R33", 1.20, -19, None),
    ("B07", 3.40, 1.10, "K05", 2.60, -26, "Batata Supreme"),
    ("B24", 0.35, 0.85, "K05", 3.60, -26, None),
    ("P30", 7.00, 1.05, "G29", 3.00, -25, "Piscina de Cheddar"),
    ("V_montagem", 1.95, 0.95, "T03", 3.00, -25, "Salada"),
]
VB = round(FOOD + sum(c[2] for c in COMIDA) + 1.0, 3)      # 1 s de Salada erguido sem fala, depois a voz volta


def b(palavra, n=1, campo="s"):
    """Tempo no vídeo da n-ésima ocorrência de `palavra` na parte da oferta."""
    k = [w for w in B if w["w"].strip(" .,!?").lower() == palavra]
    return round(VB + k[n - 1][campo], 3)


T = {"lift": round(VB - 1.0, 3), "ainda": VB, "entao": b("então"), "sofrer": b("sofrer"), "dois": b("dois"), "salada": b("salada"),
     "batata": b("batata"), "refri": b("refri"), "preco": b("oitenta"), "sexta": b("sexta"), "sabado": b("sábado"), "domingo": b("domingo"),
     "partir": b("a", 1), "santo": b("é", 1), "atibaia": b("atibaia"), "pede": b("pede"), "link": b("link"),
     "fim": round(VB + B[-1]["e"] + 0.2, 3)}
END = round(T["fim"] + 1.9, 2)

DELOGO = "delogo=x=370:y=1205:w=360:h=150,"     # figurinha 0%/100% queimada no take da montagem (o cronômetro cobre o lugar)
BASE = [("v", "T03", 12.6, 0.0), ("v", "G10", 4.86, T_SERIO)]
t = FOOD
for c in COMIDA:
    BASE.append(("v", c[0], c[1], round(t, 3)))
    t += c[2]
BASE += [("v", "V_montagem", 8.75, T["lift"]), ("bandeja", None, 0, T["dois"] - 0.05), ("v", "E22", 4.35, T["sexta"] - 0.05),
         ("f", "F27", (1.0, 1.06, 0.5, 0.62), T["santo"] - 0.05), ("f", "F39", (1.0, 1.05, 0.5, 0.42), T["pede"] - 0.05)]


def foto(z0, z1, cx, cy, n):
    z = f"({z0}+({z1}-{z0})*on/{max(n - 1, 1)})"
    return (f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,"
            f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))'"
            f":d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p")


# passeio pela bandeja: (instante, centro x, centro y, zoom) com suavização entre as paradas
def bandeja(saida, t0, quadros):
    from PIL import Image
    im = Image.open(os.path.join(TAKES, "F39.jpg")).convert("RGB")
    w, h = im.size
    lado = min(w, h * 9 / 16)
    paradas = [(t0, 0.30, 0.455, 1.62), (T["batata"] - 0.16, 0.31, 0.45, 1.70), (T["batata"] + 0.22, 0.61, 0.275, 1.80),
               (T["refri"] - 0.16, 0.61, 0.27, 1.86), (T["refri"] + 0.24, 0.70, 0.49, 1.72), (T["preco"] - 0.42, 0.70, 0.50, 1.78),
               (T["preco"] + 0.05, 0.5, 0.43, 1.0), (t0 + quadros / FPS, 0.5, 0.43, 1.04)]
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", saida], stdin=subprocess.PIPE)
    for q in range(quadros):
        tt = t0 + q / FPS
        k = max(i for i in range(len(paradas) - 1) if tt >= paradas[i][0] - 1e-6)
        a, c = paradas[k], paradas[k + 1]
        u = min(max((tt - a[0]) / (c[0] - a[0]), 0), 1)
        if k in (1, 3, 5):                      # deslocamento entre itens: arranca e freia
            u = u * u * u * (u * (6 * u - 15) + 10)
        cx, cy, z = (a[j] + (c[j] - a[j]) * u for j in (1, 2, 3))
        cw, ch = lado / z, lado / z * 16 / 9
        x = min(max(cx * w - cw / 2, 0), w - cw)
        y = min(max(cy * h - ch / 2, 0), h - ch)
        p.stdin.write(im.transform((1080, 1920), Image.EXTENT, (x, y, x + cw, y + ch), Image.BICUBIC).tobytes())   # recorte em fração de pixel
    p.stdin.close()
    p.wait()


def base():
    foot = os.path.join(HERE, "assets", "footage")
    paths = []
    for i, (tipo, take, ini, t0) in enumerate(BASE):
        t1 = END if i == len(BASE) - 1 else BASE[i + 1][3]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
        if tipo == "bandeja":
            bandeja(o, t0, fr)
        else:
            if tipo == "f":
                ent, vf = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(TAKES, take + ".jpg")], foto(*ini, fr)
            else:
                src = os.path.join(TAKES, take + ".mp4")
                if ini + fr / FPS > dur(src):
                    print("AVISO: passa do fim", take)
                ent, vf = ["-ss", f"{ini:.3f}", "-i", src], (DELOGO if take == "V_montagem" else "") + "setsar=1,format=yuv420p"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ent, "-an", "-vf", vf, "-frames:v", str(fr), "-r", str(FPS),
                            "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(foot, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    print("base.mp4", round(dur(os.path.join(foot, "base.mp4")), 2), "de", END)


def som():
    """Chiado original dos takes (sem fala, Demucs): baixo sob o aviso, alto no food porn, some quando a oferta começa."""
    def ler(n):
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.path.join(HERE, "assets", "audio", "sem_voz", n + ".wav"), "-af", "highpass=f=90:poles=2",
                            "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
        return np.frombuffer(r, np.float32).reshape(-1, 2)

    def db(x):
        return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    mix = np.zeros((int(END * SR), 2), np.float32)
    fd = int(0.04 * SR)
    itens = [("T03", 12.6, 0.0, T_SERIO, -33), ("T03", 6.0, T_SERIO, FOOD - T_SERIO, -29)]
    tt = FOOD
    for c in COMIDA:
        itens.append((c[3], c[4], tt, c[2], c[5]))
        tt += c[2]
    itens.append(("T03", 5.0, T["lift"], 1.0, -22))
    itens.append(("K05", 0.3, FOOD, T["ainda"] - FOOD, -35))      # leito contínuo
    for n, ini, t0, d, nivel in itens:
        s = ler(n)
        need = int(d * SR) + fd
        s = np.tile(s[int(ini * SR):], (int(np.ceil(need / max(len(s) - int(ini * SR), 1))), 1))[:need].copy()
        s *= 10 ** ((nivel - db(s)) / 20)
        s[:fd] *= np.linspace(0, 1, fd)[:, None]
        s[-fd:] *= np.linspace(1, 0, fd)[:, None]
        p0 = int(t0 * SR)
        s = s[:len(mix) - p0]
        mix[p0:p0 + len(s)] += s
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.7",
                    os.path.join(HERE, "assets", "audio", "chapa.wav")], input=mix.tobytes(), check=True)
    print("chapa.wav | food porn", round(db(mix[int(FOOD * SR):int(T["ainda"] * SR)]), 1), "dB")


if "base" in sys.argv:
    base()
if "som" in sys.argv:
    som()

# ---------------------------------------------------------------- grafismo
js, sfx, H = [], [], []
AGUENTOU = int(VB)
FITA = " · ".join(["NÃO ASSISTA COM FOME"] * 8)


def entra(sel, at, de="{ opacity: 0, y: 30 }", para='opacity: 1, y: 0, duration: 0.3, ease: "expo.out"', som=None, vol=0.2):
    js.append(f'tl.fromTo("{sel}", {de}, {{ {para}, immediateRender: false }}, {at:.3f});')
    if som:
        sfx.append((som, at, vol))


def sai(sel, at):
    js.append(f'tl.to("{sel}", {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, {at - 0.12:.3f});')


def bate(sel, at, som=None, vol=0.2):
    entra(sel, at, "{ opacity: 0, scale: 1.5 }", 'opacity: 1, scale: 1, duration: 0.24, ease: "expo.out"', som, vol)


H.append('<div id="somT"></div><div id="somB"></div>')
H.append(f'<div class="fita" id="fA"><span>{FITA} · </span></div><div class="fita" id="fB"><span>{FITA} · </span></div>')
H.append('<div class="cab" id="av"><div class="tri"><b>!</b></div><div class="big l1" id="av1">NÃO ASSISTA</div><div class="big l2" id="av2">COM FOME</div>'
         '<div class="ser" id="avs">tô falando sério.</div></div>')
# cronômetro: um quadro por décimo de segundo
H.append('<div id="cron"><i></i><span class="ct">SEM PEDIR HÁ</span><span class="cn">' +
         "".join(f'<b id="c{k}">{k // 10:02d},{k % 10}<small>s</small></b>' for k in range(int(FOOD * 10), int(VB * 10) + 1)) + '</span></div>')
for k, tx in enumerate(["ainda dá tempo de sair.", "piorou, né?", "já era."]):
    H.append(f'<div class="ser sus" id="q{k}">{tx}</div>')
for k, c in enumerate(COMIDA):
    if c[6]:
        H.append(f'<div class="tag" id="t{k}">{c[6]}</div>')
H.append(f'<div class="cab" id="ag"><div class="rot">VOCÊ AGUENTOU</div><div class="big num">{AGUENTOU}</div><div class="big seg">SEGUNDOS</div></div>')
H.append('<div class="cab" id="so"><div class="ser">então para de</div><div class="big">SOFRER</div></div>')
IT = [("dois", "2 BURGERS", "Salada"), ("batata", "BATATA", "frita"), ("refri", "REFRI", "600 ml")]
for k, (_, a, s2) in enumerate(IT):
    H.append(f'<div class="it" id="i{k}"><div class="big">{a}</div><div class="ser">{s2}</div></div>')
H.append('<div class="cab" id="pr"><div class="ser">tudo isso por</div><div class="val">R$ 84,99</div></div>')
H.append('<div class="faixa" id="prf"><span class="pil">2 SALADA + BATATA + REFRI 600 ML</span></div>')
H.append('<div class="cab" id="di"><div class="dias"><span id="d0">SEX</span><span id="d1">SÁB</span><span id="d2">DOM</span></div><div class="ser" id="dih">a partir das 18h</div></div>')
H.append('<div class="cab" id="lo"><div class="big">SANTO BURGER</div><div class="ser" id="loa">aqui em Atibaia</div></div>')
H.append('<div class="cab" id="fe"><div class="rot">2 SALADA + BATATA + REFRI 600 ML</div><div class="val">R$ 84,99</div><div class="pil">SEX, SÁB E DOM · A PARTIR DAS 18H</div></div>')
H.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
         '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
H.append('<div id="flash"></div>')

# aviso (a 1ª palavra já encontra o texto na tela: o gancho vale sem som)
js.append('tl.set("#av", { opacity: 1 }, 0);')
for sel, d in (("#fA span", -700), ("#fB span", 700)):
    js.append(f'tl.fromTo("{sel}", {{ x: {0 if d < 0 else -900} }}, {{ x: {d if d < 0 else -200}, duration: {FOOD:.2f}, ease: "none", immediateRender: false }}, 0);')
entra("#av .tri", 0.0, "{ scale: 0.7 }", 'scale: 1, duration: 0.35, ease: "back.out(2.4)"', "negativo.mp3", 0.2)
js.append('tl.fromTo("#av1", { scale: 0.94 }, { scale: 1, duration: 0.3, ease: "back.out(1.6)", immediateRender: false }, 0);')
fome = VA + A[5]["s"] - 0.04
js.append(f'tl.fromTo("#av2", {{ scale: 0.9 }}, {{ scale: 1, duration: 0.28, ease: "back.out(1.8)", immediateRender: false }}, {fome:.3f});')
sfx.append(("impact-bass-1.mp3", fome, 0.22))
js.append('tl.set("#avs", { opacity: 0 }, 0);')
entra("#avs", T_SERIO, "{ opacity: 0, y: 22 }")
for sel in ("#av", "#fA", "#fB"):
    sai(sel, FOOD)
js.append(f'tl.to("#somT", {{ opacity: 0.8, duration: 0.1 }}, {FOOD:.3f});')
# cronômetro
entra("#cron", FOOD, "{ opacity: 0, y: 24 }", 'opacity: 1, y: 0, duration: 0.25, ease: "expo.out"', "click-soft.mp3", 0.22)
for k in range(int(FOOD * 10), int(VB * 10) + 1):
    a, z = k / 10, (k + 1) / 10
    js.append(f'tl.set("#c{k}", {{ opacity: 1 }}, {max(a, FOOD):.2f});')
    if k < int(VB * 10):
        js.append(f'tl.set("#c{k}", {{ opacity: 0 }}, {max(z, FOOD + 0.01):.2f});')
sai("#cron", VB)
ini = [FOOD + sum(c[2] for c in COMIDA[:i]) for i in range(len(COMIDA) + 1)]
for k, (a, z) in enumerate([(ini[1], ini[2]), (ini[3], ini[4]), (T["lift"], VB)]):
    entra(f"#q{k}", a + 0.12, '{ opacity: 0, filter: "blur(14px)" }', 'opacity: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out"')
    sai(f"#q{k}", z)
for k, c in enumerate(COMIDA):
    if c[6]:
        a, z = ini[k], ini[k + 2] if c[6] == "Batata Supreme" else ini[k + 1]
        entra(f"#t{k}", a + 0.08, "{ opacity: 0, y: 16 }", 'opacity: 1, y: 0, duration: 0.22, ease: "expo.out"', "pop.mp3", 0.1)
        sai(f"#t{k}", z)
sfx.append(("riser.mp3", max(T["lift"] - 1.6, 0), 0.10))
# você aguentou N segundos
bate("#ag", VB, "impact-bass-1.mp3", 0.26)
js.append(f'tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, {VB:.3f});')
sai("#ag", T["entao"] + 0.02)
entra("#so", T["entao"], "{ opacity: 0, y: 24 }")
js.append(f'tl.set("#so .big", {{ opacity: 0 }}, {T["entao"]:.3f});')
bate("#so .big", T["sofrer"] - 0.04, "pop.mp3", 0.2)
sai("#so", T["dois"] - 0.05)
# itens da bandeja
lim = [T["dois"] - 0.05, T["batata"] - 0.06, T["refri"] - 0.06, T["preco"] - 0.36]
for k in range(3):
    entra(f"#i{k}", lim[k] + 0.04, "{ opacity: 0, y: 46 }", 'opacity: 1, y: 0, duration: 0.3, ease: "expo.out"', "whoosh-short.mp3", 0.15)
    sai(f"#i{k}", lim[k + 1])
entra("#pr", T["preco"] - 0.34, "{ opacity: 0, y: 24 }")
js.append(f'tl.set("#pr .val", {{ opacity: 0 }}, {T["preco"] - 0.34:.3f});')
bate("#pr .val", T["preco"] - 0.04, "impact-bass-1.mp3", 0.26)
js.append(f'tl.fromTo("#flash", {{ opacity: 0.4 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {T["preco"] - 0.02:.3f});')
entra("#prf", T["preco"] + 0.15, "{ opacity: 0 }", "opacity: 1, duration: 0.25")
sai("#pr", T["sexta"] - 0.05)
sai("#prf", T["sexta"] - 0.05)
# dias
js.append(f'tl.set("#di", {{ opacity: 1 }}, {T["sexta"] - 0.04:.3f});')
for k, d in enumerate(("sexta", "sabado", "domingo")):
    entra(f"#d{k}", T[d] - 0.04, "{ opacity: 0, scale: 0.6 }", 'opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.2)"', "pop.mp3", 0.16)
entra("#dih", T["partir"] - 0.04, "{ opacity: 0, y: 20 }")
sai("#di", T["santo"] - 0.05)
# a casa
bate("#lo", T["santo"], "whoosh-short.mp3", 0.14)
js.append(f'tl.set("#loa", {{ opacity: 0 }}, {T["santo"]:.3f});')
entra("#loa", T["atibaia"] - 0.45, "{ opacity: 0, y: 20 }")
sai("#lo", T["pede"] - 0.05)
# fecho
entra("#fe", T["pede"] - 0.03, "{ opacity: 0, y: 30 }")
entra(".bib-ig", T["link"] - 0.1, "{ opacity: 0, y: 30, scale: 0.94 }", 'opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "expo.out"', "click-soft.mp3", 0.24)
js.append(f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {T["link"] - 0.1:.3f});')
# sombras por trecho: forte onde tem texto grande, leve no food porn
js.append(f'tl.set("#somB", {{ opacity: 0.45 }}, {FOOD:.3f});')
js.append(f'tl.set("#somB", {{ opacity: 1 }}, {VB:.3f});')
js.append(f'tl.set("#somT", {{ opacity: 0.15 }}, {T["dois"] - 0.05:.3f});')
js.append(f'tl.set("#somB", {{ opacity: 0.8 }}, {T["dois"] - 0.05:.3f});')
js.append(f'tl.to("#somT", {{ opacity: 0.72, duration: 0.3 }}, {T["preco"] - 0.4:.3f});')
js.append(f'tl.to("#somB", {{ opacity: 0.3, duration: 0.3 }}, {T["preco"] - 0.4:.3f});')
js.append(f'tl.set("#somB", {{ opacity: 0.85 }}, {T["sexta"] - 0.05:.3f});')
js.append(f'tl.set("#somT", {{ opacity: 0.6 }}, {T["santo"] - 0.05:.3f});')
js.append(f'tl.set("#somT", {{ opacity: 0.72 }}, {T["pede"] - 0.05:.3f});')
js.append(f'tl.set("#somB", {{ opacity: 0.3 }}, {T["pede"] - 0.05:.3f});')

CSS = """
      :root { --acc: #f7c23a; --cre: #f6ead2; --ink: #1a1206; }
      #somT { position: absolute; left: 0; right: 0; top: 0; height: 900px; z-index: 2; background: linear-gradient(180deg, rgba(0,0,0,.74), rgba(0,0,0,.4) 60%, rgba(0,0,0,0)); }
      #somB { position: absolute; left: 0; right: 0; bottom: 0; height: 1060px; z-index: 2; background: linear-gradient(0deg, rgba(0,0,0,.78) 10%, rgba(0,0,0,.52) 60%, rgba(0,0,0,0)); }
      .fita { position: absolute; left: -90px; width: 1260px; height: 92px; z-index: 4; overflow: hidden; background: var(--acc); display: flex; align-items: center;
              border-top: 14px solid; border-bottom: 14px solid; border-image: repeating-linear-gradient(115deg, #17120a 0 34px, #f7c23a 34px 68px) 14; box-shadow: 0 12px 34px rgba(0,0,0,.5); }
      .fita span { font-family: "Anton", sans-serif; font-size: 46px; line-height: 1; color: var(--ink); white-space: nowrap; letter-spacing: 0.03em; }
      #fA { top: 190px; transform: rotate(-4deg); } #fB { top: 1390px; transform: rotate(3deg); }
      .cab { position: absolute; left: 0; right: 0; z-index: 5; display: flex; flex-direction: column; align-items: center; opacity: 0; text-align: center; }
      .big { font-family: "Anton", sans-serif; line-height: 1; color: #fff; text-shadow: 0 8px 34px rgba(0,0,0,.65); white-space: nowrap; }
      .rot { font-family: "Inter", sans-serif; font-weight: 800; font-size: 40px; letter-spacing: 0.14em; color: #fff; text-shadow: 0 2px 14px rgba(0,0,0,.8); white-space: nowrap; }
      .ser { font-family: "Instrument Serif", serif; font-style: italic; color: var(--cre); font-size: 100px; line-height: 1.1; text-shadow: 0 4px 24px rgba(0,0,0,.85), 0 0 6px rgba(0,0,0,.5); white-space: nowrap; }
      #av { top: 400px; }
      .tri { width: 0; height: 0; border-left: 92px solid transparent; border-right: 92px solid transparent; border-bottom: 160px solid var(--acc); position: relative;
             filter: drop-shadow(0 10px 26px rgba(0,0,0,.6)); margin-bottom: 30px; }
      .tri b { position: absolute; left: -40px; width: 80px; top: 34px; text-align: center; font-family: "Anton", sans-serif; font-size: 108px; line-height: 1; color: var(--ink); }
      #av .l1 { font-size: 212px; } #av .l2 { font-size: 262px; color: var(--acc); margin-top: 8px; }
      #avs { margin-top: 26px; font-size: 104px; }
      #cron { position: absolute; left: 50%; top: 1212px; width: 600px; margin-left: -300px; height: 138px; z-index: 5; opacity: 0; display: flex; align-items: center; justify-content: center; gap: 20px;
              border-radius: 999px; background: rgba(12,9,5,.9); border: 3px solid var(--acc); box-shadow: 0 16px 44px rgba(0,0,0,.5); }
      #cron i { width: 24px; height: 24px; border-radius: 50%; background: #ff3b30; flex: none; }
      #cron .ct { font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: 0.04em; color: #fff; white-space: nowrap; }
      #cron .cn { position: relative; width: 190px; height: 84px; }
      #cron .cn b { position: absolute; left: 0; top: 0; opacity: 0; font-family: "Anton", sans-serif; font-weight: 400; font-size: 80px; line-height: 84px; color: var(--acc); white-space: nowrap; }
      #cron .cn small { font-size: 46px; margin-left: 4px; }
      .sus { position: absolute; left: 0; right: 0; top: 210px; text-align: center; z-index: 5; opacity: 0; font-size: 112px; }
      .tag { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 1112px; z-index: 5; opacity: 0; font-family: "Inter", sans-serif; font-weight: 800; font-size: 38px;
             color: var(--ink); background: #fff; padding: 12px 28px; border-radius: 14px; box-shadow: 0 10px 28px rgba(0,0,0,.4); white-space: nowrap; }
      #ag { top: 980px; } #ag .num { font-size: 360px; color: var(--acc); margin-top: 6px; } #ag .seg { font-size: 104px; margin-top: 4px; }
      #so { top: 1010px; } #so .ser { font-size: 120px; } #so .big { font-size: 290px; color: var(--acc); }
      .it { position: absolute; left: 0; right: 0; top: 1190px; z-index: 5; opacity: 0; display: flex; flex-direction: column; align-items: center; }
      .it .big { font-size: 208px; } .it .ser { font-size: 136px; color: var(--acc); margin-top: -8px; text-shadow: 0 0 10px rgba(0,0,0,.95), 0 4px 26px rgba(0,0,0,.95); }
      #pr { top: 170px; } #pr .ser { font-size: 108px; }
      .val { font-family: "Anton", sans-serif; font-size: 278px; line-height: 1.02; color: var(--acc); text-shadow: 0 12px 40px rgba(0,0,0,.65); white-space: nowrap; }
      .faixa { position: absolute; left: 0; right: 0; top: 1430px; text-align: center; z-index: 5; opacity: 0; font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; letter-spacing: 0.02em; color: #fff; text-shadow: 0 2px 16px rgba(0,0,0,.9); }
      #di { top: 1150px; } .dias { display: flex; gap: 22px; }
      .dias span { font-family: "Anton", sans-serif; font-size: 138px; line-height: 1; color: var(--ink); background: var(--acc); padding: 20px 34px 28px; border-radius: 22px; opacity: 0; box-shadow: 0 14px 40px rgba(0,0,0,.45); }
      #dih { opacity: 0; font-size: 118px; margin-top: 18px; }
      #lo { top: 330px; } #lo .big { font-size: 178px; } #lo .ser { font-size: 118px; }
      #fe { top: 170px; } #fe .rot { letter-spacing: 0.03em; font-size: 46px; } #fe .val { margin-top: 12px; }
      .pil { font-family: "Inter", sans-serif; font-weight: 800; font-size: 40px; color: var(--ink); background: var(--cre); padding: 14px 32px; border-radius: 999px; margin-top: 18px; white-space: nowrap; }
      #flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 9; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1430px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 36px 16px 16px; border-radius: 999px; opacity: 0;
                background: rgba(11,9,8,.8); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 800; font-size: 42px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 32px; color: rgba(255,255,255,.86); margin-top: 4px; }
"""
aud = [("voz_a", VA, DUR_A, 1), ("voz_b", VB, DUR_B, 1)]
AUD = "\n        ".join(
    [f'<audio id="{n}" class="clip" src="assets/audio/{n}.wav" data-start="{at:.3f}" data-duration="{d:.3f}" data-track-index="{10 + i}" data-volume="{v}"></audio>' for i, (n, at, d, v) in enumerate(aud)]
    + [f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="{1.6 if a == "riser.mp3" else 0.7}" data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (a, at, v) in enumerate(sfx)])
FONTES = "".join(f'@font-face {{ font-family: "{n}"; src: url("assets/fonts/{a}"); font-weight: {wt}; font-style: {st}; }}\n      ' for n, a, wt, st in [
    ("Inter", "Inter-Medium.ttf", 500, "normal"), ("Inter", "Inter-ExtraBold.ttf", 800, "normal"), ("Anton", "Anton-Regular.ttf", 400, "normal"),
    ("Instrument Serif", "InstrumentSerif-Italic.ttf", 400, "italic")])
NL = "\n        "
NJ = "\n      "
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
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
        {NL.join(H)}
        {AUD}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {NJ.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
json.dump({"VA": VA, "VB": VB, "FOOD": FOOD, "END": END, **T}, open(os.path.join(HERE, "tempos.json"), "w"))
print("duração", END, "| food porn", FOOD, "->", VB, "| aguentou", AGUENTOU, "|", T)
