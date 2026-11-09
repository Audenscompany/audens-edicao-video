"""Deixa a narração contínua: corta as pausas internas e cola uma fala na outra.

Pausas entre palavras maiores que MAX_GAP viram GAP_FRASE (fim de frase) ou GAP_PALAVRA (meio de frase),
desde que o trecho cortado seja silêncio de verdade. Gera assets/audio/narracao.wav (começando em 0)
e narracao_palavras.json com os tempos novos de cada palavra.
Uso: python colar_narracao.py <take.wav>
"""
import json
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
MAX_GAP = 0.08
GAP_FRASE = 0.06
GAP_PALAVRA = 0.03
SILENCIO_DB = -38


def main(take):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a16 = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    # medium + copy como contexto: o small junta palavras ("a Perto" -> "aperto") e quebra o alinhamento
    segs, _ = WhisperModel("medium", device="cpu", compute_type="int8").transcribe(
        a16, language="pt", word_timestamps=True,
        initial_prompt="Avaré, Burger House, carne prensada na chapa, queijo derretendo, pão brioche, camada por camada, seis e meia às onze, primeiro pedido, cinco reais de desconto, cinquenta pontos de fidelidade, produtos e descontos.")
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]

    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    src = np.frombuffer(pcm, np.int16).astype(np.float32)

    def silent(t0, t1):
        seg = src[int(t0 * SR):int(t1 * SR)]
        if len(seg) == 0:
            return True
        rms = np.sqrt(np.mean((seg / 32768) ** 2)) + 1e-9
        return 20 * np.log10(rms) < SILENCIO_DB

    # trechos a remover: [ini, fim) no áudio original
    cuts = []
    lead = max(words[0][1] - 0.04, 0)
    if lead > 0:
        cuts.append((0.0, lead))
    for (w0, _, e0), (_, s1, _) in zip(words, words[1:]):
        gap = s1 - e0
        keep = GAP_FRASE if w0.endswith((".", "!", "?", ",", ":")) else GAP_PALAVRA
        if gap > MAX_GAP:
            c0, c1 = e0 + keep / 2, s1 - keep / 2
            if c1 - c0 > 0.02 and silent(c0, c1):
                cuts.append((c0, c1))

    # o fim de palavra do whisper costuma sair atrasado; mede o silêncio direto no áudio (janelas de 10 ms)
    # e encurta pausas internas maiores que 0,12 s para GAP_FRASE
    win = int(0.01 * SR)
    db = 20 * np.log10(np.sqrt(np.mean((src[:len(src) // win * win].reshape(-1, win) / 32768) ** 2, axis=1)) + 1e-9)
    quiet = db < SILENCIO_DB
    k, n = 0, len(quiet)
    while k < n:
        if quiet[k]:
            j = k
            while j < n and quiet[j]:
                j += 1
            t0, t1 = k * 0.01, j * 0.01
            if t1 - t0 > 0.12 and t0 > words[0][1] and t1 < words[-1][2]:
                c0, c1 = t0 + GAP_FRASE / 2, t1 - GAP_FRASE / 2
                if not any(a < c1 and c0 < b for a, b in cuts):
                    cuts.append((c0, c1))
            k = j
        else:
            k += 1
    cuts.sort()

    def new_time(t):
        return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)

    pieces, pos, fade = [], 0.0, int(0.006 * SR)
    for c0, c1 in cuts + [(words[-1][2] + 0.15, len(src) / SR)]:
        seg = src[int(pos * SR):int(c0 * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade)
            seg[-fade:] *= np.linspace(1, 0, fade)
        pieces.append(seg)
        pos = c1
    out = np.concatenate(pieces)
    dst = os.path.join(HERE, "assets", "audio", "narracao.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", dst],
                   input=np.clip(out, -32768, 32767).astype(np.int16).tobytes(), check=True)
    placed = [{"w": w, "s": round(new_time(s), 3), "e": round(new_time(e), 3)} for w, s, e in words]
    json.dump(placed, open(os.path.join(HERE, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    removed = sum(c1 - c0 for c0, c1 in cuts)
    print(f"original {len(src) / SR:.2f}s -> colada {len(out) / SR:.2f}s ({removed:.2f}s de pausa removida, {len(cuts)} cortes)")


if __name__ == "__main__":
    main(sys.argv[1])
