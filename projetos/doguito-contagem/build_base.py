"""Monta a base do anúncio Doguito, versão contagem (1080x1920, 30 fps), a partir dos takes 4K em assets/footage.

Um corte seco por item contado, na palavra do item (a edição segue a voz). Os takes são 60 fps:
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
_ITEM = start("pão") - LEAD
SHOTS = [
    ("IMG_9265", 0.30, 0.45, 0.0, None, 0),                                   # gancho: batata palha caindo bem lenta
    ("IMG_9259", 0.00, 1.40, _ITEM, "hblur", 0.20),                           # 1 pão
    ("IMG_9352", 0.20, 1.30, start("duas") - LEAD, None, 0),                 # 2 duas salsichas
    ("IMG_9261", 0.20, 1.40, start("maionese") - LEAD, None, 0),             # 3 maionese
    ("IMG_9262", 0.40, 1.80, start("vinagrete") - LEAD, None, 0),            # 4 vinagrete
    ("IMG_9263", 0.40, 1.00, start("milho") - LEAD, None, 0),                # 5 milho
    ("IMG_9264", 0.60, 1.20, start("ervilha") - LEAD, None, 0),              # 6 ervilha
    ("IMG_9265", 0.50, 1.20, start("batata") - LEAD, None, 0),               # 7 batata palha
    ("IMG_9267", 0.00, 1.00, start("ketchup") - LEAD, None, 0),              # 8 ketchup
    ("IMG_9266", 0.00, 0.45, start("oito") - LEAD, None, 0),                 # "Oito!": molho no dog pronto, bem lento
    # o take do ketchup tem só 1,2 s: a marca usa o fim da batata palha (dog pronto, mão saindo)
    # e o ketchup lento fica só para o CTA, para não congelar o quadro
    ("IMG_9265", 2.40, 0.70, start("doguito", start("oito")) - LEAD, "hblur", 0.22),  # marca: Doguito, Taboão, abre todo dia
    ("IMG_9267", 0.00, 0.35, start("clica") - LEAD, None, 0),                # CTA: ketchup em câmera lenta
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
