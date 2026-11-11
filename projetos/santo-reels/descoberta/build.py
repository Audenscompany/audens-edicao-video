"""Santo Burger Linhares · reels "descoberta" (estilo 04 Descoberta cinética).

A edição segue a voz: cada plano corta em start("palavra") - 0,06 s e cada grafismo entra na palavra dele.
Um grafismo por frase no lugar de legenda corrida: nome do lanche (rótulo mono + Anton creme) e etiquetas de
ingrediente (biblioteca 06), cartão do horário (biblioteca 07) e card do Instagram no fechamento (biblioteca 01).
Cores do Santo: preto, creme do logo e o amarelo do cardápio/pão.
Uso: python build.py [--sem-base]   (depois: npx --yes hyperframes@0.8.212 check / snapshot / render)
"""
import os
import sys
import wave

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "comum"))
from hf import FONTES, audios, esc  # noqa: E402
from pipeline import RAIZ, Tempos, montar_base  # noqa: E402

AD = "descoberta"
T = Tempos(AD)
s, e = T.start, T.end
L = 0.06  # o corte chega um pouco antes da palavra

with wave.open(os.path.join(AQUI, "assets", "audio", "narracao.wav")) as w:
    VOZ_DUR = w.getnframes() / w.getframerate()
FIM = round(VOZ_DUR + 2.1, 2)

# ---------------------------------------------------------------- planos (take, segundo no take, instante do corte)
P = lambda take, ini, t, **k: dict(take=take, ini=ini, t=round(t, 3), **k)  # noqa: E731
PLANOS = [
    # v2 (11/11/2026): "quero takes com o burguer no centro e com uma estabilização melhor". Só planos com o lanche inteiro
    # (saíram os closes com as laterais cortadas: 1107, 1170, 1297, 1165, 1293, 1164, 3567, 3545, 3539). Takes 4K entram em
    # 1440x2560 (IMG_NNNNw) e quadro=(aproximação, [(fração do plano, cx, cy)]) põe o centro do lanche no centro do 9:16
    # (centros marcados com comum/grade.py). Estabilização vidstab de 1 s em todos (comum/pipeline.py, ESTAB = 30).
    P("IMG_1129w", 0.3, 0.0, quadro=(1.0, [(0, 0.50, 0.40), (1, 0.50, 0.40)])),            # gancho: Santo Burger triplo inteiro nas mãos
    P("IMG_1169w", 0.5, s("pecado") - L, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),  # "pecado": o Pecador inteiro nas luvas
    P("IMG_1356", 0.3, s("salvação") - L, estab=60),                                                   # "salvação": a Salvação inteira nas luvas
    P("IMG_1328w", 2.6, s("é") - L, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),      # "É o Santo Búrguer, lá em Interlagos": parede SANTO BURGER
    P("IMG_1166w", 0.5, s("o", 3) - L, quadro=(1.05, [(0, 0.46, 0.50), (1, 0.46, 0.50)])),  # "O Pecador vem com": inteiro, a câmera chega perto
    P("IMG_1163w", 30.7, s("duplo") - L, quadro=(1.2, [(0, 0.44, 0.45), (1, 0.44, 0.45)])),  # "duplo bacon": o bacon vai por cima
    P("IMG_1166w", 2.0, s("banana") - L, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),   # "banana": de perto, a banana entre o bacon
    P("IMG_1290", 0.3, s("a", 2) - L, estab=60),                                                       # "A Salvação leva abacaxi com mel": inteira no prato
    P("IMG_3570", 4.5, s("no") - L),                                                         # "No Iluminado": na mão, centralizado (só existe de perto)
    P("IMG_3571", 5.0, s("barbecue") - L),                                                   # "o barbecue escorre por cima do bacon"
    P("IMG_3681", 2.0, s("e", 3) - L, estab=60),                                                       # "pra quem tá com muita fome ... Misericórdia": inteiro no prato
    P("IMG_3548w", 4.0, s("com", 4) - L, estab=60, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),  # "dois blends e cebola caramelizada": camadas, nas mãos
    P("IMG_3526w", 2.6, s("tudo") - L, estab=60, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),   # "Tudo no pão brioche chapeado"
    P("IMG_3682", 8.0, s("abre") - L, tripe=True),                                                       # "Abre de terça a domingo...": Misericórdia inteiro (sob o cartão)
    P("IMG_3681", 6.0, s("pede") - L, estab=60),                                                       # "Pede pelo link": Misericórdia inteiro no prato (o 1328 de 6,4 s em diante tremia 4,4 px já no bruto)
    P("IMG_1169w", 2.0, s("pecador", 2) - L, quadro=(1.0, [(0, 0.50, 0.50), (1, 0.50, 0.50)])),  # "Pecador"
    P("IMG_1357", 3.5, s("salvação", 3) - L),                                                # "ou Salvação" até o fim: plano aberto (regra 16)
]

