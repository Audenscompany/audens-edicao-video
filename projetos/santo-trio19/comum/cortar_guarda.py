"""Corta a palavra de sobra ("Valeu!", "Beijo!") gerada no fim do take para proteger a última palavra real.
Acha o silêncio entre a última palavra real e a sobra pelo som (não pelo Whisper) e corta 0,25 s depois do fim do som da fala.
Uso: python cortar_guarda.py <take.mp3> <saida.wav> <palavra_de_sobra>"""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

take, saida, sobra = sys.argv[1], sys.argv[2], sys.argv[3].lower()
SR = 48000


def pcm(sr):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                                        capture_output=True).stdout, np.int16).astype(np.float32) / 32768


a16 = pcm(16000)
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(a16, language="pt", word_timestamps=True)
ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
print("transcrição:", " ".join(w[0] for w in ws))
gi = max(i for i, w in enumerate(ws) if sobra in w[0].lower())
ultima = ws[gi - 1]
y = pcm(SR)
win = int(0.01 * SR)
db = 20 * np.log10(np.sqrt(np.mean(y[:len(y) // win * win].reshape(-1, win) ** 2, axis=1)) + 1e-9)
# procura, a partir do início da última palavra real, o primeiro trecho de >=0,15 s abaixo de -40 dB antes da sobra
k = int(ultima[1] * 100)
fim_guarda = int(ws[gi][1] * 100) + 30
corte = None
while k < min(fim_guarda, len(db)):
    if db[k] < -40:
        j = k
        while j < len(db) and db[j] < -40:
            j += 1
        if j - k >= 15:
            corte = k * 0.01 + 0.25 if (j - k) * 0.01 > 0.3 else (k + j) / 2 * 0.01
            break
        k = j
    else:
        k += 1
if corte is None:
    sys.exit(f"sem silêncio antes de '{ws[gi][0]}' ({ws[gi][1]:.2f}s): conferir o take")
out = y[:int(corte * SR)].copy()
f = int(0.02 * SR)
out[-f:] *= np.linspace(1, 0, f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", saida],
               input=(np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
tail = 20 * np.log10(np.sqrt(np.mean(out[-int(0.5 * SR):].reshape(-1, int(0.05 * SR)) ** 2, axis=1)) + 1e-9)
print(f"última palavra '{ultima[0]}' {ultima[1]:.2f}-{ultima[2]:.2f}s, sobra '{ws[gi][0]}' em {ws[gi][1]:.2f}s, corte {corte:.2f}s")
print("envelope do último 0,5 s:", [round(x) for x in tail])
