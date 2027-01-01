"""Folha de quadros dos snapshots mais recentes. Uso: python folha.py <saida.jpg>"""
import glob, os, sys
from PIL import Image
d = max(glob.glob('.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)
fs = sorted(glob.glob(d + 'frame-*.png')); c = 7
W = Image.new('RGB', (c * 290, -(-len(fs) // c) * 515), 'white')
for k, f in enumerate(fs):
    W.paste(Image.open(f).convert('RGB').resize((286, 508), Image.LANCZOS), ((k % c) * 290, (k // c) * 515))
W.save(sys.argv[1], quality=90)
