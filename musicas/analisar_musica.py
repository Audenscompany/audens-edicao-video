"""Mede BPM, batidas, compassos e volume de cada música e atualiza o catalogo.csv.

Para cada faixa grava ao lado um <nome>.batidas.json com os tempos em segundos, usado para cortar na batida.
No catálogo só preenche bpm, duração e lufs; os campos escritos à mão (título, fonte, licença...) ficam como estão.
Faixa nova entra no catálogo com o clima tirado da pasta (faixas/<clima>/).
Uso: python analisar_musica.py [arquivo ou pasta ...]   (sem argumento: analisa tudo em faixas/)
     --clique       grava <nome>.clique.wav com um tique em cada batida, para conferir de ouvido
     --bpm 75       quando o BPM sai pela metade, pelo dobro ou em 3/4 do certo
     --meio-tempo   quando os tiques caem entre as batidas (contratempo)
"""
import csv
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FAIXAS = os.path.join(HERE, "faixas")
CATALOGO = os.path.join(HERE, "catalogo.csv")
EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac")
COLUNAS = ["arquivo", "clima", "titulo", "artista", "fonte", "licenca", "comprovante",
           "bpm", "duracao", "lufs", "tem_voz", "usado_em", "observacoes"]
AUTOMATICAS = ("bpm", "duracao", "lufs")
SR = 22050
HOP = 512
NFFT = 2048
FPS = SR / HOP          # quadros por segundo do envelope (~43)
BPM_MIN, BPM_MAX = 60, 200
BPM_CENTRO = 115        # tempo mais provável quando a música permite dobro/metade
ATRASO = 0.07           # do início do quadro até o ataque (medido com batidas sintéticas de 95 a 170 BPM)
COMPASSOS_TRECHO = 8    # tamanho do "trecho mais forte" (8 compassos ≈ 15 s a 128 BPM)


def load(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(r, np.float32).copy()


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    return float(m[-1]) if m else None


def envelopes(x):
    """Fluxo espectral (aumento de energia quadro a quadro): geral e só dos graves (bumbo/baixo)."""
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    spec = np.abs(np.fft.rfft(x[idx] * np.hanning(NFFT), axis=1))
    logs = np.log1p(100 * spec)
    flux = np.maximum(np.diff(logs, axis=0, prepend=logs[:1]), 0)
    graves = int(150 * NFFT / SR)
    env, low = flux.sum(axis=1), flux[:, :graves].sum(axis=1)
    k = int(FPS)  # tira a média local de 1 s para sobrar só os ataques
    env = np.maximum(env - np.convolve(env, np.ones(k) / k, mode="same"), 0)
    return env / (env.std() + 1e-9), low / (low.std() + 1e-9)


def tempo(env, bpm_aprox=None):
    """Período da batida, em quadros, pela autocorrelação do envelope com preferência perto de BPM_CENTRO.

    Com bpm_aprox (ouvido à mão) a busca fica presa perto dele: resolve quando sai metade ou dobro.
    """
    e = env - env.mean()
    ac = np.correlate(e, e, mode="full")[len(e) - 1:]
    ac = np.maximum(ac / ac[0], 0)
    lags = np.arange(int(FPS * 60 / BPM_MAX), int(FPS * 60 / BPM_MIN) + 1)
    bpms = 60 * FPS / lags
    centro, largura = (bpm_aprox, 0.1) if bpm_aprox else (BPM_CENTRO, 0.5)
    peso = np.exp(-0.5 * (np.log2(bpms / centro) / largura) ** 2)

    def pico(lag):  # maior correlação perto de um lag fracionário (±1 quadro)
        k = int(round(lag))
        return ac[max(k - 1, 0):k + 2].max() if k + 1 < len(ac) else 0.0

    # o período certo também se repete em 2x, 3x e 4x (compasso) e se divide em colcheias (L/2). O 3+3+2 do funk e
    # do reggaeton cria um falso período de 3/4 da batida, que não se divide em colcheias nem fecha o compasso
    pente = np.array([sum(pico(m * L) / m ** 0.5 for m in (0.5, 1, 2, 3, 4)) for L in lags])
    i = int(np.argmax(pente * peso))
    lag = float(lags[i])
    if 0 < i < len(lags) - 1:  # refina entre quadros (parábola nos vizinhos)
        a, b, c = ac[lags[i - 1]], ac[lags[i]], ac[lags[i + 1]]
        if a - 2 * b + c != 0:
            lag += 0.5 * (a - c) / (a - 2 * b + c)
    return lag


def batidas(env, periodo, rigidez=100.0):
    """Programação dinâmica (Ellis, 2007): cada batida cai num ataque forte e longe ~1 período da anterior."""
    n = len(env)
    score = env.copy()
    prev = np.full(n, -1)
    voltas = np.arange(-int(round(2 * periodo)), -int(round(periodo / 2)) + 1)
    custo = -rigidez * np.log(-voltas / periodo) ** 2
    for t in range(n):
        j = t + voltas
        ok = j >= 0
        if not ok.any():
            continue
        cand = score[j[ok]] + custo[ok]
        k = int(np.argmax(cand))
        if cand[k] > 0:
            score[t] += cand[k]
            prev[t] = j[ok][k]
    # começa da batida de maior pontuação no último período e volta pela cadeia
    fim = n - 1 - int(np.argmax(score[::-1][:int(periodo) + 1]))
    out = [fim]
    while prev[out[-1]] >= 0:
        out.append(prev[out[-1]])
    return np.array(out[::-1])


def clique(path, x, t_bat, t_comp):
    """<nome>.clique.wav: a música mais baixa com um tique em cada batida (mais grave no 1 do compasso)."""
    t = np.arange(int(0.03 * SR)) / SR
    out = x * 0.5
    for tempos, freq in ((t_bat, 2000), (t_comp, 1000)):
        tique = np.sin(2 * np.pi * freq * t) * np.exp(-t * 150) * 0.5
        for s in tempos:
            a = int(s * SR)
            n = min(len(tique), len(out) - a)
            out[a:a + n] += tique[:n]
    destino = os.path.splitext(path)[0] + ".clique.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", destino],
                   input=np.clip(out, -1, 1).astype(np.float32).tobytes(), check=True)


