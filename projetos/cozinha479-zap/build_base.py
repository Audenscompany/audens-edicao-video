"""Monta a base da Cozinha 479 "áudio de WhatsApp" (promo leve 3 pague 2, segunda a quinta), 1080x1920, 30 fps.
Takes como foram gravados (sem zoom, sem filtro); fotos com avanço suave a 4x. Um plano por frase, corte seco na palavra.
Uso: python build_base.py"""
import os
import subprocess

from tempos import END, start

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, "assets", "footage")
TAKES = os.path.join(HERE, "..", "cozinha479", "takes")
FOTOS = os.path.join(HERE, "..", "cozinha479", "fotos")
FPS = 30
LEAD = 0.06

# (take ou foto, início no take, instante do corte[, x do recorte, zoom inicial, zoom final])
SHOTS = [
    ("T27", 0.2, 0.0),                                             # "Topo! Mas pede de segunda a quinta": metades do xis salada
    ("T00", 93.4, start("que") - LEAD),                            # "que na Cozinha 479": o dono abre o xis
    ("T28", 6.2, start("tá") - LEAD),                              # "tá rolando leve 3 e pague 2 no xis": dois xis, batata e latas
    ("T26", 38.2, start("vale") - LEAD),                           # "Vale pro Salada": o xis abrindo ao meio
    ("T25", 2.2, start("pro", start("salada")) - LEAD),            # "pro Frango": xis frango em pé
    ("F06", 0, start("e", start("frango")) - LEAD, 0.0, 1.0, 1.06),  # "e pro Calabresa": o dono segura o xis aberto
    ("T00", 111.0, start("é", start("calabresa")) - LEAD),         # "É xis gaúcho de verdade": xis aberto pra câmera
    ("T24", 3.4, start("no", start("verdade")) - LEAD),            # "no pão doce": pão com marca da chapa
    ("T28", 1.5, start("com", start("doce")) - LEAD),              # "com maionese caseira": pote de maionese
    ("F09", 0, start("recheado") - LEAD, 0.0, 1.06, 1.0),          # "e recheado até a borda": recheio de perto
    ("T27", 8.5, start("chama") - LEAD),                           # "Chama mais duas pessoas": a mesa de cima
    ("T29", 2.0, start("um") - LEAD),                              # "que um sai por conta da casa": metades com batata
    ("T10", 18.0, start("pede", start("casa")) - LEAD),            # "Pede pelo link e depois me conta": o dono comendo
    ("T26", 52.0, start("achou") + 0.35),                          # resposta do amigo + card do Instagram
]
CUTS = [round(s[2], 3) for s in SHOTS[1:]]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def render_shot(i):
    s = SHOTS[i]
    name, ss, t0 = s[0], s[1], s[2]
    t1 = END if i == len(SHOTS) - 1 else SHOTS[i + 1][2]
    frames = round(t1 * FPS) - round(t0 * FPS)
    out = os.path.join(FOOT, f"shot_{i:02d}.mp4")
    if name.startswith("F"):
        x, z0, z1 = s[3], s[4], s[5]
        entrada = ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(FOTOS, name + ".jpg")]
        vf = (f"crop=ih*9/16:ih:(iw-ih*9/16)*{x}:0,scale=4320:7680:flags=lanczos,"
              f"zoompan=z='{z0}+({z1}-{z0})*on/{max(frames - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
              "setsar=1,format=yuv420p")
    else:
        src = os.path.join(TAKES, name + ".mp4")
        if ss + frames / FPS > dur(src):
            print(f"aviso: {name} passa do fim ({ss + frames / FPS:.2f}s > {dur(src):.2f}s), congela")
        entrada = ["-ss", f"{ss:.3f}", "-i", src]
        vf = f"fps={FPS},tpad=stop_mode=clone:stop_duration=6,setsar=1,format=yuv420p"
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", *entrada, "-an", "-vf", vf,
                    "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium", "-crf", "14", out], check=True)
    return out


def main():
    os.makedirs(FOOT, exist_ok=True)
    paths = [render_shot(i) for i in range(len(SHOTS))]
    lst = os.path.join(FOOT, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", lst, "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base.mp4")], check=True)
    print(f"base.mp4 {dur(os.path.join(FOOT, 'base.mp4')):.2f}s (esperado {END}s); cortes:", CUTS)


if __name__ == "__main__":
    main()
