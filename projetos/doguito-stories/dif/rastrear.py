"""Rastreia os alvos do raio-x no plano do corte: acha cada ingrediente quadro a quadro para o ponto ficar preso nele.
Grava dif/raio_trilhas.json: {rotulo: [[t, x, y], ...]} em pixels de 1080x1920. Uso: python rastrear.py t_ini t_fim"""
import json, os, subprocess, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(AQUI, 'assets', 'footage', 'base.mp4')
t0, t1 = float(sys.argv[1]), float(sys.argv[2])
TREF = round(t0 + 1.56, 2)  # o mesmo quadro do take onde os alvos foram marcados
ALVOS = {"2 SALSICHAS": (680, 1260), "VINAGRETE": (440, 1040), "MILHO": (370, 920), "ERVILHA": (610, 820), "BATATA PALHA": (720, 700)}
S, W, PASSO, R = 2, 540, 0.1, 30   # escala, largura, passo, raio de busca (a escala 1/2)
def quadro(t):
    b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t:.3f}', '-i', BASE, '-frames:v', '1', '-vf', 'scale=540:960,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(960, 540).astype(np.float32)
ts_f = np.arange(TREF, t1 + .001, PASSO); ts_b = np.arange(TREF, t0 - .001, -PASSO)
Q = {round(float(t), 2): quadro(t) for t in sorted(set(np.round(np.concatenate([ts_f, ts_b]), 2)))}
def segue(f0, f1, x, y, h=36):
    x, y = int(round(x)), int(round(y))
    x = min(max(x, h + R + 1), 540 - h - R - 2); y = min(max(y, h + R + 1), 960 - h - R - 2)
    p = f0[y - h:y + h, x - h:x + h]; p = (p - p.mean()) / (p.std() + 1e-6)
    best, bx, by = -9, 0, 0
    for dy in range(-R, R + 1, 1):
        for dx in range(-R, R + 1, 1):
            c = f1[y + dy - h:y + dy + h, x + dx - h:x + dx + h]
            v = float(((c - c.mean()) / (c.std() + 1e-6) * p).mean())
            if v > best: best, bx, by = v, dx, dy
    return bx, by, best
tr = {}
for nome, (x, y) in ALVOS.items():
    pts = {TREF: (x / S, y / S)}
    for seq in (ts_f, ts_b):
        cx, cy = x / S, y / S
        for a, b in zip(seq, seq[1:]):
            a, b = round(float(a), 2), round(float(b), 2)
            dx, dy, _ = segue(Q[a], Q[b], cx, cy)
            cx += dx; cy += dy; pts[b] = (cx, cy)
    tr[nome] = [[t, round(pts[t][0] * S), round(pts[t][1] * S)] for t in sorted(pts)]
    print(nome, tr[nome][0], tr[nome][len(tr[nome]) // 2], tr[nome][-1])
json.dump(tr, open(os.path.join(AQUI, 'raio_trilhas.json'), 'w', encoding='utf-8'), ensure_ascii=False)
