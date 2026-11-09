"""Gera o index.html (HyperFrames) com legendas e letreiros brancos sobre a base do Jefferson.

Legenda: Inter SemiBold em caixa normal, branca, 2 a 4 palavras; a palavra acende quando é dita.
Nos momentos-chave a legenda some e entra um letreiro editorial branco (rótulo mono espaçado +
título Inter Bold + itálico Instrument Serif colado embaixo). Tempos vêm da transcrição do bruto
(transcricao.json) convertidos para a linha do tempo da base (cortes.json).
Uso: python build_overlay.py
"""
import html
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HOLD = 1.4  # quadro final segurado depois do "Valeu!"

CORRIGE = {"Zoniburg": "Zone Burger", "Gastromit": "Gastro Meat", "Averdoce": "agridoce"}

cortes = json.load(open(os.path.join(HERE, "cortes.json"), encoding="utf-8"))
TRECHOS = cortes["trechos"]
DUR = round(cortes["duracao"] + HOLD, 3)


def tl(t):
    """Tempo do bruto -> tempo na base. Caindo numa pausa cortada, vai para o início do trecho seguinte."""
    for m in TRECHOS:
        if t < m["src1"]:
            return round(m["t0"] + max(0.0, t - m["src0"]), 3)
    return round(TRECHOS[-1]["t0"] + TRECHOS[-1]["src1"] - TRECHOS[-1]["src0"], 3)


def palavras():
    out = []
    for s in json.load(open(os.path.join(HERE, "transcricao.json"), encoding="utf-8")):
        for w in s["words"]:
            if w["s"] < TRECHOS[0]["src0"] - 0.3:
                continue
            txt = w["w"].strip()
            if txt == "%" and out:  # "100" + "%"
                out[-1]["w"] += "%"
                out[-1]["e"] = w["e"]
                continue
            for k, v in CORRIGE.items():
                txt = txt.replace(k, v)
            out.append({"w": txt, "s": w["s"], "e": w["e"]})
    return out


W = palavras()


def idx(texto, depois=0.0):
    """Índice da primeira palavra que começa com `texto` depois de `depois` (tempo do bruto)."""
    for i, w in enumerate(W):
        if w["s"] >= depois and re.sub(r"[^\wÀ-ú%]", "", w["w"]).lower() == texto.lower():
            return i
    raise KeyError(texto)


# Letreiros: (id, palavra inicial, palavra final, depois de) — as legendas desse trecho dão lugar ao letreiro
LETREIROS = [
    ("lt_nome", ("Jefferson", 50), ("falando", 50)),
    ("lt_mudamos", ("Mudamos", 57), ("carne", 57.5)),
    ("lt_antes", ("Antes", 58.5), ("artesanal", 62)),
    ("lt_gastro", ("Nosso", 74.5), ("artesanal", 78)),
    ("lt_angus", ("Ela", 79), ("angus", 82.3)),
    ("lt_maciez", ("Ele", 82.8), ("carne", 86.5)),
    ("lt_menu", ("O", 95.4), ("bola", 102)),
    ("lt_fim", ("Valeu", 104.9), ("Valeu", 104.9)),
]
JANELAS = {}
for nome, (pa, da), (pb, db) in LETREIROS:
    JANELAS[nome] = (idx(pa, da), idx(pb, db))
COBERTAS = {i for a, b in JANELAS.values() for i in range(a, b + 1)}


def t_ini(i):
    return tl(W[i]["s"])


def t_fim(i):
    return tl(W[i]["e"])


def lt_ini(nome):
    # o fecho entra um pouco depois da última legenda sair
    return t_ini(JANELAS[nome][0]) + (0.08 if nome == "lt_fim" else -0.08)


def lt_fim_t(nome):
    a, b = JANELAS[nome]
    if nome == "lt_fim":
        return DUR
    t1 = t_fim(b) + 0.2
    seguinte = [n for n in JANELAS if JANELAS[n][0] > b]
    if seguinte:  # sai antes do próximo letreiro entrar
        t1 = min(t1, lt_ini(seguinte[0]) - 0.04)
    return t1


