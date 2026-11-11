"""Tia Penha · story UGC (estilo 07, UGC clean). Voz ElevenLabs Malu. Legenda branca simples, pino de local e card final.
Modelo: projetos/doguito-stories/ugc. Takes em velocidade normal, cor original (mezz.sh), sem som dos takes.
Uso: python ugc/build.py [--sem-base]
"""
import os
import sys
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comum"))
from hf import CARD_HTML, audios, esc, pagina  # noqa: E402
from pipeline import RAIZ, Tempos, montar_base  # noqa: E402

AD = "ugc"
T = Tempos(AD)
s, e = T.start, T.end
LEAD = 0.06
with wave.open(os.path.join(RAIZ, AD, "assets", "audio", "narracao.wav")) as w:
    VOZ = w.getnframes() / w.getframerate()
FIM = round(VOZ + 1.1, 2)


def antes(w, n=1):
    """Início da palavra anterior (ex.: o "O" de "O campeão")."""
    return T.p[T.idx(w, n) - 1]["s"]


# v2 (feedback 11/11/2026): "os takes têm que dar ênfase no produto", referência @burguer_fc (lanche enchendo a tela,
# na mão ou no prato, pouco fundo). Saíram o salão (8938), os amigos de cima (8986) e os lanches mordidos (8992).
# v4 (feedback na v3): "os hambúrgueres estão meio fora de enquadramento, não parece que estão no centro".
# Cada plano tem quadro=(aproximação, [(fração do plano, centro x, centro y do lanche)]): o recorte 9:16 segue o lanche
# (comum/pipeline.py: enquadrar). Os centros foram marcados na base de conferência (ENQ_DEBUG=1, grade 10x10).
# Trocados porque o lanche já estava na borda no take original: 8947 -> 8951 (gorgonzola), 8954 -> 8961 (crispy no prato);
# 0373 e 0382 começam mais tarde, onde o lanche está no meio. Takes 4:3 entram inteiros (IMG_NNNNw, 1440 px de largura).
PLANOS = [
    dict(take="IMG_8965w", ini=0.0, t=0.0, quadro=(1.1, [(0, 0.34, 0.50), (0.5, 0.36, 0.50), (1, 0.40, 0.50)])),                       # "olha como tá cheia…": Cheddar Bacon, salão cheio desfocado atrás
    dict(take="IMG_0373", ini=1.0, t=s("é") - LEAD, quadro=(1.25, [(0, 0.62, 0.58), (1, 0.63, 0.58)])),  # de 3 s em diante a mão mexe o lanche (tremor 1,6 px); aqui 0,4 px              # "É a Tia Penha…": Crispy Chicken na mão
    dict(take="IMG_8951w", ini=1.0, t=antes("campeão") - LEAD, quadro=(1.15, [(0, 0.50, 0.51), (1, 0.50, 0.52)])),   # "O campeão de vendas é o de gorgonzola"
    dict(take="IMG_8974w", ini=1.04, t=s("com", 1) - LEAD, quadro=(1.1, [(0, 0.425, 0.48), (0.5, 0.42, 0.48), (1, 0.40, 0.48)])),       # "com cebola crocante e farofa de bacon com mel" (ini 1.0 repetia quadros)
    dict(take="IMG_0377w", ini=1.5, t=s("e", 2) - LEAD, quadro=(1.0, [(0, 0.50, 0.53), (1, 0.53, 0.53)])),          # "E pra quem chega com fome… Duplo Bacon"
    dict(take="IMG_0369", ini=1.0, t=s("com", 4) - LEAD, quadro=(1.1, [(0, 0.45, 0.46), (1, 0.44, 0.45)])),         # "com duas carnes e cheddar em dobro": Duplo Bacon na mão
    dict(take="IMG_8961w", ini=0.0, t=s("abre") - LEAD, quadro=(1.2, [(0, 0.33, 0.60), (0.5, 0.35, 0.60), (1, 0.38, 0.60)])),          # "Abre todo dia…": Crispy Chicken no prato, salão atrás
    dict(take="IMG_8946", ini=3.0, t=s("pede") - LEAD, quadro=(1.15, [(0, 0.41, 0.56), (0.27, 0.49, 0.56), (0.54, 0.45, 0.56), (0.7, 0.41, 0.56), (1, 0.42, 0.56)])),  # Duplo Bacon inteiro no prato, salão atrás; fecha com o card (lanche mais alto no quadro para o card cair no prato). v5: o 0382 parecia queimado (carne escura e seca)
]

