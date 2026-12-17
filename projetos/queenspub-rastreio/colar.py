"""Prepara a narração (regras de 04_narracao_e_vozes.md): tira o que vem antes da 1ª palavra, encurta só silêncio
anormal (abaixo de -38 dB por mais de 0,45 s vira 0,25 s) e corta a guarda "[pause] Valeu!" do fim. O fim vem do som
(último trecho acima de -38 dB antes da guarda + 0,2 s), não do Whisper. Grava assets/audio/narracao.wav e
narracao_palavras.json. Uso: python colar.py vozes/mariana_take1.mp3 vozes/texto.txt"""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

SR, LIM, MAXGAP, NOVO = 48000, -38, 0.45, 0.25
HERE = os.path.dirname(os.path.abspath(__file__))
take, texto = sys.argv[1], open(sys.argv[2], encoding="utf-8").read().strip()


def pcm(sr):
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", take, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                                        capture_output=True).stdout, np.int16).astype(np.float32)


a16 = pcm(16000) / 32768
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(
    a16, language="pt", word_timestamps=True, initial_prompt=os.environ.get("VOCAB", "") + " Valeu!")  # prompt curto só com nomes (prompt longo faz o Whisper pular palavras)
words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
gi = next(i for i, w in enumerate(words) if w[0].lower().startswith("valeu"))
guarda, words = words[gi][1], words[:gi]

src = pcm(SR)
win = int(0.01 * SR)
db = 20 * np.log10(np.sqrt(np.mean((src[:len(src) // win * win].reshape(-1, win) / 32768) ** 2, axis=1)) + 1e-9)
alto = np.where(db[:int(guarda / 0.01)] >= LIM)[0]
fim = min(alto[-1] * 0.01 + 0.01 + 0.2, guarda - 0.03)
ini = max(np.where(db >= LIM)[0][0] * 0.01 - 0.03, 0)

cuts, k, baixo = [], 0, db < LIM
while k < len(baixo):
    if not baixo[k]:
        k += 1; continue
    j = k
    while j < len(baixo) and baixo[j]:
        j += 1
    t0, t1 = k * 0.01, j * 0.01
    if t0 > ini + 0.05 and t1 < fim and t1 - t0 > MAXGAP:
        m = (t0 + t1) / 2
        cuts.append((m - (t1 - t0 - NOVO) / 2, m + (t1 - t0 - NOVO) / 2))
    k = j


def novo(t):
    return t - ini - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cuts)


pieces, pos, fade = [], ini, int(0.005 * SR)
for c0, c1 in cuts + [(fim, len(src) / SR)]:
    seg = src[int(pos * SR):int(c0 * SR)].copy()
    seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    pieces.append(seg); pos = c1
out = np.concatenate(pieces)
os.makedirs(os.path.join(HERE, "assets", "audio"), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2",
                os.path.join(HERE, "assets", "audio", "narracao.wav")], input=np.clip(out, -32768, 32767).astype(np.int16).tobytes(), check=True)
placed = [{"w": w, "s": round(max(novo(s), 0), 3), "e": round(novo(e), 3)} for w, s, e in words]
json.dump(placed, open(os.path.join(HERE, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"{len(src)/SR:.2f}s -> {len(out)/SR:.2f}s | início {ini:.2f} | fim pelo som {fim:.2f} (whisper {words[-1][2]:.2f}, guarda {guarda:.2f}) | "
      f"{len(cuts)} silêncios encurtados: {[round(c1 - c0, 2) for c0, c1 in cuts]} | {len(words)} palavras")