LT_INT = sorted((lt_ini(n), lt_fim_t(n)) for n in JANELAS)


# ---------- legendas ----------
def grupos():
    """Frases (pausa, pontuação ou maiúscula) divididas em pedaços equilibrados de até ~4 palavras."""
    frases, cur = [], []
    for i, w in enumerate(W):
        if i in COBERTAS:
            if cur:
                frases.append(cur)
                cur = []
            continue
        if cur:
            gap = W[i]["s"] - W[cur[-1]]["e"]
            nova_frase = w["w"][:1].isupper() and not w["w"].startswith(("Zone", "Gastro"))
            if gap > 0.3 or nova_frase or re.search(r"[,.?!]$", W[cur[-1]]["w"]):
                frases.append(cur)
                cur = []
        cur.append(i)
    if cur:
        frases.append(cur)
    gs = []
    for f in frases:
        chars = sum(len(W[j]["w"]) + 1 for j in f)
        n = max(math.ceil(len(f) / 4), math.ceil(chars / 24))
        tam = [len(f) // n + (1 if k < len(f) % n else 0) for k in range(n)]
        k = 0
        for t in tam:
            gs.append(f[k:k + t])
            k += t
    return gs


def limpa(txt):
    return txt.rstrip(",.")


caps, caps_js = [], []
G = grupos()
for k, g in enumerate(G):
    t0 = max(0.0, t_ini(g[0]) - 0.06)
    nxt = t_ini(G[k + 1][0]) - 0.06 if k + 1 < len(G) else DUR
    t1 = min(nxt, t_fim(g[-1]) + 0.45)
    # legenda e letreiro nunca dividem a tela: espera o letreiro sair e some antes do próximo entrar
    for a, b in LT_INT:
        if a <= t0 < b:
            t0 = b + 0.02
        if t0 < a < t1 + 0.05:
            t1 = a - 0.05
    spans = " ".join(f'<span class="cw" id="w{i}">{html.escape(limpa(W[i]["w"]))}</span>' for i in g)
    caps.append(f'<div id="cap{k}" class="clip cap" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                f'data-track-index="5" data-track-kind="captions"><p>{spans}</p></div>')
    caps_js.append(f'tl.fromTo("#cap{k} p", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {t0:.3f});')
    caps_js.append(f'tl.to("#cap{k} p", {{ opacity: 0, duration: 0.12, ease: "power1.in" }}, {max(t0 + 0.21, t1 - 0.13):.3f});')
    for i in g:
        caps_js.append(f'tl.to("#w{i}", {{ opacity: 1, duration: 0.1, ease: "none" }}, {max(t0, t_ini(i) - 0.02):.3f});')


# ---------- letreiros ----------
def bloco(nome, inner):
    t0, t1 = round(lt_ini(nome), 3), round(lt_fim_t(nome), 3)
    return (t0, t1, f'<div id="{nome}" class="clip layer lt" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                    f'data-track-index="3" data-track-kind="graphics"><div class="scrim"></div><div class="lock">{inner}</div></div>')


def w_at(texto, depois):
    return t_ini(idx(texto, depois))


LT_HTML, LT_JS = [], []


def entra(sel, t, dy=26, dur=0.5):
    LT_JS.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: {dy}, filter: "blur(8px)" }}, '
                 f'{{ opacity: 1, y: 0, filter: "blur(0px)", duration: {dur}, ease: "expo.out" }}, {t:.3f});')


def sai(nome, t1):
    LT_JS.append(f'tl.to("#{nome} .lock, #{nome} .scrim", {{ opacity: 0, duration: 0.22, ease: "power2.in" }}, {t1 - 0.24:.3f});')


def scrim(nome, t0):
    LT_JS.append(f'tl.fromTo("#{nome} .scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power2.out" }}, {t0:.3f});')


def rule(sel, t):
    LT_JS.append(f'tl.fromTo("{sel}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, {t:.3f});')


