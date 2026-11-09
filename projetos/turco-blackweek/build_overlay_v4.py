"""Gera o index.html da v4 (teste do estilo editorial cinematográfico).

Legenda pequena palavra por palavra (Inter + Instrument Serif Italic) e palavras gigantes em
Anton; na abertura e no final o recorte do burger fica na frente das letras.
Uso: python build_overlay_v4.py
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VO_START = 0.30
DURATION = 22.1667

WORDS = [
    ("Se", 0.00, 0.22), ("você", 0.22, 0.44), ("é", 0.44, 0.60), ("de", 0.60, 0.64), ("Goiânia,", 0.64, 1.12),
    ("pra", 1.12, 1.28), ("tudo.", 1.28, 1.60),
    ("A", 1.76, 1.84), ("Turco", 1.84, 2.06), ("vai", 2.06, 2.16), ("fazer", 2.16, 2.40), ("Black", 2.40, 2.60), ("Week", 2.60, 2.84),
    ("e", 2.84, 3.02), ("todos", 3.02, 3.12), ("os", 3.12, 3.28), ("hambúrgueres", 3.28, 3.64), ("vão", 3.64, 3.76),
    ("sair", 3.76, 4.00), ("com", 4.00, 4.16), ("30%", 4.16, 4.80), ("de", 4.80, 5.00), ("desconto.", 5.00, 5.42),
    ("Todos.", 5.64, 5.72), ("Inclusive", 5.86, 6.18), ("esse", 6.18, 6.40), ("aqui,", 6.40, 6.60), ("ó.", 6.60, 6.78),
    ("Abacaxi", 6.90, 7.38), ("grelhado", 7.38, 7.86), ("e", 7.86, 7.94), ("passado", 7.94, 8.28), ("no", 8.28, 8.38), ("mel,", 8.38, 8.58),
    ("queijo", 8.70, 9.02), ("tostado", 9.02, 9.44), ("na", 9.44, 9.56), ("chapa,", 9.56, 10.10),
    ("bacon,", 10.30, 10.58), ("carne", 10.80, 11.02), ("com", 11.02, 11.22), ("queijo", 11.22, 11.44), ("derretido", 11.44, 11.96),
    ("e", 11.96, 12.02), ("o", 12.02, 12.08), ("pão", 12.08, 12.24), ("selado", 12.24, 12.58), ("na", 12.58, 12.68), ("manteiga.", 12.68, 13.16),
    ("Fala", 13.24, 13.36), ("sério.", 13.36, 13.84),
    ("É", 13.90, 14.00), ("só", 14.00, 14.18), ("dias", 14.18, 14.44), ("28,", 14.44, 15.02),
    ("29", 15.24, 15.66), ("e", 15.66, 15.88), ("30", 15.88, 16.04), ("de", 16.04, 16.22), ("outubro.", 16.22, 16.66),
    ("E", 16.68, 16.74), ("a", 16.74, 16.86), ("Turco", 16.86, 17.10), ("abre", 17.10, 17.28), ("às", 17.28, 17.40),
    ("6", 17.40, 17.64), ("da", 17.64, 17.86), ("tarde.", 17.86, 18.24),
    ("Então", 18.36, 18.44), ("já", 18.44, 18.60), ("marca", 18.60, 18.82), ("a", 18.82, 18.92), ("pessoa", 18.92, 19.14),
    ("que", 19.14, 19.24), ("vai", 19.24, 19.34), ("na", 19.34, 19.46), ("Turco", 19.46, 19.74), ("com", 19.74, 19.88), ("você.", 19.88, 20.16),
]
# frases curtas (3 a 5 palavras), quebradas nas pausas da fala
def make_groups(max_words=4):
    """Quebra nas pausas (> 0,15 s), na pontuação ou a cada max_words palavras."""
    groups, start = [], 0
    for i, (word, _, end) in enumerate(WORDS):
        last = i == len(WORDS) - 1
        gap = WORDS[i + 1][1] - end if not last else 0
        if last or word.endswith((".", ",")) or gap > 0.15 or i - start + 1 >= max_words:
            groups.append((start, i + 1))
            start = i + 1
    return groups


GROUPS = make_groups()
# as datas ficam juntas na tela: "28, 29 e 30 de outubro" vira um grupo só
_d0 = next(i for i, w in enumerate(WORDS) if w[0] == "28,")
_d1 = next(i for i, w in enumerate(WORDS) if w[0] == "outubro.") + 1
GROUPS = [g for g in GROUPS if g[1] <= _d0 or g[0] >= _d1] + [(_d0, _d1)]
GROUPS.sort()

ITALIC = {"tudo.", "inclusive", "ó.", "mel,", "derretido", "manteiga.", "sério.", "tarde.", "você.", "só"}
DATES = {"28,", "29", "30"}

# palavras gigantes: (texto, início, fim, top em px, tamanho em px)
GIANTS = [
    ("Goiânia", 0.92, 2.36, 250, 300),
    ("Black Week", 2.66, 3.30, 300, 206),
    ("Todos", 3.30, 4.68, 300, 380),
    ("30%", 4.62, 5.92, 280, 470),
    ("Abacaxi", 7.20, 8.22, 290, 272),
    ("Bacon", 10.60, 11.08, 300, 380),
    ("Turco", 18.90, DURATION, 330, 440),
]


def t(sec):
    return sec + VO_START


def group_window(g):
    a, b = GROUPS[g]
    start = t(WORDS[a][1]) - 0.08
    end = t(WORDS[b - 1][2]) + 0.25
    if g + 1 < len(GROUPS):
        end = min(end, t(WORDS[GROUPS[g + 1][0]][1]) - 0.1)
    return start, end


def caption_html():
    out = []
    for g, (a, b) in enumerate(GROUPS):
        start, end = group_window(g)
        spans = []
        for i in range(a, b):
            word = WORDS[i][0]
            cls = "cw"
            if word.lower() in ITALIC:
                cls += " it"
            if word in DATES:
                cls = "cw dt"
            spans.append(f'<span class="{cls}" id="w{i}">{html.escape(word)}</span>')
        # na abertura a palavra gigante ocupa a parte de baixo: a legenda sobe para o topo
        style = ""
        out.append(f'      <div id="cap{g}" class="clip cap" data-start="{start:.3f}" data-duration="{end - start:.3f}" '
                   f'data-track-index="5" data-track-kind="captions"><p{style}>{" ".join(spans)}</p></div>')
    return "\n".join(out)


def caption_js():
    lines = []
    for g, (a, b) in enumerate(GROUPS):
        _, end = group_window(g)
        for i in range(a, b):
            if WORDS[i][0] in DATES:
                # a data salta grande e assenta, no instante em que é falada
                lines.append(f'      tl.fromTo("#w{i}", {{ opacity: 0, scale: 1.9, y: -10 }}, '
                             f'{{ opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(2.2)" }}, {t(WORDS[i][1]) - 0.04:.3f});')
                continue
            lines.append(f'      tl.fromTo("#w{i}", {{ opacity: 0, y: 12, filter: "blur(4px)" }}, '
                         f'{{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.14, ease: "power3.out" }}, {t(WORDS[i][1]) - 0.03:.3f});')
        lines.append(f'      tl.to("#cap{g} p", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {end - 0.1:.3f});')
    return "\n".join(lines)


def giants_html():
    out = []
    for k, (word, a, b, top, size) in enumerate(GIANTS):
        out.append(f'      <div id="g{k}" class="clip giant" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3" '
                   f'data-track-kind="graphics" data-layout-allow-overlap{' style="z-index:9"' if k == 0 else ''}><div class="w" style="top:{top}px;font-size:{size}px">'
                   f'{html.escape(word)}</div></div>')
    return "\n".join(out)


def giants_js():
    lines = []
    for k, (word, a, b, top, size) in enumerate(GIANTS):
        lines.append(f'      tl.fromTo("#g{k} .w", {{ scale: 1.14, opacity: 0, filter: "blur(14px)" }}, '
                     f'{{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "expo.out" }}, {a + 0.02:.3f});')
    return "\n".join(lines)


# palavras que ganham o grave de impacto além do whoosh (as de maior peso)
HEAVY = {"Todos", "30%", "Turco"}


def giants_sfx():
    """Whoosh curto chegando e um impacto na hora em que a palavra assenta."""
    out, track = [], 20
    for k, (word, a, _, _, _) in enumerate(GIANTS):
        out.append(f'      <audio id="sfx_g{k}_in" class="clip" src="assets/audio/sfx/whoosh_curto.mp3" data-start="{max(a - 0.14, 0):.3f}" '
                   f'data-duration="0.57" data-track-index="{track}" data-volume="0.3"></audio>')
        track += 1
        src, vol, dur = ("impacto_grave.mp3", 0.34, 2.12) if word in HEAVY else ("whoosh.mp3", 0.28, 0.57)
        out.append(f'      <audio id="sfx_g{k}_hit" class="clip" src="assets/audio/sfx/{src}" data-start="{a + 0.04:.3f}" '
                   f'data-duration="{dur}" data-track-index="{track}" data-volume="{vol}"></audio>')
        track += 1
    # pop em cada data falada
    for k, i in enumerate(i for i, w in enumerate(WORDS) if w[0] in DATES):
        out.append(f'      <audio id="sfx_d{k}" class="clip" src="assets/audio/sfx/pop.mp3" data-start="{t(WORDS[i][1]) - 0.02:.3f}" '
                   f'data-duration="0.72" data-track-index="{40 + k}" data-volume="0.3"></audio>')
    return "\n".join(out)


template = open(os.path.join(HERE, "_fontes_build", "overlay_v4_template.html"), encoding="utf-8").read()
page = (template.replace("<!--CAPTIONS-->", caption_html()).replace("//CAPTION_TWEENS", caption_js())
        .replace("<!--GIANTS-->", giants_html()).replace("<!--GIANT_SFX-->", giants_sfx()).replace("//GIANT_TWEENS", giants_js())
        .replace("__DURATION__", f"{DURATION}").replace("main_template_v4", "main"))
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html v4 (teste editorial) gerado:", len(GROUPS), "legendas,", len(GIANTS), "palavras gigantes")
