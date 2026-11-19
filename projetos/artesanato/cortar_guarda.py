"""Corta a sobra de guarda ("[pause] Valeu!") no silêncio antes dela. Uso: python cortar_guarda.py take.mp3 saida.wav fim_ultima_palavra"""
import sys, subprocess, numpy as np
f, out, t_last = sys.argv[1], sys.argv[2], float(sys.argv[3])
SR = 48000
a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
win = int(0.01*SR); db = 20*np.log10(np.sqrt(np.mean(a[:len(a)//win*win].reshape(-1,win)**2,axis=1))+1e-9)
k = int(t_last*100)
while k < len(db) and not all(db[k:k+30] < -60): k += 1
corte = k/100 + 0.25
print('silêncio em', k/100, 's, corte em', round(corte,2), '| envelope antes do corte:', [round(x) for x in db[int(corte*100)-60:int(corte*100):10]])
seg = a[:int(corte*SR)].copy(); n = int(0.03*SR); seg[-n:] *= np.linspace(1,0,n)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le',out],input=seg.astype(np.float32).tobytes(),check=True)
