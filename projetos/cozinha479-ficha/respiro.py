"""Põe 0,1 s de silêncio depois de "chapa" (5,41 s) na narração colada: com a pausa de 0,05 s o "pa" sumia e o Whisper
ouvia "chá"/"chave". Ajusta os tempos de narracao_palavras.json. Rodar uma vez, depois de comum/colar_junto.py."""
import json, subprocess
import numpy as np
SR, EM, EXTRA = 48000, 5.41, 0.10
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "assets/audio/narracao.wav", "-f", "s16le", "-ac", "2", "-ar", str(SR), "-"],
                                 capture_output=True).stdout, np.int16).reshape(-1, 2)
k = int(EM * SR)
z = np.concatenate([y[:k], np.zeros((int(EXTRA * SR), 2), np.int16), y[k:]])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "assets/audio/narracao.wav"], input=z.tobytes(), check=True)
W = json.load(open("narracao_palavras.json", encoding="utf-8"))
for w in W:
    for c in ("s", "e"):
        if w[c] >= EM:
            w[c] = round(w[c] + EXTRA, 3)
json.dump(W, open("narracao_palavras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("ok", len(z) / SR)
