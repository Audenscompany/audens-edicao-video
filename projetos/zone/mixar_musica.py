"""Põe a trilha baixinha por baixo da voz do Jefferson e troca o áudio do render.

Trilha: assets/audio/trilha.mp3 (cache do CapCut 815ee782..., instrumental, Sol maior, ~103 BPM; usada a pedido
do Arthur em 02/11/2026, ciente do risco de bloqueio se o vídeo virar anúncio pago).
A trilha leva corte suave na faixa da voz (2,5 kHz), abaixa uns 7 dB enquanto ele fala (sidechain) e sai em fade
no quadro final. Nível do leito medido no trecho usado, sem loudnorm (que esmagaria a introdução).
Uso: python mixar_musica.py renders/<render>.mp4 ../../exports/<saida>.mp4
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRILHA = os.path.join(HERE, "assets", "audio", "trilha.mp3")
VOZ = os.path.join(HERE, "assets", "audio", "voz.wav")
ALVO_LEITO = -26.0  # LUFS da trilha antes do sidechain; abaixada fica ~-33,5 LUFS, uns 19 dB sob a voz (-14)
INICIO = 0.0        # a introdução da faixa cresce junto com a abertura do vídeo
FADE = 1.6


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def lufs(args):
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def main(render, saida):
    total = dur(render)
    medido = lufs(["-ss", str(INICIO), "-t", f"{total:.3f}", "-i", TRILHA])
    ganho = ALVO_LEITO - medido
    fc = (f"[1:a]atrim={INICIO}:{INICIO + total:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
          f"volume={ganho:.2f}dB,equalizer=f=2500:t=o:w=1.5:g=-4,"
          f"afade=t=in:d=0.4,afade=t=out:st={total - FADE:.3f}:d={FADE}[mus];"
          # o áudio do render já traz voz + sons dos títulos; a trilha abaixa só com a voz
          "[0:a]aresample=48000,aformat=channel_layouts=stereo[voz];"
          "[2:a]aresample=48000,aformat=channel_layouts=stereo[chave];"
          "[mus][chave]sidechaincompress=threshold=0.03:ratio=2:attack=40:release=450:makeup=1[duck];"
          "[voz][duck]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", render, "-i", TRILHA, "-i", VOZ,
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", saida], check=True)
    print(f"trilha medida {medido:.1f} LUFS, ganho {ganho:+.1f} dB; mix final {lufs(['-i', saida]):.1f} LUFS")


if __name__ == "__main__":
    main(*sys.argv[1:3])
