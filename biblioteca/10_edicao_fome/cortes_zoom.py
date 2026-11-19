"""Vídeo base da edição "fome" (biblioteca 10): um plano por frase/palavra, corte seco no tempo da voz, flash branco (no HTML).

19/11/2026: SEM ZOOM NOS VÍDEOS. O zoom lento por quadro (scale com largura inteira + crop) andava em degraus de 2 px e fazia
o plano tremer 5 a 8x mais que o take (Arthur: "vídeos meio tremidos... você está mexendo na originalidade"). Nem o zoom
supersampled (zoompan a 4x) volta ao tremido do original (0,41 px contra 0,23 px). Por isso o take entra exatamente como foi
gravado: sem zoom, sem filtro, sem grade. O ritmo vem do corte seco. Só FOTO parada pode ter zoom suave (zoompan a 4x, mede 0,1 px).
Medir com artesanato/medir_tremor.py quando mexer nisto.

Uso no build.py do projeto (formato antigo dos SHOTS continua aceito; os zooms dos vídeos são ignorados):
    from cortes_zoom import montar_base
    SHOTS = [("IMG_5503", 0.0, 0), ("F03", 0, 5, 1.0, 1.06), ...]   # (take, início, índice da palavra[, zoom ini, zoom fim só p/ foto])
    cortes = [palavras[s[2]]["s"] for s in SHOTS]
    montar_base(SHOTS, cortes, fim, "takes", "assets/footage")
Takes .mp4 já em 1080x1920 (mezanino); fotos .jpg em qualquer tamanho (preenchem a altura e recortam o centro em 9:16).
"""
import os
import subprocess

FPS = 30
VIDEO = "tpad=stop_mode=clone:stop_duration=6,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"   # o take como gravado


def foto(z0, z1, quadros):
    """Zoom suave em foto parada: amplia 4x e usa zoompan (passo de 1/4 de px na saída), sem degrau."""
    return (f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{max(quadros - 1, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
            f"setsar=1,format=yuv420p")


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def montar_base(shots, cortes, fim, pasta_takes, pasta_saida):
    os.makedirs(pasta_saida, exist_ok=True)
    paths = []
    for i, s in enumerate(shots):
        take, ss = s[0], s[1]
        z0, z1 = (s[3], s[4]) if len(s) >= 5 else (1.0, 1.0)
        t0 = cortes[i]
        t1 = fim if i == len(shots) - 1 else cortes[i + 1]
        fr = round(t1 * FPS) - round(t0 * FPS)   # quadros inteiros: os cortes não escorregam da voz
        d = fr / FPS
        jpg = os.path.join(pasta_takes, take + ".jpg")
        if os.path.exists(jpg):
            entrada, vf = ["-loop", "1", "-framerate", str(FPS), "-i", jpg], foto(z0, z1, fr)
        else:
            src = os.path.join(pasta_takes, take + ".mp4")
            if ss + d > dur(src):
                print(f"AVISO: {take} passa do fim ({ss + d:.2f}>{dur(src):.2f}), congela o último quadro")
            entrada, vf = ["-ss", f"{ss:.3f}", "-i", src], VIDEO
        o = os.path.join(pasta_saida, f"shot_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entrada, "-an", "-vf", vf,
                        "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
    lst = os.path.join(pasta_saida, "lista.txt")
    with open(lst, "w") as f:
        f.writelines("file '" + os.path.basename(p) + "'\n" for p in paths)
    saida = os.path.join(pasta_saida, "base.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida], check=True)
    print("base.mp4", round(dur(saida), 2), "s")
    return saida
