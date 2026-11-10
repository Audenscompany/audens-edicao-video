"""Troca a última frase do take (a geração cortou o "link") pela mesma frase regerada com sobra ("[pause] Valeu!").
Corta os dois no ponto mais baixo da pausa antes do "Manda", iguala o volume da fala e emenda com 30 ms de fade."""
import subprocess, numpy as np, wave
SR = 48000
def pcm(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
def vale(y, a, b):
    w = int(.01*SR); seg = y[int(a*SR):int(b*SR)]
    e = np.sqrt(np.mean(seg[:len(seg)//w*w].reshape(-1,w)**2,axis=1))
    return int(a*SR) + int(np.argmin(e))*w + w//2
def rms(y): return np.sqrt(np.mean(y**2))
A = pcm('vozes/mariana_take1.mp3'); B = pcm('vozes/final_guard.mp3')
ca = vale(A, 15.55, 16.05)          # pausa entre "viu?" e "Manda" no take
cb = vale(B, 1.0, 1.55)             # mesma pausa na frase regerada
fb = vale(B, 4.42, 4.95)            # silêncio depois do "link" (antes do "Valeu")
a, b = A[:ca], B[cb:fb]
b = b * (rms(A[int(13.6*SR):ca]) / rms(B[int(.0*SR):int(.95*SR)]))   # mesma fala ("Mas é só hoje, viu?") nos dois
f = int(.03*SR); a[-f:] *= np.linspace(1,0,f); b[:f] *= np.linspace(0,1,f); b[-int(.05*SR):] *= np.linspace(1,0,int(.05*SR))
out = np.concatenate([a, b]).clip(-32768, 32767).astype(np.int16)
with wave.open('vozes/mariana_emendada.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print('corte take', round(ca/SR,3), 'corte regerada', round(cb/SR,3), '->', round(fb/SR,3), '| total', round(len(out)/SR,2), 's')
