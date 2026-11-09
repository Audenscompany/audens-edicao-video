"""Sobrepõe os grafismos (graficos/renders/graficos.mov, transparente) na base e exporta o vídeo final.

Cada grafismo entra como um recorte do render em fila (graficos/fila.json), deslocado para o tempo
em que entra na base (campo "em"). O áudio da base passa sem mexer.
Uso: python aplicar.py <saida.mp4> [--de 120 --ate 150]   (--de/--ate exporta só um trecho para revisar)
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "renders", "base.mp4")


def arg(nome, padrao=None):
    return float(sys.argv[sys.argv.index(nome) + 1]) if nome in sys.argv else padrao


def main():
    saida = sys.argv[1]
    de, ate = arg("--de", 0.0), arg("--ate")
    fila = json.load(open(os.path.join(HERE, "graficos", "fila.json")))
    if ate is not None:
        fila = [g for g in fila if g["em"] < ate and g["em"] + g["dur"] > de]
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-stats", "-y"]
    if ate is not None:
        cmd += ["-ss", f"{de:.3f}", "-t", f"{ate - de:.3f}"]
    cmd += ["-i", BASE]
    for g in fila:
        cmd += ["-ss", f"{g['fila']:.3f}", "-t", f"{g['dur']:.3f}", "-i", os.path.join(HERE, "graficos", g.get("mov", "renders/graficos.mov"))]
    if fila:
        # cada recorte começa em 0 e é empurrado para o tempo em que entra na base
        cadeia, ant = ["[0:v]setpts=PTS-STARTPTS[v0]"], "v0"
        for k, g in enumerate(fila, 1):
            nxt = f"v{k}"
            cadeia.append(f"[{k}:v]setpts=PTS-STARTPTS+{g['em'] - de:.3f}/TB[g{k}]")
            cadeia.append(f"[{ant}][g{k}]overlay=eof_action=pass:format=auto[{nxt}]")
            ant = nxt
        cadeia.append(f"[{ant}]format=yuv420p[vout]")
        cmd += ["-filter_complex", ";".join(cadeia), "-map", "[vout]"]
    else:
        cmd += ["-map", "0:v"]
    cmd += ["-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-c:a", "copy", "-movflags", "+faststart", saida]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
