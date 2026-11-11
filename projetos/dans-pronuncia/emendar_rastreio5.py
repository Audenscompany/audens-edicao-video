"""Rastreio v5: "Olha ... pede no Dans" de B_rastreio4 (o nome no meio da frase sai curto; no fim saía "daaans") e o "Dans Burger..."
da regeração anterior (B_rastreio). Mesmas funções do emendar_dans.py."""
import wave
import numpy as np
from emendar_dans import pcm, vale, fala_rms, fade, SR
A, B1, B2 = pcm("../dans-rastreio/vozes/mariana_cortada.wav"), pcm("B_rastreio4.mp3"), pcm("B_rastreio.mp3")
a1 = vale(A, 2.30, 2.56); b1 = vale(B1, 2.32, 2.80)   # só "Olha ... no Dans:" (nome no meio da frase, curto)
a2, a3 = vale(A, 17.94, 18.44), vale(A, 21.32, 21.54); c0, c1 = vale(B2, 3.22, 4.28), vale(B2, 7.7, 8.38)
s1 = B1[:b1] * (fala_rms(A[:a1]) / fala_rms(B1[:b1])); s2 = B2[c0:c1] * (fala_rms(A[a2:a3]) / fala_rms(B2[c0:c1]))
y = np.concatenate([fade(s1), fade(A[a1:a2]), fade(s2), fade(A[a3:])]).clip(-32768, 32767).astype(np.int16)
with wave.open("../dans-rastreio/vozes/mariana_dans.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
print(f"A 0-{a1/SR:.2f} <- B1 0-{b1/SR:.2f} | A {a2/SR:.2f}-{a3/SR:.2f} <- B2 {c0/SR:.2f}-{c1/SR:.2f} | {len(y)/SR:.2f} s")
