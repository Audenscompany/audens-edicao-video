"""Põe a trilha por baixo do render dos stories e grava a próxima versão (vN+1) sem mexer no vídeo. Sem som original dos takes.

Trilhas: cache do CapCut em musicas/faixas, usadas a pedido do Arthur em 04/11/2026 ("por minha conta"), ciente do risco
de silenciamento ou bloqueio no Meta. A trilha abaixa só com a voz (sidechain), leva corte suave na faixa da fala e
tem uma batida forte alinhada ao primeiro momento de impacto do vídeo.
Uso: python mixar_musica.py
"""
import glob
import os
import re
import subprocess
import sys

import numpy as np

from pipeline import RAIZ, Tempos

FAIXAS = os.path.join(RAIZ, "..", "musicas", "faixas")
EXPORTS = os.path.join(RAIZ, "..", "..", "exports", "doguito")
SR = 11025
MEDIDA = os.path.join(RAIZ, "comum", "_musica_medida.wav")
HOP = 256

t_ugc, t_conc, t_dif = Tempos("ugc"), Tempos("conc"), Tempos("dif")
# anúncio, export base, faixa, início do trecho na faixa, instante do impacto no vídeo, nível do leito antes de abaixar
PLANO = [
    ("ugc", "doguito_story_ugc", "312e23ced8", 54.0, t_ugc.start("a", 1) - 0.06, -20.0),
    ("conc", "doguito_story_concorrencia", "1164d29b37", 53.0, t_conc.start("na", 1) - 0.06, -19.5),
    ("dif", "doguito_story_diferenciais", "41917cb87b", 0.0, t_dif.start("aqui") - 0.06, -19.0),
]


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def lufs(args):
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def batida_forte(arq, ini, depois_de):
    """Primeiro ataque forte da faixa depois de `depois_de` segundos a partir de `ini`."""
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ini), "-t", "14", "-i", arq, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    x = np.frombuffer(b, np.float32)
    n = (len(x) - 1024) // HOP
    idx = np.arange(1024)[None, :] + HOP * np.arange(n)[:, None]
    X = np.abs(np.fft.rfft(x[idx] * np.hanning(1024), axis=1))
    fl = np.maximum(np.diff(np.log1p(X * 10), axis=0), 0).sum(1)
    t = (np.arange(len(fl)) + 1) * HOP / SR
    janela = (t >= depois_de) & (t <= depois_de + 4)
    return float(t[janela][np.argmax(fl[janela])])


def main():
    for ad, base, faixa, ini, t_imp, alvo in PLANO:
        if len(sys.argv) > 1 and ad not in sys.argv[1:]:
            continue
        arq = glob.glob(os.path.join(FAIXAS, faixa + "*.mp3"))[0]
        video = os.path.join(RAIZ, ad, "renders", "atual.mp4")
        versoes = [int(re.search(r"_v(\d+)\.mp4$", f).group(1)) for f in glob.glob(os.path.join(EXPORTS, base + "_v*.mp4"))]
        saida = os.path.join(EXPORTS, f"{base}_v{max(versoes, default=0) + 1}.mp4")
        voz = os.path.join(RAIZ, ad, "assets", "audio", "narracao.wav")
        total = dur(video)
        forte = batida_forte(arq, ini, t_imp + 0.4)
        inicio = max(ini + forte - t_imp, 0)        # a batida forte cai no instante do impacto
        ganho = alvo - lufs(["-ss", f"{inicio:.3f}", "-t", f"{total:.3f}", "-i", arq])
        fc = (f"[1:a]atrim={inicio:.3f}:{inicio + total:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
              f"volume={ganho:.2f}dB,equalizer=f=2500:t=o:w=1.5:g=-4,afade=t=in:d=0.08,afade=t=out:st={total - 0.8:.3f}:d=0.8[mus];"
              "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];"
              f"[2:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={total:.3f}[k];"
              "[mus][k]sidechaincompress=threshold=0.03:ratio=2.2:attack=30:release=350:makeup=1,asplit[d][dd];"
              "[v][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84[m];"
              "[m]loudnorm=I=-14:TP=-1.5:LRA=9[a]")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-i", arq, "-i", voz,
                        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "copy",
                        "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida,
                        "-map", "[dd]", "-t", f"{total:.3f}", MEDIDA], check=True)
        sob_voz = lufs(["-t", f"{total - 1.2:.3f}", "-i", MEDIDA])
        os.remove(MEDIDA)
        print(f"{ad}: faixa {faixa} desde {inicio:.2f}s, batida no {t_imp:.2f}s, ganho {ganho:+.1f} dB, música sob a voz {sob_voz:.1f} LUFS, mix {lufs(['-i', saida]):.1f} LUFS")


if __name__ == "__main__":
    main()
