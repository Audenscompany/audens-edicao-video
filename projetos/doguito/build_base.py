"""Monta a base de vídeo do anúncio Doguito (1080x1920, 30 fps) a partir dos takes 4K em assets/footage.

Cada plano começa na palavra que ele ilustra (a edição segue a voz). Os takes são 60 fps:
velocidade 0.5 vira câmera lenta limpa em 30 fps.
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.08  # o corte chega um pouco antes da palavra

# (take, início no take, velocidade, instante do corte na linha do tempo, transição, duração da transição)
_ESPECIAIS = start("ainda") - LEAD
_BATATA = start("muita") - LEAD
SHOTS = [
    ("IMG_9266", 0.00, 0.50, 0.0, None, 0),                                   # gancho: molho caindo no dog montado
    ("IMG_9259", 0.40, 1.50, start("é", 2.2) - LEAD, "hblur", 0.22),         # "É da Doguito, lá no Taboão": salsicha no pão
    ("IMG_9352", 0.20, 1.30, start("aqui") - LEAD, None, 0),                 # "duas salsichas" lado a lado
    ("IMG_9261", 0.20, 1.40, start("maionese") - LEAD, None, 0),             # maionese
    ("IMG_9262", 0.30, 1.80, start("vinagrete") - LEAD, None, 0),            # vinagrete de tomate e cebola roxa
    ("IMG_9263", 0.40, 1.00, start("milho") - LEAD, None, 0),                # milho
    ("IMG_9264", 0.60, 1.20, start("ervilha") - LEAD, None, 0),              # ervilha
    ("IMG_9265", 0.30, 0.80, _BATATA, None, 0),                              # batata palha caindo
    # especiais: o mesmo take continua (sem corte visível), o cartão do cardápio entra por cima
    ("IMG_9265", 0.30 + (_ESPECIAIS - _BATATA) * 0.80, 0.80, _ESPECIAIS, None, 0),
    ("IMG_9267", 0.00, 0.45, start("abre") - LEAD, "hblur", 0.22),           # ketchup fecha o dog: "Abre todo dia" e CTA
]
CUTS = [(round(s[3], 3), s[4], s[5]) for s in SHOTS[1:]]


def window(i):
    t0 = 0.0 if i == 0 else CUTS[i - 1][0] - CUTS[i - 1][2] / 2
    t1 = END if i == len(SHOTS) - 1 else CUTS[i][0] + CUTS[i][2] / 2
    return t0, t1


def render_shot(i):
    take, src_start, speed = SHOTS[i][:3]
    t0, t1 = window(i)
    frames = round((t1 - t0) * FPS)
    vf = [f"setpts=(PTS-STARTPTS)/{speed}", f"fps={FPS}", "tpad=stop_mode=clone:stop_duration=6", "format=yuv420p"]
    out = os.path.join(FOOT, f"shot_{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{src_start:.3f}",
                    "-i", os.path.join(FOOT, take + ".mp4"), "-an", "-vf", ",".join(vf), "-frames:v", str(frames),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", out], check=True)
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
    out = os.path.join(FOOT, "base.mp4")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(graph),
                    "-map", acc, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
    print(f"base.mp4 pronta: {acc_len:.3f}s (esperado {END}s)")
    print("cortes:", [c[0] for c in CUTS])


if __name__ == "__main__":
    main()
