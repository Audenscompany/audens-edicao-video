"""Confere a narração colada: transcrição sem pista, ritmo, silêncios que sobraram e o fim da fala."""
import subprocess, numpy as np
from faster_whisper import WhisperModel
f = 'assets/audio/narracao.wav'
y = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
segs,_ = WhisperModel('large-v3',device='cpu',compute_type='int8').transcribe(y,language='pt',word_timestamps=True)
w = [x for s in segs for x in s.words]
print('transcrição:', ' '.join(x.word.strip() for x in w))
print(len(w), 'palavras', round(len(y)/16000,2), 's', round(len(w)/(w[-1].end-w[0].start)*60), 'ppm')
win=160; db=20*np.log10(np.sqrt(np.mean(y[:len(y)//win*win].reshape(-1,win)**2,axis=1))+1e-9)
for lim in (-40, -36):
    q=db<lim; runs=[]; k=0
    while k<len(q):
        if q[k]:
            j=k
            while j<len(q) and q[j]: j+=1
            runs.append((round(k*0.01,2),round((j-k)*0.01,2))); k=j
        else: k+=1
    print(f'abaixo de {lim} dB por >0,09 s:', [r for r in runs if r[1]>0.09])
print('envelope do último 0,6 s (dB/0,05 s):', [round(x) for x in 20*np.log10(np.sqrt(np.mean(y[-9600:].reshape(-1,800)**2,axis=1))+1e-9)])
