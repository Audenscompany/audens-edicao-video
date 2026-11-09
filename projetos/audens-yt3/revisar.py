"""Folha de revisão: cada grafismo, já completo, por cima do quadro da base em que ele aparece.

Saída: frames/revisao_graficos.jpg (3 por linha, com id e tempo na base).
Uso: python revisar.py [g05 g09 ...]
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "renders", "base.mp4")
TMP = os.path.join(HERE, "frames", "rev")


def main():
    gs = {g["id"]: g for g in json.load(open(os.path.join(HERE, "graficos.json"), encoding="utf-8"))}
    fila = json.load(open(os.path.join(HERE, "graficos", "fila.json")))
    if sys.argv[1:]:
        fila = [f for f in fila if f["id"] in sys.argv[1:]]
    os.makedirs(TMP, exist_ok=True)
    quadros = []
    for f in fila:
        g = gs[f["id"]]
        marcas = g.get("marcas", []) + ([g["marca_total"]] if "marca_total" in g else [])
        dt = min(max(marcas, default=1.6) + 1.0, g["dur"] - 0.5)
        out = os.path.join(TMP, f"{f['id']}.jpg")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{f['em'] + dt:.3f}", "-i", BASE,
                        "-ss", f"{f['fila'] + dt:.3f}", "-i", os.path.join(HERE, "graficos", f.get("mov", "renders/graficos.mov")), "-filter_complex",
                        f"[0:v]setpts=PTS-STARTPTS[b];[1:v]setpts=PTS-STARTPTS[g];[b][g]overlay=format=auto,scale=640:-2,drawtext=text='{f['id']} {f['em'] + dt:.0f}s':"
                        "x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6",
                        "-frames:v", "1", out], check=True)
        quadros.append(out)
    while len(quadros) % 3:
        quadros.append(quadros[-1])
    args = sum([["-i", q] for q in quadros], [])
    n = len(quadros)
    linhas = "".join(f"[{i}][{i + 1}][{i + 2}]hstack=3[l{i // 3}];" for i in range(0, n, 3))
    pilha = "".join(f"[l{k}]" for k in range(n // 3)) + (f"vstack={n // 3}" if n > 3 else "copy")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *args, "-filter_complex", linhas + pilha,
                    os.path.join(HERE, "frames", "revisao_graficos.jpg")], check=True)
    print(os.path.join(HERE, "frames", "revisao_graficos.jpg"))


if __name__ == "__main__":
    main()
