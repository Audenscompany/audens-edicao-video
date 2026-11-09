"""Sintetiza sons no estilo de app de mensagem (não são os sons originais do WhatsApp).

- recebida.wav: "ding" de duas notas (mensagem chegando)
- enviada.wav: "tuc" curto e agudo (mensagem enviada)
- audio_play.wav: clique do play da mensagem de voz
- digitando.wav: três toques bem baixos (enquanto aparece "digitando...")
Uso: python gerar_sons_zap.py
"""
import os
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "audio", "sfx")
SR = 48000


def tom(freq, dur, decay, amp=1.0, harm=0.25):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t / decay) * np.minimum(1, t / 0.003)
    return amp * env * (np.sin(2 * np.pi * freq * t) + harm * np.sin(2 * np.pi * 2 * freq * t))


def salvar(nome, y, ganho_db):
    y = y / (np.max(np.abs(y)) + 1e-9) * 10 ** (ganho_db / 20)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-ac", "2", os.path.join(OUT, nome)], input=y.astype(np.float32).tobytes(), check=True)
    print(nome, f"{len(y) / SR:.2f}s")


# mensagem chegando: duas notas subindo (Mi6 -> Lá6), com cauda curta
a = tom(1318.5, 0.18, 0.05)
b = tom(1760.0, 0.32, 0.08)
y = np.zeros(int(0.42 * SR))
y[:len(a)] += a
y[int(0.09 * SR):int(0.09 * SR) + len(b)] += b
salvar("recebida.wav", y, -6)

# mensagem enviada: "tuc" com glissando rápido para cima
t = np.arange(int(0.12 * SR)) / SR
f = 700 + 900 * (t / t[-1]) ** 0.5
fase = 2 * np.pi * np.cumsum(f) / SR
y = np.sin(fase) * np.exp(-t / 0.025) * np.minimum(1, t / 0.002)
salvar("enviada.wav", y, -9)

# play da mensagem de voz: clique seco + corpo grave
t = np.arange(int(0.06 * SR)) / SR
y = (np.random.default_rng(7).normal(0, 1, len(t)) * np.exp(-t / 0.004) * 0.6
     + np.sin(2 * np.pi * 220 * t) * np.exp(-t / 0.015))
salvar("audio_play.wav", y, -10)

# digitando: três toques suaves
y = np.zeros(int(0.9 * SR))
for k in range(3):
    c = tom(2400, 0.04, 0.01, harm=0)
    p = int(k * 0.28 * SR)
    y[p:p + len(c)] += c
salvar("digitando.wav", y, -22)
