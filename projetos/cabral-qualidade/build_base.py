"""Monta a base do anúncio Cabral Villa Gourmet, versão "ficha de qualidade" (1080x1920, 30 fps).

Cada diferencial falado tem o plano que mostra exatamente aquilo, em velocidade normal, corte seco na palavra.
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.06

# (trecho, início no trecho, instante do corte na linha do tempo)
SHOTS = [
    ("capricho", 3.20, 0.0),                                        # "Repara no capricho dessa pizza. Na Cabral Villa Gourmet": pizza e depois a caixa com a marca
    ("molho", 1.20, start("toda") - LEAD),                          # "toda pizza começa com molho artesanal": molho na massa
    ("bbq_box", 0.40, start("depois") - LEAD),                      # "Depois vem recheio de verdade: a de copa lombo leva camadas generosas": barbecue caindo
    ("bbq_close", 4.20, start("requeijão") - LEAD),                 # "...de requeijão cremoso e molho defumado": de perto, cebola roxa e requeijão
    ("geleia", 0.30, start("a", start("defumado")) - LEAD),         # "A de lombo canadense ganha geleia de amora": lombo, geleia e queijo
    ("manjericao", 0.40, start("e", start("amora")) - LEAD),        # "e manjericão depois de assada": assada, com manjericão
    ("pull", 2.10, start("assada") + 0.25),                         # "Olha esse queijo puxando": entra no fim de "assada" para a puxada ter tempo
    ("carnes", 0.40, start("carnes") - LEAD),                       # "Carnes selecionadas, vinte e três sabores": um plano só (cada plano de produto >= 1,2 s)
    ("caixas_logo", 7.60, start("lá") - LEAD),                      # "lá no Cabral, em Contagem": termina na caixa com a marca
    ("peca", 1.50, start("pede") - LEAD),                           # "Pede pelo link aqui embaixo" + card do Instagram: pizza inteira, plano aberto
]
CUTS = [round(s[2], 3) for s in SHOTS[1:]]


def window(i):
    t0 = SHOTS[i][2]
    t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][2]
    return t0, t1


def render_shot(i):
    name, src_start, _ = SHOTS[i]
    t0, t1 = window(i)
    frames = round((t1 - t0) * FPS)
    out = os.path.join(FOOT, f"shot_{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{src_start:.3f}",
                    "-i", os.path.join(FOOT, name + ".mp4"), "-an", "-vf",
                    f"fps={FPS},tpad=stop_mode=clone:stop_duration=6,format=yuv420p", "-frames:v", str(frames),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", out], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(FOOT, name + ".mp4")], capture_output=True, text=True).stdout)
    if src_start + (t1 - t0) > dur:
        print(f"aviso: {name} passa do fim do trecho ({src_start + (t1 - t0):.2f}s > {dur:.2f}s), congela")
    print(f"  {i:02d} {name:12s} {t0:6.2f}-{t1:6.2f} ({t1 - t0:.2f}s)")
    return out


def main():
    paths = [render_shot(i) for i in range(len(SHOTS))]
    lst = os.path.join(FOOT, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base.mp4")], check=True)
    print(f"base.mp4 pronta (esperado {END}s); cortes:", CUTS)


if __name__ == "__main__":
    main()
