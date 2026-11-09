"""Monta a base do anúncio Burger House (1080x1920, 30 fps) a partir dos 3 vídeos tratados em assets/footage.

Cada plano começa na palavra que ele ilustra (a edição segue a voz).
Takes: smash (36,9 s), start (Start Burger, 15 s), chapeiro (21 s; os 3 s iniciais têm texto na imagem, não usar).
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.08  # o corte chega um pouco antes da palavra

# (take, início no take, velocidade, instante do corte na linha do tempo, transição, duração da transição)
# copy genérica (vale para qualquer burger da casa): cada frase mostra exatamente o que diz
_montado = start("montado")
# takes em velocidade normal (pedido do Arthur, 30/10); a voz segue calma (speed 0.90) e os planos longos.
# Pontos de partida escolhidos para nenhum plano repetir imagem de outro nem passar do fim do take.
SHOTS = [
    ("smash", 28.60, 1.00, 0.0, None, 0),                                     # gancho "Avaré, olha isso aqui": burger cortado, camadas
    ("smash", 4.60, 1.00, start("carne") - LEAD, "hblur", 0.22),             # "carne prensada na chapa até dourar"
    ("smash", 15.50, 1.00, start("queijo") - LEAD, None, 0),                 # "queijo derretendo por cima": pilha com queijo
    ("smash", 19.20, 1.00, start("pão") - LEAD, None, 0),                    # "pão brioche macio": a tampa desce
    ("start", 5.30, 1.00, _montado - LEAD, None, 0),                         # "montado camada por camada": fim do molho + bacon caindo
    ("smash", 21.00, 1.00, start("isso", _montado) - LEAD, "hblur", 0.22),   # "Isso é a Burger House": smash pronto na mão
    ("chapeiro", 15.00, 1.00, start("todo") - LEAD, None, 0),                # horário: burger aberto
    ("smash", 31.00, 1.00, start("primeiro") - LEAD, None, 0),               # "Primeiro pedido? R$5 de desconto": o corte das camadas
    ("chapeiro", 18.00, 1.00, start_after("desconto", 2) - LEAD, None, 0),   # "50 pontos de fidelidade...": queijo puxando
    ("start", 11.00, 1.00, start("clica") - LEAD, "hblur", 0.22),            # CTA: o pão fecha e fica o burger pronto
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
