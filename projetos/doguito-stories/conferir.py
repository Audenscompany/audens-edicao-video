"""Confere takes: transcrição large-v3 (palavras com confiança), ppm, pausas, palavras longas, fim. Uso: python conferir.py vozes/ugc_t1.wav ..."""
import sys, json, numpy as np, subprocess
from faster_whisper import WhisperModel
m = WhisperModel('large-v3', device='cpu', compute_type='int8')
for f in sys.argv[1:]:
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, language='pt', word_timestamps=True)
    W = [w for s in segs for w in s.words]
    txt = ''.join(w.word for w in W)
    dur = W[-1].end - W[0].start
    win = 160; db = 20 * np.log10(np.sqrt(np.mean(a[:len(a)//win*win].reshape(-1, win)**2, axis=1)) + 1e-9)
    q = db < -38; pa = []; k = 0
    while k < len(q):
        if q[k]:
            j = k
            while j < len(q) and q[j]: j += 1
            if (j-k)*.01 > .3 and k > 5 and j < len(q)-5: pa.append(round((j-k)*.01, 2))
            k = j
        else: k += 1
    loud = np.where(db > -38)[0]
    print(f'== {f} dur={len(a)/16000:.2f} fala={dur:.2f} ppm={len(W)/dur*60:.0f} pausas>.3={pa} fim_som={loud[-1]*.01:.2f} ultima={W[-1].word}({W[-1].start:.2f}-{W[-1].end:.2f})')
    print(txt.strip())
    print('fracas:', [(w.word.strip(), round(w.probability, 2)) for w in W if w.probability < .6], 'longas:', [(w.word.strip(), round(w.end-w.start, 2)) for w in W if w.end-w.start > .6])
    json.dump([{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3), 'p': round(w.probability, 3)} for w in W], open(f[:-4] + '.json', 'w', encoding='utf-8'), ensure_ascii=False)
