"""Gera o index.html da v3 (tipografia e motion graphics) a partir dos tempos da narração.

Legendas em grupos curtos com a palavra falada destacada; nos trechos de ingredientes e
datas a legenda sai e entram as etiquetas e os cards. Uso: python build_overlay_v3.py
"""
import html
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VO_START = 0.30
DURATION = 22.1667

# palavras da narração (texto, início, fim) em segundos da narração
WORDS = [
    ("Se", 0.00, 0.22), ("você", 0.22, 0.44), ("é", 0.44, 0.60), ("de", 0.60, 0.64), ("Goiânia,", 0.64, 1.12),
    ("pra", 1.12, 1.28), ("tudo.", 1.28, 1.60),
    ("A", 1.76, 1.84), ("Turco", 1.84, 2.06), ("vai", 2.06, 2.16), ("fazer", 2.16, 2.40), ("Black", 2.40, 2.60), ("Week", 2.60, 2.84),
    ("e", 2.84, 3.02), ("todos", 3.02, 3.12), ("os", 3.12, 3.28), ("hambúrgueres", 3.28, 3.64), ("vão", 3.64, 3.76),
    ("sair", 3.76, 4.00), ("com", 4.00, 4.16),
    ("Todos,", 5.64, 5.72), ("inclusive", 5.86, 6.18), ("esse", 6.18, 6.40), ("aqui,", 6.40, 6.60), ("ó.", 6.60, 6.78),
    ("Fala", 13.24, 13.36), ("sério.", 13.36, 13.84),
    ("É", 13.90, 14.00), ("só", 14.00, 14.18), ("dias", 14.18, 14.44),
    ("E", 16.68, 16.74), ("a", 16.74, 16.86), ("Turco", 16.86, 17.10), ("abre", 17.10, 17.28), ("às", 17.28, 17.40),
    ("6", 17.40, 17.64), ("da", 17.64, 17.86), ("tarde.", 17.86, 18.24),
    ("Então", 18.36, 18.44), ("já", 18.44, 18.60), ("marca", 18.60, 18.82), ("a", 18.82, 18.92), ("pessoa", 18.92, 19.14),
    ("que", 19.14, 19.24), ("vai", 19.24, 19.34), ("na", 19.34, 19.46), ("Turco", 19.46, 19.74), ("com", 19.74, 19.88), ("você.", 19.88, 20.16),
]
# grupos curtos (2 a 4 palavras): índices [ini, fim) em WORDS
GROUPS = [(0, 4), (4, 7), (7, 11), (11, 14), (14, 17), (17, 20), (20, 21), (21, 25), (25, 27), (27, 30),
          (30, 34), (34, 38), (38, 43), (43, 49)]


def t(sec):
    return sec + VO_START


def group_window(g):
    a, b = GROUPS[g]
    start = t(WORDS[a][1]) - 0.10
    end = t(WORDS[b - 1][2]) + 0.25
    if g + 1 < len(GROUPS):
        end = min(end, t(WORDS[GROUPS[g + 1][0]][1]) - 0.12)
    return start, end


def caption_html():
    out = []
    for g, (a, b) in enumerate(GROUPS):
        start, end = group_window(g)
        spans = " ".join(
            f'<span class="cw" id="w{i}"><i class="hl"></i><span class="tx">{html.escape(WORDS[i][0])}</span></span>'
            for i in range(a, b)
        )
        out.append(f'      <div id="cap{g}" class="clip cap" data-start="{start:.3f}" data-duration="{end - start:.3f}" '
                   f'data-track-index="5" data-track-kind="captions"><p>{spans}</p></div>')
    return "\n".join(out)


def caption_js():
    lines = []
    for g, (a, b) in enumerate(GROUPS):
        _, end = group_window(g)
        for i in range(a, b):
            w0 = t(WORDS[i][1])
            nxt = t(WORDS[i + 1][1]) if i + 1 < b else end
            lines.append(f'      tl.fromTo("#w{i}", {{ scale: 0.55, y: 26, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.2, ease: "back.out(2.2)" }}, {w0 - 0.05:.3f});')
            hl_in = w0 - 0.02
            lines.append(f'      tl.fromTo("#w{i} .hl", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.1, ease: "power3.out" }}, {hl_in:.3f});')
            lines.append(f'      tl.set("#w{i} .tx", {{ color: "#0b0a09", "--sk": "0px" }}, {w0:.3f});')
            if i + 1 < b:
                hl_out = max(nxt - 0.04, hl_in + 0.11)
                lines.append(f'      tl.to("#w{i} .hl", {{ scaleX: 0, transformOrigin: "100% 50%", duration: 0.08, ease: "power2.in" }}, {hl_out:.3f});')
                lines.append(f'      tl.set("#w{i} .tx", {{ color: "#ffffff", "--sk": "10px" }}, {hl_out + 0.04:.3f});')
        lines.append(f'      tl.to("#cap{g} p", {{ opacity: 0, scale: 0.94, duration: 0.1, ease: "power2.in" }}, {end - 0.1:.3f});')
    return "\n".join(lines)


def burst_path(points=22, r_out=206, r_in=182, cx=210, cy=210):
    pts = []
    for k in range(points * 2):
        r = r_out if k % 2 == 0 else r_in
        a = math.pi * k / points - math.pi / 2
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


template = open(os.path.join(HERE, "_fontes_build", "overlay_v3_template.html"), encoding="utf-8").read()
page = (template.replace("<!--CAPTIONS-->", caption_html())
        .replace("//CAPTION_TWEENS", caption_js())
        .replace("__DURATION__", f"{DURATION}")
        .replace("__BURST__", burst_path())
        .replace("main_template_v3", "main"))
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html v3 gerado:", len(GROUPS), "grupos de legenda")
