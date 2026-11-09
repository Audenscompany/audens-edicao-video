"""Folha de contato: uma linha por take, 7 quadros distribuídos. Uso: python folha.py saida.jpg take1 take2 ..."""
import subprocess, sys, io, os
from PIL import Image, ImageDraw
out, names = sys.argv[1], sys.argv[2:]
W, H, N = 150, 267, 7
sheet = Image.new('RGB', (W * N + 90, (H + 2) * len(names)), (17, 17, 17))
d = ImageDraw.Draw(sheet)
for r, n in enumerate(names):
    p = f'takes/{n}.mp4' if not os.path.exists(n) else n
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
    d.text((4, r * (H + 2) + 6), f'{os.path.basename(n)[-8:]}\n{dur:.1f}s', fill=(255, 255, 0))
    for i in range(N):
        t = dur * (i + .5) / N
        b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t:.2f}', '-i', p, '-frames:v', '1', '-vf', f'scale={W}:{H}', '-f', 'image2pipe', '-c:v', 'mjpeg', '-'], capture_output=True).stdout
        if b:
            sheet.paste(Image.open(io.BytesIO(b)), (90 + i * W, r * (H + 2)))
            d.text((92 + i * W, r * (H + 2) + 2), f'{t:.1f}', fill=(255, 255, 255))
sheet.save(out, quality=82)
print(sheet.size)
