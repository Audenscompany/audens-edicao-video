"""Monta a base do anúncio Cabral Villa Gourmet, versão "áudio de WhatsApp" (1080x1920, 30 fps).

Takes diferentes dos usados na versão descoberta, cor natural de celular, velocidade normal,
um plano por frase com corte seco na palavra.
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
    ("borbulha", 1.50, 0.0),                                        # "Todo mundo me pergunta onde eu peço pizza...": saindo do forno
    ("caixa_logo", 5.60, start("é") - LEAD),                        # "É na Cabral Villa Gourmet, lá no Cabral": caixa com a marca
    ("bbq_box", 3.40, start("olha") - LEAD),                        # "Olha o recheio dessa: copa lombo...": molho defumado caindo
    ("bbq_close", 5.00, start("requeijão") - LEAD),                 # "...requeijão cremoso e molho defumado": de perto
    ("geleia", 0.20, start("e", start("defumado")) - LEAD),         # "E essa aqui é de lombo com geleia de amora"
    ("calabresa", 2.00, start("doce") - LEAD),                      # "doce e salgada ao mesmo tempo": gratinada de perto
    ("vegetal", 8.60, start("são") - LEAD),                         # "São 23 sabores...": outro sabor
    ("faca", 0.20, start("pede") - LEAD),                           # "Pede pelo link aqui embaixo"
    ("gratinada", 1.00, start("tem", start("embaixo")) - LEAD),     # "tem delivery e retirada"
    ("fatia", 2.00, start("depois") - LEAD),                        # "Depois me conta qual foi a tua" + CTA: pizza inteira na pá, plano aberto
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
