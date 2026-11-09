"""Monta uma narração a partir de trechos de vários takes da mesma voz, emendando em fronteiras de frase.

Cada trecho é (take, palavra inicial, palavra final): vai do início da primeira ocorrência de `palavra inicial`
até o fim da primeira ocorrência de `palavra final` depois dela (None = começo/fim do take). O corte cai no
ponto de menor energia perto da fronteira e o volume de cada trecho é igualado ao do primeiro.
Uso: editar TRECHOS e rodar python emendar_trechos.py <saida.wav>
"""
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 24000
GAP = 0.05  # respiro entre trechos (fala contínua)

# narração do depoimento v3: sem o "né?" depois de "contado" e sem o gaguejo em "cinquenta" do take 4.
# A troca de take fica na pausa natural depois de "Burger House." (na v2 ficava colada no "né?" e sobrava um resto dele)
TRECHOS = [
    ("alternativas_voz/depoimento_take1.wav", None, "house"),
    ("alternativas_voz/depoimento_take4.wav", "pão", "deles"),
    ("alternativas_voz/depoimento_take1.wav", "no", "produtos"),
    ("alternativas_voz/depoimento_take4.wav", "clica", None),
]


def load(f, sr):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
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


def main(out):
    model = WhisperModel("large-v3", device="cpu", compute_type="int8")
    cache = {}

    def words(f):
        if f not in cache:
            segs, _ = model.transcribe(load(f, 16000), language="pt", word_timestamps=True)
            cache[f] = [(w.word.strip().strip(".,!?").lower(), w.start, w.end) for s in segs for w in s.words]
        return cache[f]

    pieces, ref = [], None
    for f, w0, w1 in TRECHOS:
        path = os.path.join(HERE, f)
        ws, a = words(path), load(path, SR)
        i0 = 0 if w0 is None else next(k for k, w in enumerate(ws) if w[0] == w0)
        i1 = len(ws) - 1 if w1 is None else next(k for k, w in enumerate(ws) if k >= i0 and w[0] == w1)
        if w0 is None:
            c0 = 0.0
        else:
            prv = ws[i0 - 1][2] if i0 else 0.0
            c0 = quietest(a, min(prv, ws[i0][1]) - 0.04, ws[i0][1] + 0.04)
        if w1 is None:
            c1 = len(a) / SR
        else:
            nxt = ws[i1 + 1][1] if i1 + 1 < len(ws) else ws[i1][2] + 0.2
            c1 = quietest(a, ws[i1][2] - 0.04, max(nxt, ws[i1][2]) + 0.04)
        seg = a[int(c0 * SR):int(c1 * SR)].copy()
        if ref is None:
            ref = rms(seg[seg ** 2 > 1e-4])
        else:
            seg *= ref / rms(seg[seg ** 2 > 1e-4])
        fi, fo = int(0.012 * SR), int(0.04 * SR)
        if w0 is not None:
            seg[:fi] *= np.linspace(0, 1, fi)
        if w1 is not None:
            seg[-fo:] *= np.linspace(1, 0, fo) ** 1.5
        pieces += [seg, np.zeros(int(GAP * SR), np.float32)]
        print(f"{os.path.basename(f)}: {c0:.2f}s -> {c1:.2f}s ({ws[i0][0]} ... {ws[i1][0]})")
    y = np.concatenate(pieces[:-1])
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", out],
                   input=y.astype(np.float32).tobytes(), check=True)
    print(f"salvo {out}: {len(y) / SR:.2f}s")
    segs, _ = model.transcribe(load(out, 16000), language="pt", word_timestamps=True)
    ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    print("conferência:", " ".join(w for w, _, _ in ws))
    longas = [f"{w}({e - s:.2f}s)" for w, s, e in ws if e - s > 0.55]
    print("palavras longas (possível gaguejo):", " ".join(longas) or "nenhuma")


if __name__ == "__main__":
    main(sys.argv[1])
