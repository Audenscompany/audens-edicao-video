"""Troca só a frase do preço na narração aprovada da concorrência, sem mexer no resto da voz.

Pega "E o tradicional sai a ... reais." de um take novo (mesma voz, mesmo speed) e cola no take aprovado,
cortando no ponto mais silencioso entre as frases, com o volume igualado e cruzamento de 15 ms nas duas pontas.
Uso: python emendar_preco.py vozes/conc_t22 vozes/conc_t3X vozes/saida.wav
"""
import json
import subprocess
import sys

import numpy as np

SR = 48000


def rd(p):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768


def limpa(w):
    return w.lower().strip(".,!?:;")


def frase(ws):
    """Índices da primeira palavra da frase do preço ("E" antes de "o tradicional") e da palavra seguinte a ela."""
    for i in range(len(ws) - 2):
        if limpa(ws[i]["w"]) == "e" and limpa(ws[i + 1]["w"]) == "o" and limpa(ws[i + 2]["w"]) == "tradicional":
            j = next(k for k in range(i, len(ws)) if limpa(ws[k]["w"]) == "doguito")
            return i, j
    raise SystemExit("frase do preço não achada")


def vale(a, t0, t1):
    """Instante mais silencioso entre t0 e t1 (janelas de 10 ms)."""
    w = int(0.01 * SR)
    i0, i1 = int(t0 * SR), int(t1 * SR)
    seg = a[i0:i1]
    n = max(len(seg) // w, 1)
    e = (seg[:n * w].reshape(n, w) ** 2).mean(1)
    return (i0 + int(np.argmin(e)) * w + w // 2) / SR


def pontos(a, ws):
    i, j = frase(ws)
    ini = vale(a, ws[i - 1]["e"] - 0.08, ws[i]["s"] + 0.03)
    fim = vale(a, ws[j - 1]["e"] - 0.05, ws[j]["s"] + 0.03)
    return ini, fim


def main(base, novo, saida):
    a, b = rd(base + ".wav"), rd(novo + ".wav")
    wa = json.load(open(base + ".json", encoding="utf-8"))
    wb = json.load(open(novo + ".json", encoding="utf-8"))
    a0, a1 = pontos(a, wa)
    b0, b1 = pontos(b, wb)
    velha, nova = a[int(a0 * SR):int(a1 * SR)], b[int(b0 * SR):int(b1 * SR)].copy()
    ganho = np.sqrt((velha ** 2).mean()) / (np.sqrt((nova ** 2).mean()) + 1e-9)
    nova *= ganho
    x = int(0.015 * SR)
    ramp = np.linspace(0, 1, x)
    antes, depois = a[:int(a0 * SR)].copy(), a[int(a1 * SR):].copy()
    nova[:x] = nova[:x] * ramp + antes[-x:] * (1 - ramp)
    antes = antes[:-x]
    depois[:x] = depois[:x] * ramp + nova[-x:] * (1 - ramp)
    nova = nova[:-x]
    out = np.concatenate([antes, nova, depois])
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", saida],
                   input=(np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
    print(f"aprovado {a0:.3f}-{a1:.3f}s ({a1 - a0:.2f}s) trocado pelo novo {b0:.3f}-{b1:.3f}s ({b1 - b0:.2f}s), ganho {20 * np.log10(ganho):+.1f} dB, total {len(out) / SR:.2f}s")


if __name__ == "__main__":
    main(*sys.argv[1:4])
