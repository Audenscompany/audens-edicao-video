"""Troca o fechamento da voz dif: mantém o take 1 até a pausa antes de "Clica" e cola o trecho "Clica aqui e pede o teu."
do take curto (que tinha uma sobra depois, então o "teu" decai inteiro). Volume igualado pelo trecho falado."""
import subprocess
import numpy as np
SR = 48000
def rd(f):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def env(a, w=480):
    return 20 * np.log10(np.sqrt(np.mean(a[:len(a) // w * w].reshape(-1, w) ** 2, axis=1)) + 1e-9)
a, b = rd("vozes/dif_t1.wav"), rd("vozes/dif_fim1.wav")
ea = env(a)
i0, i1 = int(18.25 / .01), int(18.55 / .01)
corte = (i0 + int(np.argmin(ea[i0:i1]))) * 0.01
print("corte no take 1:", corte, "nível", ea[int(corte / .01)])
ini = 0.10
eb = env(b)
fim = 1.32
seg = b[int(ini * SR):int(fim * SR)].copy()
voz = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2))
ref = a[int((corte - 3) * SR):int(corte * SR)]
g = voz(ref) / voz(seg)
seg *= g
print("ganho", round(float(20 * np.log10(g)), 1), "dB")
f = int(.05 * SR); seg[-f:] *= np.linspace(1, 0, f) ** 2
f2 = int(.012 * SR); seg[:f2] *= np.linspace(0, 1, f2)
head = a[:int(corte * SR)].copy(); head[-f2:] *= np.linspace(1, 0, f2)
out = np.concatenate([head, np.zeros(int(.04 * SR), np.float32), seg, np.zeros(int(.1 * SR), np.float32)])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "vozes/dif_final.wav"], input=out.astype(np.float32).tobytes(), check=True)
print("final", round(len(out) / SR, 2))
