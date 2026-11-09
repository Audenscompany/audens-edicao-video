"""Monta a base de vídeo do story Black Week (v2, narração guia local) (1080x1920, 30 fps) a partir do VIDEO 1.mp4.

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
    (97.40, 1.0, "out"),   # gancho: burger pronto na tábua com o logo ("Se você é de Goiânia")
    (20.35, 1.0, None),    # "a Turco vai fazer Black Week": queijo sobre a carne
    (74.90, 1.0, None),    # "todos os hambúrgueres": carne com queijo indo pro burger
    (88.40, 1.0, None),    # "30% de desconto": bacon no burger (topo livre pro 30%)
    (85.40, 1.0, None),    # "Todos, inclusive esse aqui": queijo caindo no burger
    (35.40, 1.0, "in"),    # "abacaxi grelhado"
    (46.40, 1.0, None),    # "passado no mel"
    (40.40, 1.0, None),    # "queijo tostado na chapa"
    (31.00, 1.0, None),    # "bacon"
    (27.90, 1.0, None),    # "carne com queijo derretido"
    (65.20, 1.0, None),    # "pão selado na manteiga"
    (93.00, 1.0, None),    # "fala sério"
    (70.60, 0.7, None),    # "28, 29 e 30 de outubro": abacaxi pingando mel
    (98.90, 0.5, "in"),    # encerramento: pão fechando em câmera lenta + burger pronto parado
]
# tempo de cada corte na linha do tempo final e a transição usada nele
CUTS = [
    (2.36, "hblur", 0.30),
    (3.32, None, 0),
    (4.70, "fadewhite", 0.24),
    (5.94, None, 0),
    (7.20, "zoomin", 0.36),
    (8.24, None, 0),
    (9.00, None, 0),
    (10.60, None, 0),
    (11.10, None, 0),
    (12.32, None, 0),
    (13.50, None, 0),
    (14.20, "hblur", 0.30),
    (16.96, "zoomin", 0.40),
]
END = 22.20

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
    out = os.path.join(OUT_DIR, f"v2_shot_{i:02d}.mp4")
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
    out = os.path.join(OUT_DIR, "base_v2.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs,
                    "-filter_complex", ";".join(graph), "-map", acc, "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", out], check=True)
    print(f"base_v2.mp4 pronta: {acc_len:.3f}s (esperado {END}s)")


if __name__ == "__main__":
    main()
