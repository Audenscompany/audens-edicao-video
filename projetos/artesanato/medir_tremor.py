"""Mede o tremido: deslocamento entre quadros (correlação de fase, subpixel) no centro da imagem.
Tremido = desvio da 'aceleração' (mudança brusca de deslocamento de um quadro pro outro), em px. Uso: python medir_tremor.py video [inicio dur]"""
import sys, subprocess, numpy as np
f = sys.argv[1]; ss = sys.argv[2] if len(sys.argv) > 2 else "0"; t = sys.argv[3] if len(sys.argv) > 3 else "3"
W, H = 1080, 1920
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", ss, "-t", t, "-i", f, "-vf", "crop=512:512:284:704,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 512, 512).astype(np.float32)
win = np.outer(np.hanning(512), np.hanning(512))
def shift(a, b):
    A = np.fft.fft2((a - a.mean()) * win); B = np.fft.fft2((b - b.mean()) * win)
    R = A * np.conj(B); R /= np.abs(R) + 1e-9; r = np.real(np.fft.ifft2(R))
    y, x = np.unravel_index(np.argmax(r), r.shape)
    def sub(c, m, p):
        d = m - 2 * c + p
        return 0 if d == 0 else 0.5 * (m - p) / d
    dy = sub(r[y, x], r[(y - 1) % 512, x], r[(y + 1) % 512, x]); dx = sub(r[y, x], r[y, (x - 1) % 512], r[y, (x + 1) % 512])
    y = y - 512 if y > 256 else y; x = x - 512 if x > 256 else x
    return x + dx, y + dy
s = np.array([shift(fr[i], fr[i + 1]) for i in range(len(fr) - 1)])
acc = np.diff(s, axis=0)
print(f"{f.split('/')[-1]} {ss}+{t}s: movimento médio {np.abs(s).mean(axis=0).round(2)} px/quadro | tremido (desvio da aceleração) {acc.std(axis=0).round(2)} px")
