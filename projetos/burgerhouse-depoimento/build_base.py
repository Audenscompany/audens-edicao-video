"""Monta a base do anúncio Burger House estilo depoimento (1080x1920, 30 fps).

Trechos já tratados em assets/footage (extraídos dos brutos 4K do Drive). Takes em velocidade normal,
cortes secos na palavra que cada plano ilustra. O trecho da "dor" sai em preto e branco; a cor volta
na revelação ("Até que eu pedi na Burger House").
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.06  # o corte chega um pouco antes da palavra

BW = "hue=s=0,eq=contrast=1.12:brightness=-0.03"  # dor: preto e branco, mais duro

# (trecho, início no trecho, instante do corte na linha do tempo, filtro extra)
SHOTS = [
    ("gancho", 12.60, 0.0, None),                                   # "não assiste esse vídeo com fome": queijo esticando
    ("dor", 0.20, start("eu") - LEAD, BW),                          # "cansado de pedir... murcho, seco": embrulho no papel, P&B
    ("revela", 0.60, start("até") - LEAD, None),                    # "Até que eu pedi na Burger House": abre o papel, cor volta
    ("brioche", 3.40, start("pão") - LEAD, None),                   # "Pão brioche": a tampa desce
    ("chapa", 0.50, start("carne") - LEAD, None),                   # "carne prensada na chapa"
    ("cheddar", 0.40, start("queijo") - LEAD, None),                # "queijo escorrendo pelos lados": cheddar despejado
    ("cebola", 0.30, start("eles") - LEAD, None),                   # "Eles não economizam em nada": cebola caramelizada
    ("aluminio", 0.50, start("peço") - LEAD, None),                 # "peço direto pelo cardápio": burger saindo do alumínio
    ("camadas", 0.30, start("primeiro") - LEAD, None),              # "primeiro pedido... R$5": corte com camadas
    ("triplo", 2.50, start_after("desconto", 2) - LEAD, None),      # "cinquenta pontos": smash triplo fechando
    ("final", 0.00, start("clica") - LEAD, None),                   # CTA: Start Burger pronto
]
CUTS = [round(s[2], 3) for s in SHOTS[1:]]


def window(i):
    t0 = 0.0 if i == 0 else CUTS[i - 1]
    t1 = END if i == len(SHOTS) - 1 else CUTS[i]
    return t0, t1


def render_shot(i):
    name, src_start, _, extra = SHOTS[i]
    t0, t1 = window(i)
    frames = round((t1 - t0) * FPS)
    vf = [f"fps={FPS}"] + ([extra] if extra else []) + ["tpad=stop_mode=clone:stop_duration=6", "format=yuv420p"]
    out = os.path.join(FOOT, f"shot_{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{src_start:.3f}",
                    "-i", os.path.join(FOOT, name + ".mp4"), "-an", "-vf", ",".join(vf), "-frames:v", str(frames),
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
    out = os.path.join(FOOT, "base.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
    print(f"base.mp4 pronta (esperado {END}s); cortes:", CUTS)


if __name__ == "__main__":
    main()
