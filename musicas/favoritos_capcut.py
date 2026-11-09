"""Monta a pasta de favoritas do CapCut com ligação EXATA título -> arquivo.

Como funciona: o key_value.json de um projeto do CapCut lista as músicas adicionadas (materialId, materialName,
materialThirdcategory "Favoritos"), e no Cache/music/downLoadcfg o campo "hex" de cada mp3 é o md5 do materialId.
Então md5(materialId) -> arquivo do cache, sem depender de duração nem de som.

Para atualizar: no CapCut, adicione (botão +) as favoritas num projeto e rode
    python favoritos_capcut.py "<pasta do projeto em User Data/Projects/com.lveditor.draft>"
Ele copia os mp3 que faltarem para faixas/, mede o BPM (medir_capcut), move os arquivos no Drive
(02 - MÚSICAS/CAPCUT: favoritas em "00 - ★ FAVORITOS DO ARTHUR/<tema>/", o resto na pasta do estilo),
refaz favoritas_capcut/ e o capcut_ritmos.csv. Tema e artista vêm de favoritos_titulos.json (pelos prints)."""
import csv
import hashlib
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import medir_capcut as mc  # noqa: E402

CAP = r"C:\Users\pes1m\AppData\Local\CapCut\User Data"
CACHE = os.path.join(CAP, "Cache", "music")
DST = "G:/Meu Drive/ANÚNCIOS ASSESSORADOS/🔒AUDENS EDIÇÃO DE VÍDEO/02 - MÚSICAS/CAPCUT"
FAV = "00 - ★ FAVORITOS DO ARTHUR"
CSV = os.path.join(AQUI, "capcut_ritmos.csv")
LOCAL_FAV = os.path.join(AQUI, "favoritas_capcut")
PASTA = {"funk": "Funk", "pop": "Pop", "eletronica": "Eletrônica", "hip hop e trap": "Hip hop e trap", "lo-fi": "Lo-fi",
         "rock": "Rock", "acustico": "Acústico", "sertanejo": "Sertanejo", "latino e reggaeton": "Latino e reggaeton",
         "jazz e soul": "Jazz e soul", "cinematografico": "Cinematográfico", "calmo e piano": "Calmo e piano",
         "alegre (ukulele e assobio)": "Alegre (ukulele e assobio)", "forro piseiro": "Forró piseiro",
         "italiana (pizzaria)": "Italiana (pizzaria)"}
ARTISTA_ORIGINAL = {"Ni Li De Gang Qin Shi": "逆理的钢琴师", "Wu Hou Ye": "武侯爷"}


def mmss(s):
    s = int(round(s))
    return f"{s // 60}m{s % 60:02d}s"


def ritmo(b):
    return "lenta" if b < 90 else "média" if b < 110 else "animada" if b < 130 else "acelerada"


def limpo(t):
    return re.sub(r'[<>:"/\\|?*]', "", t).strip().rstrip(".")


def seg(t):
    a, b = t.split(":")
    return int(a) * 60 + int(b)


