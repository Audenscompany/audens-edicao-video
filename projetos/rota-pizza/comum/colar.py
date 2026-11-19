"""Prepara a narração sem picotar: tira o ruído inicial, encurta só silêncio anormal (>0,45 s) e grava
<ad>/assets/audio/narracao.wav e <ad>/narracao_palavras.json. Baseado no colar_narracao.py da betao-story.
Uso: python comum/colar.py <ad> <take.wav>"""
import json
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR, MAX_GAP, GAP_FRASE, SILENCIO_DB = 48000, 0.45, 0.25, -38


def pcm(f, sr):
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                          capture_output=True).stdout


def tirar_ruido_inicial(take):
    a = np.frombuffer(pcm(take, SR), np.int16).astype(np.float32) / 32768
    win = int(0.01 * SR)
    db = 20 * np.log10(np.sqrt(np.mean(a[:len(a) // win * win].reshape(-1, win) ** 2, axis=1)) + 1e-9)
    first = int(np.argmax(db > -35))
    k = first
    while k < len(db) and not db[k] < -45:
        k += 1
    j = k
    while j < len(db) and db[j] < -45:
        j += 1
    if k * 0.01 < 0.7 and (j - k) >= 6 and j < len(db):
        corte = (k + j) / 2 * 0.01
        limpo = os.path.splitext(take)[0] + "_sem_ruido.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{corte:.3f}", "-i", take, limpo], check=True)
        print(f"ruído inicial removido até {corte:.2f}s")
        return limpo
    return take


def main(ad, take):
    # ElevenLabs não tem o clique inicial das vozes clonadas: a limpeza comia o "Em" da abertura.
    # take = tirar_ruido_inicial(take)
    a16 = np.frombuffer(pcm(take, 16000), np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(
        a16, language="pt", word_timestamps=True, initial_prompt="Padre Bernardo, Rubin Grill, cheddar, brioche, picles.")
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    src = np.frombuffer(pcm(take, SR), np.int16).astype(np.float32)
    win = int(0.01 * SR)
    db = 20 * np.log10(np.sqrt(np.mean((src[:len(src) // win * win].reshape(-1, win) / 32768) ** 2, axis=1)) + 1e-9)
    quiet = db < SILENCIO_DB
    cuts = []
    lead = max(words[0][1] - 0.04, 0)
    if lead > 0:
        cuts.append((0.0, lead))
    k, n = 0, len(quiet)
    while k < n:
        if quiet[k]:
            j = k
            while j < n and quiet[j]:
                j += 1
            t0, t1 = k * 0.01, j * 0.01
            if t1 - t0 > MAX_GAP + 0.05 and t0 > words[0][1] and t1 < words[-1][2]:
                cuts.append((t0 + GAP_FRASE / 2, t1 - GAP_FRASE / 2))
            k = j
        else:
            k += 1
    cuts.sort()

    def new(t):
        return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)

    # o fim da fala vem do som, não do whisper (ele marca a última palavra terminando cedo demais)
    fim_som = (np.where(~quiet)[0][-1] + 1) * 0.01
    pieces, pos, fade = [], 0.0, int(0.006 * SR)
    for c0, c1 in cuts + [(max(words[-1][2], fim_som) + 0.2, len(src) / SR)]:
        seg = src[int(pos * SR):int(c0 * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade)
            seg[-fade:] *= np.linspace(1, 0, fade)
        pieces.append(seg)
        pos = c1
    out = np.concatenate(pieces)
    dst = os.path.join(ad, "assets", "audio", "narracao.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", dst],
                   input=np.clip(out, -32768, 32767).astype(np.int16).tobytes(), check=True)
    placed = [{"w": w, "s": round(new(s), 3), "e": round(new(e), 3)} for w, s, e in words]
    json.dump(placed, open(os.path.join(ad, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"{ad}: {len(src) / SR:.2f}s -> {len(out) / SR:.2f}s, {len(cuts)} cortes, fim som {fim_som:.2f} whisper {words[-1][2]:.2f}")
    print(" ".join(f"{p['w']}@{p['s']:.2f}" for p in placed))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
