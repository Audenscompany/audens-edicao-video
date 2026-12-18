"""Tira a pausa no meio de "burgers Salada" (6,20-6,40 s) e parte a narração em gancho (a) e oferta (b)."""
import json,subprocess,numpy as np
SR=48000; A='assets/audio/'
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+'narracao.wav','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
W=json.load(open('narracao_palavras.json',encoding='utf-8'))
c0,c1=6.225,6.375                      # corta 0,15 s
y=np.concatenate([y[:int(c0*SR)],y[int(c1*SR):]]); d=c1-c0
for w in W:
    for k in('s','e'):
        if w[k]>=c1: w[k]=round(w[k]-d,3)
        elif w[k]>c0: w[k]=c0
i=next(k for k,w in enumerate(W) if w['w']=='Salada,'); W[i]['s']=6.24; W[i-1]['e']=6.2
j=next(k for k,w in enumerate(W) if w['w']=='Ainda'); cut=W[j]['s']-0.06
def grava(n,s):
    f=int(.006*SR); s=s.copy(); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-ac','2',A+n],input=s.astype(np.int16).tobytes(),check=True)
grava('voz_a.wav',y[:int(cut*SR)]); grava('voz_b.wav',y[int(cut*SR):])
json.dump({'a':W[:j],'b':[{**w,'s':round(w['s']-cut,3),'e':round(w['e']-cut,3)} for w in W[j:]]},open('palavras.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('gancho',round(cut,2),'s | oferta',round(len(y)/SR-cut,2),'s')
