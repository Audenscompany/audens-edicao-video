"""Gera o projeto HyperFrames com todos os grafismos da aula, em fila, num render transparente só.

Lê ../graficos.json (lista de grafismos com o tempo na base) e escreve compositions/<id>.html + index.html.
Cada grafismo ocupa uma vaga de dur + 0,5 s na fila; fila.json guarda onde cada um está no render
e onde entra na base, para o aplicar.py sobrepor com ffmpeg.
Tipos: nome, capitulo, numero, formula, lista, ficha, cta (estilo em ../../youtube/guia_de_estilo_youtube.md).
Uso: python gerar.py [g23 g25]  →  npx hyperframes render --format mov -o <mov que ele imprime>
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLGA = 0.5
ENTRA, SAI = 0.55, 0.35

CSS = """
@font-face { font-family: "InterK"; src: url("assets/fonts/Inter-Medium.ttf"); font-weight: 500; }
@font-face { font-family: "InterK"; src: url("assets/fonts/Inter-SemiBold.ttf"); font-weight: 600; }
@font-face { font-family: "InterK"; src: url("assets/fonts/Inter-Bold.ttf"); font-weight: 700; }
@font-face { font-family: "InterK"; src: url("assets/fonts/Inter-ExtraBold.ttf"); font-weight: 800; }
#root { position: absolute; inset: 0; font-family: "InterK"; color: #161424; font-feature-settings: "tnum" 1, "ss01" 1; }
.pn { position: absolute; background: rgba(255,255,255,.95); border: 1px solid rgba(22,20,36,.07); border-radius: 22px;
      box-shadow: 0 22px 60px rgba(11,17,32,.26), 0 3px 8px rgba(11,17,32,.12); }
