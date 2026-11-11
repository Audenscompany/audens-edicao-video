"""Narração colada (estilo Curte BH): acabou uma fala, já começa a outra. Corta o silêncio (e a respiração baixa)
só na divisa entre duas palavras, deixando ~0,05 s. Conferir sempre com comum/conferir_voz.py
que a transcrição não perdeu palavra. Grava assets/audio/narracao.wav e narracao_palavras.json.
Uso: python comum/colar_junto.py <take.wav> "<texto do take>" """
import json
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR = 48000
DEIXA, MINIMO = 0.05, 0.12
LIMIAR_DIVISA = -36   # silêncio e respiração baixa
HERE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ugc")  # Tia Penha: um story só, o UGC


def pcm(f, sr):
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                          capture_output=True).stdout


def main(take, texto):
    a16 = np.frombuffer(pcm(take, 16000), np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(
        a16, language="pt", word_timestamps=True, initial_prompt=texto)
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    src = np.frombuffer(pcm(take, SR), np.int16).astype(np.float32)
    win = int(0.01 * SR)
    db = 20 * np.log10(np.sqrt(np.mean((src[:len(src) // win * win].reshape(-1, win) / 32768) ** 2, axis=1)) + 1e-9)

    # O whisper estica as palavras para dentro das pausas, então o ponto de partida é o som: todo trecho abaixo de
    # LIMIAR_DIVISA por MINIMO s ou mais vira DEIXA s. Oclusiva dentro de palavra é mais curta que isso; a prova de
    # que nada foi comido é transcrever antes e depois e comparar (comum/conferir_voz.py).
    cuts = [(0.0, max(words[0][1] - 0.03, 0))]
    fala_ini, fala_fim = words[0][1], words[-1][2]
    baixo = db < LIMIAR_DIVISA
    k = 0
    while k < len(baixo):
        if not baixo[k]:
            k += 1
            continue
        j = k
        while j < len(baixo) and baixo[j]:
            j += 1
        t0, t1 = k * 0.01, j * 0.01
        k = j
        if t0 > fala_ini and t1 < fala_fim and t1 - t0 >= MINIMO:
            cuts.append((t0 + DEIXA / 2, t1 - DEIXA / 2))
    cuts.sort()

    def new(t):
        return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)

    quiet = db < -42
    fim_som = (np.where(~quiet)[0][-1] + 1) * 0.01
    pieces, pos, fade = [], 0.0, int(0.005 * SR)
    for c0, c1 in cuts + [(max(words[-1][2], fim_som) + 0.2, len(src) / SR)]:
        seg = src[int(pos * SR):int(c0 * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade)
            seg[-fade:] *= np.linspace(1, 0, fade)
        pieces.append(seg)
        pos = c1
    out = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2",
                    os.path.join(HERE, "assets", "audio", "narracao.wav")],
                   input=np.clip(out, -32768, 32767).astype(np.int16).tobytes(), check=True)
    placed = [{"w": w, "s": round(new(s), 3), "e": round(new(e), 3)} for w, s, e in words]
    json.dump(placed, open(os.path.join(HERE, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"{len(src) / SR:.2f}s -> {len(out) / SR:.2f}s, {len(cuts)} cortes, fim som {fim_som:.2f} whisper {words[-1][2]:.2f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
