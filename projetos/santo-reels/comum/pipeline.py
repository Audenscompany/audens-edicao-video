"""Peças comuns dos stories da Tia Penha (copiado de doguito-stories): narração, base de vídeo e fechamento de áudio.

A edição segue a voz: primeiro prepara a narração, depois corta os planos nos tempos das palavras.
"""
import json
import os
import subprocess

import numpy as np

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAKES = os.path.join(RAIZ, "takes")
BRUTOS = os.path.join(RAIZ, "..", "..", "materiais_brutos", "tiapenha")
FPS = 30
SR = 48000
ESTAB = 30  # suavização do vidstab em quadros (1 s); 0 desliga. Santo v2 (11/11/2026): 15 (0,5 s) deixou tremor visível,
            # "quero uma estabilização melhor". Por plano: dict(..., estab=N)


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


def enquadrar(z, pontos, dur, alvo_y=0.5):
    """Recorte 9:16 que mantém o lanche no centro do quadro (pedido do Lucas na v3 da Tia Penha, 11/11/2026: "os
    hambúrgueres estão meio fora de enquadramento"). z: aproximação em relação à altura do take. pontos: lista de
    (fração do plano 0-1, cx, cy), o centro do lanche em coordenadas 0-1 do take já estabilizado (marcado na base de
    conferência ENQ_DEBUG=1). Entre os pontos o centro anda em linha reta, então o recorte acompanha câmera que gira."""
    def serie(k):
        pts = [(q[0] * dur, q[1 + k]) for q in pontos]
        expr = f"{pts[-1][1]}"
        for (t0, a), (t1, b) in reversed(list(zip(pts, pts[1:]))):
            expr = f"if(lt(t,{t1:.3f}),{a}+({b}-{a})*(t-{t0:.3f})/{max(t1 - t0, 1e-3):.3f},{expr})"
        return expr
    h = f"ih/{z}"
    w = f"ih/{z}*9/16"
    x = f"max(0,min(iw-ow,({serie(0)})*iw-ow/2))"
    y = f"max(0,min(ih-oh,({serie(1)})*ih-oh*{alvo_y}))"
    return f"crop=w='{w}':h='{h}':x='{x}':y='{y}',scale=1080:1920:flags=lanczos"


def montar_base(ad, planos, fim, saida="base.mp4", grade=None):  # sem filtro de cor (regra 15)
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
        debug = os.environ.get("ENQ_DEBUG")
        if p.get("quadro") and not debug:
            # O recorte que centraliza o lanche vem ANTES da estabilização: o crop anda em pixels inteiros e, depois dele,
            # o vidstab (interpolação bicúbica) alisa esses degraus junto com a tremida da mão (Tia Penha v4).
            vf.append(enquadrar(*p["quadro"], dur=n / FPS))
        estab = p.get("estab", ESTAB)
        if estab:
            # Estabilização em 2 passadas (vidstab). smoothing de 0,5 s tira o tremor da mão e mantém o movimento de
            # câmera intencional; optzoom esconde as bordas.
            # Pedido do Lucas na v2 da Tia Penha (11/11/2026): "melhora a estabilização".
            # tripe=True (Santo v2): lanche parado, câmera de mão. O vidstab trava a câmera no 1º quadro (tripod) em vez de só
            # suavizar; tirou o balanço que sobrava nos planos de prato.
            tripe = ":tripod=1" if p.get("tripe") else ""
            trf = f"p{i:02d}.trf"  # caminho relativo: o "C:" quebraria a sintaxe do filtro
            subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{p['ini']:.3f}", "-i", src,
                            "-an", "-vf", ",".join(vf + [f"vidstabdetect=shakiness=10:accuracy=15:stepsize=4{tripe}:result={trf}"]),
                            "-frames:v", str(n), "-f", "null", "-"], cwd=tmp, check=True)
            vf += [f"vidstabtransform=input={trf}:smoothing={estab}{tripe}:optzoom=1:interpol=bicubic",
                   "unsharp=5:5:0.8:5:5:0"]  # devolve o detalhe que a interpolação tira (só nitidez, sem mexer na cor)
        if debug:
            # Base de conferência: só estabilizada, sem recorte, com grade 10x10 para marcar onde o lanche está.
            vf += ["scale=1080:1920", "drawgrid=w=iw/10:h=ih/10:t=2:c=white@0.6"]
        elif p.get("quadro"):
            pass  # já recortado antes da estabilização
        elif p.get("vf"):
            vf.append(p["vf"])
        if grade:
            vf.append(grade)
        vf += ["tpad=stop_mode=clone:stop_duration=3", "format=yuv420p"]
        out = os.path.join(tmp, f"p{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{p['ini']:.3f}", "-i", src,
                        "-an", "-vf", ",".join(vf), "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", out],
                       cwd=tmp, check=True)
        if estab:
            os.remove(os.path.join(tmp, trf))
        lista.append((out, n))
    # Junta decodificando quadro a quadro num encoder só, a 30 fps exatos. O concat com "-c copy" deixava dois quadros
    # com o mesmo tempo na emenda de dois planos e o render do HyperFrames segurava a imagem ~0,1 s (Tia Penha, 11/11/2026).
    W, H = 1080, 1920
    tam = W * H * 3 // 2
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p",
                            "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15",
                            "-g", str(FPS), "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(pasta, saida)], stdin=subprocess.PIPE)
    total = 0
    for out, n in lista:
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", out, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                             capture_output=True, check=True).stdout
        quadros = [raw[k:k + tam] for k in range(0, len(raw) - tam + 1, tam)]
        if len(quadros) != n:
            print(f"  ATENÇÃO {os.path.basename(out)}: {len(quadros)} quadros, esperado {n}")
        for q in (quadros + [quadros[-1]] * n)[:n]:
            enc.stdin.write(q)
        total += n
        os.remove(out)
    enc.stdin.close()
    enc.wait()
    os.rmdir(tmp)
    print(f"{ad}: base pronta, {len(planos)} planos, {total} quadros, {fim:.2f}s")
