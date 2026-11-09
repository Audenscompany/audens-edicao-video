"""Liga cada favorito (título dos prints do CapCut) a um mp3 do cache: candidatos pela duração (±1,2 s) e,
quando há empate, pelo som (CLAP: áudio x descrição do título), com atribuição ótima (húngaro) por grupo."""
import json
import os
import sys

import numpy as np
import torch
from scipy.optimize import linear_sum_assignment

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import estilo_capcut as g  # noqa: E402

TOL = 1.2
fav = json.load(open(os.path.join(AQUI, "favoritos_titulos.json"), encoding="utf-8"))
cache = json.load(open(os.path.join(AQUI, "capcut_cache_novo.json")))
med = json.load(open(os.path.join(AQUI, "capcut_medidas.json")))


def seg(t):
    a, b = t.split(":")
    return int(a) * 60 + int(b)


cand = {i: [n for n in cache if abs(med[n]["dur"] - seg(f["dur"])) <= TOL] for i, f in enumerate(fav)}
torch.set_grad_enabled(False)
proc = g.ClapProcessor.from_pretrained("laion/larger_clap_music_and_speech")
model = g.ClapModel.from_pretrained("laion/larger_clap_music_and_speech").eval()
arquivos = sorted({n for c in cand.values() for n in c})
ae = {}
for n in arquivos:
    ws = g.janelas(os.path.join(g.FAIXAS, n), med[n]["dur"])
    a = g.emb(model.get_audio_features(**proc(audios=ws, sampling_rate=g.SR, return_tensors="pt")))
    a = a / a.norm(dim=-1, keepdim=True)
    v = a.mean(0)
    ae[n] = (v / v.norm()).numpy()
te = g.emb(model.get_text_features(**proc(text=[f["som"] for f in fav], return_tensors="pt", padding=True)))
te = (te / te.norm(dim=-1, keepdim=True)).numpy()

# grupos ligados por candidatos em comum
idx = [i for i in cand if cand[i]]
custo = np.full((len(idx), len(arquivos)), 10.0)
for r, i in enumerate(idx):
    for n in cand[i]:
        custo[r, arquivos.index(n)] = -float(te[i] @ ae[n])
rows, cols = linear_sum_assignment(custo)
res = []
for r, c in zip(rows, cols):
    i = idx[r]
    if custo[r, c] >= 10:
        continue
    n = arquivos[c]
    unico = len(cand[i]) == 1
    res.append({**fav[i], "arquivo_cache": n, "dur_arquivo": round(med[n]["dur"], 1), "bpm": med[n]["bpm"],
                "certeza": "duração única" if unico else f"pelo som, entre {len(cand[i])} de mesma duração",
                "sim": round(-float(custo[r, c]), 3)})
sem = [f["titulo"] for i, f in enumerate(fav) if not cand[i]]
nao_atrib = [fav[idx[r]]["titulo"] for r in range(len(idx)) if r not in rows or custo[r, cols[list(rows).index(r)]] >= 10]
json.dump({"casados": res, "sem_arquivo": sem, "nao_atribuidos": nao_atrib}, open(os.path.join(AQUI, "favoritos_casados.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for x in sorted(res, key=lambda x: x["tema"]):
    print(f'{x["tema"]:14s} {x["titulo"][:38]:38s} {x["dur"]} -> {x["arquivo_cache"][:6]} {x["dur_arquivo"]:6.1f}s  {x["certeza"]}  sim={x["sim"]}')
print("sem arquivo no cache:", sem)
print("sem par:", nao_atrib)
