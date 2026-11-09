"""Monta a base do vídeo do Jefferson (Zone Burguer) falando da carne nova (1080x1920, 30 fps).

Usa só o último take bom do bruto (49,3 s em diante; antes são as tentativas). Corta as pausas
acima de ~0,45 s deixando ~0,24 s (fala natural, sem picotar) e alterna plano aberto / plano
fechado a cada emenda para esconder o pulo. O bruto é HLG (HDR do iPhone): converte para SDR.
Saídas: assets/footage/base.mp4 (sem som), assets/audio/voz.wav e cortes.json (mapa de tempos).
Uso: python build_base.py
"""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "materiais_brutos", "zone", "IMG_9389.MOV")
FOOT = os.path.join(HERE, "assets", "footage")
AUD = os.path.join(HERE, "assets", "audio")
FPS = 30

IN, OUT = 49.30, 106.05
# pausas medidas com silencedetect (-30 dB); fica 0,12 s de cada lado
PAUSAS = [(57.19, 57.75), (68.64, 69.65), (74.28, 74.86), (80.55, 81.04), (83.03, 83.59), (88.19, 88.68), (93.54, 93.99)]
MARGEM = 0.12

HDR2SDR = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = "eq=contrast=1.04:saturation=1.04"
ZOOM = 1.12   # plano fechado
FOCO_Y = 0.30  # o rosto fica no terço de cima: o recorte fechado sobe até ele


def trechos():
    t, out = IN, []
    for a, b in PAUSAS:
        out.append((t, a + MARGEM))
        t = b - MARGEM
    out.append((t, OUT))
    return out


def enquadra(fechado):
    if not fechado:
        return "scale=1080:1920:flags=lanczos"
    w, h = round(2160 / ZOOM / 2) * 2, round(3840 / ZOOM / 2) * 2
    x, y = (2160 - w) // 2, round((3840 - h) * FOCO_Y)
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"


def main():
    segs = trechos()
    mapa, tl = [], 0.0
    parts = []
    for i, (a, b) in enumerate(segs):
        frames = round((b - a) * FPS)
        dur = frames / FPS
        vf = ",".join([HDR2SDR, enquadra(i % 2 == 1), GRADE, f"fps={FPS}"])
        out = os.path.join(FOOT, f"seg_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{a:.3f}", "-i", SRC,
                        "-an", "-vf", vf, "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium", "-crf", "14",
                        "-pix_fmt", "yuv420p", out], check=True)
        parts.append(out)
        mapa.append({"src0": round(a, 3), "src1": round(a + dur, 3), "t0": round(tl, 3), "fechado": i % 2 == 1})
        tl += dur
    with open(os.path.join(FOOT, "lista.txt"), "w") as f:
        f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", os.path.join(FOOT, "lista.txt"), "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base.mp4")], check=True)
    # segura o último quadro para o letreiro final
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", os.path.join(FOOT, "base.mp4"),
                    "-vf", "tpad=stop_mode=clone:stop_duration=1.6", "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(FOOT, "base_hold.mp4")], check=True)

    # voz: mesmos trechos, micro fade nas emendas, limpeza leve e -14 LUFS
    fc, labels = [], []
    for i, m in enumerate(mapa):
        d = m["src1"] - m["src0"]
        fc.append(f"[0:a:0]atrim={m['src0']:.4f}:{m['src1']:.4f},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d=0.015,afade=t=out:st={d - 0.02:.4f}:d=0.02[a{i}]")
        labels.append(f"[a{i}]")
    fc.append("".join(labels) + f"concat=n={len(mapa)}:v=0:a=1,highpass=f=90,afftdn=nf=-30,"
              "acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=7[out]")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", SRC,
                    "-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", "-ac", "2",
                    os.path.join(AUD, "voz.wav")], check=True)
    with open(os.path.join(HERE, "cortes.json"), "w") as f:
        json.dump({"duracao": round(tl, 3), "trechos": mapa}, f, indent=1)
    print(f"base {tl:.2f}s em {len(mapa)} trechos")


if __name__ == "__main__":
    main()
