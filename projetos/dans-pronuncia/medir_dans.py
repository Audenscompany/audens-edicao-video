"""Mede a vogal de "Dan's" (F1/F2 no meio da palavra): "a" aberto tem F2 baixo (~1300-1600 Hz), "é" de "dens" tem F2 alto (~2000+).
Referência na mesma voz: o "é" de "Pede". Uso: python medir_dans.py arquivo [palavras-alvo separadas por vírgula]"""
import subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
SR = 10000
def rd(p, sr):
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def formantes(x, ordem=12):
    x = np.append(x[0], x[1:] - 0.94*x[:-1]) * np.hamming(len(x))
    r = np.correlate(x, x, "full")[len(x)-1:len(x)+ordem]
    a = np.zeros(ordem+1); a[0], e = 1.0, r[0]+1e-9
    for i in range(1, ordem+1):
        k = -(r[i] + a[1:i] @ r[i-1:0:-1]) / e
        a[1:i+1] = a[1:i+1] + k*np.append(a[i-1:0:-1], 1.0); e *= 1-k*k
    f = sorted(np.angle(z)*SR/(2*np.pi) for z in np.roots(a) if z.imag > 0.01 and -np.log(abs(z))*SR/np.pi < 400)
    return [v for v in f if v > 250]
def vogal(x, t0, t1):
    """F1/F2 medianos no trecho mais forte (vogal) entre t0 e t1."""
    n, h = int(.025*SR), int(.008*SR)
    fr = [(t, x[int(t*SR):int(t*SR)+n]) for t in np.arange(t0, t1-.025, .008)]
    en = np.array([np.sqrt(np.mean(f**2)) for _, f in fr])
    top = [fr[i] for i in range(len(fr)) if en[i] > .55*en.max()]
    F = [formantes(f) for _, f in top]; F = [f for f in F if len(f) >= 2]
    return int(np.median([f[0] for f in F])), int(np.median([f[1] for f in F]))
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for p in sys.argv[1:]:
    x = rd(p, SR)
    segs, _ = m.transcribe(rd(p,16000), language="pt", word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    out = []
    for i, w in enumerate(ws):
        nome = w.word.strip().strip("!.,")
        if i > 0 and ws[i-1].word.strip().lower() == "no":
            f1, f2 = vogal(x, w.start, w.end); out.append(f"{nome}: F1 {f1} F2 {f2}")
        if nome.lower() == "pede":
            f1, f2 = vogal(x, w.start, w.start + (w.end-w.start)*.55); out.append(f"[é de Pede: F1 {f1} F2 {f2}]")
    print(p, "|", " ; ".join(out))
