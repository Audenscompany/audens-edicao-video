"""Extrai o áudio dos brutos do Lucas (Audens Finance, vídeo YT 3.0) e transcreve com tempos por palavra.

Saídas: audio/<take>.wav (16 kHz mono) e transcricoes/<take>.json no mesmo formato do projeto zone
(lista de segmentos {s, e, t, words: [{w, s, e, p}]}).
Uso: python transcrever.py [IMG_0102 IMG_0105 ...]
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"G:\Meu Drive\ANÚNCIOS ASSESSORADOS\00 - ARTHUR\AUDENS FINANCE\VÍDEO YT 3.0"
TAKES = sys.argv[1:] or ["IMG_0102", "IMG_0105", "IMG_0106", "IMG_0108"]


def main():
    model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=12)
    for take in TAKES:
        wav = os.path.join(HERE, "audio", f"{take}.wav")
        out = os.path.join(HERE, "transcricoes", f"{take}.json")
        if os.path.exists(out):
            continue
        if not os.path.exists(wav):
            subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                            "-i", os.path.join(SRC, f"{take}.MOV"), "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
        with wave.open(wav) as w:
            pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        segs, _ = model.transcribe(pcm, language="pt", word_timestamps=True, vad_filter=False,
                                   condition_on_previous_text=False, beam_size=5)
        data = []
        for s in segs:
            data.append({"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text,
                         "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)}
                                   for w in s.words]})
            print(f"{take} {s.start:7.1f} {s.text}", flush=True)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
