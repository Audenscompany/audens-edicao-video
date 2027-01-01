import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from pecas import *
limpar()
mundo((0.012, 0.012, 0.013))
p, c, z = hamburguer()
p.rotation_euler.z = 0.4
chao((0.01, 0.01, 0.011), 0.35)
area("key", (-3.5, -4, 5), (0, 0, .8), 3, 420, (1, .95, .88))
area("rim", (3.5, 3.5, 3.2), (0, 0, .9), 2, 520, (1, .97, .93))
area("fill", (4, -4, 1.4), (0, 0, .7), 3, 90)
camera((0, -9.5, 1.9), (0, 0, .85), 78)
configurar(sys.argv[-1], amostras=48, escala=60, borrao=False)
bpy.ops.render.render(write_still=True)
