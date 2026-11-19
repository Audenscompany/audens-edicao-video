"""Põe a trilha (Italian Pizza - Kley Kley, favoritas/Pizzaria) por baixo do render, que já traz
voz + efeitos. Sem som original dos takes. A trilha abaixa só com a voz (sidechain) e sai em fade no fim.
Baseado em doguito-stories/comum/mixar_musica.py. Uso: python mixar_musica.py <render.mp4> <saida.mp4>"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUSICA = os.path.join(HERE, "assets", "audio", "musica.mp3")
VOZ = os.path.join(HERE, "assets", "audio", "narracao.wav")
ALVO = -23.0   # leito antes de abaixar: ~12 dB sob a voz, como nas peças aprovadas


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def lufs(args):
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


video, saida = sys.argv[1], sys.argv[2]
total = dur(video)
ganho = (lufs(["-i", VOZ]) - 2.8) - lufs(["-t", f"{total:.3f}", "-i", MUSICA])   # leito 2,8 dB sob a voz antes do ducking: ~12 dB depois (Malu; com a Mariana da v1 era 5,3)
medida = os.path.join(HERE, "renders", "_musica_medida.wav")
fc = (f"[1:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
      f"volume={ganho:.2f}dB,equalizer=f=2500:t=o:w=1.5:g=-4,afade=t=in:d=0.05,afade=t=out:st={total - 1.2:.3f}:d=1.2[mus];"
      "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];"
      f"[2:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={total:.3f}[k];"
      "[mus][k]sidechaincompress=threshold=0.03:ratio=2.2:attack=30:release=350:makeup=1,asplit[d][dd];"
      "[v][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84[m];"
      "[m]loudnorm=I=-14:TP=-1.5:LRA=9[a]")
subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-i", MUSICA, "-i", VOZ,
                "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "copy",
                "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida,
                "-map", "[dd]", "-t", f"{total:.3f}", medida], check=True)
voz = lufs(["-i", VOZ])
sob = lufs(["-t", f"{dur(VOZ):.3f}", "-i", medida])
print(f"{os.path.basename(saida)}: final {lufs(['-i', saida]):.1f} LUFS | voz {voz:.1f} | trilha sob a voz {sob:.1f} ({voz - sob:.1f} dB abaixo)")
os.remove(medida)