.lb { font-weight: 700; font-size: 24px; letter-spacing: .14em; text-transform: uppercase; color: #5B3DF5; }
.tt { font-weight: 800; letter-spacing: -0.035em; line-height: 1.02; }
.ap { font-weight: 500; font-size: 29px; line-height: 1.3; color: #5d5a72; }
.ac { color: #5B3DF5; }
.m { display: block; overflow: hidden; padding-bottom: .08em; margin-bottom: -.08em; }
.w { display: inline-block; white-space: pre; }
.rule { width: 46px; height: 4px; border-radius: 2px; background: #5B3DF5; transform-origin: 0 50%; }
"""

LOGO = """<svg viewBox="0 0 64 64" width="{s}" height="{s}"><defs><linearGradient id="{id}-lg" x1="0" y1="1" x2="1" y2="0">
<stop offset="0" stop-color="#8B6BFF"/><stop offset="1" stop-color="#5B3DF5"/></linearGradient></defs>
<rect width="64" height="64" rx="15" fill="#0B0A1F"/>
<path d="M27 13h10l14 38h-9.5l-3.2-9.5-4.6 4.2-2.6-7.4 4.4-3.9L32.2 26 22.4 51H13z" fill="url(#{id}-lg)"/>
<path d="M27.5 46.5l8.6-13.4-3.6-.6 9.5-6.2-.7 11.3-2.5-2.6-8.4 12.8z" fill="#0B0A1F"/></svg>"""


IG = """<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#5B3DF5" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5.2"/>
<circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1.2" fill="#5B3DF5" stroke="none"/></svg>"""


def palavras(texto, cls=""):
    """Quebra o texto em palavras dentro de máscara; *palavra* sai na cor de destaque."""
    out = []
    for p in texto.split(" "):
        ac = p.startswith("*")
        p = p.strip("*")
        out.append(f'<span class="w{" ac" if ac else ""}">{html.escape(p)} </span>')
    return f'<span class="m {cls}">{"".join(out)}</span>'


def corpo(g):
    t, gid = g["tipo"], g["id"]
    if t == "nome":
        return f"""<div class="pn" id="{gid}-p" style="left:96px; top:808px; padding:26px 38px 28px 34px; display:flex; gap:22px; align-items:center;">
  <div class="rule" style="width:6px; height:78px; border-radius:3px;"></div>
  <div><div class="tt" style="font-size:46px;">{palavras(g['titulo'])}</div>
  <div class="ap" style="margin-top:6px; display:flex; align-items:center; gap:10px;">{IG if g.get('ig') else ''}{palavras(g['apoio'])}</div></div></div>"""
    if t == "capitulo":
        return f"""<div class="pn" id="{gid}-p" style="left:72px; top:64px; padding:16px 30px 16px 16px; display:flex; gap:18px; align-items:center; border-radius:40px;">
  <div style="width:56px; height:56px; border-radius:28px; background:#5B3DF5; color:#fff; font-weight:800; font-size:24px; display:flex; align-items:center; justify-content:center; letter-spacing:-.02em;">{g['num']}</div>
  <div><div class="tt" style="font-size:34px; letter-spacing:-.02em;">{palavras(g['titulo'])}</div></div></div>"""
    lado = g.get("lado", "dir")
    x = "right:96px;" if lado == "dir" else "left:96px;"
    if t == "numero":
        return f"""<div class="pn" id="{gid}-p" style="{x} top:{g.get('y', 300)}px; min-width:{g.get('w', 520)}px; padding:40px 48px 42px;">
  <div class="lb">{palavras(g['rotulo'])}</div>
  <div class="tt ac" style="font-size:{g.get('tam', 112)}px; margin-top:14px; white-space:nowrap;">{palavras(g['valor'])}</div>
  <div class="ap" style="margin-top:14px; max-width:500px;">{palavras(g['apoio'])}</div></div>"""
    if t == "formula":
        linhas = "".join(f'<div class="ln" style="margin-top:{18 if i else 22}px; font-weight:{800 if i == len(g["linhas"]) - 1 else 700}; font-size:{g.get("tam", 44)}px; letter-spacing:-.03em;">{palavras(l)}</div>'
                         for i, l in enumerate(g["linhas"]))
        return f"""<div class="pn" id="{gid}-p" style="{x} top:{g.get('y', 260)}px; width:{g.get('w', 640)}px; padding:40px 46px 44px;">
  <div class="lb">{palavras(g['rotulo'])}</div>{linhas}
  {('<div class="ap" style="margin-top:20px;">' + palavras(g['apoio']) + '</div>') if g.get('apoio') else ''}</div>"""
    if t == "lista":
        itens = "".join(f"""<div class="it" style="display:flex; gap:18px; align-items:center; margin-top:20px;">
  <div class="ck" style="flex:none; width:40px; height:40px; border-radius:20px; border:3px solid #d9d5ea; display:flex; align-items:center; justify-content:center;">
  <svg class="cs" viewBox="0 0 24 24" width="22" height="22"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  <div class="tt" style="font-size:36px; font-weight:700; letter-spacing:-.02em;">{palavras(i)}</div></div>""" for i in g["itens"])
        return f"""<div class="pn" id="{gid}-p" style="{x} top:{g.get('y', 250)}px; width:{g.get('w', 600)}px; padding:38px 44px 44px;">
  <div class="lb">{palavras(g['rotulo'])}</div>{itens}</div>"""
    if t == "ficha":
        # ficha técnica: cada insumo com o custo, acende quando ele soma; total no fim
        itens = "".join(f"""<div class="fi" style="display:flex; align-items:baseline; gap:12px; margin-top:{10 if k else 18}px; font-size:30px;">
  <span style="font-weight:600;">{html.escape(n)}</span><span style="flex:1; border-bottom:2px dotted #cfcadf; transform:translateY(-6px);"></span>
  <span style="font-weight:700;">{html.escape(v)}</span></div>""" for k, (n, v) in enumerate(g["itens"]))
        tot = (f"""<div class="tot" style="display:flex; justify-content:space-between; align-items:baseline; margin-top:20px; padding-top:18px; border-top:2px solid #161424;">
  <span class="tt" style="font-size:36px;">{palavras(g['total'][0])}</span><span class="tt ac" style="font-size:52px;">{palavras(g['total'][1])}</span></div>"""
               if g.get("total") else "")
        return f"""<div class="pn" id="{gid}-p" style="{x} top:{g.get('y', 120)}px; width:{g.get('w', 560)}px; padding:34px 42px 36px;">
  <div class="lb">{palavras(g['rotulo'])}</div>{itens}
  {tot}</div>"""
    if t == "cta":
        return f"""<div class="pn" id="{gid}-p" style="right:96px; top:{g.get('y', 790)}px; padding:24px 26px 24px 24px; display:flex; gap:22px; align-items:center;">
  {LOGO.format(s=84, id=gid)}
  <div><div class="tt" style="font-size:36px; letter-spacing:-.025em;">{palavras(g['titulo'])}</div>
  <div class="ap" style="font-size:28px; margin-top:4px;">{palavras(g['apoio'])}</div></div>
  <div style="margin-left:10px; background:#FF7A18; color:#14100c; font-weight:700; font-size:28px; padding:16px 26px; border-radius:30px; white-space:nowrap;">{html.escape(g.get('botao', 'Link na descrição'))}</div></div>"""
    raise ValueError(t)


def animacao(g):
    gid, d = g["id"], g["dur"]
    js = [f'tl.fromTo("#{gid}-p", {{opacity: 0, y: 26, scale: .985}}, {{opacity: 1, y: 0, scale: 1, duration: {ENTRA}, ease: "power3.out"}}, 0);',
          f'tl.fromTo("#{gid} .w", {{yPercent: 110}}, {{yPercent: 0, duration: .5, ease: "power3.out", stagger: .045}}, .12);',
          f'tl.fromTo("#{gid} .rule", {{scaleY: 0}}, {{scaleY: 1, duration: .4, ease: "power2.out"}}, .15);']
    if g["tipo"] == "formula":
        # cada linha da conta acende no tempo em que ele fala (marcas, em s desde o início do grafismo)
        for i, m in enumerate(g.get("marcas", [])):
            js.append(f'tl.fromTo("#{gid} .ln:nth-of-type({i + 2})", {{opacity: 0}}, {{opacity: 1, duration: .3}}, {m});')
            js.append(f'tl.fromTo("#{gid} .ln:nth-of-type({i + 2}) .w", {{yPercent: 110}}, {{yPercent: 0, duration: .45, ease: "power3.out", stagger: .04, immediateRender: false}}, {m});')
    if g["tipo"] == "lista":
        for i, m in enumerate(g.get("marcas", [])):
            sel = f"#{gid} .it:nth-of-type({i + 2})"
            js.append(f'tl.fromTo("{sel}", {{opacity: .32}}, {{opacity: 1, duration: .3}}, {max(m, .6)});')
            js.append(f'tl.fromTo("{sel} .ck", {{backgroundColor: "rgba(91,61,245,0)", borderColor: "#d9d5ea"}}, {{backgroundColor: "#5B3DF5", borderColor: "#5B3DF5", duration: .25}}, {max(m, .6)});')
            js.append(f'tl.fromTo("{sel} .cs", {{scale: 0}}, {{scale: 1, duration: .35, ease: "back.out(2.4)"}}, {max(m, .6) + .05});')
    if g["tipo"] == "ficha":
        for i, m in enumerate(g.get("marcas", [])):
            js.append(f'tl.fromTo("#{gid} .fi:nth-of-type({i + 2})", {{opacity: .28}}, {{opacity: 1, duration: .25}}, {max(m, .6)});')
        if g.get("total"):
            js.append(f'tl.fromTo("#{gid} .tot", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: .45, ease: "power3.out"}}, {g["marca_total"]});')
    js.append(f'tl.fromTo("#{gid}-p", {{opacity: 1, y: 0}}, {{opacity: 0, y: 12, duration: {SAI}, ease: "power2.in", immediateRender: false}}, {d - SAI - 0.04:.2f});')
    return "\n    ".join(js)


def cena(g):
    gid = g["id"]
    return f"""<template>
  <style>{CSS.replace('#root', '#' + gid)}</style>
  <div id="{gid}" data-composition-id="{gid}" data-width="1920" data-height="1080" data-layout-allow-overlap>
    {corpo(g)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {animacao(g)}
    window.__timelines["{gid}"] = tl;
  </script>
</template>
"""


def main():
    gs = json.load(open(os.path.join(HERE, "..", "graficos.json"), encoding="utf-8"))
    # com ids na linha de comando, gera só esses num render à parte (renders/<ids>.mov) e mantém o resto da fila
    so = sys.argv[1:]
    mov = "renders/graficos.mov" if not so else f"renders/{'_'.join(so)}.mov"
    antiga = {f["id"]: f for f in json.load(open(os.path.join(HERE, "fila.json")))} if so else {}
    if so:
        gs = [g for g in gs if g["id"] in so]
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    hosts, fila, t = [], [], 0.0
    for k, g in enumerate(gs):
        open(os.path.join(HERE, "compositions", f"{g['id']}.html"), "w", encoding="utf-8").write(cena(g))
        hosts.append(f'      <div id="{g["id"]}" data-composition-id="{g["id"]}" data-composition-src="compositions/{g["id"]}.html" '
                     f'data-start="{t:.2f}" data-duration="{g["dur"]}" data-track-index="{k % 2 + 1}" data-track-kind="graphics" '
                     f'data-width="1920" data-height="1080"></div>')
        fila.append({"id": g["id"], "fila": round(t, 2), "dur": g["dur"], "em": g["em"], "mov": mov})
        t += g["dur"] + FOLGA
    total = round(t, 2)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: transparent; }}
    #main {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; }}</style>
  </head>
  <body>
    <div id="main" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    if so:
        antiga.update({f["id"]: f for f in fila})
        fila = sorted(antiga.values(), key=lambda f: f["em"])
    json.dump(fila, open(os.path.join(HERE, "fila.json"), "w"), indent=1)
    print(f"{len(gs)} grafismos, fila de {total} s -> {mov}")


if __name__ == "__main__":
    main()