# ---------------------------------------------------------------- blocos de grafismo (início, fim)
B = {
    "hook": (0.0, s("é") - 0.1),
    "marca": (s("é") - L, s("o", 3) - 0.12),
    "pecador": (s("o", 3) - L, s("a", 2) - 0.12),
    "salvacao": (s("a", 2) - L, s("no") - 0.12),
    "iluminado": (s("no") - L, s("e", 3) - 0.12),
    "miseri": (s("e", 3) - L, s("tudo") - 0.12),
    "pao": (s("tudo") - L, s("abre") - 0.12),
    "horario": (s("abre") - L, s("pede") - 0.12),
    "cta": (s("pede") - L, FIM),
}
CHECK = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0d0b09" stroke-width="3.4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5 10 17 19 7"/></svg>')
PIN = ('<svg width="34" height="34" viewBox="0 0 24 24" fill="#0d0b09"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 '
       '7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>')


def pill(txt, extra="", destaque=False, peq=""):
    cls = "pill destaque" if destaque else "pill"
    p = f'<div class="{cls}"><div class="ck">{CHECK}</div><b>{esc(txt)}</b>{f"<small>{esc(peq)}</small>" if peq else ""}</div>'
    if extra:
        p = f'<div class="linha">{p}<span class="extra">{esc(extra)}</span></div>'
    return p


def nome(rotulo, titulo):
    return f'<div class="rot">{esc(rotulo)}</div><div class="ttl">{esc(titulo)}</div>'


def bloco(k, corpo):
    a, b = B[k]
    dur = (FIM - a) if k == "cta" else (b + 0.16 - a)
    return f'<div id="b_{k}" class="clip blk" data-start="{a:.3f}" data-duration="{dur:.3f}" data-track-index="2">{corpo}</div>'


CORPO = "\n".join([
    '<div id="fadet" class="clip" data-start="0" data-duration="{:.3f}" data-track-index="1"></div>'.format(FIM),
    bloco("hook", '<div class="tag"><span>LINHARES · ES</span></div>'
                  '<div class="duelo"><div class="w1">PECADO</div><div class="ou">ou</div><div class="w2">SALVAÇÃO</div></div>'),
    bloco("marca", '<div class="selo"><img src="assets/img/perfil.jpg" alt="" /></div>'
                   f'<div class="local"><div class="pin">{PIN}</div><b>Interlagos</b><small>Linhares · ES</small></div>'),
    bloco("pecador", '<div class="nome">' + nome("CAMPEÃO DE VENDAS", "PECADOR") + '</div><div class="lista">'
                     + pill("duplo bacon") + pill("banana", destaque=True) + '</div>'),
    bloco("salvacao", '<div class="nome">' + nome("NO CARDÁPIO", "SALVAÇÃO") + '</div><div class="lista">'
                      + pill("abacaxi com mel", destaque=True) + '</div>'),
    bloco("iluminado", '<div class="nome">' + nome("CAMPEÃO DE VENDAS", "ILUMINADO") + '</div><div class="lista">'
                       + pill("molho barbecue", extra="escorrendo", destaque=True) + '</div>'),
    bloco("miseri", '<div class="nome">' + nome("PRA MUITA FOME", "MISERICÓRDIA") + '</div><div class="lista">'
                    + pill("2 blends", peq="de 130 g") + pill("cebola caramelizada", destaque=True) + '</div>'),
    bloco("pao", '<div class="lista baixa">' + pill("pão brioche", extra="chapeado", destaque=True) + '</div>'),
    bloco("horario", '<div class="dim"></div><div class="cartao"><div class="hd">abre de</div>'
                     '<div class="it"><span>TERÇA A</span></div><div class="it"><span>DOMINGO</span></div>'
                     '<div class="mais">a partir das 18h</div></div>'),
    bloco("cta", '<div class="duelo fim"><div class="w1">PECADOR</div><div class="ou">ou</div><div class="w2">SALVAÇÃO</div></div>'
                 '<div class="hora">ter a dom · a partir das 18h</div>'
                 '<div class="bib-ig-row"><div class="bib-ig"><div class="bib-ig-ring"><img src="assets/img/perfil.jpg" alt="" /></div>'
                 '<div><div class="bib-ig-handle">@osantoburger</div><div class="bib-ig-sub">peça no link abaixo</div></div></div></div>'),
])

