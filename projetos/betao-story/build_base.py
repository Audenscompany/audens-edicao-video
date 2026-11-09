"""Monta a base do anúncio UGC do Betão Burguer em formato de story do Instagram (1080x1920, 30 fps).

Cada diferencial falado tem o plano que mostra exatamente aquilo, em velocidade normal, corte seco na palavra.
Só takes com luz do dia. v2: takes diferentes da v1, com as fotos HEIC da pasta viradas em planos com avanço lento.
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
    ("f_parede", 0.00, 0.0),                                        # "Gente, achei um lugar aqui em Rio Preto": foto de alguém fotografando o mural (IMG_0279)
    ("f_desde", 0.00, start("que") - LEAD),                         # "que faz hambúrguer há quase trinta anos": lanche na mão diante do logo "desde 1997" (IMG_0290)
    ("f_duplo", 0.00, start("o", start("anos")) - LEAD),            # "o Betão Búrguer. Olha isso": foto do lanche duplo na mesa (IMG_0249)
    ("fora", 4.20, start("o", start("isso")) - LEAD),               # "o hambúrguer é caseiro, vem com cheddar derretendo": a carne com cheddar pousa (IMG_0272)
    ("fora", 12.40, start("e", start("derretendo")) - LEAD),        # "e bacon crocante": bacon indo por cima (IMG_0272)
    ("fora", 25.80, start("lançaram") - LEAD),                      # "E eles lançaram o Fora da Curva": o pão fecha o lanche com o empanado (IMG_0272)
    ("f_fora", 0.00, start("com", start("curva")) - LEAD),          # "com queijo cremoso empanado": foto do Fora da Curva (IMG_0274)
    ("logo", 5.40, start("abre") - LEAD),                           # "Abre de terça a domingo": a mordida diante do logo (IMG_0265)
    ("f_ceu", 0.00, start("das") - LEAD),                           # "das sete da noite à meia-noite": lanche erguido contra o céu (IMG_0256)
    ("f_mural", 0.00, start("combo") - 0.25),                       # "E no Combo Betão, pedindo dois hambúrgueres, a Coca de um litro vem de graça": lanche diante do mural (IMG_0284)
    ("fora_mesa", 0.50, start("deixei") - LEAD),                    # "Deixei o link aqui embaixo, depois me conta" + card do Instagram: Fora da Curva inteiro na mesa (IMG_0293, plano aberto)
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
