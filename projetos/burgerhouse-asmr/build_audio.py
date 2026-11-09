"""Mixa o ASMR original dos takes (assets/audio/asmr.wav), sem a voz da equipe.

Os stems vêm do Demucs (htdemucs) rodado sobre cada trecho bruto: usa bateria + baixo + outros, ou seja, tudo
menos a voz. Cada plano toca o som do próprio take, igualado em volume, com cortes suaves. Um leito baixo de
chapa chiando corre por baixo do vídeo todo. Quando a narração entra, o ASMR abaixa (ducking).
Uso: python build_audio.py <pasta_dos_stems>   (ex.: .../htdemucs)
"""
import os
import subprocess
import sys

import numpy as np

from build_base import END, SHOTS, window
from tempos import VO_START

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
ALVO_DB = -22.0    # volume de cada plano na abertura
LEITO_DB = -36.0   # chiado de fundo contínuo
DUCK_DB = -16.0    # quanto o ASMR abaixa sob a voz


def load(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def sem_voz(stems, name):
    d = os.path.join(stems, name)
    parts = [load(os.path.join(d, k + ".wav")) for k in ("drums", "bass", "other")]
    n = min(len(p) for p in parts)
    return sum(p[:n] for p in parts)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def ganho(x, alvo):
    return x * 10 ** ((alvo - rms_db(x)) / 20)


def main(stems):
    total = int(END * SR)
    mix = np.zeros((total, 2), np.float32)
    # leito de chapa em loop com cruzamento de 0,5 s
    leito = ganho(sem_voz(stems, "chapa_3946"), LEITO_DB)
    xf = int(0.5 * SR)
    pos = 0
    while pos < total:
        seg = leito.copy()
        seg[:xf] *= np.linspace(0, 1, xf)[:, None]
        seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
        n = min(len(seg), total - pos)
        mix[pos:pos + n] += seg[:n]
        pos += len(seg) - xf
    # som de cada plano
    fade = int(0.03 * SR)
    for i, (_, _, _, _, aud, a0) in enumerate(SHOTS):
        if not aud:
            continue
        t0, t1 = window(i)
        src = sem_voz(stems, aud)
        clip = src[int(a0 * SR):int((a0 + t1 - t0 + 0.06) * SR)].copy()
        clip = ganho(clip, ALVO_DB)
        clip[:fade] *= np.linspace(0, 1, fade)[:, None]
        clip[-fade:] *= np.linspace(1, 0, fade)[:, None]
        p0 = int(t0 * SR)
        n = min(len(clip), total - p0)
        mix[p0:p0 + n] += clip[:n]
    # nivela cada plano da abertura no mesmo volume (rampas de 80 ms entre planos)
    rmp = int(0.08 * SR)
    g = np.ones(total, np.float32)
    for i, (_, _, _, t0s, aud, _) in enumerate(SHOTS):
        t0, t1 = window(i)
        if t0 >= VO_START - 0.2:
            break
        a, b = int(t0 * SR), int(min(t1, VO_START - 0.2) * SR)
        g[a:b] = 10 ** ((ALVO_DB - rms_db(mix[a:b])) / 20)
    k = np.ones(rmp, np.float32) / rmp
    g = np.convolve(g, k, mode="same").astype(np.float32)
    mix *= g[:, None]
    # ducking sob a narração (rampa de 0,4 s)
    env = np.ones(total, np.float32)
    d0, ramp = int((VO_START - 0.2) * SR), int(0.4 * SR)
    duck = 10 ** (DUCK_DB / 20)
    env[d0:d0 + ramp] = np.linspace(1, duck, ramp)
    env[d0 + ramp:] = duck
    mix *= env[:, None]
    mix[-int(0.6 * SR):] *= np.linspace(1, 0, int(0.6 * SR))[:, None]
    mix = np.clip(mix, -0.98, 0.98)
    out = os.path.join(HERE, "assets", "audio", "asmr.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", out],
                   input=mix.tobytes(), check=True)
    print(f"asmr.wav: {total / SR:.2f}s | abertura {rms_db(mix[:int(VO_START * SR)]):.1f} dB | sob a voz {rms_db(mix[int(VO_START * SR):]):.1f} dB")


if __name__ == "__main__":
    main(sys.argv[1])
