"""Nota de takes de narração: python avaliar_voz.py <texto_alvo.txt> <take.wav>...
Opcional: VOCAB="Nome da Loja, Bairro, Nome do Lanche." para o Whisper acertar nomes próprios (curto!).
Erros contra o texto, ppm, pausas >0,25 s, palavras longas (>0,6 s, indício de gagueira),
tom médio e quantas frases sobem no fim."""
import difflib
import os
import re
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

SR = 16000
alvo = open(sys.argv[1], encoding="utf-8").read()
norm = lambda s: re.sub(r"[^\wà-ú ]", " ", s.lower()).split()
VOCAB = os.environ.get("VOCAB") or None
model = WhisperModel("large-v3", device="cpu", compute_type="int8")


def f0_track(a, win=0.04, hop=0.01, fmin=70, fmax=350):
    n, h = int(win * SR), int(hop * SR)
    out = []
    for i in range(0, len(a) - n, h):
        x = a[i:i + n] * np.hanning(n)
        if np.sqrt(np.mean(x ** 2)) < 0.01:
            out.append(0.0); continue
        ac = np.correlate(x, x, "full")[n - 1:]
        lo, hi = int(SR / fmax), int(SR / fmin)
        k = lo + int(np.argmax(ac[lo:hi]))
        out.append(SR / k if ac[k] > 0.35 * ac[0] else 0.0)
    return np.array(out)


for f in sys.argv[2:]:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = model.transcribe(a, language="pt", word_timestamps=True, initial_prompt=VOCAB)  # prompt curto: o texto inteiro mascarava erros
    words = [w for s in segs for w in s.words]
    txt = " ".join(w.word.strip() for w in words)
    a_, b_ = norm(alvo), norm(txt)
    erros = [(op, " ".join(a_[i1:i2]), " ".join(b_[j1:j2]))
             for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a_, b_).get_opcodes() if op != "equal"]
    fala = words[-1].end - words[0].start
    ppm = len(words) / fala * 60
    pausas = [round(words[i + 1].start - words[i].end, 2) for i in range(len(words) - 1) if words[i + 1].start - words[i].end > 0.25]
    longas = [(w.word.strip(), round(w.end - w.start, 2)) for w in words if w.end - w.start > 0.6]
    baixas = [(w.word.strip(), round(w.probability, 2)) for w in words if w.probability < 0.75]  # palavra que soa estranha
    f0 = f0_track(a)
    corpo = np.median(f0[f0 > 0])
    # subida no fim de frase: últimas 0,25 s da palavra final de cada frase vs a frase toda
    subidas, frases, ini = 0, 0, words[0].start
    for i, w in enumerate(words):
        if re.search(r"[.!?:]$", w.word.strip()) or i == len(words) - 1:
            fr = f0[int(ini * 100):int(w.end * 100)]; fim = f0[int((w.end - 0.25) * 100):int(w.end * 100)]
            fr, fim = fr[fr > 0], fim[fim > 0]
            if len(fr) > 10 and len(fim) > 3:
                frases += 1
                subidas += np.median(fim) > 1.12 * np.median(fr)
            if i + 1 < len(words):
                ini = words[i + 1].start
    print(f"\n== {f.replace(chr(92), '/').rsplit('/', 1)[-1]} | {len(erros)} erros | {ppm:.0f} ppm | fala {fala:.1f}s | "
          f"pausas>0.25: {pausas} | longas: {longas} | duvidosas: {baixas} | tom {corpo:.0f} Hz | sobe no fim {subidas}/{frases}")
    for e in erros:
        print("   ", e)
