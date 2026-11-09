"""Monta a base do anúncio Burger House ASMR foodporn (1080x1920, 30 fps).

Trechos tratados em assets/footage a 60 fps (cor quente de foodporn). Abertura só com som original (ASMR),
depois a narração curta da oferta. Câmera lenta (0,6x) só nos momentos de queijo e cheddar escorrendo;
o resto em velocidade normal.
Uso: python build_base.py
"""
import os
import subprocess

from tempos import ASMR_DURS, END, VO_START, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.06

_c = [0.0]
for d in ASMR_DURS:
    _c.append(round(_c[-1] + d, 3))

# (trecho, início no trecho, velocidade, instante do corte, trecho de áudio ASMR ou None, início no áudio)
SHOTS = [
    ("chapa_smash", 1.00, 1.0, _c[0], "chapa_smash", 1.00),          # carne prensada chiando
    ("chapa_3946", 0.30, 1.0, _c[1], "chapa_3946", 0.30),            # espátula prensando, fumaça
    ("cheddar", 0.20, 0.6, _c[2], "cheddar", 0.20),                  # fio de cheddar caindo (lento)
    ("cebola", 1.00, 1.0, _c[3], "cebola", 1.00),                    # cebola caramelizada desabando
    ("pull_3970", 21.00, 0.6, _c[4], "pull_3970", 21.00),           # queijo esticando no corte, plano aberto (lento)
    ("mordida", 2.80, 1.0, _c[5], "mordida", 2.80),                  # mordida com som original
    ("faca", 5.30, 1.0, _c[6], "faca", 5.30),                        # "Primeira vez na Burger House?": metades suculentas
    ("camadas_b244", 3.40, 1.0, start("o") - LEAD, None, 0),         # "o seu primeiro pedido tem R$5 de desconto"
    ("corte_4042", 1.00, 1.0, start("e", start("desconto")) - LEAD, None, 0),  # "e ainda vale 50 pontos": metades com queijo
    ("heroi", 1.80, 1.0, start("clica") - LEAD, None, 0),            # CTA: tampa pousa e fica o burger pronto (plano aberto)
]
CUTS = [round(s[3], 3) for s in SHOTS[1:]]


def window(i):
    t0 = SHOTS[i][3]
    t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][3]
    return t0, t1


def render_shot(i):
    name, src_start, speed = SHOTS[i][:3]
    t0, t1 = window(i)
    frames = round((t1 - t0) * FPS)
    out = os.path.join(FOOT, f"shot_{i:02d}.mp4")
    vf = f"setpts=(PTS-STARTPTS)/{speed},fps={FPS},tpad=stop_mode=clone:stop_duration=6,format=yuv420p"
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{src_start:.3f}",
                    "-i", os.path.join(FOOT, name + ".mp4"), "-an", "-vf", vf, "-frames:v", str(frames),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", out], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(FOOT, name + ".mp4")], capture_output=True, text=True).stdout)
    if src_start + (t1 - t0) * speed > dur:
        print(f"aviso: {name} passa do fim do trecho ({src_start + (t1 - t0) * speed:.2f}s > {dur:.2f}s), congela")
    return out


def main():
    paths = [render_shot(i) for i in range(len(SHOTS))]
    lst = os.path.join(FOOT, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base.mp4")], check=True)
    print(f"base.mp4 pronta (esperado {END}s); voz em {VO_START}s; cortes:", CUTS)


if __name__ == "__main__":
    main()