# 1. Jefferson · Zone Burger
t0, t1, h = bloco("lt_nome", '<div class="lab"><i class="rl"></i>Jefferson</div><div class="ttl">Zone Burger</div>')
LT_HTML.append(h); scrim("lt_nome", t0); rule("#lt_nome .rl", t0); entra("#lt_nome .lab", t0)
entra("#lt_nome .ttl", t0 + 0.1); sai("lt_nome", t1)

# 2. Mudamos a nossa carne
t0, t1, h = bloco("lt_mudamos", '<div class="lab"><i class="rl"></i>Novidade na cozinha</div><div class="ttl">Mudamos</div>'
                                '<div class="it">a nossa carne.</div>')
LT_HTML.append(h); scrim("lt_mudamos", t0); rule("#lt_mudamos .rl", t0); entra("#lt_mudamos .lab", t0)
entra("#lt_mudamos .ttl", t0 + 0.06); entra("#lt_mudamos .it", t0 + 0.16); sai("lt_mudamos", t1)

# 3. Antes premium -> agora 100% artesanal
t0, t1, h = bloco("lt_antes", '<div class="row r1"><div class="lab"><i class="rl"></i>Antes</div><div class="mid"><span class="strike">carne premium</span></div></div>'
                              '<div class="row r2"><div class="lab"><i class="rl"></i>Agora</div><div class="ttl">100%</div><div class="it">artesanal.</div></div>')
LT_HTML.append(h); scrim("lt_antes", t0)
rule("#lt_antes .r1 .rl", t0); entra("#lt_antes .r1 .lab", t0); entra("#lt_antes .r1 .mid", w_at("carne", 60.3) - 0.1)
t_agora = w_at("Agora", 60.9)
LT_JS.append(f'tl.fromTo("#lt_antes .strike", {{ "--s": 0 }}, {{ "--s": 1, duration: 0.35, ease: "power2.inOut" }}, {t_agora - 0.05:.3f});')
LT_JS.append(f'tl.to("#lt_antes .r1", {{ opacity: 0.45, duration: 0.3 }}, {t_agora + 0.2:.3f});')
rule("#lt_antes .r2 .rl", t_agora); entra("#lt_antes .r2 .lab", t_agora)
entra("#lt_antes .r2 .ttl", w_at("100%", 61.5) - 0.06); entra("#lt_antes .r2 .it", w_at("artesanal", 62) - 0.08); sai("lt_antes", t1)

# 4. Novo fornecedor Gastro Meat
t0, t1, h = bloco("lt_gastro", '<div class="lab"><i class="rl"></i>Novo fornecedor</div><div class="ttl">Gastro Meat</div>'
                               '<div class="it">carne 100% artesanal.</div>')
LT_HTML.append(h); scrim("lt_gastro", t0); rule("#lt_gastro .rl", t0); entra("#lt_gastro .lab", t0)
entra("#lt_gastro .ttl", w_at("GastroMeat", 76) - 0.08); entra("#lt_gastro .it", w_at("carne", 76.9) - 0.08); sai("lt_gastro", t1)

# 5. Gordura angus
t0, t1, h = bloco("lt_angus", '<div class="lab"><i class="rl"></i>Vem com</div><div class="ttl">Gordura</div><div class="it">angus.</div>')
LT_HTML.append(h); scrim("lt_angus", t0); rule("#lt_angus .rl", t0); entra("#lt_angus .lab", t0)
entra("#lt_angus .ttl", w_at("gordura", 80.5) - 0.08); entra("#lt_angus .it", w_at("angus", 81.2) - 0.06)
t_rep = w_at("Gordura", 81.8)
LT_JS.append(f'tl.fromTo("#lt_angus .ttl, #lt_angus .it", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }}, {t_rep:.3f});')
sai("lt_angus", t1)

