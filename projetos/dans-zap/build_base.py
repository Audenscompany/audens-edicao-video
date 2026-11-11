"""Monta a base do anúncio Dan's Burger "áudio de WhatsApp" para cliente novo no delivery (1080x1920, 30 fps).
Takes que não entraram nas duas promos (brasa com labareda, Pancetta, BaconZola, cozinha), cor original, velocidade normal,
um plano por frase com corte seco na palavra. Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
TAKES = os.path.join(HERE, "takes")
FPS = 30
LEAD = 0.06

# (trecho, início no trecho, instante do corte na linha do tempo)
SHOTS = [
    ("T89", 12.0, 0.0),                                        # "Amiga, pede no Dan's!": o pessoal do Dan's na chapa
    ("B02", 1.0, start("lá") - LEAD),                          # "Lá o hambúrguer é feito na brasa": carne na grelha, a chama sobe
    ("B02", 7.5, start("com") - LEAD),                         # "com aquele gostinho de churrasco": labareda
    ("T91", 23.5, start("o", start("churrasco")) - LEAD),      # "O meu favorito é o Pancetta": o Pancetta fechando
    ("T91", 10.5, start("carne") - LEAD),                      # "Carne Angus": carne na brasa
    ("T91", 14.0, start("parmesão") - LEAD),                   # "parmesão": carne coberta de parmesão indo pro pão
    ("T91", 6.5, start("panceta") - LEAD),                     # "panceta": panceta de rolo frita
    ("T91", 21.0, start("geleia") - LEAD),                     # "e geleia de pimenta": geleia caindo
    ("A10", 5.5, start("se") - LEAD),                          # "Se você curte queijo forte": fatia de gorgonzola na carne
    ("A10", 11.0, start("vai") - LEAD),                        # "vai de BaconZola, com gorgonzola": gorgonzola derretido
    ("A10", 13.3, start("e", start("gorgonzola")) - LEAD),     # "e geleia de bacon": bacon por cima
    ("A10", 26.5, start("e", start("bacon")) - LEAD),          # "E no primeiro pedido você já": o BaconZola cortado ao meio
    ("A05", 32.0, start("pontos") - LEAD),                     # "ganha pontos pra trocar depois": burger herói
    ("T89", 6.0, start("abre") - LEAD),                        # "Abre todo dia menos quarta": a cozinha trabalhando
    ("T89", 9.5, start("a", start("quarta")) - LEAD),          # "a partir das seis": pães na chapa
    ("A10", 29.5, start("pede", start("seis")) - LEAD),        # "Pede pelo link e depois me conta o que achou": as metades
    ("B02", 12.0, start("achou") + 0.35),                      # resposta do amigo + card do Instagram: brasa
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
                    "-i", os.path.join(TAKES, name + ".mp4"), "-an", "-vf",
                    f"fps={FPS},tpad=stop_mode=clone:stop_duration=6,format=yuv420p", "-frames:v", str(frames),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", out], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(TAKES, name + ".mp4")], capture_output=True, text=True).stdout)
    if src_start + (t1 - t0) > dur:
        print(f"aviso: {name} passa do fim do trecho ({src_start + (t1 - t0):.2f}s > {dur:.2f}s), congela")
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