def analisar(path, bpm_aprox=None, meio_tempo=False, com_clique=False):
    x = load(path)
    env, low = envelopes(x)
    periodo = tempo(env, bpm_aprox)
    # o bumbo marca a batida; chimbal e caixa no contratempo puxariam a batida meio tempo para o lado
    b = batidas(env + low, periodo)
    if meio_tempo:  # correção à mão quando a grade caiu no contratempo
        b = b[b + int(round(periodo / 2)) < len(env)] + int(round(periodo / 2))
    # o "1" do compasso é a fase (de 4) onde os graves batem mais forte
    fase = int(np.argmax([low[b[f::4]].mean() if len(b[f::4]) else 0 for f in range(4)]))
    t_bat = b / FPS + ATRASO
    t_comp = t_bat[fase::4]
    # trecho mais forte: janela de 8 compassos com maior volume
    trecho = None
    if len(t_comp) > COMPASSOS_TRECHO:
        rms = [np.sqrt(np.mean(x[int(t_comp[i] * SR):int(t_comp[i + COMPASSOS_TRECHO] * SR)] ** 2))
               for i in range(len(t_comp) - COMPASSOS_TRECHO)]
        i = int(np.argmax(rms))
        trecho = [round(float(t_comp[i]), 3), round(float(t_comp[i + COMPASSOS_TRECHO]), 3)]
    if com_clique:
        clique(path, x, t_bat, t_comp)
    return {
        "arquivo": os.path.basename(path),
        "duracao": round(len(x) / SR, 2),
        "bpm": round(60 * FPS / periodo, 1),
        "lufs": lufs(path),
        "batidas": [round(float(t), 3) for t in t_bat],
        "compassos": [round(float(t), 3) for t in t_comp],
        "trecho_mais_forte": trecho,
    }


def ler_catalogo():
    if not os.path.exists(CATALOGO):
        return []
    with open(CATALOGO, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def salvar_catalogo(linhas):
    # ";" e números sem casa decimal para o Excel em português abrir certo
    with open(CATALOGO, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, COLUNAS, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(linhas, key=lambda r: r["arquivo"]))


def faixas_em(alvos):
    for a in alvos:
        if os.path.isdir(a):
            for raiz, _, nomes in os.walk(a):
                yield from (os.path.join(raiz, n) for n in sorted(nomes) if n.lower().endswith(EXT))
        elif a.lower().endswith(EXT):
            yield a


def main(alvos, bpm_aprox=None, meio_tempo=False, com_clique=False):
    linhas = {r["arquivo"]: r for r in ler_catalogo()}
    for path in faixas_em(alvos or [FAIXAS]):
        path = os.path.abspath(path)
        r = analisar(path, bpm_aprox, meio_tempo, com_clique)
        with open(os.path.splitext(path)[0] + ".batidas.json", "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        rel = os.path.relpath(path, HERE).replace("\\", "/")
        if rel.startswith(".."):  # fora da biblioteca: só grava o .batidas.json
            print(f"{path}: {r['bpm']} BPM | {r['duracao']} s | {r['lufs']} LUFS | {len(r['batidas'])} batidas")
            continue
        linha = linhas.setdefault(rel, {c: "" for c in COLUNAS} | {"arquivo": rel})
        if not linha["clima"] and rel.startswith("faixas/") and rel.count("/") >= 2:
            linha["clima"] = rel.split("/")[1]
        m, s = divmod(round(r["duracao"]), 60)
        linha.update(bpm=str(round(r["bpm"])), duracao=f"{m}:{s:02d}",
                     lufs="" if r["lufs"] is None else str(round(r["lufs"])))
        t = r["trecho_mais_forte"]
        print(f"{rel}: {r['bpm']} BPM | {linha['duracao']} | {linha['lufs']} LUFS | "
              f"{len(r['batidas'])} batidas | trecho forte {t[0] if t else '-'}–{t[1] if t else '-'} s")
        if not linha["licenca"]:
            print("  ! sem licença no catálogo: preencher antes de usar em vídeo de cliente")
    if linhas:
        salvar_catalogo(list(linhas.values()))


if __name__ == "__main__":
    args = sys.argv[1:]
    bpm = None
    if "--bpm" in args:
        i = args.index("--bpm")
        bpm = float(args[i + 1])
        del args[i:i + 2]
    flags = {a for a in args if a.startswith("--")}
    main([a for a in args if a not in flags], bpm, "--meio-tempo" in flags, "--clique" in flags)
