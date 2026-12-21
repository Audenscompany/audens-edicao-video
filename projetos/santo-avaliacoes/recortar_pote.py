"""Recorta o pote de maionese da foto F39 (bandeja do combo). O pão cobre a borda de cima: esse pedaço é completado
com o lado oposto do próprio pote (girado 180°), com emenda suave."""
from PIL import Image, ImageDraw
import numpy as np
im = Image.open('../santo-atibaia/takes/F39.jpg').convert('RGB')
cx, cy, r, R = 589, 1405, 131, 180
n = 2 * R * 3
c = im.crop((cx - R, cy - R, cx + R, cy + R)).resize((n, n), Image.LANCZOS).rotate(-45, resample=Image.BICUBIC)
a = np.array(c).astype(float); b = a[::-1, ::-1]
topo = n // 2 - r * 3
w = np.clip((np.arange(n) - (topo + 205)) / 70, 0, 1)[:, None, None]      # 0 = usa o lado oposto
o = Image.fromarray((a * w + b * (1 - w)).astype(np.uint8))
m = Image.new('L', (n * 2, n * 2), 0); q = r * 3 * 2 - 6
ImageDraw.Draw(m).ellipse((n - q, n - q, n + q, n + q), fill=255)
o.putalpha(m.resize((n, n), Image.LANCZOS)); k = r * 3 + 6; h = n // 2
o = o.crop((h - k, h - k, h + k, h + k)).resize((520, 520), Image.LANCZOS); o.save('assets/img/pote.png')
