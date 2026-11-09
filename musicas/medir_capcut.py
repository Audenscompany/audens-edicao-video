"""Mede BPM e duração de cada mp3 do cache do CapCut (musicas/faixas) e grava capcut_medidas.json."""
import json
import os
import subprocess
import sys
from multiprocessing import Pool

MUS = r"C:\Users\pes1m\Desktop\edit-v2\elementos_do_projeto\musicas"
sys.path.insert(0, MUS)
import analisar_musica as am  # noqa: E402

FAIXAS = os.path.join(MUS, "faixas")
SAIDA = os.path.join(MUS, "capcut_medidas.json")


def medir(nome):
    p = os.path.join(FAIXAS, nome)
    try:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                   capture_output=True, text=True).stdout)
    except ValueError:
        return nome, {"erro": "sem duração"}
    if dur < 15:
        return nome, {"dur": dur, "bpm": None}
    try:
        x = am.load(p)
        env, _ = am.envelopes(x)
        lag = am.tempo(env)
        return nome, {"dur": dur, "bpm": round(60 * am.FPS / lag)}
    except Exception as e:  # noqa: BLE001
        return nome, {"dur": dur, "bpm": None, "erro": str(e)[:80]}


if __name__ == "__main__":
    nomes = sorted(n for n in os.listdir(FAIXAS) if n.endswith(".mp3"))
    with Pool(6) as pool:
        res = dict(pool.map(medir, nomes, chunksize=4))
    json.dump(res, open(SAIDA, "w"), indent=1)
    print(len(res), "medidas em", SAIDA)
