"""Junta trechos de takes de voz com fade curto e uma pausa depois de cada um.

Uso: python emendar_trechos.py saida.wav  take1.wav INICIO FIM PAUSA  take2.wav INICIO FIM PAUSA ...
FIM pode ser "fim" (até o final do arquivo). Tempos em segundos. Corte sempre numa pausa de fim de frase,
nunca colado numa hesitação, e transcreva o resultado para confirmar que nenhuma sílaba sumiu.
"""
import subprocess, sys, numpy as np
SR = 48000
def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)
out, trechos = sys.argv[1], sys.argv[2:]
f = int(0.012 * SR)
partes = []
for k in range(0, len(trechos), 4):
    arq, t0, t1, pausa = trechos[k], float(trechos[k+1]), trechos[k+2], float(trechos[k+3])
    a = load(arq)
    seg = a[int(t0*SR):(len(a) if t1 == "fim" else int(float(t1)*SR))].copy()
    seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    partes += [seg, np.zeros(int(pausa*SR), np.float32)]
o = np.concatenate(partes)
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","1","-i","-",out], input=np.clip(o,-32768,32767).astype(np.int16).tobytes(), check=True)
print("salvo", out, round(len(o)/SR, 2), "s")
