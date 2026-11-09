"""Mede a abertura do "e" tônico de vinagrete pelo primeiro formante (F1): "é" aberto tem F1 maior que "ê" fechado.
Acha a palavra com whisper, olha a parte central dela e separa as vogais por picos de energia.
Uso: python medir_vogal.py arquivo.wav ...
"""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR = 8000


def rd(p, sr):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768


def formantes(x, ordem=10):
    x = np.append(x[0], x[1:] - 0.94 * x[:-1]) * np.hamming(len(x))
    r = np.correlate(x, x, "full")[len(x) - 1:len(x) + ordem]
    a = np.zeros(ordem + 1)
    a[0], e = 1.0, r[0] + 1e-9
    for i in range(1, ordem + 1):
        k = -(r[i] + a[1:i] @ r[i - 1:0:-1]) / e
        a[1:i + 1] = a[1:i + 1] + k * np.append(a[i - 1:0:-1], 1.0)
        e *= 1 - k * k
    raizes = [z for z in np.roots(a) if z.imag > 0.01]
    f = sorted(np.angle(z) * SR / (2 * np.pi) for z in raizes if -np.log(abs(z)) * SR / np.pi < 400)
    return [v for v in f if v > 200]


def main():
    m = WhisperModel("small", device="cpu", compute_type="int8")
    for p in sys.argv[1:]:
        a16 = rd(p, 16000)
        segs, _ = m.transcribe(a16, language="pt", word_timestamps=True, initial_prompt="vinagrete, milho, ervilha")
        ws = [w for s in segs for w in s.words]
        v = [w for w in ws if "nagr" in w.word.lower() or "vinag" in w.word.lower()]
        if not v:
            print(p, "palavra não achada:", "".join(w.word for w in ws)[:60])
            continue
        w = v[0]
        x = rd(p, SR)
        n = int(0.03 * SR)
        h = int(0.01 * SR)
        linhas = []
        t = w.start
        while t < w.end + 0.05:
            q = x[int(t * SR):int(t * SR) + n]
            if len(q) == n:
                f = formantes(q)
                e = 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)
                if e > -36 and f:
                    linhas.append((round(t - w.start, 2), round(f[0]), round(f[1]) if len(f) > 1 else 0, round(e)))
            t += h / SR
        # vogais = trechos contínuos com energia alta; a tônica é a vogal logo depois do "a" (F1 mais alto da palavra)
        L = np.array(linhas, float)
        if len(L) < 6:
            print(p[-22:], "curto"); continue
        fortes = L[(L[:, 3] > L[:, 3].max() - 12) & (L[:, 1] < 1000) & (L[:, 1] > 220)]
        ia = int(np.argmax(np.convolve(fortes[:, 1], np.ones(3) / 3, "same")))
        ta = fortes[ia, 0]
        depois = fortes[fortes[:, 0] > ta + 0.09]
        # primeiro bloco de vogal depois do "a"
        if len(depois) == 0:
            print(p[-22:], "sem vogal"); continue
        fim = depois[0, 0] + 0.12
        v = depois[depois[:, 0] <= fim]
        print(f"{p[-20:]:>22} a@{ta:.2f} tônica@{depois[0, 0]:.2f} F1={np.median(v[:, 1]):.0f} F2={np.median(v[:, 2]):.0f} n={len(v)}")


if __name__ == "__main__":
    main()
