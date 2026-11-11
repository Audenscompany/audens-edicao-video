"""Transcreve um take com tempo e confiança por palavra (Whisper large-v3, CPU int8). Uso: python palavras.py take.wav saida.json [pista]"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
take, saida = sys.argv[1], sys.argv[2]
pista = sys.argv[3] if len(sys.argv) > 3 else None
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                 capture_output=True).stdout, np.int16).astype(np.float32) / 32768
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(a, language="pt", word_timestamps=True, initial_prompt=pista)
ws = [dict(w=w.word.strip(), s=round(w.start, 3), e=round(w.end, 3), p=round(w.probability, 2)) for s in segs for w in s.words]
json.dump(ws, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(" ".join(f"{w['w']}[{w['s']:.2f}-{w['e']:.2f}]" for w in ws))
