"""Transcreve 3 s antes e 3 s depois de cada emenda da base, para achar palavra cortada ou repetida.
Uso: python conferir_emendas.py  (lê mapa.json e renders/base.mp4)"""
import json, os, subprocess
import numpy as np
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__))
mapa = json.load(open(os.path.join(HERE, "mapa.json"), encoding="utf-8"))
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=12)
for m in mapa[1:]:
    t = m["ini"]
    pcm = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{t - 3:.3f}", "-t", "6", "-i",
                          os.path.join(HERE, "renders", "base.mp4"), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = model.transcribe(a, language="pt", word_timestamps=True, condition_on_previous_text=False)
    ws = [w for s in segs for w in s.words]
    txt = " ".join((("| " if w.start >= 3 and (i == 0 or ws[i - 1].start < 3) else "") + w.word.strip()) for i, w in enumerate(ws))
    print(f"{m['i']:2d} {t:7.1f}s {m['take']} {m['a']:.1f}: {txt}", flush=True)
