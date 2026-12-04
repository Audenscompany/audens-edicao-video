"""Folha de quadros de um render. Uso: python folha.py <render.mp4> <saida.jpg> t1 t2 ..."""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw
src, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
W, H, cols = 216, 384, 10
rows = (len(ts) + cols - 1) // cols
s = Image.new('RGB', (cols * W, rows * (H + 16)), 'white'); d = ImageDraw.Draw(s)
tmp = os.path.join(tempfile.gettempdir(), '_f.jpg')
for i, t in enumerate(ts):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', '-vf', f'scale={W}:{H}', '-pix_fmt', 'yuvj420p', tmp])
    x = (i % cols) * W; y = (i // cols) * (H + 16); s.paste(Image.open(tmp), (x, y)); d.text((x + 3, y + H + 2), f'{t}', fill='black')
s.save(out, quality=88)
