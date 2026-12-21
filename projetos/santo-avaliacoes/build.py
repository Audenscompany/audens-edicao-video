"""Santo Burger Atibaia (SP): "Lê as avaliações" v1 (18/12/2026).
O print real da página de avaliações do cardápio abre o vídeo; depois cada comentário vira um cartão (mesmo desenho do cardápio,
texto copiado letra por letra) em cima da comida que combina com ele. Fecha com um cartão de avaliação em branco: o seu.
Visual claro: fonte do próprio cardápio (Rubik), branco, azul-marinho e o amarelo da estrela.
Takes de vídeo entram como gravados; só foto tem zoom (a 4x). Uso: python build.py base | python build.py"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "santo-atibaia", "takes")
FPS, VA = 30, 0.05
W = json.load(open(os.path.join(HERE, "narracao_palavras.json"), encoding="utf-8"))


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def t(palavra, n=1):
    k = [w for w in W if w["w"].strip(" .,!?").lower() == palavra]
    return round(VA + k[n - 1]["s"], 3)


def q(x):                       # corte no quadro
    return round(round(x * FPS) / FPS, 4)


DUR_V = dur(os.path.join(HERE, "assets", "audio", "narracao.wav"))
END = q(VA + DUR_V + 1.5)
C = {"pagina": q(t("lê") - 0.04), "priscila": q(t("priscila") - 0.12), "tais": q(t("taís") - 0.12), "iris": q(t("pedido") - 0.12), "quente": q(t("quentinho") - 0.06),
     "ivone": q(t("ivone") - 0.12), "potes": q(t("tinha") - 0.06), "luis": q(t("luís") - 0.2), "salao": q(t("imagina") - 0.05), "santo": q(t("santo") - 0.2),
     "horario": q(t("todo") - 0.06), "fim": q(t("pede") - 0.06)}

DELOGO = "delogo=x=370:y=1205:w=360:h=150,"     # figurinha "100%" queimada no take da montagem (o cartão cobre o lugar)
BASE = [("v", "T04", 0.6, 0.0), ("v", "V_montagem", 8.35, C["priscila"]), ("v", "E22", 3.95, C["tais"]), ("v", "V_montagem", 18.85, C["iris"]),
        ("v", "K05", 2.6, C["quente"]), ("f", "F39", (1.25, 2.05, 0.5, 0.75), C["ivone"]), ("v", "P30", 7.0, C["luis"]), ("v", "D16", 8.3, C["salao"]),
        ("v", "G29", 1.0, C["horario"]), ("f", "F27", (1.0, 1.07, 0.5, 0.55), C["fim"])]


def foto(z0, z1, cx, cy, n):
    z = f"({z0}+({z1}-{z0})*on/{max(n - 1, 1)})"
    return (f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,"
            f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))'"
            f":d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p")


def base():
    foot = os.path.join(HERE, "assets", "footage")
    paths = []
    for i, (tipo, take, ini, t0) in enumerate(BASE):
        t1 = END if i == len(BASE) - 1 else BASE[i + 1][3]
        fr = round(t1 * FPS) - round(t0 * FPS)
        o = os.path.join(foot, f"shot_{i:02d}.mp4")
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


if "base" in sys.argv:
    base()

# ---------------------------------------------------------------- grafismo
js, sfx, H = [], [], []


def entra(sel, at, de="{ opacity: 0, y: 30 }", para='opacity: 1, y: 0, duration: 0.35, ease: "expo.out"', som=None, vol=0.2):
    js.append(f'tl.fromTo("{sel}", {de}, {{ {para}, immediateRender: false }}, {at:.3f});')
    if som:
        sfx.append((som, at, vol))


def some(sel, at):
    js.append(f'tl.set("{sel}", {{ opacity: 0 }}, {at:.3f});')


STAR = '<svg viewBox="0 0 24 24"><path d="M12 1.8c.5 0 .9.3 1.1.7l2.6 5.5 6 .8c1 .1 1.4 1.3.7 2l-4.4 4.2 1.1 6c.2 1-.8 1.7-1.7 1.3L12 19.4l-5.4 2.9c-.9.4-1.9-.3-1.7-1.3l1.1-6L1.600 10.800c-.7-.7-.3-1.900.7-2l6-.8 2.600-5.500c.200-.400.600-.700 1.100-.700z"/></svg>'
CHECK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#15803d"/><path d="M7 12.400l3.400 3.400L17.200 9" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cartao(id_, nome, data, texto, cls=""):
    return (f'<div class="card {cls}" id="{id_}"><div class="top"><b>{nome}</b><span class="ver">{CHECK}Pedido verificado</span></div>'
            f'<div class="mid"><span class="st">{STAR * 5}</span><span class="dt">{data}</span></div><div class="tx">{texto}</div></div>')


# gancho: 1º quadro já com o texto na tela
H.append('<div id="topo"></div><div id="gan"><div class="h1" id="g1">Não acredita</div><div class="h1 am" id="g2">na gente?</div></div>')
js.append('tl.fromTo("#g1", { y: 14 }, { y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, 0);')
js.append(f'tl.fromTo("#g2", {{ scale: 0.94 }}, {{ scale: 1, duration: 0.3, ease: "back.out(1.8)", immediateRender: false }}, {t("gente") - 0.05:.3f});')
sfx.append(("impact-bass-1.mp3", 0.0, 0.16))

# print real: sobe por cima do vídeo correndo de baixo para cima e pousa na nota
P0 = C["pagina"]
POUSO = t("com", 1) - 0.02
K = 1080 / 1170
CY = 355                         # centro da caixa da nota no print (já em 1080 de largura)
H.append('<div id="pag"><div id="rola"><img id="pfull" src="assets/img/print_full.png" alt="" /><img id="ptopo" src="assets/img/print_topo.png" alt="" /><i class="limpa" style="top:-600px;height:850px"></i><i class="limpa" style="top:460px;height:6000px"></i><i class="limpa" style="top:200px;height:300px;width:100px"></i><i class="limpa" style="top:200px;height:300px;left:980px;width:100px"></i></div></div>')
H.append('<div id="conta"><span class="st1">' + STAR + '</span><b id="num">0</b><span>avaliações</span></div>')
H.append('<svg id="circ" viewBox="0 0 640 300"><path d="M 84 168 C 70 70, 250 26, 372 34 C 520 42, 606 96, 588 168 C 570 246, 400 276, 262 262 C 130 250, 52 206, 96 128 C 110 102, 150 76, 196 62" /></svg>')
js.append(f'tl.fromTo("#pag", {{ y: 1920 }}, {{ y: 0, duration: 0.42, ease: "expo.out", immediateRender: false }}, {P0:.3f});')
js.append(f'tl.fromTo("#rola", {{ y: -4300 }}, {{ y: {800 - CY}, duration: {POUSO - P0 + 0.25:.3f}, ease: "power3.inOut", immediateRender: false }}, {P0:.3f});')
js.append(f'tl.fromTo("#rola", {{ scale: 1 }}, {{ scale: 3.1, duration: 0.5, ease: "expo.inOut", immediateRender: false }}, {POUSO + 0.12:.3f});')
js.append(f'tl.fromTo(".limpa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power1.out", immediateRender: false }}, {POUSO + 0.14:.3f});')   # só a nota fica na tela
entra("#conta", P0 + 0.35, "{ opacity: 0, y: 60, scale: 0.9 }", 'opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)"', "whoosh-short.mp3", 0.2)
js.append(f'const nn = {{ v: 0 }}; const el = document.getElementById("num"); tl.fromTo(nn, {{ v: 0 }}, {{ v: 244, duration: {t("quatro", 1) + 0.2 - P0 - 0.35:.3f}, ease: "power2.out", immediateRender: false, onUpdate: () => {{ el.textContent = Math.round(nn.v); }} }}, {P0 + 0.35:.3f});')
js.append(f'tl.to("#conta", {{ opacity: 0, y: 40, duration: 0.2, ease: "power2.in" }}, {POUSO + 0.1:.3f});')
sfx += [("whoosh-short.mp3", P0, 0.26), ("impact-bass-2.mp3", POUSO + 0.36, 0.2), ("sparkle.mp3", t("vírgula"), 0.2)]
js.append(f'tl.set("#circ", {{ opacity: 1 }}, {t("vírgula") - 0.1:.3f});')
js.append(f'tl.fromTo("#circ path", {{ strokeDashoffset: 1900 }}, {{ strokeDashoffset: 0, duration: 0.55, ease: "power2.inOut", immediateRender: false }}, {t("vírgula") - 0.1:.3f});')
some("#pag", C["priscila"])
some("#circ", C["priscila"])
some("#topo", C["pagina"] + 0.45)
some("#gan", C["pagina"] + 0.45)

# depoimentos: texto exatamente como está no cardápio; <i> = trecho marcado quando a voz chega nele
M = '<i class="mk">{}</i>'
CARDS = [
    ("c0", "Priscila", "25 de novembro de 2026", "Uma delícia! " + M.format("O melhor de Atibaia."), "g", C["priscila"], C["tais"], t("melhor"), 0.7),
    ("c1", "Tais", "24 de agosto de 2026", "Depois que experimentei a primeira vez, " + M.format("foi amor a primeira mordida") + " kkkk", "m", C["tais"], C["iris"], t("foi"), 0.95),
    ("c2", "Iris", "21 de novembro de 2026", "Amamos nosso pedido! " + M.format("Chegou super rápido e estava quentinho!"), "m", C["iris"], C["ivone"], t("chegou"), 1.35),
    ("c3", "Ivone", "25 de setembro de 2026", "A maionese é muito boa ,só um potinho é pouco,<i class='mk'>tinha que ser uns 6</i> 😋🫣kk", "m", C["ivone"], C["luis"], t("tinha"), 0.6),
    ("c4", "Luís", "30 de outubro de 2026", "Hambúrguer sensacional, batata maravilhosa, muito bom mesmo. " + M.format("Se no delivery já é bom imagina no salão."), "p", C["luis"], C["santo"], t("se"), 2.2),
]
H.append('<div id="baixo"></div><div id="claro"></div>')
js.append(f'tl.set("#baixo", {{ opacity: 1 }}, {C["priscila"]:.3f});')
for i in range(6):
    H.append(f'<img class="pote" id="p{i}" src="assets/img/pote.png" alt="" style="left:{98 + (i % 3) * 302}px;top:{330 + (i // 3) * 302}px" />')
for id_, nome, data, tx, cls, a, z, mk, dm in CARDS:
    H.append(cartao(id_, nome, data, tx, cls))
    entra(f"#{id_}", a + 0.04, "{ opacity: 0, y: 170, rotation: 2.5, scale: 0.94 }", 'opacity: 1, y: 0, rotation: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)"', "pop.mp3", 0.22)
    js.append(f'tl.fromTo("#{id_} .st svg", {{ scale: 0 }}, {{ scale: 1, duration: 0.28, stagger: 0.05, ease: "back.out(2.6)", immediateRender: false }}, {a + 0.2:.3f});')
    js.append(f'tl.fromTo("#{id_} .mk", {{ backgroundSize: "0% 100%" }}, {{ backgroundSize: "100% 100%", duration: {dm}, ease: "power1.inOut", immediateRender: false }}, {mk - 0.04:.3f});')
    some(f"#{id_}", z)

# seis potinhos
js.append(f'tl.set("#claro", {{ opacity: 1 }}, {C["potes"]:.3f});')
ult = t("seis") + 0.02
for i in range(6):
    at = C["potes"] + 0.02 + (ult - C["potes"]) * i / 5
    entra(f"#p{i}", at, "{ opacity: 0, scale: 0.3, rotation: -40 }", f'opacity: 1, scale: 1, rotation: {(-8, 14, -20, 30, 5, -14)[i]}, duration: 0.34, ease: "back.out(2)"', "click.mp3", 0.2)
for s in ["#claro"] + [f"#p{i}" for i in range(6)]:
    some(s, C["luis"])

# mural: comentários curtos reais (todos 5 estrelas, conferidos um a um na página) + a casa
MURAL = [("Maycon", "amooo essa hamburgueria"), ("Gerson", "Vou pedir novamente com certeza!!!!!"), ("Izabela", "Sabor maravilhoso, atenciosos e ágeis"), ("Gustavo", "Muito saboroso! Entrega rápida."),
         ("Christiano", "Um dos melhores lanches que ja comi."), ("Rob", "Burger foi muito saboroso! Parabens!"), ("Raquel", "Superou as expectativas!"), ("Thiago", "Melhor de Atibaia"),
         ("Carlos", "Excelente!!!"), ("Guilherme", "Melhor custo e Benefício da cidade"), ("Maria", "Grata surpresa!"), ("Edson", "Excelente"),
         ("Leiliane", "Qualidade maravilhosa"), ("Matheus", "Os melhores!"), ("Neide", "Gostamos demais dos lanches."), ("Camila", "Suculento delicioso 🤤"),
         ("Francielly", "Simplesmente Maravilhoso"), ("Shirley", "Delicioso!!!"), ("Renato", "Excelente qualidade"), ("Luciana", "Lanche é muito bom"),
         ("Celina", "Tudo muito bom😋"), ("Vivian", "Adoramos"), ("Paula", "Gostamos muito!!"), ("Marcos", "Ótimo lanche")]      # 24 pessoas/comentários diferentes
mini = lambda n, x: f'<div class="mini"><div><b>{n}</b><span class="st">{STAR * 5}</span></div><p>{x}</p></div>'
H.append('<div id="mural"><div class="col" id="m0">' + "".join(mini(*x) for x in MURAL[0::2]) + '</div><div class="col" id="m1">' + "".join(mini(*x) for x in MURAL[1::2]) +
         '</div><div id="veu"></div><div id="casa"><img src="assets/img/logo.jpg" alt="" /><div class="nt"><b>4,9</b><span class="st">' + STAR * 5 + '</span></div><div class="onde">aqui em Atibaia</div></div></div>')
js.append(f'tl.set("#mural", {{ opacity: 1 }}, {C["santo"]:.3f});')
js.append(f'tl.set("#baixo", {{ opacity: 0 }}, {C["santo"]:.3f});')
d = C["horario"] - C["santo"]
js.append(f'tl.fromTo("#m0", {{ y: 0 }}, {{ y: -420, duration: {d:.3f}, ease: "power1.out", immediateRender: false }}, {C["santo"]:.3f});')
js.append(f'tl.fromTo("#m1", {{ y: -460 }}, {{ y: -60, duration: {d:.3f}, ease: "power1.out", immediateRender: false }}, {C["santo"]:.3f});')
entra("#casa img", C["santo"] + 0.02, "{ opacity: 0, scale: 0.5 }", 'opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)"', "impact-bass-1.mp3", 0.2)
entra("#casa .nt", C["santo"] + 0.25, som="sparkle.mp3", vol=0.14)
entra("#casa .onde", t("aqui") - 0.05)
some("#mural", C["horario"])

# dias da semana
DIAS = [("seg", 1), ("ter", 0), ("qua", 1), ("qui", 1), ("sex", 1), ("sáb", 1), ("dom", 1)]
H.append('<div id="hora"><div class="h1" id="h1a">Todo dia,</div><div class="h1 am" id="h1b">a partir das 18h</div><div class="dias">' +
         "".join(f'<span class="{"on" if o else "off"}" id="d{i}">{n}</span>' for i, (n, o) in enumerate(DIAS)) + '</div><div id="terca">terça a gente descansa</div></div>')
js.append(f'tl.set("#topo", {{ opacity: 1 }}, {C["horario"]:.3f});')
js.append(f'tl.set("#hora", {{ opacity: 1 }}, {C["horario"]:.3f});')
entra("#h1a", C["horario"] + 0.02)
entra("#h1b", t("partir") - 0.12)
js.append(f'tl.fromTo(".dias span", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, stagger: 0.07, ease: "back.out(2)", immediateRender: false }}, {C["horario"] + 0.25:.3f});')
sfx.append(("pop.mp3", C["horario"] + 0.3, 0.16))
js.append(f'tl.to("#d1", {{ backgroundColor: "rgba(17,24,39,0.82)", color: "#9ca3af", scale: 0.86, duration: 0.25, ease: "power2.out" }}, {t("menos") - 0.02:.3f});')
js.append(f'tl.fromTo("#d1 ", {{ "--r": 0 }}, {{ "--r": 1, duration: 0.25, ease: "power2.out", immediateRender: false }}, {t("menos") + 0.05:.3f});')
entra("#terca", t("menos") + 0.05, som="click-soft.mp3", vol=0.2)
some("#hora", C["fim"])

# fecho: a avaliação em branco é a sua
H.append(f'<div class="card" id="voce"><div class="top"><b>Você</b><span class="ver cz">Próximo pedido</span></div><div class="mid"><span class="st vz">{STAR * 5}</span></div>'
         '<div class="tx ph">Escreva sua avaliação<u id="cur"></u></div></div>')
H.append('<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
         '<div><div class="bib-ig-handle">@santoburgeratibaia</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>')
js.append(f'tl.set("#topo", {{ opacity: 0.5 }}, {C["fim"]:.3f});')
entra(".bib-ig", t("link") - 0.15, "{ opacity: 0, y: 30, scale: 0.94 }", 'opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out"', "click-soft.mp3", 0.24)
js.append(f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out", immediateRender: false }}, {t("link") - 0.15:.3f});')
VO = t("depois") - 0.1
entra("#voce", VO, "{ opacity: 0, y: -120, rotation: -2, scale: 0.94 }", 'opacity: 1, y: 0, rotation: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)"', "pop.mp3", 0.22)
for k in range(5):
    at = t("avaliação") + k * 0.12
    js.append(f'tl.to("#voce .st svg:nth-child({k + 1})", {{ fill: "#ffcd3c", duration: 0.1 }}, {at:.3f});')
    js.append(f'tl.fromTo("#voce .st svg:nth-child({k + 1})", {{ scale: 1 }}, {{ scale: 1.3, duration: 0.09, yoyo: true, repeat: 1, immediateRender: false }}, {at:.3f});')
    sfx.append(("click.mp3", at, 0.16))
sfx.append(("sparkle.mp3", t("avaliação") + 0.6, 0.18))
x = VO
while x < END:
    js.append(f'tl.set("#cur", {{ opacity: 0 }}, {x + 0.4:.2f});')
    js.append(f'tl.set("#cur", {{ opacity: 1 }}, {x + 0.8:.2f});')
    x += 0.8

CSS = """
      :root { --nav: #111827; --am: #ffcd3c; }
      #root { font-family: "Rubik", sans-serif; color: var(--nav); }
      svg { display: block; }
      #topo { position: absolute; left: 0; right: 0; top: 0; height: 1000px; z-index: 2; background: linear-gradient(180deg, rgba(8,12,20,.72), rgba(8,12,20,.46) 58%, rgba(8,12,20,0)); }
      #baixo { position: absolute; left: 0; right: 0; bottom: 0; height: 900px; z-index: 2; opacity: 0; background: linear-gradient(0deg, rgba(8,12,20,.5), rgba(8,12,20,0)); }
      .h1 { font-weight: 800; font-size: 148px; line-height: 1.04; letter-spacing: -0.035em; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.35); white-space: nowrap; }
      .am { color: var(--am); }
      #gan { position: absolute; left: 0; right: 0; top: 300px; z-index: 3; text-align: center; }
      #pag { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 4; background: #fff; overflow: hidden; transform: translateY(1920px); box-shadow: 0 -20px 60px rgba(0,0,0,.35); }
      #rola { position: absolute; left: 0; top: 0; width: 1080px; transform-origin: 540px 355px; }
      #rola img { position: absolute; left: 0; top: 0; width: 1080px; display: block; }
      #conta { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 1330px; z-index: 5; opacity: 0; display: flex; align-items: center; gap: 18px; padding: 26px 48px 26px 38px;
               border-radius: 999px; background: var(--nav); color: #fff; font-size: 56px; font-weight: 500; box-shadow: 0 24px 60px rgba(17,24,39,.35); }
      #conta b { font-weight: 800; min-width: 116px; text-align: right; font-variant-numeric: tabular-nums; } #conta .st1 svg { width: 60px; height: 60px; fill: var(--am); }
      .limpa { position: absolute; left: 0; width: 1080px; background: #fff; opacity: 0; }
      #circ { position: absolute; left: 155px; top: 630px; width: 794px; height: 372px; z-index: 5; opacity: 0; }
      #circ path { fill: none; stroke: var(--am); stroke-width: 13; stroke-linecap: round; stroke-dasharray: 1900; stroke-dashoffset: 1900; }
      .card { position: absolute; left: 60px; width: 960px; bottom: 370px; box-sizing: border-box; z-index: 6; opacity: 0; background: #fff; border-radius: 44px; padding: 44px 50px 50px; box-shadow: 0 30px 80px rgba(8,12,20,.38); }
      .card .top { display: flex; align-items: center; gap: 22px; } .card .top b { font-weight: 700; font-size: 54px; letter-spacing: -0.01em; }
      .ver { display: inline-flex; align-items: center; gap: 10px; font-weight: 500; font-size: 32px; color: #15803d; background: #edfdf3; border-radius: 999px; padding: 9px 22px 9px 14px; white-space: nowrap; }
      .ver svg { width: 34px; height: 34px; } .ver.cz { color: #6b7280; background: #f3f4f6; padding: 9px 24px; }
      .mid { display: flex; align-items: center; justify-content: space-between; margin-top: 16px; } .dt { font-size: 30px; color: #6b7280; white-space: nowrap; }
      .st { display: inline-flex; gap: 8px; } .st svg { width: 54px; height: 54px; fill: var(--am); }
      .tx { margin-top: 24px; font-weight: 500; font-size: 54px; line-height: 1.26; letter-spacing: -0.012em; color: #1f2937; text-wrap: pretty; }
      .g .tx { font-size: 84px; line-height: 1.16; } .m .tx { font-size: 62px; line-height: 1.24; } .p .tx { font-size: 50px; }
      .mk { font-style: normal; background: linear-gradient(#ffdf7a, #ffdf7a) no-repeat 0 0; background-size: 0% 100%; border-radius: 8px; }
      #claro { position: absolute; inset: 0; z-index: 3; opacity: 0; background: #e9f4f8; }
      .pote { position: absolute; width: 280px; height: 280px; z-index: 4; opacity: 0; filter: drop-shadow(0 18px 24px rgba(17,24,39,.28)); }
      #mural { position: absolute; inset: 0; z-index: 4; opacity: 0; background: #e9f4f8; overflow: hidden; }
      .col { position: absolute; top: 40px; width: 490px; display: flex; flex-direction: column; gap: 28px; } #m0 { left: 36px; } #m1 { left: 554px; }
      .mini { background: #fff; border-radius: 30px; padding: 30px 32px; box-shadow: 0 10px 30px rgba(17,24,39,.08); } .mini > div { display: flex; justify-content: space-between; align-items: center; }
      .mini b { font-size: 36px; font-weight: 700; } .mini .st { gap: 3px; } .mini .st svg { width: 32px; height: 32px; } .mini p { margin: 14px 0 0; font-size: 38px; line-height: 1.25; color: #374151; }
      #veu { position: absolute; inset: 0; background: radial-gradient(ellipse 660px 640px at 540px 880px, rgba(233,244,248,1) 64%, rgba(233,244,248,.8) 80%, rgba(233,244,248,0) 100%); }
      #casa { position: absolute; left: 0; right: 0; top: 540px; display: flex; flex-direction: column; align-items: center; }
      #casa img { width: 400px; height: 400px; border-radius: 50%; border: 12px solid #fff; box-shadow: 0 24px 60px rgba(17,24,39,.22); }
      .nt { display: flex; align-items: center; gap: 24px; margin-top: 30px; } .nt b { font-weight: 800; font-size: 128px; line-height: 1; letter-spacing: -0.03em; } .nt .st svg { width: 70px; height: 70px; }
      .onde { font-weight: 500; font-size: 60px; color: #374151; margin-top: 10px; }
      #hora { position: absolute; left: 0; right: 0; top: 300px; z-index: 5; opacity: 0; text-align: center; } #hora .h1 { font-size: 128px; }
      .dias { display: flex; justify-content: center; gap: 14px; margin-top: 46px; }
      .dias span { position: relative; width: 126px; height: 126px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 44px; background: #fff; color: var(--nav); box-shadow: 0 10px 30px rgba(0,0,0,.25); }
      #d1 { --r: 0; } #d1::after { content: ""; position: absolute; left: 16px; right: 16px; top: 60px; height: 6px; border-radius: 3px; background: var(--am); transform: rotate(-32deg) scaleX(var(--r)); }
      #terca { margin-top: 30px; font-weight: 500; font-size: 48px; color: #fff; text-shadow: 0 3px 16px rgba(0,0,0,.6); opacity: 0; }
      #voce { bottom: auto; top: 270px; } .vz svg { fill: #e5e7eb !important; width: 92px; height: 92px; } #voce .vz svg { width: 96px; height: 96px; } .ph { color: #9ca3af; }
      #cur { display: inline-block; width: 5px; height: 56px; background: var(--nav); margin-left: 6px; vertical-align: -8px; }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1430px; display: flex; justify-content: center; z-index: 7; }
      .bib-ig { display: flex; align-items: center; gap: 22px; padding: 16px 40px 16px 16px; border-radius: 999px; opacity: 0; background: #fff; box-shadow: 0 24px 60px rgba(8,12,20,.4); }
      .bib-ig-ring { width: 124px; height: 124px; box-sizing: border-box; border-radius: 50%; padding: 5px; flex: none; background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; box-sizing: border-box; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #fff; object-fit: cover; }
      .bib-ig-handle { font-weight: 700; font-size: 46px; letter-spacing: -0.015em; white-space: nowrap; } .bib-ig-sub { font-size: 34px; color: #4b5563; margin-top: 4px; }
""".replace(".vz svg { fill: #e5e7eb !important; width: 92px; height: 92px; } #voce .vz svg {", "#voce .vz svg { fill: #e5e7eb;")
AUD = "\n        ".join(
    [f'<audio id="voz" class="clip" src="assets/audio/narracao.wav" data-start="{VA}" data-duration="{DUR_V:.3f}" data-track-index="10" data-volume="1"></audio>']
    + [f'<audio id="sx{i}" class="clip" src="assets/audio/sfx/{a}" data-start="{max(at, 0):.3f}" data-duration="0.7" data-track-index="{30 + i}" data-volume="{v}"></audio>' for i, (a, at, v) in enumerate(sfx)])
NL, NJ = "\n        ", "\n      "
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Rubik"; src: url("assets/fonts/Rubik.woff2"); font-weight: 300 900; font-style: normal; }}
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
print("duração", END, C)
