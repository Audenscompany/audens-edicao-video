"""Folha de marcação do enquadramento: para cada plano, 3 quadros (começo, meio, fim do trecho usado) com grade 10x10
e as frações escritas nas bordas, para marcar o centro do lanche (cx, cy em 0-1) que vai no quadro= do build.
Uso: python grade.py saida.jpg take:ini:dur [take:ini:dur ...]   (take = nome em takes/, sem .mp4)
"""
import io
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

TAKES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "takes")
W, H = 216, 384
f = ImageFont.truetype("arial.ttf", 15)
fb = ImageFont.truetype("arialbd.ttf", 18)
linhas = []
for arg in sys.argv[2:]:
    take, ini, dur = arg.split(":")
    ini, dur = float(ini), float(dur)
    row = Image.new("RGB", (W * 3 + 120, H + 24), "white")
    d = ImageDraw.Draw(row)
    d.text((4, 4), take, fill="black", font=fb)
    for k, frac in enumerate((0.0, 0.5, 1.0)):
        t = ini + max(min(frac * dur, dur - 0.05), 0)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", os.path.join(TAKES, take + ".mp4"), "-frames:v", "1",
                              "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "mjpeg", "-"], capture_output=True).stdout
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        g = ImageDraw.Draw(im)
        for i in range(1, 10):
            cor = (255, 255, 0) if i == 5 else (255, 255, 255)
            g.line([(i * W / 10, 0), (i * W / 10, H)], fill=cor, width=1)
            g.line([(0, i * H / 10), (W, i * H / 10)], fill=cor, width=1)
        for i in range(0, 10, 2):
            g.text((i * W / 10 + 2, 2), f".{i}", fill=(255, 60, 60), font=f)
            g.text((2, i * H / 10 + 2), f".{i}", fill=(255, 60, 60), font=f)
        row.paste(im, (120 + k * W, 24))
        d.text((120 + k * W + 4, 4), f"{int(frac * 100)}%  t={t:.1f}", fill="black", font=f)
    linhas.append(row)
out = Image.new("RGB", (linhas[0].width, sum(r.height for r in linhas)), "white")
y = 0
for r in linhas:
    out.paste(r, (0, y))
    y += r.height
out.save(sys.argv[1], quality=85)
