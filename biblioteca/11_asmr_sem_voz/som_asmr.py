"""Som do ASMR sem voz (biblioteca 11): só o som original dos takes, sem a fala da equipe, nivelado por plano.
Copiado do rubin-asmr/build.py (Rubi'n ASMR v2, aprovado em 09/11/2026).

Passo 1 · tirar o áudio dos takes sem baixar o vídeo (Drive: o ffmpeg lê da URL e grava só o .wav):
    ffmpeg -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=<ID>" -vn -ac 2 -ar 44100 raw/<take>.wav
Passo 2 · separar a voz com o Demucs do runtime do VoiceStudio:
    "$APPDATA/VoiceStudio/runtime/project/.venv/Scripts/python.exe" -m demucs -n htdemucs -o sep raw/*.wav
Passo 3 · juntar tudo menos a voz (bateria + baixo + outros) em assets/audio/sem_voz/<take>.wav:
    ffmpeg -i sep/htdemucs/<t>/drums.wav -i .../bass.wav -i .../other.wav -filter_complex amix=inputs=3:normalize=0 sem_voz/<t>.wav
Passo 4 · no build.py do projeto:
    from som_asmr import mixar
    SHOTS = [("5492", 1.4, 2.0, 1.10, 1.0, -21), ...]   # (take, início, duração, zoom inicial, zoom final, nível em dB)
    mixar(SHOTS, "assets/audio/sem_voz", leito="5483", saida="assets/audio/asmr.wav")

Conferir: transcrever o asmr.wav com o faster-whisper. Palavra solta ("Tchau", "Obrigado") em cima de chiado costuma ser
alucinação: medir o stem vocals.wav daquele trecho; abaixo de ~-55 dB não tem fala.
"""
import os
import subprocess

import numpy as np

SR = 44100


def carregar(p):
    # passa-alta em 90 Hz: tira o ronco da coifa e deixa o chiado
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-af", "highpass=f=90:poles=2", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def mixar(shots, pasta_sem_voz, leito, saida, leito_db=-36, fim_fade=1.0):
    inicios = [0.0]
    for s in shots:
        inicios.append(inicios[-1] + s[2])
    total = int(inicios[-1] * SR)
    mix = np.zeros((total, 2), np.float32)
    # leito baixo e contínuo de chapa (take de chapa vazia), em loop com cruzamento de 0,5 s: sem buraco entre planos
    base = carregar(os.path.join(pasta_sem_voz, f"{leito}.wav"))
    base *= 10 ** ((leito_db - rms_db(base)) / 20)
    xf, pos = int(0.5 * SR), 0
    while pos < total:
        seg = base.copy()
        seg[:xf] *= np.linspace(0, 1, xf)[:, None]
        seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
        n = min(len(seg), total - pos)
        mix[pos:pos + n] += seg[:n]
        pos += len(seg) - xf
    # cada plano toca o som do próprio take, no mesmo trecho da imagem, nivelado e com 40 ms de cruzamento
    fade = int(0.04 * SR)
    for i, (n, ss, d, _, _, alvo) in enumerate(shots):
        src = carregar(os.path.join(pasta_sem_voz, f"{n}.wav"))
        clip = src[int(ss * SR):int((ss + d) * SR) + fade].copy()
        if len(clip) < int(d * SR) + fade:
            clip = np.concatenate([clip, np.zeros((int(d * SR) + fade - len(clip), 2), np.float32)])
        clip *= 10 ** ((alvo - rms_db(clip)) / 20)
        clip[:fade] *= np.linspace(0, 1, fade)[:, None]
        clip[-fade:] *= np.linspace(1, 0, fade)[:, None]
        p0 = max(int(inicios[i] * SR) - fade // 2, 0)
        k = min(len(clip), total - p0)
        mix[p0:p0 + k] += clip[:k]
    mix[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))[:, None]
    mix[-int(fim_fade * SR):] *= np.linspace(1, 0.0, int(fim_fade * SR))[:, None]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", saida], input=mix.tobytes(), check=True)
    print(os.path.basename(saida), round(inicios[-1], 2), "s | por plano (dB):",
          [round(rms_db(mix[int(inicios[i] * SR):int(inicios[i + 1] * SR)])) for i in range(len(shots))])
    return inicios


def exportar(render, asmr, saida):
    """O render do HyperFrames sai mais baixo (~-20 LUFS): troca o áudio pelo asmr.wav e fecha em ~-15,7 LUFS."""
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", render, "-i", asmr, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", saida], check=True)
