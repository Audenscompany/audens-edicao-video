"""Vídeo base da edição "fome" (biblioteca 10): um plano por frase/palavra, corte seco, zoom lento em cada plano
alternando entrada (1,10 -> 1,00) e saída (1,00 -> 1,08). Sem transição de mistura: o "efeito" é o corte no tempo da voz,
o zoom e o flash branco (no HTML). Copiado do rubin-fome/build.py.

Uso no build.py do projeto:
    from cortes_zoom import montar_base
    SHOTS = [("IMG_5503", 0.0, 0, 1.14, 1.0), ...]   # (take, início no take, índice da palavra do corte, zoom inicial, zoom final)
    cortes = [palavras[s[2]]["s"] for s in SHOTS]
    montar_base(SHOTS, cortes, fim, "takes", "assets/footage")
"""
import os
import subprocess

FPS = 30


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def montar_base(shots, cortes, fim, pasta_takes, pasta_saida):
    os.makedirs(pasta_saida, exist_ok=True)
    paths = []
    for i, (take, ss, _, z0, z1) in enumerate(shots):
        t0 = cortes[i]
        t1 = fim if i == len(shots) - 1 else cortes[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)   # quadros inteiros: os cortes não escorregam da voz
        d = fr / FPS
        src = os.path.join(pasta_takes, take + ".mp4")
        if ss + d > dur(src):
            print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
        z = f"({z0}+({z1}-{z0})*min(t/{d:.3f},1))"
        vf = (f"tpad=stop_mode=clone:stop_duration=6,scale=w='trunc(1080*{z}/2)*2':h=-2:eval=frame:flags=bicubic,"
              f"crop=1080:1920,setsar=1,format=yuv420p")
        o = os.path.join(pasta_saida, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", src, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(pasta_saida, "lista.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in paths)
    saida = os.path.join(pasta_saida, "base.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida], check=True)
    print("base.mp4", round(dur(saida), 2), "s")
    return saida
