"""Mede abertura da pergunta do UGC (tom de 'Sul' contra o resto, ritmo, pico) e a vogal tônica de 'doce' (F1/F2)."""
import glob, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
SR = 16000
M = WhisperModel("large-v3", device="cpu", compute_type="int8")
def rd(f):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def words(a):
    segs, _ = M.transcribe(a, language="pt", word_timestamps=True)
    return [w for s in segs for w in s.words]
def f0(x):
    w = int(.04 * SR); h = int(.01 * SR); out = []
    for i in range(0, len(x) - w, h):
        s = x[i:i + w] * np.hanning(w)
        if np.sqrt(np.mean(s ** 2)) < 0.012: out.append(0); continue
        c = np.correlate(s, s, "full")[w - 1:]
        lo, hi = SR // 320, SR // 70
        k = lo + int(np.argmax(c[lo:hi]))
        out.append(SR / k if c[k] / (c[0] + 1e-9) > .45 else 0)
    return np.array(out)
def formantes(x):
    x = np.append(x[0], x[1:] - .95 * x[:-1]) * np.hamming(len(x))
    # reamostra para 10 kHz
    n = int(len(x) * 10000 / SR); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    p = 12; r = np.correlate(x, x, "full")[len(x) - 1:len(x) + p]
    A = np.array([[r[abs(i - j)] for j in range(p)] for i in range(p)]); a = np.linalg.solve(A + 1e-6 * np.eye(p) * r[0], r[1:p + 1])
    rts = np.roots(np.r_[1, -a]); rts = rts[np.imag(rts) > 0]
    fr = np.angle(rts) * 10000 / (2 * np.pi); bw = -np.log(np.abs(rts)) * 10000 / np.pi
    fr = np.sort(fr[(fr > 200) & (bw < 450)])
    return fr[:2] if len(fr) >= 2 else None
def vogal_do(a, w):
    """Trecho vozeado logo antes do /s/ de 'doce'."""
    i0, i1 = int(w.start * SR), min(int((w.end + .12) * SR), len(a)); h = int(.01 * SR)
    fr = [a[i:i + h] for i in range(i0, i1 - h, h)]
    db = np.array([20 * np.log10(np.sqrt(np.mean(f ** 2)) + 1e-9) for f in fr])
    zc = np.array([np.mean(np.abs(np.diff(np.sign(f)))) / 2 for f in fr])
    vo = (db > -32) & (zc < .18)
    s_idx = [k for k in range(len(fr)) if zc[k] > .3 and db[k] > -48]
    if not s_idx: return None
    k = s_idx[0] if len(s_idx) == 1 else max(s_idx[0], int(len(fr) * .35))
    k = next((j for j in s_idx if j >= int(len(fr) * .35)), s_idx[-1])
    j = k - 1
    while j >= 0 and not vo[j]: j -= 1
    e = j
    while j >= 0 and vo[j]: j -= 1
    b = j + 1
    if e - b < 3: return None
    m0, m1 = b + (e - b) // 4, e - (e - b) // 4 + 1
    F = [formantes(a[i0 + q * h:i0 + q * h + int(.03 * SR)]) for q in range(m0, m1)]
    F = [f for f in F if f is not None]
    return (np.median([f[0] for f in F]), np.median([f[1] for f in F]), (e - b + 1) * 10) if F else None
print("== abertura UGC (referência: ugc_t3)")
for f in ["vozes/ugc_t3.wav"] + sorted(glob.glob("vozes/v2/ugc_ab*.wav")):
    a = rd(f); ws = words(a); t = "".join(w.word for w in ws)
    sul = next((w for w in ws if "sul" in w.word.lower()), None)
    if not sul: print(f, t); continue
    i = int(sul.start * SR); e = int((sul.end + .08) * SR)
    F = f0(a[i:e]); v = F[F > 0]
    G = f0(a[:i]); g = G[G > 0]
    rise = (np.mean(v[-max(len(v) // 3, 1):]) / np.mean(v[:max(len(v) // 3, 1)])) if len(v) > 3 else 0
    rel = (np.mean(v) / np.median(g)) if len(g) else 0
    pk = 20 * np.log10(np.max(np.abs(a[:e])) + 1e-9)
    print(f"{f[-14:]} pergunta {sul.end - ws[0].start:.2f}s  sobe {rise:.2f}x  Sul/resto {rel:.2f}x  pico {pk:.1f}dB dur {len(a) / SR:.2f}  | {t.strip()}", flush=True)
print("== vogal de doce (F1 maior = mais aberta)")
for f in sorted(glob.glob("vozes/v2/dif_*.wav")) + ["vozes/dif_final.wav"]:
    a = rd(f); ws = words(a); t = "".join(w.word for w in ws)
    w = next((w for w in ws if "doce" in w.word.lower() or "dôce" in w.word.lower() or "dóce" in w.word.lower()), None)
    r = vogal_do(a, w) if w else None
    print(f"{f[-16:]} {('F1 %.0f F2 %.0f (%d ms)' % r) if r else 'sem medida'}  | {t.strip()}", flush=True)
