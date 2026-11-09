"""Monta a base do anúncio de diferenciais do Betão Burguer, ficha de qualidade (1080x1920, 30 fps).

Cada diferencial falado tem o plano que mostra exatamente aquilo, em velocidade normal, corte seco na palavra.
Só takes com luz do dia: o take de chapa (CATUPIRY E ALFACE.mp4) ficou escuro e saiu na v4.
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
    ("logo", 2.50, 0.0),                                            # "Há quase trinta anos fazendo hambúrguer em Rio Preto": mordida na frente da parede com o logo
    ("logo", 11.20, start("preto") + 0.15),                        # "...Preto, esse é o Betão Burguer": o lanche mordido vem para a câmera, logo atrás
    ("cheddar", 2.90, start("aqui") - LEAD),                        # "Aqui o hambúrguer é caseiro, com cheddar derretendo por cima": a carne com cheddar desce no pão (IMG_0268)
    ("bacon", 16.90, start("tem") - LEAD),                          # "Tem bacon crocante": bacon indo por cima (IMG_0269; depois de 18,3 s a mão tampa)
    ("montagem", 11.00, start("maionese") - LEAD),                  # "e maionese caseira no pão brioche": a bisnaga solta a maionese no pão (IMG_0267)
    ("fora", 18.40, start("e", start("brioche")) - LEAD),           # "E a novidade é o Fora da Curva, com queijo cremoso empanado": o empanado entra no lanche (IMG_0272)
    ("montagem", 18.40, start("bacon", start("empanado")) - LEAD),  # "bacon, alface e tomate": alface e tomate entrando (IMG_0267)
    ("prensa", 2.00, start("não") - LEAD),                          # "E não tem pedido mínimo": a mão prensa o Fora da Curva (IMG_0293)
    ("hero", 10.00, start("pede") - LEAD),                          # "Pede pelo link aqui embaixo" + card do Instagram: plano aberto; o take perde o foco entre 6 e 10 s, só usar de 10 s em diante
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
