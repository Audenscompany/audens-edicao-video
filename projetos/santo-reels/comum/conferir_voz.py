"""Confere um take de voz sem pista pro Whisper: palavras com confiança, tom no fim de cada frase e fim do som.
Uso: python comum/conferir_voz.py vozes/take.wav
"""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR = 16000
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(a, language="pt", word_timestamps=True)
ws = [w for s in segs for w in s.words]
print(" ".join(f"{w.word.strip()}[{w.probability:.2f}]" for w in ws))


def f0(x):
    n = len(x)
    x = x * np.hanning(n)
    if np.sqrt(np.mean(x ** 2)) < 0.01:
        return 0
    ac = np.correlate(x, x, "full")[n - 1:]
    lo, hi = SR // 350, SR // 70
    k = lo + int(np.argmax(ac[lo:hi]))
    return SR / k if ac[k] > .35 * ac[0] else 0


for w in ws:
    if w.word.strip()[-1:] in ".?!":
        tr = [f0(a[int(t * SR):int(t * SR) + 640]) for t in np.arange(w.start, w.end - 0.04, 0.02)]
        tr = [v for v in tr if v]
        if tr:
            print(f"{w.word.strip():14s} {w.start:5.2f}-{w.end:5.2f}  tom início {np.mean(tr[:3]):.0f} Hz  fim {np.mean(tr[-3:]):.0f} Hz")
win = 160
db = 20 * np.log10(np.sqrt(np.mean(a[:len(a) // win * win].reshape(-1, win) ** 2, 1)) + 1e-9)
fim = (np.where(db > -38)[0][-1] + 1) * 0.01
print(f"fim do som {fim:.2f}s (whisper {ws[-1].end:.2f}s), duração {len(a) / SR:.2f}s, depois do fim: {db[int(fim * 100):].max():.0f} dB")
