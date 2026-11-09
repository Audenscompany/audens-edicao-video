"""Story 1 · UGC, edição clean. Voz @guiacapixaba. Sem grafismo além da legenda, do pino de local e do card final.
Uso: python build.py [--sem-base]
"""
import os
import sys
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comum"))
from hf import CARD_HTML, audios, esc, pagina  # noqa: E402
from pipeline import BRUTOS, RAIZ, Tempos, montar_base  # noqa: E402

AD = "ugc"
T = Tempos(AD)
s, e = T.start, T.end
LEAD = 0.06
with wave.open(os.path.join(RAIZ, AD, "assets", "audio", "narracao.wav")) as w:
    VOZ = w.getnframes() / w.getframerate()
FIM = round(VOZ + 1.1, 2)
B9265 = "IMG_9265"  # takes/IMG_9265.mp4 (pasta MATERIAIS DOGUITO no Drive; materiais_brutos foi esvaziada)

PLANOS = [
    dict(take="IMG_3096", ini=34.6, t=0.0),                              # "olha o tamanho desse dog": corte do dog aberto
    dict(take="IMG_3068", ini=6.8, t=s("é") - LEAD),                     # o de alcatra
    dict(take="IMG_3090", ini=17.3, t=s("lá") - LEAD),                   # lá no Taboão: a equipe com o dog no prato
    dict(take="IMG_3060", ini=2.2, t=s("a", 1) - LEAD),            # alcatra na chapa
    dict(take="IMG_3064", ini=2.3, t=s("e", 1) - LEAD),                    # duas salsichas saindo da panela
    dict(take="IMG_3068", ini=0.2, t=s("vinagrete") - LEAD),             # vinagrete, milho, ervilha
    dict(take=B9265, ini=0.5, t=s("muita") - LEAD),                      # batata palha caindo
    dict(take="IMG_3352", ini=5.0, t=s("esse") - LEAD),                  # fome de verdade: mordida
    dict(take="IMG_3084", ini=2.2, t=s("e", 3) - LEAD),          # de bacon
    dict(take="IMG_3080", ini=2.0, t=s("e", 4) - LEAD),         # de coração
    dict(take="IMG_3094", ini=26.6, t=s("pede") - LEAD),                 # dog aberto, fecha o vídeo
]

# legendas: (primeira palavra, ocorrência, texto, palavras em amarelo)
LEG = [
    ("gente", 1, "Gente, olha o tamanho", ["tamanho"]),
    ("desse", 1, "desse dog", ["dog"]),
    ("é", 1, "É o de alcatra", ["alcatra"]),
    ("da", 1, "da Doguito", ["Doguito"]),
    ("lá", 1, "lá no Taboão,", []),
    ("em", 1, "em Rio do Sul", []),
    ("a", 1, "A alcatra vai pra chapa", ["chapa"]),
    ("e", 1, "e vêm duas salsichas", ["duas"]),
    ("vinagrete", 1, "vinagrete, milho, ervilha", []),
    ("e", 2, "e muita batata palha", ["batata", "palha"]),
    ("esse", 1, "Esse aqui é pra quem chega", []),
    ("com", 1, "com fome de verdade", ["fome"]),
    ("e", 3, "E tem de bacon", ["bacon"]),
    ("e", 4, "e de coração também", ["coração"]),
    ("pede", 1, "Pede no link aqui embaixo", ["link"]),
    ("e", 5, "e depois me conta", []),
    ("o", 3, "o que achou", []),
]

CSS = """
      #fade { position: absolute; left: 0; right: 0; top: 860px; height: 620px;
              background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.42) 45%, rgba(0,0,0,.42) 70%, rgba(0,0,0,0)); }
      .leg { position: absolute; left: 90px; right: 90px; top: 1120px; text-align: center; }
      .leg p { margin: 0; font-family: "Inter", sans-serif; font-weight: 800; font-size: 68px; line-height: 1.12; letter-spacing: -0.015em;
               color: #fff; text-shadow: 0 3px 18px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.5); }
      .leg b { color: #ffc61a; font-weight: 800; }
      #pino { position: absolute; left: 0; right: 0; top: 300px; display: flex; justify-content: center; }
      #pino div { display: flex; align-items: center; gap: 14px; padding: 16px 30px 16px 24px; border-radius: 999px; background: #fff; opacity: 0;
                  font-family: "Inter", sans-serif; font-weight: 700; font-size: 38px; color: #111; box-shadow: 0 10px 30px rgba(0,0,0,.25); }
      #pino svg { width: 34px; height: 34px; fill: #d81f26; }
"""


def legenda(i, item, proximo):
    w, n, txt, amarelas = item
    t0 = s(w, n) - 0.03
    t1 = (s(proximo[0], proximo[1]) - 0.03) if proximo else (e("achou") + 0.5)
    h = esc(txt)
    for a in amarelas:
        h = h.replace(a, f"<b>{a}</b>")
    return (f'      <div id="l{i}" class="clip leg" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="3"><p>{h}</p></div>', t0)


def main():
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    corpo, js = ['      <div id="fade" class="clip" data-start="0" data-duration="%.3f" data-track-index="1"></div>' % (s("pede") - 0.1)], []
    for i, it in enumerate(LEG):
        linha, t0 = legenda(i, it, LEG[i + 1] if i + 1 < len(LEG) else None)
        corpo.append(linha)
        js.append(f'      tl.fromTo("#l{i} p", {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.16, ease: "power2.out" }}, {t0:.3f});')
    t_pino, t_pino_fim = s("lá") - 0.02, s("a", 1) - 0.1
    corpo.append(f'      <div id="pino" class="clip" data-start="{t_pino:.3f}" data-duration="{t_pino_fim - t_pino:.3f}" data-track-index="4"><div>'
                 '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
                 'Taboão, Rio do Sul</div></div>')
    js.append(f'      tl.fromTo("#pino div", {{ scale: .7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {t_pino:.3f});')
    t_card = s("link") - 0.15
    corpo.append(f'      <div id="card" class="clip" data-start="{t_card:.3f}" data-duration="{FIM - t_card:.3f}" data-track-index="5">')
    corpo.append("        " + CARD_HTML + "\n      </div>")
    js.append(f"      igEntra({t_card:.3f});")
    sfx = [("pop.mp3", t_pino, 0.3, 0.22), ("click-soft.mp3", t_card, 0.37, 0.3)]
    pagina(AD, FIM, CSS, "\n".join(corpo), audios(FIM, 0, VOZ, sfx), "\n".join(js))
    print("ugc ok", FIM)


if __name__ == "__main__":
    main()
