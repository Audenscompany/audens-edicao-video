"""Concorrência (edição média) da Alles Burguer: "teste do hambúrguer". Três perguntas viram uma lista que marca
sozinha; a parte da dor é só texto em fundo escuro; a cor volta com flash em "Na Alles".
Nenhuma casa é citada. Voz @rolezandocuritiba.
Uso: python build.py [base]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from comum.lib import CARD_HTML, Voz, base, card_js, pagina

HERE = os.path.dirname(os.path.abspath(__file__))
V = Voz("conc", vo_start=0.0, tail=1.9)
END = V.end_t
L = 0.06
s = V.s
t_tem = s("tem")
t_pao = s("o", t_tem)
t_mai = s("a", t_pao)
t_dor = s("se", t_mai)
t_na = s("na", t_dor)
t_sai = s("e", t_na)
t_lugar = s("é", t_sai + 0.8)
t_clica = s("clica")

SHOTS = [  # v3 (09/11/2026): só burgers do cardápio de hoje, takes de outubro
    ("IMG_3054", 3.0, 0.0),                                # gancho: o Alles Salada no prato
    ("IMG_2967", 1.0, t_tem - L),                          # "Tem 150 gramas de carne?": as carnes na chapa, abaixo do cartão
    ("IMG_2978", 1.0, t_pao - L),                          # "O pão é brioche?": o Blumenau na mão, o pão abaixo do cartão
    ("IMG_2981", 3.0, t_mai - L),                          # "A maionese é artesanal?": a maionese do Blumenau
    ("FUNDO_escuro", 0.0, t_dor - L),                      # dor: só texto em fundo escuro (nenhum lanche da casa em preto e branco)
    ("IMG_3007", 0.0, t_na - L),                           # "Na Alles Búrguer isso é o padrão": o Supreme diante do logo
    ("IMG_3006", 1.0, t_sai - L),                          # preço
    ("IMG_0407", 0.4, t_lugar - L),                        # "É lá no Taboão, todo dia"
    ("IMG_3051", 0.2, t_clica - L),                        # CTA: o Salada inteiro
]
if len(sys.argv) > 1 and sys.argv[1] == "base":
    base("conc", SHOTS, END)

corpo, js, sfx = [], [], []

corpo.append('<div class="fade" id="fadeg"></div>')
# gancho
corpo.append('<div class="gancho" id="g"><small>ANTES DE PEDIR HOJE</small><b>FAZ ESSE</b><b class="am">TESTE</b></div>')
js.append(f'      tl.fromTo("#g small", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, immediateRender: false }}, 0.05);')
tt = s("faz")
js.append(f'      tl.fromTo("#g b", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "power4.out", stagger: 0.12, immediateRender: false }}, {tt - 0.06:.3f});')
js.append(f'      tl.to("#g", {{ opacity: 0, duration: 0.12 }}, {t_tem - 0.16:.3f});')
sfx.append(("impact-bass-1.mp3", tt - 0.06, 0.9, 0.16))

# lista que se marca
ITENS = [("150 g de carne?", t_tem, s("carne")), ("Pão brioche?", t_pao, s("brioche")), ("Maionese artesanal?", t_mai, s("artesanal"))]
linhas = "".join(f'<li id="i{k}"><i id="x{k}"></i><span>{txt}</span></li>' for k, (txt, _, _) in enumerate(ITENS))
corpo.append(f'<div class="lista" id="lista"><small>TESTE DO HAMBÚRGUER</small><ul>{linhas}</ul></div>')
js.append(f'      tl.fromTo("#lista", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", immediateRender: false }}, {t_tem - 0.04:.3f});')
for k, (_, a, b) in enumerate(ITENS):
    js.append(f'      tl.fromTo("#i{k}", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.26, ease: "power3.out", immediateRender: false }}, {a - 0.02:.3f});')
    js.append(f'      tl.fromTo("#x{k}", {{ scale: 0 }}, {{ scale: 1, duration: 0.24, ease: "back.out(3)", immediateRender: false }}, {b + 0.08:.3f});')
    sfx += [("click-soft.mp3", b + 0.08, 0.37, 0.24)]
js.append(f'      tl.to("#lista", {{ opacity: 0, duration: 0.12 }}, {t_dor - 0.12:.3f});')

# dor em preto e branco
corpo.append('<div class="dor" id="dor"><small>SE FALTOU ALGUMA</small><b>PAGANDO</b><b>POR <u id="risco">MENOS</u></b></div>')
tp = s("pagando")
js.append(f'      tl.fromTo("#dor small", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, {t_dor:.3f});')
js.append(f'      tl.fromTo("#dor b", {{ opacity: 0, y: 34 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", stagger: 0.12, immediateRender: false }}, {tp - 0.06:.3f});')
js.append(f'      tl.to("#dor", {{ opacity: 0, duration: 0.08 }}, {t_na - 0.1:.3f});')
sfx.append(("whoosh-short.mp3", t_dor - 0.04, 0.5, 0.12))

# flash e padrão
corpo.append('<div class="flash" id="flash"></div>')
js.append(f'      tl.fromTo("#flash", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, {t_na - L:.3f});')
sfx.append(("impact-bass-2.mp3", t_na - L, 0.9, 0.18))
corpo.append('<div class="placar" id="placar"><span>3/3</span><div><small>NA ALLES</small><b>É O PADRÃO</b></div></div>')
js.append(f'      tl.fromTo("#placar", {{ opacity: 0, scale: 1.3, rotation: -3 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.3, ease: "power4.out", immediateRender: false }}, {s("isso", t_na) - 0.04:.3f});')
js.append(f'      tl.to("#placar", {{ opacity: 0, duration: 0.1 }}, {t_lugar - 0.1:.3f});')
sfx.append(("pop.mp3", s("isso", t_na) - 0.04, 0.3, 0.26))

# preço
corpo.append('<div class="preco" id="preco"><small>A PARTIR DE</small><b>R$ 33</b></div>')
t_r = t_sai + 0.05
js.append(f'      tl.fromTo("#preco", {{ opacity: 0, scale: 1.3, rotation: 2 }}, {{ opacity: 1, scale: 1, rotation: 2, duration: 0.3, ease: "power4.out", immediateRender: false }}, {t_r:.3f});')
js.append(f'      tl.to("#preco", {{ opacity: 0, duration: 0.1 }}, {t_lugar - 0.1:.3f});')
sfx.append(("pop.mp3", t_r, 0.3, 0.26))

# onde
corpo.append('<div class="onde" id="onde"><svg viewBox="0 0 24 32" width="46" height="60"><path fill="#a81e1e" d="M12 0C5.4 0 0 5.4 0 12c0 9 12 20 12 20s12-11 12-20C24 5.4 18.6 0 12 0z"/><circle fill="#fff" cx="12" cy="12" r="4.6"/></svg><div><b>Taboão, Rio do Sul</b><span>todo dia, 17h30 às 23h</span></div></div>')
js.append(f'      tl.fromTo("#onde", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.34, ease: "expo.out", immediateRender: false }}, {t_lugar:.3f});')
js.append(f'      tl.to("#onde", {{ opacity: 0, duration: 0.1 }}, {t_clica - 0.1:.3f});')
sfx.append(("pop.mp3", t_lugar, 0.3, 0.2))

# CTA
corpo.append('<div class="fade" id="fade"></div>')
corpo.append(CARD_HTML)
js.append(f'      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {t_clica - 0.05:.3f});')
js.append(card_js(t_clica))
sfx.append(("click-soft.mp3", t_clica, 0.37, 0.24))

css = """
      @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf"); }
      :root { --ouro: #f6b81c; --verm: #c8201f; --ink: #15100c; }
      .gancho { position: absolute; left: 0; right: 0; top: 280px; text-align: center; color: #fff; z-index: 6; }
      .gancho small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 40px; letter-spacing: .1em; opacity: 0; text-shadow: 0 3px 16px rgba(0,0,0,.7); }
      .gancho b { display: block; font-family: "Anton", sans-serif; font-weight: 400; font-size: 180px; line-height: 1.05; opacity: 0; text-shadow: 0 8px 34px rgba(0,0,0,.55); }
      .gancho .am { color: var(--ouro); }
      .lista { position: absolute; left: 60px; right: 60px; top: 280px; padding: 26px 34px 30px; border-radius: 30px; opacity: 0; z-index: 6;
               background: #fff; box-shadow: 0 22px 60px rgba(0,0,0,.4); }
      .lista small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 30px; letter-spacing: .12em; color: var(--verm); margin-bottom: 16px; }
      .lista ul { list-style: none; }
      .lista li { display: flex; align-items: center; gap: 22px; height: 88px; font-family: "Anton", sans-serif; font-size: 62px; color: var(--ink); opacity: 0; }
      .lista li + li { border-top: 2px solid #eee; }
      .lista i { position: relative; display: block; flex: none; width: 58px; height: 58px; border-radius: 14px; background: var(--verm); transform: scale(0); }
      .lista i::after { content: ""; position: absolute; left: 20px; top: 8px; width: 15px; height: 30px; border: solid #fff; border-width: 0 8px 8px 0; transform: rotate(42deg); }
      .dor { position: absolute; left: 0; right: 0; top: 620px; text-align: center; color: #fff; z-index: 6; }
      .dor small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 40px; letter-spacing: .1em; margin-bottom: 8px; opacity: 0; }
      .dor b { display: block; font-family: "Anton", sans-serif; font-weight: 400; font-size: 170px; line-height: 1.08; opacity: 0; }
      .dor u { text-decoration: none; color: #ff6a5f; }
      .flash { position: absolute; inset: 0; background: #fff; opacity: 0; z-index: 9; }
      .placar { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 300px; display: flex; align-items: center; gap: 26px; padding: 18px 40px 18px 26px; border-radius: 26px;
                background: var(--verm); color: #fff; opacity: 0; z-index: 6; box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .placar span { font-family: "Anton", sans-serif; font-size: 130px; line-height: 1; color: var(--ouro); }
      .placar small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 30px; letter-spacing: .12em; }
      .placar b { display: block; font-family: "Anton", sans-serif; font-weight: 400; font-size: 72px; line-height: 1.1; }
      .preco { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 1220px; padding: 18px 54px 22px; border-radius: 26px; text-align: center;
               background: var(--ouro); color: var(--ink); opacity: 0; z-index: 6; box-shadow: 0 18px 50px rgba(0,0,0,.4); }
      .preco small { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: .12em; }
      .preco b { display: block; font-family: "Anton", sans-serif; font-weight: 400; font-size: 160px; line-height: 1.08; }
      .onde { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 1260px; display: flex; align-items: center; gap: 22px; padding: 20px 38px; border-radius: 24px;
              background: #fff; opacity: 0; z-index: 6; box-shadow: 0 16px 44px rgba(0,0,0,.35); }
      .onde b { display: block; font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: var(--ink); }
      .onde span { display: block; font-family: "Inter", sans-serif; font-weight: 600; font-size: 34px; color: #666; }
      .fade { position: absolute; left: 0; right: 0; bottom: 0; height: 760px; opacity: 0; z-index: 1; background: linear-gradient(0deg, rgba(0,0,0,.6), rgba(0,0,0,0)); }
      #fadeg { display: none; }
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(
    pagina(css, "\n".join("        " + c for c in corpo), "\n".join(js), sfx, END, V.dur))
print("conc index.html | duração", END, "| voz", round(V.dur, 2))