CSS = """
      :root { --creme: #f3e6c8; --preto: #0d0b09; --amarelo: #f6b81a; }
      #fadet { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
               background: linear-gradient(180deg, rgba(8,6,5,.66) 0px, rgba(8,6,5,.34) 560px, rgba(8,6,5,0) 900px,
                                           rgba(8,6,5,0) 1250px, rgba(8,6,5,.5) 1700px, rgba(8,6,5,.7) 1920px); }
      .blk { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      .tag { position: absolute; left: 0; width: 1080px; top: 250px; text-align: center; }
      .tag span, .rot { font-family: "Plex Mono", monospace; font-weight: 500; font-size: 34px; letter-spacing: .32em; color: var(--creme);
                        text-shadow: 0 2px 10px rgba(0,0,0,.6); }
      .duelo { position: absolute; left: 0; width: 1080px; top: 320px; text-align: center; }
      .duelo .w1, .duelo .w2 { font-family: "Anton", sans-serif; font-size: 176px; line-height: .98; color: var(--creme);
                               text-shadow: 0 6px 28px rgba(0,0,0,.55); }
      .duelo .w2 { color: var(--amarelo); }
      .duelo .ou { font-family: "Instrument Serif", serif; font-style: italic; font-size: 84px; line-height: 1; color: var(--creme);
                   margin: 14px 0 12px; text-shadow: 0 3px 14px rgba(0,0,0,.6); }
      .duelo.fim { top: 250px; }
      .duelo.fim .w1, .duelo.fim .w2 { font-size: 150px; }
      .selo { position: absolute; left: 390px; top: 250px; width: 300px; height: 300px; border-radius: 50%; overflow: hidden;
              border: 5px solid var(--creme); box-shadow: 0 20px 60px rgba(0,0,0,.5); }
      .selo img { width: 100%; height: 100%; object-fit: cover; display: block; }
      .local { position: absolute; left: 50%; top: 590px; transform: translateX(-50%); display: flex; align-items: center; gap: 18px;
               background: var(--creme); border-radius: 999px; padding: 14px 40px 14px 16px; box-shadow: 0 12px 34px rgba(0,0,0,.35);
               white-space: nowrap; }
      .local .pin { width: 58px; height: 58px; border-radius: 50%; background: var(--amarelo); display: flex; align-items: center; justify-content: center; }
      .local b { font-family: "Inter", sans-serif; font-weight: 800; font-size: 48px; color: var(--preto); }
      .local small { font-family: "Inter", sans-serif; font-weight: 500; font-size: 34px; color: #5c5040; }
      .nome { position: absolute; left: 70px; top: 250px; }
      .nome .ttl { font-family: "Anton", sans-serif; font-size: 150px; line-height: 1; color: var(--creme); margin-top: 26px;
                   text-shadow: 0 6px 26px rgba(0,0,0,.55); }
      .lista { position: absolute; left: 70px; top: 500px; display: flex; flex-direction: column; align-items: flex-start; gap: 16px; }
      .lista.baixa { top: 300px; }
      .linha { display: flex; align-items: center; }
      .pill { display: flex; align-items: center; gap: 16px; background: var(--creme); border-radius: 999px; padding: 12px 34px 12px 14px;
              box-shadow: 0 10px 30px rgba(0,0,0,.3); transform-origin: 0% 50%; }
      .pill .ck { width: 52px; height: 52px; border-radius: 50%; background: var(--amarelo); display: flex; align-items: center; justify-content: center; }
      .pill b { font-family: "Inter", sans-serif; font-weight: 800; font-size: 46px; color: var(--preto); letter-spacing: -0.01em; }
      .pill small { font-family: "Inter", sans-serif; font-weight: 500; font-size: 34px; color: #5c5040; margin-left: 2px; }
      .pill.destaque { background: var(--amarelo); }
      .pill.destaque .ck { background: var(--preto); }
      .pill.destaque .ck svg { stroke: var(--amarelo); }
      .extra { font-family: "Instrument Serif", serif; font-style: italic; font-size: 72px; color: var(--creme); margin-left: 20px;
               text-shadow: 0 3px 14px rgba(0,0,0,.65); }
      .dim { position: absolute; inset: 0; background: rgba(8,6,5,.6); }
      .cartao { position: absolute; left: 110px; top: 470px; width: 860px; padding: 46px 60px 52px; border-radius: 44px; box-sizing: border-box;
                background: rgba(13,11,9,.82); border: 3px solid rgba(246,184,26,.6); box-shadow: 0 30px 80px rgba(0,0,0,.5); text-align: center; }
      .cartao .hd { font-family: "Instrument Serif", serif; font-style: italic; font-size: 70px; color: var(--creme); }
      .cartao .it span { font-family: "Anton", sans-serif; font-size: 150px; line-height: 1.02; color: var(--amarelo); }
      .cartao .it { transform-origin: 50% 70%; }
      .cartao .mais { margin-top: 22px; font-family: "Inter", sans-serif; font-weight: 700; font-size: 50px; color: var(--creme); }
      .hora { position: absolute; left: 0; width: 1080px; top: 1395px; text-align: center; font-family: "Plex Mono", monospace; font-weight: 500;
              font-size: 34px; letter-spacing: .22em; color: var(--creme); text-transform: uppercase; text-shadow: 0 2px 10px rgba(0,0,0,.7); }
      .bib-ig-row { position: absolute; left: 0; width: 1080px; top: 1460px; display: flex; justify-content: center; }
      .bib-ig { display: flex; align-items: center; gap: 24px; padding: 16px 40px 16px 16px; border-radius: 999px;
                background: rgba(11,9,8,.7); border: 2px solid rgba(255,255,255,.22); box-shadow: 0 18px 50px rgba(0,0,0,.4); opacity: 0; }
      .bib-ig-ring { width: 124px; height: 124px; border-radius: 50%; padding: 5px;
                     background: conic-gradient(from 210deg, #feda75, #fa7e1e, #d62976, #962fbf, #4f5bd5, #feda75); }
      .bib-ig-ring img { display: block; width: 114px; height: 114px; border-radius: 50%; border: 4px solid #0b0908; object-fit: cover; background: #000; }
      .bib-ig-handle { font-family: "Inter", sans-serif; font-weight: 700; font-size: 46px; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }
      .bib-ig-sub { font-family: "Inter", sans-serif; font-weight: 500; font-size: 30px; color: rgba(255,255,255,.82); margin-top: 4px; }
"""

