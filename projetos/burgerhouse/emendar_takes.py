"""Emenda dois takes da mesma voz numa fronteira de frase, quando nenhum take sai inteiro certo.

Usa o take A até o fim da palavra `fim_a` e o take B a partir do início da palavra `inicio_b` (a última
ocorrência em B). O corte cai no ponto de menor energia perto da fronteira; o volume de B é igualado ao de A.
Uso: python emendar_takes.py <take_a.wav> <fim_a> <take_b.wav> <inicio_b> <saida.wav>
"""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR = 24000


def load(f, sr):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def rms(x):
    return np.sqrt(np.mean(x ** 2) + 1e-12)


def quietest(x, t0, t1, win=0.02):
    best, bt, t = 9.0, t0, t0
    while t < t1:
        r = rms(x[int(t * SR):int((t + win) * SR)])
        if r < best:
            best, bt = r, t + win / 2
        t += 0.005
    return bt


def main(a_f, fim_a, b_f, inicio_b, out):
    model = WhisperModel("large-v3", device="cpu", compute_type="int8")

    def words(f):
        segs, _ = model.transcribe(load(f, 16000), language="pt", word_timestamps=True)
        return [(w.word.strip().strip(".,!?").lower(), w.start, w.end) for s in segs for w in s.words]

    wa, wb = words(a_f), words(b_f)
    i = next(k for k, (w, _, _) in enumerate(wa) if w.startswith(fim_a.lower()))
    t_end, nxt = wa[i][2], wa[i + 1][1] if i + 1 < len(wa) else wa[i][2] + 0.2
    j = max(k for k, (w, _, _) in enumerate(wb) if w.startswith(inicio_b.lower()))
    t_start, prv = wb[j][1], wb[j - 1][2] if j else 0.0
    a, b = load(a_f, SR), load(b_f, SR)
    ca = quietest(a, t_end - 0.06, max(nxt, t_end) + 0.04)
    cb = quietest(b, min(prv, t_start) - 0.04, t_start + 0.06)
    A, B = a[:int(ca * SR)].copy(), b[int(cb * SR):].copy()
    B *= rms(A[A ** 2 > 1e-4]) / rms(B[B ** 2 > 1e-4])
    fa, fb = int(0.05 * SR), int(0.012 * SR)
    A[-fa:] *= np.linspace(1, 0, fa) ** 1.5  # fim de A com cauda suave (a fala costuma emendar direto)
    B[:fb] *= np.linspace(0, 1, fb)
    y = np.concatenate([A, np.zeros(int(0.05 * SR), np.float32), B])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out],
                   input=y.astype(np.float32).tobytes(), check=True)
    print(f"A até {ca:.3f}s + B desde {cb:.3f}s = {len(y) / SR:.2f}s")
    print("conferência:", " ".join(w for w, _, _ in words(out)))


if __name__ == "__main__":
    main(*sys.argv[1:6])
