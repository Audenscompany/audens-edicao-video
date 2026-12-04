"""Transcreve os áudios do lote 2 (pasta do celular) com Whisper large-v3, palavra a palavra.
Grava transcricoes/<take>.json e um resumo transcricoes/RESUMO.md com o texto por trecho e o tempo."""
import json, os, sys, glob, subprocess
import numpy as np
from faster_whisper import WhisperModel
os.makedirs("transcricoes", exist_ok=True)
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
PISTA = "Artesanato da Pizza, pizzaiolo, massa, fermentação, mussarela, calabresa, catupiry, forno, borda, molho de tomate, longa fermentação."
resumo = []
for f in sorted(glob.glob("audio/*.wav")):
    n = os.path.basename(f)[:-4]; out = f"transcricoes/{n}.json"
    if os.path.exists(out):
        segs = json.load(open(out, encoding="utf-8"))
    else:
        a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
        s, _ = m.transcribe(a, language="pt", word_timestamps=True, vad_filter=True, initial_prompt=PISTA)
        segs = [{"s": round(x.start, 2), "e": round(x.end, 2), "t": x.text.strip(), "nsp": round(x.no_speech_prob, 2),
                 "w": [[w.word, round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for w in x.words]} for x in s]
        json.dump(segs, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    fala = sum(x["e"] - x["s"] for x in segs if x["nsp"] < 0.5)
    resumo.append(f"## {n} ({fala:.0f} s de fala)\n" + "\n".join(f"- [{x['s']:.1f}-{x['e']:.1f}] {x['t']}" for x in segs if x["nsp"] < 0.6))
    print(n, round(fala), "s de fala", flush=True)
open("transcricoes/RESUMO.md", "w", encoding="utf-8").write("\n\n".join(resumo))
