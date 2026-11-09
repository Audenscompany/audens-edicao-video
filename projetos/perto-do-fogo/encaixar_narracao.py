"""Encaixa uma narração nova na edição existente, bloco a bloco.

Cada bloco de frases é posicionado de modo que sua palavra-âncora caia no mesmo instante da edição
(ex.: "fogo" na labareda). Dentro do bloco o ritmo natural da voz é mantido.
Gera assets/audio/narracao.wav (já começando em 0 da narração) e narracao_palavras.json.
Uso: python encaixar_narracao.py <take.wav>
"""
import json
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
# (primeira palavra do bloco, palavra-âncora, instante da âncora na narração em s)
BLOCKS = [
    ("se", "se", 0.00),
    ("é", "é", 3.18),
    ("o", "fogo", 9.04),
    ("olha", "duas", 10.72),
    ("fala", "fala", 13.60),
    ("clica", "clica", 14.70),
]
GAP = 0.08  # folga mínima entre blocos


def norm(w):
    return w.strip().strip(".,:;!?").lower()


def main(take):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    audio16 = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(audio16, language="pt", word_timestamps=True)
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]

    # índices de início de cada bloco
    starts, k = [], 0
    for first, _, _ in BLOCKS:
        # o bloco começa numa frase nova: a palavra anterior termina com pontuação final
        while not (norm(words[k][0]) == first and (k == 0 or words[k - 1][0].endswith((".", "!", "?")))):
            k += 1
        starts.append(k)
        k += 1
    starts.append(len(words))

    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    src = np.frombuffer(pcm, np.int16).astype(np.float32)
    out = np.zeros(int(SR * 20), np.float32)
    placed, prev_end = [], 0.0
    for b, (first, anchor, at) in enumerate(BLOCKS):
        blk = words[starts[b]:starts[b + 1]]
        a_word = next(w for w in blk if norm(w[0]) == anchor)
        shift = at - a_word[1]
        cut0 = max(blk[0][1] - 0.06, 0)
        cut1 = blk[-1][2] + 0.12
        if cut0 + shift < prev_end + GAP:  # bloco anterior ainda falando: empurra para depois
            shift = prev_end + GAP - cut0
        seg = src[int(cut0 * SR):int(cut1 * SR)].copy()
        fade = int(0.01 * SR)
        seg[:fade] *= np.linspace(0, 1, fade)
        seg[-fade:] *= np.linspace(1, 0, fade)
        o = int((cut0 + shift) * SR)
        out[o:o + len(seg)] += seg
        prev_end = cut1 + shift
        placed += [(w, s + shift, e + shift) for w, s, e in blk]
        print(f"bloco {b}: '{blk[0][0]} … {blk[-1][0]}' em {cut0 + shift:.2f}-{prev_end:.2f}s (âncora '{anchor}' → {at:.2f})")
    out = out[:int((prev_end + 0.2) * SR)]
    dst = os.path.join(HERE, "assets", "audio", "narracao.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", dst],
                   input=np.clip(out, -32768, 32767).astype(np.int16).tobytes(), check=True)
    json.dump([{"w": w, "s": round(s, 3), "e": round(e, 3)} for w, s, e in placed],
              open(os.path.join(HERE, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"narracao.wav: {prev_end + 0.2:.2f}s")


if __name__ == "__main__":
    main(sys.argv[1])
