"""Gera o index.html da Cozinha 479 "áudio de WhatsApp" (promo leve 3 pague 2, seg a qui), a partir do Dan's (estilo 12).
Um amigo pergunta no chat, a resposta vem como mensagem de voz (Malu, onda calculada da narração), os pontos-chave
aparecem como mensagens enviadas, e no fim o card do Instagram (biblioteca 01). Uso: python build_overlay.py
"""
import html
import os
import subprocess
import wave

import numpy as np

from build_base import CUTS
from tempos import END, VO_START, WORDS, end, start

HERE = os.path.dirname(os.path.abspath(__file__))
DURATION = round(END, 3)
N_BARS = 46
TOP = 600          # topo da mensagem mais nova no fio de conversa
STEP = 124         # altura de uma mensagem + espaço
MAX_VIS = 3        # mensagens visíveis ao mesmo tempo

TICKS = ('<svg width="30" height="20" viewBox="0 0 30 20" fill="none" stroke="#53bdeb" stroke-width="2.6" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M2 11l5 5L18 4"/><path d="M12 15l1 1L24 4"/></svg>')

FIM_FALA = VO_START + WORDS[-1]["e"]
T_RESPOSTA = FIM_FALA + 0.85
MSGS = [
    (0.05, "recv", "alguém topa um xis<br>essa semana?"),
    (start("mas") - 0.05, "sent", "pede de <b>segunda a quinta</b>"),
    (start("tá") - 0.05, "sent", "na <b>Cozinha 479</b> tá rolando<br><b>leve 3, pague 2</b> no xis"),
    (start("vale") - 0.05, "sent", "vale pro <b>Salada</b>, <b>Frango</b><br>e <b>Calabresa</b>"),
    (start("é", start("calabresa")) - 0.05, "sent", "xis gaúcho, pão doce<br>e <b>maionese caseira</b>"),
    (start("chama") - 0.05, "sent", "chama mais 2: <b>um sai<br>por conta da casa</b>"),
    (start("link") - 0.05, "recv", "manda o link!!"),
    (start("depois", start("link")) - 0.05, "sent", "depois me conta o que achou"),
    (T_RESPOSTA, "recv", "fechou, pedindo os 3!!"),
]

with wave.open(os.path.join(HERE, "assets", "audio", "narracao.wav")) as w:
    vo_dur = w.getnframes() / w.getframerate()
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.path.join(HERE, "assets", "audio", "narracao.wav"),
                      "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
chunks = np.array_split(a, N_BARS)
lv = np.array([np.sqrt(np.mean(c ** 2)) for c in chunks])
lv = (lv / lv.max()) ** 0.7
heights = [int(16 + 58 * v) for v in lv]
bars = "".join(f'<i id="b{k}" style="height:{h}px"></i>' for k, h in enumerate(heights))
# o acender das barras é calculado no template pela posição real de cada barra (sincronia com o ponto)

msg_html, msg_js, sfx = [], [], []
for i, (t, side, txt) in enumerate(MSGS):
    meta = f'<span class="t">19:42{" " + TICKS if side == "sent" else ""}</span>'
    msg_html.append(f'        <div class="msg {side}" id="m{i}" style="top:auto;bottom:{1920 - TOP - 96}px"><span>{txt}</span>{meta}</div>')
    msg_js.append(f'      tl.fromTo("#m{i}", {{ opacity: 0, y: 40, scale: 0.9 }}, '
                  f'{{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {t:.3f});')
    # empurra as anteriores pela altura real da mensagem nova (medida no navegador; layout fixo)
    for j in range(i):
        slot = i - j
        fade = ", opacity: 0" if slot >= MAX_VIS else ""
        if slot <= MAX_VIS:
            msg_js.append(f'      tl.to("#m{j}", {{ y: () => -pilha({j}, {i}){fade}, duration: 0.28, ease: "power3.out" }}, {t:.3f});')
    # sons no estilo de app de mensagem (gerar_sons_zap.py): "ding" ao receber, "tuc" ao enviar
    sound, vol, dur = ("recebida.wav", 0.55, 0.42) if side == "recv" else ("enviada.wav", 0.4, 0.12)
    sfx.append(f'      <audio id="sx_m{i}" class="clip" src="assets/audio/sfx/{sound}" data-start="{t:.3f}" '
               f'data-duration="{dur}" data-track-index="{12 + i}" data-volume="{vol}"></audio>')
    # o amigo "digitando..." antes de cada resposta dele (menos a primeira, que abre o vídeo)
    if side == "recv" and i > 0:
        t0 = t - 0.75
        msg_html.append(f'        <div class="msg recv typing" id="d{i}" style="top:{TOP + 120}px"><span class="dots"><i></i><i></i><i></i></span></div>')
        msg_js.append(f'      tl.fromTo("#d{i}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power2.out" }}, {t0:.3f});')
        msg_js.append(f'      tl.fromTo("#d{i} .dots i", {{ y: 0 }}, {{ y: -8, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 3, stagger: 0.09 }}, {t0 + 0.1:.3f});')
        msg_js.append(f'      tl.to("#d{i}", {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, {t - 0.08:.3f});')
        sfx.append(f'      <audio id="sx_d{i}" class="clip" src="assets/audio/sfx/digitando.wav" data-start="{t0:.3f}" '
                   f'data-duration="0.7" data-track-index="{24 + i}" data-volume="0.6"></audio>')

cta_s = T_RESPOSTA + 0.45  # o card entra depois da resposta do amigo, no lugar do áudio
page = open(os.path.join(HERE, "_fontes_build", "overlay_template.html"), encoding="utf-8").read()
page = (page.replace("<!--MSGS-->", "\n".join(msg_html)).replace("//MSG_TWEENS", "\n".join(msg_js))
        .replace("<!--MSG_SFX-->", "\n".join(sfx)).replace("<!--BARS-->", bars)
        .replace("__DURATION__", f"{DURATION}").replace("__VO_DUR__", f"{vo_dur:.3f}")
        .replace("__VO_PLAY__", f"{vo_dur:.3f}").replace("__VO_START__", f"{VO_START:.3f}").replace("__VO_LEN__", f"0:{round(vo_dur):02d}")
        .replace("__THREAD_D__", f"{DURATION:.3f}").replace("__THREAD_OUT__", f"{DURATION + 1:.3f}")  # a conversa fica até o fim
        .replace("__VOICE_D__", f"{FIM_FALA + 0.6:.3f}").replace("__VOICE_OUT__", f"{FIM_FALA + 0.2:.3f}")
        .replace("__CTA_S__", f"{cta_s:.3f}").replace("__CTA_D__", f"{DURATION - cta_s:.3f}")
        .replace("__CTA_IG__", f"{cta_s + 0.15:.3f}")
        .replace("main_template", "main"))
assert "__" not in page.replace("__timelines", ""), "token sem resolver"
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html gerado:", len(MSGS), "mensagens | voz", round(vo_dur, 2), "s | CTA", cta_s)
