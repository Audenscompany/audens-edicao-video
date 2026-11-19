import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('large-v3', device='cpu', compute_type='int8')
for f in sys.argv[1:]:
    y = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_ = m.transcribe(y, language='pt', word_timestamps=True)
    w = [x for s in segs for x in s.words]
    print('==', f, round(len(y)/16000,2), 's')
    print(' '.join(f"{x.word.strip()}[{x.start:.2f}|{x.probability:.2f}]" for x in w))
    win=160; db=20*np.log10(np.sqrt(np.mean(y[:len(y)//win*win].reshape(-1,win)**2,axis=1))+1e-9)
    print('envelope últimos 2 s (dB/0,1 s):', [round(v) for v in db[-200:].reshape(-1,10).mean(axis=1)])
