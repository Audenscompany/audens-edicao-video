"""Mede a tremida de um vídeo: movimento global quadro a quadro (fluxo de fase em meia resolução) e quanto dele é
"tremor" (diferença para a média móvel de 0,5 s, que é o movimento intencional). Uso: python comum/medir_tremida.py video.mp4 [cortes em s]"""
import sys

import cv2
import numpy as np

c = cv2.VideoCapture(sys.argv[1])
fps = c.get(cv2.CAP_PROP_FPS)
prev, mv = None, []
while True:
    ok, f = c.read()
    if not ok:
        break
    g = np.float32(cv2.cvtColor(cv2.resize(f, (270, 480)), cv2.COLOR_BGR2GRAY))
    if prev is not None:
        (dx, dy), _ = cv2.phaseCorrelate(prev, g)
        mv.append((dx * 4, dy * 4))  # em px de 1080x1920
    prev = g
mv = np.array(mv)
k = int(fps * 0.5) | 1
cortes = [0.0] + [float(x) for x in sys.argv[2:]] + [len(mv) / fps]
for a, b in zip(cortes, cortes[1:]):
    seg = mv[int(round(a * fps)) + 1:int(round(b * fps)) - 1]  # sem o quadro do corte
    traj = np.cumsum(seg, axis=0)
    suave = np.stack([np.convolve(np.pad(traj[:, i], k // 2, mode="edge"), np.ones(k) / k, "valid") for i in range(2)], 1)
    tremor = np.linalg.norm(traj - suave, axis=1)
    print(f"{a:5.2f}-{b:5.2f}s  tremor médio {tremor.mean():5.1f} px  pico {tremor.max():5.1f} px")
