"""Narração da Black (24/11/2026) a partir do áudio enviado no pedido (vídeo de tela preta, 32,9 s).

O áudio já vem pronto: "É BOMBA!" (trecho de outra gravação, mais alto e mais brilhante) colado em "A Black da Tia
Penha é hoje!...". Pedido: usar esse áudio e só amenizar o corte do "ÉEEE BOMBA" para o resto.

Medido no original (1ª passada):
- "É BOMBA!" 0-2,43 s: -11,1 LUFS; o resto: -18,2 LUFS (7 dB de salto) e timbre mais aberto (centroide ~2,6 kHz x ~1,4 kHz).
- O "bomba" termina num corte seco em 2,43 s (cai 12 dB em 20 ms) e a voz seguinte entra 80 ms depois.

O que este script faz (só na emenda, o resto fica como veio):
1. "É BOMBA!" desce 5 dB e perde 3 dB de agudo acima de 4 kHz, para ficar perto da voz que vem depois.
2. O fim do "bomba" ganha um fade de 70 ms e uma cauda de ambiência (reverb curto, só neste trecho), que morre
   em ~0,4 s por baixo da frase seguinte, no lugar do corte seco.
3. A frase seguinte entra 0,22 s mais tarde (respiro) com fade de 20 ms.
Uso: python comum/preparar_audio.py <arquivo do pedido .mp4>
"""
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pipeline import RAIZ, SR, _pcm  # noqa: E402

AD = "story"
CORTE = 2.445       # fim do "É BOMBA!" no áudio do pedido
GANHO_BOMBA = -5.0  # dB
RESPIRO = 0.22      # s de atraso da frase seguinte


def biquad_highshelf(x, f0, gain_db, sr=SR):
    A = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / sr
    alpha = np.sin(w0) / 2 * np.sqrt(2)
    cw = np.cos(w0)
    b0 = A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * alpha)
    b1 = -2 * A * ((A - 1) + (A + 1) * cw)
    b2 = A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * alpha)
    a0 = (A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * alpha
    a1 = 2 * ((A - 1) - (A + 1) * cw)
    a2 = (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * alpha
    from scipy.signal import lfilter
    return lfilter([b0 / a0, b1 / a0, b2 / a0], [1, a1 / a0, a2 / a0], x).astype(np.float32)


def main(src):
    a = _pcm(src)
    k = int(CORTE * SR)
    bomba, resto = a[:k].copy(), a[k:].copy()

    bomba *= 10 ** (GANHO_BOMBA / 20)
    bomba = biquad_highshelf(bomba, 4000, -3.0)
    f = int(0.07 * SR)
    bomba[-f:] *= np.linspace(1, 0, f) ** 1.5

    # cauda: reverb curto (ruído com decaimento exponencial, RT60 ~0,45 s, abafado) aplicado só ao fim do "bomba"
    rng = np.random.default_rng(7)
    n_ir = int(0.6 * SR)
    t = np.arange(n_ir) / SR
    ir = rng.standard_normal(n_ir) * np.exp(-6.9 * t / 0.45)
    ir = np.convolve(ir, np.ones(24) / 24, mode="same")  # tira o chiado da cauda
    ir /= np.sqrt((ir ** 2).sum())
    trecho = bomba[-int(0.35 * SR):]
    cauda = np.convolve(trecho, ir)[len(trecho) - int(0.07 * SR):]  # começa no fade
    cauda *= 10 ** (-9 / 20)

    f_in = int(0.02 * SR)
    resto[:f_in] *= np.linspace(0, 1, f_in)
    gap = np.zeros(int(RESPIRO * SR), np.float32)
    out = np.concatenate([bomba, gap, resto])
    ini = len(bomba) - int(0.07 * SR)
    out[ini:ini + len(cauda)] += cauda[:len(out) - ini]

    # fim pelo som: último trecho acima de -38 dB + 0,25 s
    win = int(0.01 * SR)
    n = len(out) // win * win
    db = 20 * np.log10(np.sqrt((out[:n].reshape(-1, win) ** 2).mean(1)) + 1e-9)
    fim = (np.where(db > -38)[0][-1] + 1) * 0.01 + 0.25
    out = out[:int(fim * SR)]
    fo = int(0.08 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)

    dst = os.path.join(RAIZ, AD, "assets", "audio", "narracao.wav")
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-ar", str(SR), "-ac", "2", dst], input=pcm, check=True)
    json.dump({"corte": CORTE, "respiro": RESPIRO, "dur": len(out) / SR},
              open(os.path.join(RAIZ, AD, "_audio_meta.json"), "w"))
    print(f"narracao.wav {len(out) / SR:.2f}s (fim pelo som em {fim:.2f}s)")


if __name__ == "__main__":
    main(sys.argv[1])
