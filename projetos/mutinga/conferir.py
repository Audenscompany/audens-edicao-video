"""Transcreve os takes com large-v3 (sem prompt), mede ppm, pausas e palavras longas."""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, condition_on_previous_text=False)
    ws = [(w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)) for s in segs for w in s.words]
    print("==", f, "fim", ws[-1][2], "ppm", round(len(ws) / (ws[-1][2] - ws[0][1]) * 60))
    print(" ".join(w[0] for w in ws))
    print("pausas", [(ws[i][0], ws[i + 1][0], round(ws[i + 1][1] - ws[i][2], 2)) for i in range(len(ws) - 1) if ws[i + 1][1] - ws[i][2] > .3])
    print("longas", [w for w in ws if w[2] - w[1] > .6], "baixa conf", [w for w in ws if w[3] < .6])
    json.dump(ws, open(f + ".json", "w", encoding="utf-8"), ensure_ascii=False)