SFX = []


def js():
    j = []
    a = j.append

    def sai(k):
        if k != "cta":
            a(f'tl.to("#b_{k} > *", {{ opacity: 0, duration: 0.16, ease: "power2.in" }}, {B[k][1]:.3f});')

    def bate(sel, t, som="pop.mp3", vol=0.26):
        a(f'tl.fromTo("{sel}", {{ scale: 1.7, opacity: 0, rotation: -3 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.26, ease: "power4.out" }}, {t:.3f});')
        SFX.append((som, t, 0.6, vol))

    def etiqueta(sel, t):
        a(f'tl.fromTo("{sel}", {{ x: -60, opacity: 0, scale: 0.85 }}, {{ x: 0, opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.2)" }}, {t:.3f});')
        SFX.append(("click-soft.mp3", t, 0.5, 0.3))

    def nomeia(k, t):
        a(f'tl.fromTo("#b_{k} .rot", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {t - 0.1:.3f});')
        bate(f"#b_{k} .ttl", t)

    def extra(k, t):
        a(f'tl.fromTo("#b_{k} .extra", {{ opacity: 0, scale: 0.4, y: 16 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(2.4)" }}, {t:.3f});')

    # gancho: rótulo da cidade, PECADO, "ou", SALVAÇÃO
    a(f'tl.fromTo("#b_hook .tag", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "expo.out" }}, {s("linhares") - 0.04:.3f});')
    bate("#b_hook .w1", s("pecado") - 0.04)
    a(f'tl.fromTo("#b_hook .ou", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {s("e", 1) - 0.02:.3f});')
    bate("#b_hook .w2", s("salvação") - 0.04)
    sai("hook")
    # marca: selo do logo e o pino de Interlagos
    a(f'tl.fromTo("#b_marca .selo", {{ scale: 0.6, opacity: 0, rotation: -12 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.45, ease: "back.out(1.8)" }}, {s("santo") - 0.08:.3f});')
    SFX.append(("pop.mp3", s("santo") - 0.08, 0.6, 0.26))
    a(f'tl.fromTo("#b_marca .local", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "back.out(2)" }}, {s("interlagos") - 0.06:.3f});')
    SFX.append(("click-soft.mp3", s("interlagos") - 0.06, 0.5, 0.3))
    sai("marca")
    # lanches: nome na palavra, etiquetas nos ingredientes
    nomeia("pecador", s("pecador") - 0.04)
    etiqueta("#b_pecador .pill:nth-child(1)", s("duplo") - 0.04)
    etiqueta("#b_pecador .pill:nth-child(2)", s("banana") - 0.04)
    sai("pecador")
    nomeia("salvacao", s("salvação", 2) - 0.04)
    etiqueta("#b_salvacao .pill", s("abacaxi") - 0.04)
    sai("salvacao")
    nomeia("iluminado", s("iluminado") - 0.04)
    etiqueta("#b_iluminado .pill", s("barbecue") - 0.04)
    extra("iluminado", s("escorre") - 0.02)
    sai("iluminado")
    a(f'tl.fromTo("#b_miseri .rot", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {s("muita") - 0.04:.3f});')
    bate("#b_miseri .ttl", s("misericórdia") - 0.04)
    etiqueta("#b_miseri .pill:nth-child(1)", s("dois") - 0.04)
    etiqueta("#b_miseri .pill:nth-child(2)", s("cebola") - 0.04)
    sai("miseri")
    etiqueta("#b_pao .pill", s("brioche") - 0.04)
    extra("pao", s("chapeado") - 0.02)
    sai("pao")
    # horário: cartão escuro (biblioteca 07), cada linha bate na palavra
    t0 = B["horario"][0]
    a(f'tl.fromTo("#b_horario .dim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {t0:.3f});')
    a(f'tl.fromTo("#b_horario .cartao", {{ y: 120, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, {t0 + 0.02:.3f});')
    for k, (w, n) in enumerate([("terça", 1), ("domingo", 1)]):
        t = s(w, n) - 0.04
        a(f'tl.fromTo("#b_horario .it:nth-of-type({k + 2})", {{ scale: 1.9, opacity: 0, rotation: -4 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.26, ease: "power4.out" }}, {t:.3f});')
        SFX.append(("pop.mp3", t, 0.6, 0.26))
    a(f'tl.fromTo("#b_horario .mais", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {s("partir") - 0.04:.3f});')
    sai("horario")
    # fechamento: card do Instagram (biblioteca 01) no "Pede", horário pequeno, e o duelo de volta
    tc = B["cta"][0] + 0.04
    a(f'tl.fromTo(".bib-ig", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "expo.out" }}, {tc:.3f});')
    a(f'tl.fromTo(".bib-ig-ring", {{ rotation: -90 }}, {{ rotation: 0, duration: 0.8, ease: "expo.out" }}, {tc:.3f});')
    SFX.append(("click-soft.mp3", tc, 0.5, 0.24))
    a(f'tl.fromTo("#b_cta .hora", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {tc + 0.3:.3f});')
    bate("#b_cta .w1", s("pecador", 2) - 0.04)
    a(f'tl.fromTo("#b_cta .ou", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {s("ou", 1) - 0.02:.3f});')
    bate("#b_cta .w2", s("salvação", 3) - 0.04)
    return "\n      ".join(j)


