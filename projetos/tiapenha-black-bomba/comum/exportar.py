"""Põe a trilha por baixo do render e exporta em exports/tiapenha/tiapenha_black_bomba_vN.mp4 (-14 LUFS).

Trilha: BURGER SHACK (5050 Music, 127 BPM), favorita do Drive (02 - MÚSICAS/CAPCUT/00 - ★ FAVORITOS/Hamburgueria):
é a mesma da peça "BLACK TIA PENHA.mp4" (identificada por correlação de espectro, 0,81, começando do 0 da faixa).
Leito ~13 LU abaixo da voz, abaixa mais quando a voz fala (sidechain), fade de 0,8 s no fim. Sem som original dos takes.
Uso: python comum/exportar.py <render.mp4> <N>
"""
import os
import re
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAIXA = os.path.join(RAIZ, "story", "assets", "audio", "musica_burger_shack.mp3")
EXPORTS = os.path.join(RAIZ, "..", "..", "exports", "tiapenha")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def lufs(args):
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def main(render, n):
    d = dur(render)
    voz = lufs(["-i", render, "-vn"])
    mus = lufs(["-t", f"{d:.2f}", "-i", FAIXA])
    ganho = (voz - 13) - mus
    os.makedirs(EXPORTS, exist_ok=True)
    out = os.path.join(EXPORTS, f"tiapenha_black_bomba_v{n}.mp4")
    fc = (f"[1:a]atrim=0:{d:.3f},asetpts=PTS-STARTPTS,volume={ganho:.2f}dB,afade=t=out:st={d - 0.8:.3f}:d=0.8,aformat=channel_layouts=stereo[m];"
          "[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];"
          "[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=300[md];"
          "[v][md]amix=inputs=2:normalize=0:duration=first[mix]")
    # loudnorm em duas passadas (a de uma passada ficou em -14,8)
    import json
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", render, "-i", FAIXA, "-filter_complex",
                          fc + ";[mix]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]", "-map", "[a]", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    fc += (f";[mix]loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
           f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", render, "-i", FAIXA,
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(f"{out}  voz {voz:.1f} LUFS, trilha {mus:.1f} -> {mus + ganho:.1f}; final {lufs(['-i', out, '-vn']):.1f} LUFS")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
