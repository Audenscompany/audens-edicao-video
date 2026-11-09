"""Gera o index.html da v2 (narração guia local) a partir dos tempos da fala.

As legendas usam os tempos por palavra da narração (Whisper) deslocados por VO_START.
Uso: python build_overlay_v2.py
"""
import html
import os

VO_START = 0.30
DURATION = 22.1667

# (texto, início, fim) de cada palavra na narração, já com a grafia correta
WORDS = [
    ("todos", 3.02, 3.12), ("os", 3.12, 3.28), ("hambúrgueres", 3.28, 3.64), ("vão", 3.64, 3.76),
    ("sair", 3.76, 4.00), ("com", 4.00, 4.16),
    ("Todos,", 5.64, 5.72), ("inclusive", 5.86, 6.18), ("esse", 6.18, 6.40), ("aqui,", 6.40, 6.60), ("ó.", 6.60, 6.78),
    ("Abacaxi", 6.90, 7.38), ("grelhado", 7.38, 7.86), ("e", 7.86, 7.94), ("passado", 7.94, 8.28), ("no", 8.28, 8.38), ("mel,", 8.38, 8.58),
    ("queijo", 8.70, 9.02), ("tostado", 9.02, 9.44), ("na", 9.44, 9.56), ("chapa,", 9.56, 10.10),
    ("bacon,", 10.30, 10.58), ("carne", 10.80, 11.02), ("com", 11.02, 11.22), ("queijo", 11.22, 11.44), ("derretido", 11.44, 11.96),
    ("e", 11.96, 12.02), ("o", 12.02, 12.08), ("pão", 12.08, 12.24), ("selado", 12.24, 12.58), ("na", 12.58, 12.68), ("manteiga.", 12.68, 13.16),
    ("Fala", 13.24, 13.36), ("sério.", 13.36, 13.84),
    ("É", 13.90, 14.00), ("só", 14.00, 14.18), ("dias", 14.18, 14.44), ("28,", 14.44, 15.02),
    ("29", 15.24, 15.66), ("e", 15.66, 15.88), ("30", 15.88, 16.04), ("de", 16.04, 16.22), ("outubro.", 16.22, 16.66),
    ("E", 16.68, 16.74), ("a", 16.74, 16.86), ("Turco", 16.86, 17.10), ("abre", 17.10, 17.28), ("às", 17.28, 17.40), ("6", 17.40, 17.64),
    ("da", 17.64, 17.86), ("tarde.", 17.86, 18.24),
    ("Então", 18.36, 18.44), ("já", 18.44, 18.60), ("marca", 18.60, 18.82), ("a", 18.82, 18.92), ("pessoa", 18.92, 19.14),
    ("que", 19.14, 19.24), ("vai", 19.24, 19.34), ("na", 19.34, 19.46), ("Turco", 19.46, 19.74), ("com", 19.74, 19.88), ("você.", 19.88, 20.16),
]
# grupos de legenda: índices [ini, fim) em WORDS
GROUPS = [(0, 6), (6, 11), (11, 17), (17, 21), (21, 26), (26, 32), (32, 34), (34, 38), (38, 43), (43, 51), (51, 56), (56, 62)]
EMPHASIS = {"todos", "todos,", "28,", "29", "30"}


def caption_html():
    out = []
    for g, (a, b) in enumerate(GROUPS):
        start = WORDS[a][1] + VO_START - 0.12
        end = WORDS[b - 1][2] + VO_START + 0.22
        if g + 1 < len(GROUPS):
            end = min(end, WORDS[GROUPS[g + 1][0]][1] + VO_START - 0.13)
        spans = []
        for i in range(a, b):
            word = WORDS[i][0]
            cls = "cw em" if word.lower() in EMPHASIS else "cw"
            spans.append(f'<span class="{cls}" id="w{i}">{html.escape(word)}</span>')
        out.append(
            f'      <div id="cap{g}" class="clip cap" data-start="{start:.3f}" data-duration="{end - start:.3f}" '
            f'data-track-index="2" data-track-kind="captions"><p>{" ".join(spans)}</p></div>'
        )
    return "\n".join(out)


def caption_js():
    lines = []
    for g, (a, b) in enumerate(GROUPS):
        for i in range(a, b):
            t = WORDS[i][1] + VO_START - 0.04
            lines.append(f'      word("#w{i}", {t:.3f});')
        end = WORDS[b - 1][2] + VO_START + 0.22
        if g + 1 < len(GROUPS):
            end = min(end, WORDS[GROUPS[g + 1][0]][1] + VO_START - 0.13)
        lines.append(f'      capOut("#cap{g} p", {end:.3f});')
    return "\n".join(lines)


TEMPLATE = open(os.path.join(os.path.dirname(__file__), "_fontes_build", "overlay_v2_template.html"), encoding="utf-8").read()
page = TEMPLATE.replace("<!--CAPTIONS-->", caption_html()).replace("//CAPTION_TWEENS", caption_js())
page = page.replace("__DURATION__", f"{DURATION}").replace("main_template_v2", "main")
open(os.path.join(os.path.dirname(__file__), "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado com", len(GROUPS), "grupos de legenda")
