"""Transcreve takes com large-v3 (sem initial_prompt) e mostra confiança por palavra, duração, ppm e os últimos 0,5 s."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for f in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a = np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,_ = m.transcribe(a,language="pt",word_timestamps=True)
    ws=[w for s in segs for w in s.words]
    dur=len(a)/16000
    txt="".join(w.word for w in ws)
    baixos=[f"{w.word.strip()}({w.probability:.2f})" for w in ws if w.probability<0.6]
    longos=[f"{w.word.strip()}({w.end-w.start:.2f}s)" for w in ws if w.end-w.start>0.6]
    gaps=[f"{b.start-a_.end:.2f}@{a_.end:.1f}" for a_,b in zip(ws,ws[1:]) if b.start-a_.end>0.35]
    fala=ws[-1].end-ws[0].start if ws else 1
    print(f"\n{f} dur {dur:.2f}s  ppm {len(ws)/fala*60:.0f}\n  {txt}\n  baixa conf: {baixos}\n  longas: {longos}\n  pausas: {gaps}\n  fim whisper {ws[-1].end:.2f}", flush=True)