def main(projeto):
    kv = json.load(open(os.path.join(projeto, "key_value.json"), encoding="utf-8"))
    cfg = json.load(open(os.path.join(CACHE, "downLoadcfg")))["list"]
    por_hex = {x["hex"]: x["path"] for x in cfg if x["path"].endswith(".mp3")}
    titulos = json.load(open(os.path.join(AQUI, "favoritos_titulos.json"), encoding="utf-8"))
    med = json.load(open(os.path.join(AQUI, "capcut_medidas.json")))
    gen = json.load(open(os.path.join(AQUI, "capcut_generos.json")))

    favs = {}
    for mid, v in kv.items():
        if v.get("materialCategory") != "audio" or v.get("materialThirdcategory") != "Favoritos":
            continue
        arq = por_hex.get(hashlib.md5(mid.encode()).hexdigest())
        if not arq:
            print("sem arquivo no cache (adicione com +):", v["materialName"])
            continue
        if not os.path.exists(os.path.join(mc.FAIXAS, arq)):
            shutil.copy2(os.path.join(CACHE, arq), os.path.join(mc.FAIXAS, arq))
        if arq not in med:
            med[arq] = mc.medir(arq)[1]
        nome = v["materialName"].replace("时尚潮流动感节奏  ", "").strip()
        # tema e artista pelos prints: mesmo título, e duração mais próxima quando o título se repete
        cand = [t for t in titulos if t["titulo"].replace(" (2)", "").lower().rstrip(".") == re.sub(r"\(\d+\)$", "", nome).lower().rstrip(".").strip()]
        cand = cand or [t for t in titulos if t["titulo"].lower()[:14] == nome.lower()[:14]]
        t = min(cand, key=lambda t: abs(seg(t["dur"]) - med[arq]["dur"])) if cand else {"tema": "Outros", "artista": ""}
        favs[arq] = {"id": mid, "titulo": re.sub(r"\(\d+\)$", "", nome).strip(), "artista": ARTISTA_ORIGINAL.get(t["artista"], t["artista"]),
                     "tema": t["tema"]}
    json.dump(med, open(os.path.join(AQUI, "capcut_medidas.json"), "w"), indent=1)

    linhas = {l["arquivo_cache"]: l for l in csv.DictReader(open(CSV, encoding="utf-8-sig"), delimiter=";")}
    for arq in favs:
        if arq not in linhas:
            v = med[arq]
            linhas[arq] = {"arquivo_drive": "", "bpm": v.get("bpm") or "", "ritmo": ritmo(v["bpm"]) if v.get("bpm") else "curto",
                           "duracao_s": round(v["dur"], 1), "arquivo_cache": arq,
                           "estilo": PASTA.get(gen.get(arq, {}).get("estilo"), ""), "segundo_estilo": PASTA.get(gen.get(arq, {}).get("segundo"), "")}
    movidos = 0
    for arq, l in linhas.items():
        v, cod = med[arq], arq[:6]
        if arq in favs:
            f = favs[arq]
            novo = f'{FAV}/{f["tema"]}/' + limpo(f'{f["titulo"]} - {f["artista"]} - {v["bpm"]:03d} BPM - {mmss(v["dur"])}') + f" - {cod}.mp3"
            l.update(favorita="sim", titulo=f["titulo"], artista=f["artista"], tema=f["tema"], certeza_titulo="exata (id do CapCut)")
        else:
            if l.get("ritmo") == "curto":
                novo = l["arquivo_drive"]
            else:
                pasta = l.get("estilo") or PASTA[gen[arq]["estilo"]]
                novo = f'{pasta}/{v["bpm"]:03d} BPM - {ritmo(v["bpm"])} - {mmss(v["dur"])} - {cod}.mp3'
            l.update(favorita="", titulo="", artista="", tema="", certeza_titulo="")
        if l["arquivo_drive"] != novo:
            origem = os.path.join(DST, l["arquivo_drive"]) if l["arquivo_drive"] else None
            os.makedirs(os.path.dirname(os.path.join(DST, novo)), exist_ok=True)
            if origem and os.path.exists(origem):
                shutil.move(origem, os.path.join(DST, novo))  # mover no G: mantém o id no Drive
            else:
                shutil.copy2(os.path.join(mc.FAIXAS, arq), os.path.join(DST, novo))
            l["arquivo_drive"] = novo
            movidos += 1
    for raiz, pastas, arqs in os.walk(os.path.join(DST, FAV), topdown=False):  # pastas de tema vazias
        if raiz != os.path.join(DST, FAV) and not [a for a in os.listdir(raiz) if a != "desktop.ini"]:
            shutil.rmtree(raiz)

    campos = ["arquivo_drive", "favorita", "titulo", "artista", "tema", "certeza_titulo", "estilo", "segundo_estilo", "bpm", "ritmo",
              "duracao_s", "arquivo_cache"]
    for d in (CSV, os.path.join(DST, "capcut_ritmos.csv")):
        with open(d, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.DictWriter(fh, fieldnames=campos, delimiter=";", extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(linhas.values(), key=lambda l: l["arquivo_drive"]))
    shutil.rmtree(LOCAL_FAV, ignore_errors=True)
    shutil.copytree(os.path.join(DST, FAV), LOCAL_FAV, ignore=shutil.ignore_patterns("desktop.ini"))
    print(len(favs), "favoritas;", movidos, "arquivos movidos ou copiados")
    for t in sorted(os.listdir(os.path.join(DST, FAV))):
        p = os.path.join(DST, FAV, t)
        if os.path.isdir(p):
            print(f"  {t}:", sorted(a for a in os.listdir(p) if a.endswith(".mp3")))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(CAP, "Projects", "com.lveditor.draft", "1028 (3)"))
