"""Monta a base do anúncio Burger House UGC para cliente novo (1080x1920, 30 fps).

Trechos já tratados em assets/footage (extraídos dos brutos 4K do Drive, cor natural de celular). Takes em
velocidade normal, cortes secos na palavra que cada plano ilustra. Nenhum take repete as versões anteriores.
Uso: python build_base.py
"""
import os
import subprocess

from tempos import END, start, start_after

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
FPS = 30
LEAD = 0.06  # o corte chega um pouco antes da palavra

# (trecho, início no trecho, instante do corte na linha do tempo)
SHOTS = [
    ("mordida", 0.30, 0.0),                                    # "Gente, você que é de Avaré...": cheddar e mordida
    ("desembrulha", 1.00, start("o", 2.0) - LEAD),             # "o seu primeiro pedido vem com vantagem": abre o alumínio
    ("start_mao", 3.20, start("são") - LEAD),                  # "cinco reais de desconto": burger na mão
    ("batata", 2.00, start("e", start("cara")) - LEAD),        # "ganha 50 pontos de fidelidade": a batata
    ("molho", 0.20, start("que", start("fidelidade")) - LEAD), # "que depois dá pra trocar por produto e desconto"
    ("corte", 7.00, start("olha") - LEAD),                     # "E olha o que chega na sua casa": camadas
    ("tampa", 0.80, start("pão") - LEAD),                      # "pão brioche"
    ("chapa", 0.80, start("carne") - LEAD),                    # "carne feita na chapa"
    ("queijo", 2.40, start("queijo") - LEAD),                  # "queijo derretendo" (trecho sem texto queimado)
    ("cebola", 9.00, start("funciona") - LEAD),                # "Funciona todo dia...": rapaz segurando o burger
    ("final", 4.90, start("clica") - LEAD),                    # CTA: corte com queijo escorrendo
]
CUTS = [round(s[2], 3) for s in SHOTS[1:]]


def window(i):
    t0 = 0.0 if i == 0 else CUTS[i - 1]
    t1 = END if i == len(SHOTS) - 1 else CUTS[i]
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
    out = os.path.join(FOOT, "base.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
    print(f"base.mp4 pronta (esperado {END}s); cortes:", CUTS)


if __name__ == "__main__":
    main()
