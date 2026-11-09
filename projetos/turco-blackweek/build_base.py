"""Monta a base de vídeo do story Black Week (1080x1920, 30 fps) a partir do VIDEO 1.mp4.

Cada plano é cortado do bruto, recebe cor e (quando indicado) zoom, e os planos são
unidos com xfade nos tempos definidos em CUTS. Uso: python build_base.py
"""
import os
import subprocess

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "materiais_brutos", "VIDEO 1.mp4"))
OUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "footage")
FPS = 30

# (inicio no bruto, velocidade, zoom "in"/"out"/None) — um item por plano
SHOTS = [
    (97.40, 1.0, "out"),   # gancho: burger pronto na tábua com o logo
    (20.35, 1.0, None),    # "28": queijo sobre a carne
    (27.90, 1.0, None),    # "29": carne com queijo derretido
    (31.00, 1.0, None),    # "30": bacon chiando
    (35.40, 1.0, "in"),    # abacaxi caramelizado
    (51.80, 1.0, None),    # mel escorrendo (entra o 30%)
    (73.90, 1.0, None),    # montagem: abacaxi na alface
    (75.30, 1.0, None),    # carne com queijo
    (85.40, 1.0, None),    # queijo coalho
    (88.60, 1.0, None),    # bacon
    (93.00, 1.0, None),    # maionese
    (98.90, 0.5, "in"),    # encerramento: pão fechando em câmera lenta + burger pronto parado
]
# tempo de cada corte na linha do tempo final e a transição usada nele
CUTS = [
    (2.64, "hblur", 0.30),
    (3.30, None, 0),
    (3.94, None, 0),
    (4.72, "zoomin", 0.36),
    (6.10, "fadewhite", 0.24),
    (8.20, None, 0),
    (8.80, None, 0),
    (9.25, None, 0),
    (9.75, None, 0),
    (10.30, "hblur", 0.30),
    (12.00, "zoomin", 0.40),
]
END = 16.50

# correção de cor: contraste um pouco mais forte e leve aquecimento (look noturno da Black Week)
GRADE = ("curves=all='0/0 0.12/0.09 0.5/0.5 0.88/0.92 1/1',"
         "colorbalance=rs=-0.02:bs=0.03:rm=0.03:bm=-0.02,"
         "eq=saturation=1.04,vignette=angle=0.45")


def shot_window(i):
    """Intervalo [ini, fim] que o plano i ocupa na linha do tempo, incluindo as sobras das transições."""
    start = 0.0 if i == 0 else CUTS[i - 1][0] - CUTS[i - 1][2] / 2
    end = END if i == len(SHOTS) - 1 else CUTS[i][0] + CUTS[i][2] / 2
    return start, end


def render_shot(i):
    src_start, speed, zoom = SHOTS[i]
    t0, t1 = shot_window(i)
    # o quadro do bruto que deve aparecer no corte de entrada é src_start
    lead = 0.0 if i == 0 else CUTS[i - 1][2] / 2
    ss = src_start - lead * speed
    frames = round((t1 - t0) * FPS)
    vf = [f"setpts=(PTS-STARTPTS)/{speed}", f"fps={FPS}",
          "scale=1080:1920:flags=lanczos", "unsharp=5:5:0.55"]
    if i == len(SHOTS) - 1:
        # o bruto acaba antes do encerramento: segura o último quadro (burger limpo)
        vf.append("tpad=stop_mode=clone:stop_duration=4")
    if zoom:
        n = max(frames - 1, 1)
        z = f"1.10-0.10*on/{n}" if zoom == "out" else f"1.0+0.07*on/{n}"
        vf.append(f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS}")
    vf += [GRADE, "format=yuv420p"]
    out = os.path.join(OUT_DIR, f"shot_{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{ss:.3f}", "-i", SRC, "-an",
                    "-vf", ",".join(vf), "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "14", out], check=True)
    return out, frames / FPS


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shots = [render_shot(i) for i in range(len(SHOTS))]
    inputs, graph = [], []
    for path, _ in shots:
        inputs += ["-i", path]
    for i in range(len(shots)):
        graph.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS,fps={FPS}[v{i}]")
    acc, acc_len = "[v0]", shots[0][1]
    for i, (cut, kind, dur) in enumerate(CUTS, start=1):
        nxt = f"[v{i}]"
        label = f"[x{i}]"
        if kind:
            offset = acc_len - dur
            graph.append(f"{acc}{nxt}xfade=transition={kind}:duration={dur}:offset={offset:.4f}{label}")
            acc_len = acc_len + shots[i][1] - dur
        else:
            graph.append(f"{acc}{nxt}concat=n=2:v=1:a=0,settb=AVTB,fps={FPS}{label}")
            acc_len += shots[i][1]
        acc = label
    out = os.path.join(OUT_DIR, "base.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs,
                    "-filter_complex", ";".join(graph), "-map", acc, "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", out], check=True)
    print(f"base.mp4 pronta: {acc_len:.3f}s (esperado {END}s)")


if __name__ == "__main__":
    main()
