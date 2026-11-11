"""Vogal de "Dan's" medida no Praat (Burg, teto 5500 Hz para voz feminina): F1/F2 medianos no miolo da vogal.
"a" aberto: F1 alto (~800+) e F2 ~1300-1700. "é" (dens): F1 ~600 e F2 ~2000+. "ã" nasal: F1 mais baixo, F2 ~1400.
Uso: python medir_praat.py arquivo ..."""
import subprocess, sys
import numpy as np, parselmouth
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
def rd(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def med(snd, fm, it, t0, t1):
    ts = np.arange(t0, t1, .005)
    v = [it.get_value(t) or -99 for t in ts]; mx = max(v)
    core = [t for t, e in zip(ts, v) if e > mx - 6]
    f1 = [fm.get_value_at_time(1, t) for t in core]; f2 = [fm.get_value_at_time(2, t) for t in core]
    f1 = [x for x in f1 if x == x]; f2 = [x for x in f2 if x == x]
    return (int(np.median(f1)) if f1 else 0), (int(np.median(f2)) if f2 else 0)
for p in sys.argv[1:]:
    y = rd(p); snd = parselmouth.Sound(y.astype(np.float64), 16000)
    fm = snd.to_formant_burg(time_step=0.005, max_number_of_formants=5, maximum_formant=5500)
    it = snd.to_intensity(time_step=0.005)
    segs, _ = m.transcribe(y, language="pt", word_timestamps=True, initial_prompt="Pede no Dan's.")
    ws = [w for s in segs for w in s.words]
    out = []
    for i, w in enumerate(ws):
        nome = w.word.strip().strip("!.,")
        if i > 0 and ws[i-1].word.strip().lower() == "no":
            out.append("%s %.2f: F1 %d F2 %d" % ((nome, w.start) + med(snd, fm, it, w.start, w.end)))
        if nome.lower() == "pede":
            out.append("[pé %d/%d]" % med(snd, fm, it, w.start, w.start + (w.end - w.start) * .6))
    print(p.split("/")[-1], "|", " ; ".join(out))