# legendas: (primeira palavra, ocorrência, texto, palavras em amarelo)
LEG = [
    ("gente", 1, "Gente, olha como tá cheia", ["cheia"]),
    ("essa", 1, "essa hamburgueria", []),
    ("aqui", 1, "aqui em Belo Horizonte", ["Belo Horizonte"]),
    ("é", 1, "É a Tia Penha,", ["Tia Penha"]),
    ("na", 1, "na rua Contagem", []),
    ("o", 1, "O campeão de vendas", ["campeão"]),
    ("é", 2, "é o de gorgonzola", ["gorgonzola"]),
    ("com", 1, "com cebola crocante", ["crocante"]),
    ("e", 1, "e farofa de bacon com mel", ["bacon", "mel"]),
    ("e", 2, "E pra quem chega", []),
    ("com", 3, "com fome de verdade", ["fome"]),
    ("tem", 1, "tem o Duplo Bacon", ["Duplo Bacon"]),
    ("com", 4, "com duas carnes", ["duas"]),
    ("e", 3, "e cheddar em dobro", ["cheddar"]),
    ("abre", 1, "Abre todo dia", ["todo dia"]),
    ("das", 1, "das 18h às 23h", ["18h", "23h"]),
    ("pede", 1, "Pede no link aqui embaixo", ["link"]),
    ("e", 4, "e depois me conta", []),
    ("o", 4, "o que achou", []),
]

# Legenda (v6, 11/11/2026: "baixa mais um pouco a legenda e usa outros tipos de legenda se achar mais legal").
# Desceu de 1240 para 1310 px; o card do Instagram ficou menor e foi para 1420 px (termina em 1540, limite do story).
# LEGENDA=karaoke (padrão): texto branco, a palavra falada acende em amarelo e sobe 7 px; palavra-chave fica amarela.
# (aumentar a palavra acesa comia o espaço da vizinha: só cor e movimento)
# LEGENDA=caixa: caixa branca arredondada com marca-texto amarelo na palavra-chave (receita do estilo 11, burgerhouse-ugc).
LEGENDA = os.environ.get("LEGENDA", "karaoke")
TOPO_LEG = 1310

CSS_COMUM = """
      .bib-ig-row { top: 1420px !important; }
      .bib-ig { padding: 10px 34px 10px 10px !important; gap: 20px !important; }
      .bib-ig-ring { width: 100px !important; height: 100px !important; padding: 4px !important; }
      .bib-ig-ring img { width: 92px !important; height: 92px !important; border-width: 3px !important; }
      .bib-ig-handle { font-size: 40px !important; }
      .bib-ig-sub { font-size: 27px !important; }
      #pino { position: absolute; left: 0; right: 0; top: 300px; display: flex; justify-content: center; }
      #pino div { display: flex; align-items: center; gap: 14px; padding: 16px 30px 16px 24px; border-radius: 999px; background: #fff; opacity: 0;
                  font-family: "Inter", sans-serif; font-weight: 700; font-size: 38px; color: #111; box-shadow: 0 10px 30px rgba(0,0,0,.25); }
      #pino svg { width: 34px; height: 34px; fill: #AE0925; }
"""

CSS_KARAOKE = f"""
      #fade {{ position: absolute; left: 0; right: 0; top: {TOPO_LEG - 260}px; height: 600px;
              background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.42) 45%, rgba(0,0,0,.42) 70%, rgba(0,0,0,0)); }}
      .leg {{ position: absolute; left: 70px; right: 70px; top: {TOPO_LEG}px; text-align: center; }}
      .leg p {{ margin: 0; font-family: "Inter", sans-serif; font-weight: 800; font-size: 66px; line-height: 1.12; letter-spacing: -0.015em;
               color: #fff; text-shadow: 0 0 2px rgba(0,0,0,.9), 0 3px 18px rgba(0,0,0,.6), 0 1px 3px rgba(0,0,0,.6); }}
      .leg .w {{ display: inline-block; transform-origin: 50% 75%; }}
"""

CSS_CAIXA = f"""
      .leg {{ position: absolute; left: 0; width: 1080px; top: {TOPO_LEG}px; display: flex; justify-content: center; }}
      .leg p {{ display: inline-block; max-width: 900px; margin: 0; text-align: center; background: #fff; color: #111;
               font-family: "Inter", sans-serif; font-weight: 700; font-size: 52px; line-height: 1.22; padding: 14px 28px 16px;
               border-radius: 22px; box-shadow: 0 10px 30px rgba(0,0,0,.25); opacity: 0; }}
      .leg mark {{ background: linear-gradient(180deg, transparent 52%, #ffd84a 52%, #ffd84a 92%, transparent 92%); color: inherit; padding: 0 4px; }}
"""