# 6. Suculência e maciez
t0, t1, h = bloco("lt_maciez", '<div class="lab"><i class="rl"></i>Na sua carne</div><div class="ttl">Suculência</div><div class="it">e maciez.</div>')
LT_HTML.append(h); scrim("lt_maciez", t0); rule("#lt_maciez .rl", t0); entra("#lt_maciez .lab", t0)
entra("#lt_maciez .ttl", w_at("suculência", 83.5) - 0.12); entra("#lt_maciez .it", w_at("maciez", 85) - 0.1); sai("lt_maciez", t1)

# 7. Cardápio: celular com a página de cada burger (fotos, preços e descrições do cardapioweb.com/zone_burger)
def item(n, foto, nome, desc, preco, extra=""):
    return (f'<div class="item" id="it{n}"><div class="foto"><img src="assets/menu/{foto}" />{extra}</div><div class="info">'
            f'<span class="tag">Novidade</span><h3>{nome}</h3><p>{desc}</p>'
            f'<div class="compra"><span class="preco">{preco}</span><span class="btn">Adicionar</span></div></div></div>')


t0, t1 = round(lt_ini("lt_menu"), 3), round(lt_fim_t("lt_menu"), 3)
LT_HTML.append(
    f'<div id="lt_menu" class="clip layer lt" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="3" '
    'data-track-kind="graphics"><div class="veu"></div><div class="phone"><div class="screen">'
    '<div class="sbar"><span>18:00</span><span class="ic"><i></i><i></i><i></i></span></div>'
    '<div class="loja"><img src="assets/menu/logo.jpg" /><div><b>Zone Burger</b><small>Tijuca · Rio de Janeiro</small></div></div>'
    '<div class="trilho">'
    + item(1, "coalho.png", "Zone Coalho", "Brioche selado na chapa, blend 140g, queijo coalho grelhado, maionese defumada e vinagrete.", "R$ 29,90")
    + item(2, "mussarela.png", "Zone Mussarela", "Brioche selado na chapa, blend 140g, mussarela empanada, bacon e geleia de pimenta.", "R$ 34,90",
           '<span class="chip">Geleia de pimenta <em>agridoce</em></span>')
    + '</div></div></div></div>')
t_coalho, t_muss, t_agri = t0 + 0.3, w_at("Mussarela", 97) - 0.05, w_at("agridoce", 100)  # Coalho já entra com o celular
LT_JS.append(f'tl.fromTo("#lt_menu .veu", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "power2.out" }}, {t0:.3f});')
LT_JS.append(f'tl.fromTo("#lt_menu .phone", {{ y: 1100, rotation: 7, scale: 0.92 }}, {{ y: 0, rotation: -2, scale: 0.92, duration: 0.85, ease: "expo.out" }}, {t0:.3f});')
LT_JS.append(f'tl.to("#lt_menu .phone", {{ rotation: 1.5, y: -14, duration: {t1 - t0 - 1.45:.2f}, ease: "sine.inOut" }}, {t0 + 0.85:.3f});')
LT_JS.append(f'tl.fromTo("#it1 .foto img", {{ scale: 1.25 }}, {{ scale: 1, duration: 1.2, ease: "expo.out" }}, {t0 + 0.1:.3f});')
LT_JS.append(f'tl.fromTo("#it1 .info > *", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", stagger: 0.07 }}, {t_coalho - 0.3:.3f});')
LT_JS.append(f'tl.fromTo("#lt_menu .trilho", {{ x: 0 }}, {{ x: -532, duration: 0.6, ease: "power3.inOut" }}, {t_muss - 0.3:.3f});')
LT_JS.append(f'tl.fromTo("#it2 .foto img", {{ scale: 1.25 }}, {{ scale: 1, duration: 1.2, ease: "expo.out" }}, {t_muss - 0.2:.3f});')
LT_JS.append(f'tl.fromTo("#it2 .info > *", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", stagger: 0.07 }}, {t_muss:.3f});')
LT_JS.append(f'tl.fromTo("#it2 .chip", {{ opacity: 0, scale: 0.4, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: 0.45, ease: "back.out(2.4)" }}, {t_agri - 0.08:.3f});')
LT_JS.append(f'tl.fromTo("#it2 .btn", {{ scale: 1 }}, {{ scale: 0.9, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.inOut" }}, {t_agri + 0.9:.3f});')
LT_JS.append(f'tl.to("#lt_menu .phone", {{ y: 1100, rotation: -6, duration: 0.5, ease: "power3.in" }}, {t1 - 0.52:.3f});')
LT_JS.append(f'tl.to("#lt_menu .veu", {{ opacity: 0, duration: 0.4 }}, {t1 - 0.42:.3f});')

