"""Peças comuns dos 3 stories da Doguito: narração, base de vídeo e fechamento de áudio.

A edição segue a voz: primeiro prepara a narração, depois corta os planos nos tempos das palavras.
"""
import json
import os
import subprocess

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKES = os.path.join(RAIZ, "takes")
BRUTOS = os.path.join(RAIZ, "..", "..", "materiais_brutos", "doguito")
FPS = 30
SR = 48000


def _pcm(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def _db(a, win):
    n = len(a) // win * win
    return 20 * np.log10(np.sqrt(np.mean(a[:n].reshape(-1, win) ** 2, axis=1)) + 1e-9)


def preparar_narracao(ad, wav, palavras_json, max_pausa=0.45, nova_pausa=0.25, inicio=0.0):
    """Só encurta silêncio anormal (fala de gente, sem picotar) e tira o estalo/silêncio do começo.
    O fim vem do som: último trecho acima do limiar + 0,2 s, nunca do fim da palavra do whisper."""
    a = _pcm(wav)
    win = int(0.01 * SR)
    db = _db(a, win)
    voz = db > -38
    # estalo antes da primeira palavra: som que acaba antes de 0,7 s seguido de >= 40 ms de vale
    primeiro = int(np.argmax(voz))
    k = primeiro
    while k < len(db) and db[k] >= -40:
        k += 1
    j = k
    while j < len(db) and db[j] < -35:
        j += 1
    corte_ini = max(primeiro - 3, 0) * 0.01
    if k * 0.01 < 0.7 and (j - k) >= 4 and j < len(db):
        corte_ini = max(j - 3, 0) * 0.01
        print(f"{ad}: ruído inicial {primeiro * .01:.2f}-{k * .01:.2f}s removido")
    fim = min((np.where(voz)[0][-1] + 1) * 0.01 + 0.2, len(a) / SR)

    cortes = [(0.0, corte_ini)]
    i, n = int(corte_ini * 100), int(fim * 100) - 25
    while i < n:
        if not voz[i]:
            q = i
            while q < n and not voz[q]:
                q += 1
            if (q - i) * 0.01 > max_pausa:
                cortes.append(((i * 0.01) + nova_pausa / 2, (q * 0.01) - nova_pausa / 2))
            i = q
        else:
            i += 1

    def novo(t):
        return t - sum(min(max(t - c0, 0), c1 - c0) for c0, c1 in cortes)

    pedacos, pos, fade = [], 0.0, int(0.006 * SR)
    for c0, c1 in cortes[1:] + [(fim, fim)]:
        pass
    pos = corte_ini
    for c0, c1 in cortes[1:] + [(fim, fim)]:
        seg = a[int(pos * SR):int(c0 * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade)
            seg[-fade:] *= np.linspace(1, 0, fade)
        pedacos.append(seg)
        pos = c1
    out = np.concatenate(pedacos)
    if inicio:
        out = np.concatenate([np.zeros(int(inicio * SR), np.float32), out])
    pasta = os.path.join(RAIZ, ad)
    dst = os.path.join(pasta, "assets", "audio", "narracao.wav")
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "loudnorm=I=-16:TP=-2:LRA=7", "-ar", str(SR), "-ac", "2", dst], input=pcm, check=True)
    palavras = json.load(open(palavras_json, encoding="utf-8"))
    for p in palavras:
        p["s"] = round(novo(p["s"]) + inicio, 3)
        p["e"] = round(novo(p["e"]) + inicio, 3)
    json.dump(palavras, open(os.path.join(pasta, "narracao_palavras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    dur = len(out) / SR
    print(f"{ad}: {len(a) / SR:.2f}s -> {dur:.2f}s, {len(cortes) - 1} pausas encurtadas")
    return dur


class Tempos:
    """start('palavra', n) devolve o início da n-ésima ocorrência (1 = primeira) na narração."""

    def __init__(self, ad):
        self.p = json.load(open(os.path.join(RAIZ, ad, "narracao_palavras.json"), encoding="utf-8"))

    @staticmethod
    def _limpa(w):
        return w.lower().strip('.,!?:;"')

    def idx(self, w, n=1):
        achadas = [i for i, x in enumerate(self.p) if self._limpa(x["w"]) == w]
        return achadas[n - 1]

    def start(self, w, n=1):
        return self.p[self.idx(w, n)]["s"]

    def end(self, w, n=1):
        return self.p[self.idx(w, n)]["e"]


def montar_base(ad, planos, fim, saida="base.mp4", grade="eq=saturation=1.07:contrast=1.03"):
    """planos: dicts com take, ini (segundo no take), t (instante do corte na linha do tempo) e, opcionais,
    vel (velocidade), vf (filtro extra). Cada plano vai até o próximo. Se faltar material, avisa: congelar é erro."""
    pasta = os.path.join(RAIZ, ad, "assets", "footage")
    tmp = os.path.join(pasta, "_planos")
    os.makedirs(tmp, exist_ok=True)
    lista = []
    for i, p in enumerate(planos):
        t1 = planos[i + 1]["t"] if i + 1 < len(planos) else fim
        n = round(t1 * FPS) - round(p["t"] * FPS)
        vel = p.get("vel", 1.0)
        src = p["take"] if os.path.exists(p["take"]) else os.path.join(TAKES, p["take"] + ".mp4")
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
        precisa = n / FPS * vel
        if p["ini"] + precisa > dur + 0.02:
            print(f"  ATENÇÃO plano {i} {p['take']}: precisa {p['ini'] + precisa:.2f}s, take tem {dur:.2f}s")
        vf = [f"setpts=(PTS-STARTPTS)/{vel}", f"fps={FPS}"]
        if src.lower().endswith(".mov"):
            vf.append("scale=1080:1920:flags=lanczos")
        if p.get("vf"):
            vf.append(p["vf"])
        if grade:
            vf.append(grade)
        vf += ["tpad=stop_mode=clone:stop_duration=3", "format=yuv420p"]
        out = os.path.join(tmp, f"p{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{p['ini']:.3f}", "-i", src,
                        "-an", "-vf", ",".join(vf), "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", out], check=True)
        lista.append(out)
    txt = os.path.join(tmp, "lista.txt")
    with open(txt, "w") as f:
        for o in lista:
            f.write(f"file '{os.path.basename(o)}'\n")
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", txt,
                    "-c", "copy", "-movflags", "+faststart", os.path.join(pasta, saida)], check=True)
    for o in lista:
        os.remove(o)
    os.remove(txt)
    os.rmdir(tmp)
    print(f"{ad}: base pronta, {len(planos)} planos, {fim:.2f}s")