CSS = CSS_COMUM + (CSS_CAIXA if LEGENDA == "caixa" else CSS_KARAOKE)


def faixa(i):
    """Início e fim da legenda i (vai até a próxima começar)."""
    w, n = LEG[i][0], LEG[i][1]
    t0 = s(w, n) - 0.03
    t1 = (s(LEG[i + 1][0], LEG[i + 1][1]) - 0.03) if i + 1 < len(LEG) else (e("achou") + 0.5)
    return t0, t1


def tempos_palavras(i):
    """Tempo de cada palavra escrita da legenda i. Se o texto escrito difere do falado ("18h" x "seis"), distribui
    as palavras escritas pelas faladas na ordem."""
    k0 = T.idx(LEG[i][0], LEG[i][1])
    k1 = T.idx(LEG[i + 1][0], LEG[i + 1][1]) if i + 1 < len(LEG) else len(T.p)
    faladas = [T.p[k]["s"] for k in range(k0, k1)]
    escritas = LEG[i][2].split()
    return [(pal, faladas[int(j * len(faladas) / len(escritas))]) for j, pal in enumerate(escritas)]


def legenda(i):
    w, n, txt, amarelas = LEG[i]
    t0, t1 = faixa(i)
    js = []
    if LEGENDA == "caixa":
        h = esc(txt)
        for a in amarelas:
            h = h.replace(a, f"<mark>{a}</mark>")
        js.append(f'      tl.fromTo("#l{i} p", {{ opacity: 0, scale: 0.88, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.18, ease: "back.out(2)" }}, {t0:.3f});')
    else:
        chave = {p for a in amarelas for p in a.split()}
        spans, pal = [], tempos_palavras(i)
        for j, (palavra, tp) in enumerate(pal):
            spans.append(f'<span class="w w{j}">{esc(palavra)}</span>')
            limpa = palavra.strip(",.")
            ta = tp - 0.04
            js.append(f'      tl.fromTo("#l{i} .w{j}", {{ color: "#ffffff", y: 0 }}, {{ color: "#ffc61a", y: -7, duration: 0.09, ease: "power2.out" }}, {ta:.3f});')
            fim = (pal[j + 1][1] - 0.04) if j + 1 < len(pal) else t1 - 0.05
            volta = {"y": 0} if limpa in chave else {"y": 0, "color": "#ffffff"}
            props = ", ".join(f'{k}: {v if k == "y" else chr(34) + v + chr(34)}' for k, v in volta.items())
            js.append(f'      tl.to("#l{i} .w{j}", {{ {props}, duration: 0.12, ease: "power2.out" }}, {max(fim, ta + 0.1):.3f});')
        h = " ".join(spans)
        js.insert(0, f'      tl.fromTo("#l{i} p", {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.14, ease: "power2.out" }}, {t0:.3f});')
    html = f'      <div id="l{i}" class="clip leg" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="3"><p>{h}</p></div>'
    return html, js, t0


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    t_card = s("link") - 0.15
    corpo, js, sfx_leg = [], [], []
    if LEGENDA != "caixa":
        corpo.append('      <div id="fade" class="clip" data-start="0" data-duration="%.3f" data-track-index="1"></div>' % (s("pede") - 0.1))
    for i in range(len(LEG)):
        linha, js_i, t0 = legenda(i)
        corpo.append(linha)
        js += js_i
        if LEGENDA == "caixa":
            sfx_leg.append(("click-soft.mp3", t0, 0.37, 0.12))  # clique baixinho a cada caixa, como no estilo 11
    t_pino, t_pino_fim = s("aqui", 1) - 0.02, antes("campeão") - 0.1
    corpo.append(f'      <div id="pino" class="clip" data-start="{t_pino:.3f}" data-duration="{t_pino_fim - t_pino:.3f}" data-track-index="4"><div>'
                 '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
                 'R. Contagem, 1743 · Santa Inês</div></div>')
    js.append(f'      tl.fromTo("#pino div", {{ scale: .7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {t_pino:.3f});')
    corpo.append(f'      <div id="card" class="clip" data-start="{t_card:.3f}" data-duration="{FIM - t_card:.3f}" data-track-index="5">')
    corpo.append("        " + CARD_HTML + "\n      </div>")
    js.append(f"      igEntra({t_card:.3f});")
    sfx = [("pop.mp3", t_pino, 0.3, 0.22), ("click-soft.mp3", t_card, 0.37, 0.3)] + sfx_leg
    pagina(AD, FIM, CSS, "\n".join(corpo), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("ugc ok", FIM, "legenda:", LEGENDA)


if __name__ == "__main__":
    main()