# 8. Fecho: marca segurada no quadro final
t0 = lt_ini("lt_fim")
LT_HTML.append(f'<div id="lt_fim" class="clip layer lt" data-start="{t0:.3f}" data-duration="{DUR - t0:.3f}" data-track-index="3" '
               f'data-track-kind="graphics"><div class="scrim"></div><div class="lock">'
               '<div class="lab"><i class="rl"></i>Carne 100% artesanal</div><div class="ttl">Zone Burger</div>'
               '<div class="it">te esperamos no cardápio.</div></div></div>')
scrim("lt_fim", t0); rule("#lt_fim .rl", t0); entra("#lt_fim .lab", t0); entra("#lt_fim .ttl", t0 + 0.12); entra("#lt_fim .it", t0 + 0.3)
LT_JS.append(f'tl.to("#fade", {{ opacity: 0.35, duration: 0.8, ease: "power1.inOut" }}, {t0:.3f});')

# ---------- sons dos títulos (discretos: acentos, não competem com a voz) ----------
SFX_DUR = {"whoosh-short": 0.57, "click-soft": 0.36, "pop": 0.72, "impact-bass-1": 2.1, "impact-bass-2": 2.5, "sparkle": 1.8}
SONS = [
    ("whoosh-short", lt_ini("lt_nome") - 0.05, 0.20),          # Zone Burger
    ("whoosh-short", lt_ini("lt_mudamos") - 0.05, 0.20),      # Mudamos
    ("click-soft", lt_ini("lt_mudamos") + 0.14, 0.4),
    ("click-soft", w_at("carne", 60.3) - 0.1, 0.4),          # carne premium
    ("whoosh-short", w_at("Agora", 60.9) - 0.12, 0.18),       # risco no premium
    ("impact-bass-1", w_at("100%", 61.5) - 0.06, 0.22),       # 100%
    ("whoosh-short", lt_ini("lt_gastro") - 0.05, 0.18),
    ("impact-bass-2", w_at("GastroMeat", 76) - 0.08, 0.20),   # Gastro Meat
    ("click-soft", w_at("carne", 76.9) - 0.08, 0.3),
    ("whoosh-short", w_at("gordura", 80.5) - 0.2, 0.18),      # Gordura angus
    ("pop", w_at("Gordura", 81.8), 0.3),
    ("whoosh-short", w_at("suculência", 83.5) - 0.24, 0.18),  # Suculência
    ("click-soft", w_at("maciez", 85) - 0.1, 0.4),           # e maciez
    ("whoosh-short", lt_ini("lt_menu") + 0.05, 0.26),         # celular sobe
    ("click-soft", w_at("Coalho", 96) - 0.1, 0.4),
    ("whoosh-short", w_at("Mussarela", 97) - 0.35, 0.2),         # desliza para o Mussarela
    ("pop", w_at("agridoce", 100) - 0.08, 0.32),              # selo agridoce
    ("click", w_at("agridoce", 100) + 0.9, 0.3),             # toque no Adicionar
    ("whoosh-short", lt_fim_t("lt_menu") - 0.55, 0.16),       # celular desce
    ("impact-bass-2", lt_ini("lt_fim") + 0.1, 0.20),          # Zone Burger no fecho
    ("sparkle", lt_ini("lt_fim") + 0.25, 0.14),
]
SFX_DUR["click"] = 0.36
SX_HTML = [f'<audio id="sx{n}" class="clip" src="assets/audio/sfx/{a}.mp3" data-start="{max(0, t):.3f}" '
           f'data-duration="{min(SFX_DUR[a], DUR - t):.2f}" data-track-index="{30 + n}" data-volume="{v}"></audio>'
           for n, (a, t, v) in enumerate(SONS)]

