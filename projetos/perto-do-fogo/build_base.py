"""Monta a base de vídeo do anúncio Perto do Fogo (1080x1920, 30 fps) a partir de assets/footage/master.mp4.

Cada plano é cortado do master (já em 1080x1920 e com cor) e encaixado na fala da narração.
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END as TEMPO_END, warp, word

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "footage", "master.mp4")
OUT_DIR = os.path.join(HERE, "assets", "footage")
FPS = 30

# (início no master, velocidade) — um item por plano, na ordem do vídeo
SHOTS = [
    (19.90, 1.0),   # gancho: burger pronto
    (0.00, 0.75),   # "presta atenção nesse lugar": fogo e placa (o master tem flash branco em 1,60 a 1,67 s)
    (0.55, 0.58),   # "É a Perto do Fogo": placa com o fogo
    (4.40, 1.0),    # "ali nas Oficinas": carnes na grelha
    (6.30, 1.0),    # "posto Tio Mucufa": pão na grelha
    (2.00, 1.0),    # "feito direto no fogo, na brasa": labareda em 9,3 s
    (8.40, 1.0),    # "Olha esse": molho no pão
    (12.00, 1.0),   # "duas carnes": primeira carne
    (15.00, 1.0),   # "cheddar derretendo": segunda carne
    (16.20, 1.0),   # "bacon crocante"
    (18.40, 1.0),   # "Fala sério": tampa do pão
    (20.00, 0.5),   # CTA: burger pronto em câmera lenta, segura o último quadro
]
# (tempo do corte na linha do tempo, transição ou None, duração da transição)
# cortes desenhados sobre a primeira narração; warp() leva para a narração atual (a edição segue a voz)
ORIGINAL_CUTS = [
    (1.50, "hblur", 0.24),
    (3.30, "hblur", 0.24),
    (4.90, None, 0),
    (6.50, None, 0),
    (7.80, "hblur", 0.24),
    (10.10, None, 0),
    (11.00, None, 0),
    (11.95, None, 0),
    (12.80, None, 0),
    (13.70, None, 0),
    (15.00, "zoomin", 0.30),
]
CUTS = [(round(warp(c), 3), kind, dur) for c, kind, dur in ORIGINAL_CUTS]
END = round(TEMPO_END, 3)
# a labareda do master (3,5 s) cai em "fogo" da frase "direto no fogo"
_fogo = word("fogo", word("hambúrguer") - 0.30)
SHOTS[5] = (max(3.50 - (_fogo - CUTS[4][0]), 1.75), 1.0)


def window(i):
    start = 0.0 if i == 0 else CUTS[i - 1][0] - CUTS[i - 1][2] / 2
    end = END if i == len(SHOTS) - 1 else CUTS[i][0] + CUTS[i][2] / 2
    return start, end


def render_shot(i):
    src_start, speed = SHOTS[i]
    t0, t1 = window(i)
    lead = 0.0 if i == 0 else CUTS[i - 1][2] / 2
    frames = round((t1 - t0) * FPS)
    vf = [f"setpts=(PTS-STARTPTS)/{speed}", f"fps={FPS}"]
    if i == len(SHOTS) - 1:
        vf.append("tpad=stop_mode=clone:stop_duration=4")
    vf.append("format=yuv420p")
    out = os.path.join(OUT_DIR, f"shot_{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{src_start - lead * speed:.3f}",
                    "-i", SRC, "-an", "-vf", ",".join(vf), "-frames:v", str(frames), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "14", out], check=True)
    return out, frames / FPS


def main():
    shots = [render_shot(i) for i in range(len(SHOTS))]
    inputs, graph = [], []
    for path, _ in shots:
        inputs += ["-i", path]
    for i in range(len(shots)):
        graph.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS,fps={FPS}[v{i}]")
    acc, acc_len = "[v0]", shots[0][1]
    for i, (_, kind, dur) in enumerate(CUTS, start=1):
        label = f"[x{i}]"
        if kind:
            graph.append(f"{acc}[v{i}]xfade=transition={kind}:duration={dur}:offset={acc_len - dur:.4f}{label}")
            acc_len += shots[i][1] - dur
        else:
            graph.append(f"{acc}[v{i}]concat=n=2:v=1:a=0,settb=AVTB,fps={FPS}{label}")
            acc_len += shots[i][1]
        acc = label
    out = os.path.join(OUT_DIR, "base.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(graph),
                    "-map", acc, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
    print(f"base.mp4 pronta: {acc_len:.3f}s (esperado {END}s)")


if __name__ == "__main__":
    main()
