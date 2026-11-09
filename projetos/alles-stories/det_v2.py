import subprocess, numpy as np
from faster_whisper import WhisperModel
SR=16000
M=WhisperModel("large-v3",device="cpu",compute_type="int8")
def rd(f):
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def env(a,w=160):
    return 20*np.log10(np.sqrt(np.mean(a[:len(a)//w*w].reshape(-1,w)**2,axis=1))+1e-9)
for f in ("vozes/v2/ugc_ab2.wav","vozes/v2/ugc_ab5.wav","vozes/v2/dif_c1.wav","vozes/v2/dif_d1.wav"):
    a=rd(f); s,_=M.transcribe(a,language="pt",word_timestamps=True)
    ws=[w for x in s for w in x.words]
    print(f, "dur",round(len(a)/SR,2)); print("  "," ".join(f"{w.word.strip()}@{w.start:.2f}-{w.end:.2f}({w.probability:.2f})" for w in ws))
    e=env(a)
    print("  início(0-0.5s, 20ms)",np.round(e[:50:2]).astype(int).tolist())
    q=[i*0.01 for i in range(len(e)) if e[i]<-38]
    runs=[];
    for t in q:
        if runs and t-runs[-1][1]<0.015: runs[-1][1]=t
        else: runs.append([t,t])
    print("  silêncios:",[(round(a0,2),round(b0,2)) for a0,b0 in runs if b0-a0>=0.02])