VOZ_DUR = cortes["duracao"]

PAGE = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-SemiBold.ttf"); font-weight: 600; }}
      @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-Bold.ttf"); font-weight: 700; }}
      @font-face {{ font-family: "Instrument Serif"; src: url("assets/fonts/InstrumentSerif-Italic.ttf"); font-style: italic; font-weight: 400; }}
      @font-face {{ font-family: "Plex Mono"; src: url("assets/fonts/IBMPlexMono-Medium.ttf"); font-weight: 500; }}
      :root {{ --white: #ffffff; --ink: #0b0a09; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #base {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; pointer-events: none; }}
      /* sombra suave só embaixo, onde ficam as letras */
      #grad {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 5; pointer-events: none;
               background: linear-gradient(180deg, rgba(0,0,0,0) 52%, rgba(0,0,0,.22) 70%, rgba(0,0,0,.42) 100%); }}
      #fade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 6; background: #000; opacity: 0; }}

      /* legenda */
      .cap {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 30; pointer-events: none; }}
      .cap p {{ position: absolute; left: 90px; right: 90px; top: 1330px; text-align: center; font-family: "Inter"; font-weight: 600;
               font-size: 60px; line-height: 1.12; letter-spacing: -0.015em; color: var(--white);
               text-shadow: 0 2px 4px rgba(0,0,0,.35), 0 4px 22px rgba(0,0,0,.45); }}
      .cw {{ opacity: 0.4; }}

      /* letreiro editorial */
      .lt {{ z-index: 20; }}
      .lt .scrim {{ position: absolute; left: -200px; right: -200px; top: 1060px; height: 720px;
                   background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,.42) 0%, rgba(0,0,0,.18) 45%, rgba(0,0,0,0) 70%); }}
      .lock {{ position: absolute; left: 0; width: 1080px; top: 1200px; display: flex; flex-direction: column; align-items: center;
              color: var(--white); text-shadow: 0 2px 4px rgba(0,0,0,.3), 0 6px 30px rgba(0,0,0,.45); }}
      .lab {{ display: flex; align-items: center; gap: 18px; font-family: "Plex Mono"; font-weight: 500; font-size: 28px;
             letter-spacing: 0.34em; text-transform: uppercase; color: rgba(255,255,255,.92); margin-bottom: 16px; }}
      .rl {{ display: block; width: 56px; height: 2px; background: var(--white); transform-origin: 0 50%; box-shadow: 0 1px 6px rgba(0,0,0,.4); }}
      .ttl {{ font-family: "Inter"; font-weight: 700; font-size: 112px; line-height: 0.98; letter-spacing: -0.045em; }}
      .it {{ font-family: "Instrument Serif"; font-style: italic; font-size: 82px; line-height: 1; margin-top: 2px; letter-spacing: -0.01em; }}
      #lt_antes .lock {{ top: 1195px; gap: 30px; }}
      #lt_antes .row {{ display: flex; flex-direction: column; align-items: center; }}
      #lt_antes .mid {{ font-family: "Instrument Serif"; font-style: italic; font-size: 72px; line-height: 1; }}
      .strike {{ position: relative; }}
      .strike::after {{ content: ""; position: absolute; left: -6px; right: -6px; top: 54%; height: 3px; background: var(--white);
                       transform: scaleX(var(--s, 0)); transform-origin: 0 50%; }}
      #lt_antes .r2 .ttl {{ font-size: 150px; }}
      /* celular com o cardápio */
      #lt_menu .veu {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.1) 0%, rgba(0,0,0,.45) 45%, rgba(0,0,0,.6) 100%); }}
      .phone {{ position: absolute; left: 260px; top: 580px; width: 560px; height: 1080px; border-radius: 76px; padding: 14px;
               background: linear-gradient(145deg, #3a3a3c, #121214 45%, #2a2a2c); transform-origin: 50% 80%;
               box-shadow: 0 0 0 2px rgba(255,255,255,.12) inset, 0 40px 90px rgba(0,0,0,.6), 0 12px 30px rgba(0,0,0,.45); }}
      .screen {{ position: relative; width: 532px; height: 1052px; border-radius: 62px; overflow: hidden; background: #0a0a0a; color: #fff; }}
      .sbar {{ height: 64px; padding: 22px 44px 0; display: flex; justify-content: space-between; font-family: "Inter"; font-weight: 600; font-size: 24px; }}
      .sbar .ic {{ display: flex; gap: 6px; align-items: center; }}
      .sbar .ic i {{ display: block; width: 8px; height: 8px; border-radius: 50%; background: #fff; }}
      .loja {{ display: flex; align-items: center; gap: 16px; padding: 10px 30px 18px; }}
      .loja img {{ width: 64px; height: 64px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 2px rgba(255,255,255,.25); }}
      .loja b {{ display: block; font-family: "Inter"; font-weight: 700; font-size: 30px; letter-spacing: -0.02em; }}
      .loja small {{ display: block; font-family: "Inter"; font-weight: 600; font-size: 22px; color: rgba(255,255,255,.6); margin-top: 2px; }}
      .trilho {{ display: flex; width: 1064px; }}
      .item {{ width: 532px; flex: none; }}
      .foto {{ position: relative; width: 532px; height: 470px; overflow: hidden; }}
      .foto img {{ width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 60%; }}
      .chip {{ position: absolute; right: 24px; bottom: 26px; padding: 12px 20px; border-radius: 999px; background: rgba(255,255,255,.96);
              color: #111; font-family: "Inter"; font-weight: 700; font-size: 26px; box-shadow: 0 10px 30px rgba(0,0,0,.45); }}
      .chip em {{ font-family: "Instrument Serif"; font-style: italic; font-weight: 400; font-size: 32px; }}
      .info {{ padding: 26px 34px 0; }}
      .tag {{ display: inline-block; font-family: "Plex Mono"; font-weight: 500; font-size: 22px; letter-spacing: 0.24em; text-transform: uppercase;
             padding: 7px 14px; border: 1.5px solid rgba(255,255,255,.7); border-radius: 8px; }}
      .info h3 {{ font-family: "Inter"; font-weight: 700; font-size: 58px; letter-spacing: -0.04em; line-height: 1; margin: 18px 0 14px; }}
      .info p {{ font-family: "Inter"; font-weight: 600; font-size: 25px; line-height: 1.38; color: rgba(255,255,255,.72); }}
      .compra {{ display: flex; align-items: center; justify-content: space-between; margin-top: 28px; }}
      .preco {{ font-family: "Inter"; font-weight: 700; font-size: 44px; letter-spacing: -0.03em; }}
      .btn {{ font-family: "Inter"; font-weight: 700; font-size: 26px; padding: 18px 30px; border-radius: 999px; background: #e3141b; }}
      #lt_fim .lock {{ top: 1180px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base_hold.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video>
      <div id="grad"></div>
      <div id="fade"></div>
      <audio id="voz" class="clip" src="assets/audio/voz.wav" data-start="0" data-duration="{VOZ_DUR}" data-track-index="10" data-volume="1"></audio>
      {chr(10).join('      ' + x for x in SX_HTML).strip()}
      {chr(10).join('      ' + x for x in LT_HTML).strip()}
      {chr(10).join('      ' + x for x in caps).strip()}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      gsap.set(".cw", {{ opacity: 0.4 }});
      {chr(10).join('      ' + x for x in LT_JS).strip()}
      {chr(10).join('      ' + x for x in caps_js).strip()}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""

with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
    f.write(PAGE)
print(f"index.html: {DUR}s, {len(G)} legendas, {len(LT_HTML)} letreiros")