def pagina():
    j = js()
    # deixa os elementos animados invisíveis até a entrada (o tween fromTo cuida do resto)
    aud = audios(FIM, 0.0, VOZ_DUR, SFX)
    aud += f'\n      <audio id="mus" class="clip" src="assets/audio/musica_mix.wav" data-start="0" data-duration="{FIM:.3f}" data-track-index="12" data-volume="1"></audio>' if os.path.exists(os.path.join(AQUI, "assets", "audio", "musica_mix.wav")) else ""
    doc = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{FONTES}
      html, body {{ margin: 0; padding: 0; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{FIM:.3f}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{FIM:.3f}" data-track-index="0" muted playsinline></video>
{CORPO}
      {aud}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {j}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(AQUI, "index.html"), "w", encoding="utf-8").write(doc)
    print(f"index.html: {FIM}s, {len(SFX)} efeitos | blocos", {k: (round(a, 2), round(b, 2)) for k, (a, b) in B.items()})


if __name__ == "__main__":
    for i, p in enumerate(PLANOS):
        nxt = PLANOS[i + 1]["t"] if i + 1 < len(PLANOS) else FIM
        print(f"  {i:2d} {p['take']} {p['ini']:5.2f}s  {p['t']:6.2f} -> {nxt:6.2f} ({nxt - p['t']:.2f}s)")
    if "--sem-base" not in sys.argv:
        montar_base(AD, PLANOS, FIM)
    pagina()
