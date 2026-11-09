"""Monta a base contínua da aula do Lucas (Audens Finance, vídeo YT 3.0): 1920x1080, 30 fps, SDR.

Lê roteiro.json (lista de trechos {take, a, b, zoom}) e corta cada trecho dos brutos HLG do iPhone,
converte para SDR Rec.709 (sem filtro) e cola tudo. O áudio de cada trecho leva
fade de 15 ms nas pontas para a emenda não estalar.
Saídas: renders/base.mp4 (vídeo + voz normalizada em -14 LUFS) e mapa.json (tempo na base de cada trecho).
Uso: python montar_base.py [--so 0-5]   (--so monta só alguns trechos, para revisar emendas)
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = HERE
while not os.path.isdir(os.path.join(RAIZ, "materiais_brutos")):
    RAIZ = os.path.dirname(RAIZ)
BRUTOS = os.path.join(RAIZ, "materiais_brutos", "audens")
SEGS = os.path.join(HERE, "renders", "trechos")
FPS = 30
FADE = 0.015

# Imagem original, sem filtro nem ajuste de cor: o Arthur reprovou os dois (v1 com contraste, v2 com o Aprimorar do CapCut).
# Fica só a conversão técnica HLG → SDR no libplacebo (GPU): bt.2390 com gama relative segura pele e altas luzes
# sem desviar o laranja. O tonemap do ffmpeg (projeto zone) lavava a pele e amarelava os brancos.
COR = ("libplacebo=tonemapping=bt.2390:gamut_mode=relative:colorspace=bt709:color_primaries=bt709:color_trc=bt709:"
       "range=tv:format=yuv420p")
VERSAO_COR = 3


def enquadra(zoom, foco_y):
    if zoom <= 1.001:
        return "scale=1920:1080:flags=lanczos"
    w, h = round(1920 / zoom / 2) * 2, round(1080 / zoom / 2) * 2
    return f"crop={w}:{h}:{(1920 - w) // 2}:{round((1080 - h) * foco_y)},scale=1920:1080:flags=lanczos"


def corta(i, t):
    out = os.path.join(SEGS, f"t{i:03d}.mp4")
    frames = round((t["b"] - t["a"]) * FPS)
    dur = frames / FPS
    chave = dict(t, cor=VERSAO_COR)
    if os.path.exists(out) and json.load(open(out + ".json")) == chave:
        return out, dur
    vf = ",".join([f"fps={FPS}", COR, enquadra(t.get("zoom", 1.0), t.get("foco_y", 0.35))])
    af = f"afade=t=in:d={FADE},afade=t=out:st={dur - FADE:.3f}:d={FADE}"
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-init_hw_device", "vulkan",
                    "-ss", f"{t['a']:.3f}", "-i", os.path.join(BRUTOS, t["take"] + ".MOV"), "-t", f"{dur:.4f}",
                    "-map", "0:v:0", "-map", "0:a:0", "-vf", vf, "-frames:v", str(frames),
                    "-af", af, "-ar", "48000", "-ac", "2",
                    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-g", str(FPS),
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "pcm_s16le", out.replace(".mp4", ".mov")], check=True, cwd=HERE)
    os.replace(out.replace(".mp4", ".mov"), out)
    json.dump(chave, open(out + ".json", "w"))
    return out, dur


def main():
    roteiro = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))
    idx = range(len(roteiro))
    if "--so" in sys.argv:
        a, b = map(int, sys.argv[sys.argv.index("--so") + 1].split("-"))
        idx = range(a, b + 1)
    os.makedirs(SEGS, exist_ok=True)
    lista, mapa, tl = [], [], 0.0
    for i in idx:
        t = roteiro[i]
        out, dur = corta(i, t)
        lista.append(f"file '{out.replace(os.sep, '/')}'")
        mapa.append({"i": i, "take": t["take"], "a": t["a"], "b": t["b"], "ini": round(tl, 3), "fim": round(tl + dur, 3)})
        tl += dur
    conc = os.path.join(SEGS, "lista.txt")
    open(conc, "w").write("\n".join(lista))
    nome = "base.mp4" if "--so" not in sys.argv else "amostra.mp4"
    # voz: passa-alta leve e -14 LUFS / -1 dBTP
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", conc, "-c:v", "copy",
                    "-af", "highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", os.path.join(HERE, "renders", nome)], check=True)
    if "--so" not in sys.argv:
        json.dump(mapa, open(os.path.join(HERE, "mapa.json"), "w", encoding="utf-8"), indent=1)
    print(f"{nome}: {tl:.1f} s, {len(lista)} trechos")


if __name__ == "__main__":
    main()
