"""Classifica o estilo musical das faixas do CapCut com o CLAP de música (laion/larger_clap_music_and_speech), sem texto do título.
Embedding de áudio = média de 3 janelas de 10 s (25 %, 50 % e 75 % da faixa) comparada com uma frase por estilo.
Roda no ambiente C:/Users/pes1m/.venvs/musica-genero (torch CPU + transformers 4.x). O checkpoint
laion/larger_clap_music está quebrado (textos saem iguais); use o larger_clap_music_and_speech.
Antes: python medir_capcut.py (BPM). Uso: <venv>/python -I estilo_capcut.py  -> capcut_generos.json (retoma de onde parou).
Precisão: nas 21 favoritas com título conhecido acertou ~6 (piseiro 3 de 5; pizza e hambúrguer quase nunca). Serve para
separar grosso modo; tema (pizzaria, hamburgueria) só pelo título."""
import json
import os
import subprocess
import sys

import numpy as np
import torch
from transformers import ClapModel, ClapProcessor

AQUI = os.path.dirname(os.path.abspath(__file__))
FAIXAS = r"C:\Users\pes1m\Desktop\edit-v2\elementos_do_projeto\musicas\faixas"
MEDIDAS = json.load(open(os.path.join(AQUI, "capcut_medidas.json")))
SAIDA = os.path.join(AQUI, "capcut_generos.json")
SR = 48000

ESTILOS = {
    "funk": "brazilian funk carioca baile funk beat with heavy bass",
    "pop": "upbeat modern pop song",
    "eletronica": "electronic dance music, house, edm with synths",
    "hip hop e trap": "hip hop trap beat with 808 bass and hi-hats",
    "lo-fi": "lofi chill hop beat, relaxed and dusty",
    "rock": "rock music with distorted electric guitars and drums",
    "acustico": "acoustic guitar folk song, unplugged",
    "sertanejo": "brazilian sertanejo country music with accordion and acoustic guitar",
    "latino e reggaeton": "reggaeton latin dance music with dembow rhythm",
    "jazz e soul": "jazz and soul groove with saxophone and keys",
    "cinematografico": "cinematic orchestral epic trailer music",
    "calmo e piano": "calm ambient piano music, soft and emotional",
    "alegre (ukulele e assobio)": "happy cheerful commercial music with ukulele, claps and whistling",
    "forro piseiro": "brazilian piseiro forro dance music with electronic keyboard and accordion",
    "italiana (pizzaria)": "italian tarantella restaurant music with accordion and mandolin",
}


def emb(o):
    """transformers 5 devolve um objeto com pooler_output (já projetado); o 4 devolvia o tensor."""
    return o.pooler_output if hasattr(o, "pooler_output") else o


def janelas(path, dur):
    out = []
    for f in (0.25, 0.5, 0.75):
        ss = max(0.0, min(dur * f - 5, dur - 10))
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss:.2f}", "-t", "10", "-i", path,
                            "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
        x = np.frombuffer(r, np.float32)
        if len(x) > SR:
            out.append(x)
    return out


def main(n=None):
    torch.set_num_threads(os.cpu_count() or 4)
    proc = ClapProcessor.from_pretrained("laion/larger_clap_music_and_speech")
    model = ClapModel.from_pretrained("laion/larger_clap_music_and_speech").eval()
    nomes = list(ESTILOS)
    with torch.no_grad():
        t = proc(text=list(ESTILOS.values()), return_tensors="pt", padding=True)
        te = emb(model.get_text_features(**t))
        te = te / te.norm(dim=-1, keepdim=True)
    res = json.load(open(SAIDA)) if os.path.exists(SAIDA) else {}
    alvo = [k for k, v in sorted(MEDIDAS.items()) if v.get("bpm")]
    if n:
        alvo = alvo[::max(1, len(alvo) // n)][:n]
    for i, nome in enumerate(alvo):
        if nome in res:
            continue
        ws = janelas(os.path.join(FAIXAS, nome), MEDIDAS[nome]["dur"])
        if not ws:
            res[nome] = {"estilo": None}
            continue
        with torch.no_grad():
            a = proc(audios=ws, sampling_rate=SR, return_tensors="pt")
            ae = emb(model.get_audio_features(**a))
            ae = ae / ae.norm(dim=-1, keepdim=True)
            sim = (ae.mean(0, keepdim=True) / ae.mean(0).norm()) @ te.T
        p = torch.softmax(sim[0] * 100, -1).numpy()
        o = np.argsort(-p)
        res[nome] = {"estilo": nomes[o[0]], "conf": round(float(p[o[0]]), 3), "segundo": nomes[o[1]],
                     "conf2": round(float(p[o[1]]), 3)}
        if i % 20 == 0:
            json.dump(res, open(SAIDA, "w"), indent=1)
            print(i, len(alvo), nome, res[nome], flush=True)
    json.dump(res, open(SAIDA, "w"), indent=1)
    print("feito", len(res))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
