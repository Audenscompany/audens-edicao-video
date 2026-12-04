"""Duração do "Dans" (do fim do "no" até o som cair 20 dB abaixo do pico da palavra) e do "pede".
Uso: python medir_dur.py arquivo ..."""
import subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for p in sys.argv[1:]:
    y = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    s, _ = m.transcribe(y, language="pt", word_timestamps=True)
    ws = [x for seg in s for x in seg.words]
    db = 20*np.log10(np.sqrt(np.mean(y[:len(y)//160*160].reshape(-1,160)**2,axis=1))+1e-9)
    for i, w in enumerate(ws[1:], 1):
        if ws[i-1].word.strip().lower() == "no" and i > 1:
            a = int(ws[i-1].end*100); seg = db[a:a+80]; pk = seg.max()
            fim = a + int(np.where(seg > pk - 20)[0][-1])
            print(p.split("/")[-2] if "/" in p else p, f"Dans {ws[i].word.strip()} ~{(fim - a)/100:.2f} s", end=" | ")
            break
    print()
