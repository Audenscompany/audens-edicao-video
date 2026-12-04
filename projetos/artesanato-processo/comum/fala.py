"""Monta uma peça falada a partir de trechos dos takes do lote 2 (Ronaldo explicando enquanto faz a pizza).
Cada trecho (take, início, fim) entra com a imagem ORIGINAL do take (sem zoom, sem filtro) e a voz do mesmo instante.
Voz: stem "vocals" do Demucs (tira o barulho da cozinha) quando existir em ../artesanato/takes2/sep, senão o áudio do take.
Fim de cada trecho pelo som (a última palavra do Whisper termina cedo), início 0,06 s antes da primeira palavra.
Gera assets/footage/base.mp4, assets/audio/fala.wav e fala_palavras.json (tempo de cada palavra já na linha do tempo final)."""
import json
import os
import subprocess

import numpy as np

FPS, SR = 30, 48000
TAKES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "artesanato", "takes2")


def pcm(src, a=None, d=None, ch=1, sr=SR):
    args = ["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", f"{a:.3f}", "-t", f"{d:.3f}"] if a is not None else []) + ["-i", src, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(args, capture_output=True).stdout, np.float32)


def palavras(take, a, b):
    out = []
    for s in json.load(open(os.path.join(TAKES, "transcricoes", f"C_IMG_{take}.json"), encoding="utf-8")):
        for w, s0, e0, p in s["w"]:
            if a - 0.05 <= s0 < b - 0.01:
                out.append([w.strip(), s0, e0])
    return out


def voz(take):
    v = os.path.join(TAKES, "sep", "htdemucs", take, "vocals.wav")
    return v if os.path.exists(v) else os.path.join(TAKES, take + ".mp4")


def fim_pelo_som(take, b, folga=0.35):
    """Estende o fim até a voz cair abaixo de -40 dB (máx. +folga s)."""
    y = pcm(voz(take), b - 0.05, folga + 0.1, sr=16000)
    if len(y) < 160:
        return b + 0.12
    db = 20 * np.log10(np.sqrt(np.mean(y[: len(y) // 160 * 160].reshape(-1, 160) ** 2, axis=1)) + 1e-9)
    for k in range(5, len(db)):
        if db[k] < -40:
            return b - 0.05 + k * 0.01 + 0.06
    return b + folga


def montar(trechos, pasta, fim_extra=0.0, final=None):
    """trechos: [(take, a, b)] com a = início da 1ª palavra e b = fim da última (tempos do take).
    fim_extra: segundos de imagem depois da última fala (o último take continua rodando, sem voz)."""
    foot = os.path.join(pasta, "assets", "footage"); aud = os.path.join(pasta, "assets", "audio")
    os.makedirs(foot, exist_ok=True); os.makedirs(aud, exist_ok=True)
    pos, paths, partes, mapa, quadros = 0.0, [], [], [], 0
    for i, t in enumerate(trechos):
        take, a, b = t[:3]
        a0 = max(a - 0.06, 0); b0 = t[3] if len(t) > 3 else fim_pelo_som(take, b)   # 4º valor: fim fixo (a próxima palavra cola)
        extra = fim_extra if i == len(trechos) - 1 else 0.0
        fr = round((pos + b0 - a0 + extra) * FPS) - quadros          # quadros inteiros, sem escorregar
        dur = fr / FPS; quadros += fr
        o = os.path.join(foot, f"seg_{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a0:.3f}", "-i", os.path.join(TAKES, take + ".mp4"), "-an",
                        "-vf", "tpad=stop_mode=clone:stop_duration=8,setsar=1,format=yuv420p", "-frames:v", str(fr), "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o)
        y = pcm(voz(take), a0, b0 - a0)
        n = int(0.012 * SR); y = y.copy()
        if len(y) > 2 * n:
            y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
        seg = np.zeros(int(round(dur * SR)), np.float32); seg[:min(len(y), len(seg))] = y[:len(seg)]
        partes.append(seg)
        for w, s0, e0 in palavras(take, a, b):
            s0 = max(s0, a)   # palavra que o Whisper esticou para antes do corte começa no corte
            mapa.append({"w": w, "s": round(pos + s0 - a0, 3), "e": round(pos + e0 - a0, 3), "trecho": i})
        pos += dur
    if final:   # (take, início, duração): plano sem voz depois da última fala (pizza pronta, fechamento)
        take, ss, d = final
        fr = round((pos + d) * FPS) - quadros; quadros += fr
        o = os.path.join(foot, f"seg_{len(paths):02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", os.path.join(TAKES, take + ".mp4"), "-an",
                        "-vf", "tpad=stop_mode=clone:stop_duration=8,setsar=1,format=yuv420p", "-frames:v", str(fr), "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "14", o], check=True)
        paths.append(o); partes.append(np.zeros(int(round(fr / FPS * SR)), np.float32)); pos += fr / FPS
    lst = os.path.join(foot, "lista.txt")
    open(lst, "w").writelines("file '" + os.path.basename(p) + "'\n" for p in paths)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS), "-c:v", "libx264",
                    "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(foot, "base.mp4")], check=True)
    y = np.concatenate(partes)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "2", os.path.join(aud, "fala.wav")], input=y.tobytes(), check=True)
    json.dump(mapa, open(os.path.join(pasta, "fala_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    cortes = []; acc = 0.0
    print(f"base {pos:.2f} s, {len(trechos)} trechos, {len(mapa)} palavras")
    return pos, mapa
