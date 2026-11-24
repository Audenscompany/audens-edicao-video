"""Tempos de cada palavra da narração (faster-whisper) em story/narracao_palavras.json. O fim da fala vem do som."""
import json, os, sys, wave
import numpy as np
from faster_whisper import WhisperModel
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pipeline import RAIZ, _pcm
a = _pcm(os.path.join(RAIZ, "story", "assets", "audio", "narracao.wav"), 16000)
m = WhisperModel(os.environ.get("WMODEL", "medium"), device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, language="pt", word_timestamps=True)
out = []
for s in segs:
    print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}")
    for w in s.words:
        out.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 2)})
json.dump(out, open(os.path.join(RAIZ, "story", "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(" ".join(f"{x['w']}@{x['s']:.2f}" for x in out))
