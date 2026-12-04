"""Confere se esta máquina (ou nuvem) tem o que o time usa para editar os vídeos com a mesma qualidade do PC do Arthur.

Uso (na raiz do repositório):
    python ferramentas/conferir_ambiente.py

Mostra OK, FALTA ou AVISO em cada item, com o que fazer. Não instala nada e não altera nada.
Itens que um script não consegue ver (modelo do Claude, conectores) aparecem no fim como lista para conferir à mão.
"""
import importlib.util
import os
import re
import shutil
import socket
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser("~")
FALTAS, AVISOS = [], []


def linha(estado, item, detalhe=""):
    marca = {"ok": "[ OK ]", "falta": "[FALTA]", "aviso": "[AVISO]"}[estado]
    print(f"{marca} {item}" + (f" · {detalhe}" if detalhe else ""))
    if estado == "falta":
        FALTAS.append(item)
    elif estado == "aviso":
        AVISOS.append(item)


def rodar(cmd, timeout=20):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
        return (r.stdout or "") + (r.stderr or "")
    except Exception:
        return ""


def ffmpeg():
    print("\n## ffmpeg")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        linha("falta", "ffmpeg e ffprobe no PATH", "Windows: winget install Gyan.FFmpeg · Mac: brew install ffmpeg · Linux: build estático johnvansickle.com")
        return
    versao = rodar(["ffmpeg", "-version"]).splitlines()[0] if rodar(["ffmpeg", "-version"]) else "?"
    linha("ok", "ffmpeg", versao[:70])
    filtros = rodar(["ffmpeg", "-hide_banner", "-filters"])
    for f, porque in (("loudnorm", "volume final -14 LUFS"),
                      ("libplacebo", "cor dos takes HDR do iPhone; sem ele a cor sai lavada (build 'full' do gyan.dev ou ffmpeg com --enable-libplacebo)"),
                      ("zscale", "conversão de cor de reserva")):
        if re.search(rf"\b{f}\b", filtros):
            linha("ok", f"filtro {f}")
        else:
            linha("falta" if f != "zscale" else "aviso", f"filtro {f}", porque)


def node():
    print("\n## Node e HyperFrames")
    if not shutil.which("node"):
        linha("falta", "Node 20+", "nodejs.org (LTS)")
        return
    v = rodar(["node", "-v"]).strip()
    m = re.match(r"v(\d+)", v)
    linha("ok" if m and int(m.group(1)) >= 20 else "falta", f"Node {v}", "precisa 20 ou mais" if not (m and int(m.group(1)) >= 20) else "")
    linha("ok" if shutil.which("npx") else "falta", "npx", "HyperFrames roda com: npx --yes hyperframes@0.8.212 ...")


def python():
    print("\n## Python")
    v = sys.version_info
    linha("ok" if v >= (3, 10) else "falta", f"Python {v.major}.{v.minor}", "" if v >= (3, 10) else "use 3.12")
    for mod, pip, porque, obrig in (("numpy", "numpy", "medições de áudio", True),
                                    ("faster_whisper", "faster-whisper", "conferir cada take de voz (avaliar_voz.py)", True),
                                    ("pillow_heif", "pillow-heif", "fotos HEIC do iPhone", True),
                                    ("PIL", "pillow", "imagens", True),
                                    ("demucs", "demucs", "separar voz e som (ASMR, fala do dono)", False)):
        if importlib.util.find_spec(mod):
            linha("ok", f"módulo {mod}")
        elif mod == "demucs" and shutil.which("demucs"):
            linha("ok", "demucs (comando)")
        else:
            linha("falta" if obrig else "aviso", f"módulo {mod}", f"pip install {pip} · {porque}")


def modelos():
    print("\n## Modelos baixados")
    hf = os.environ.get("HF_HOME", os.path.join(HOME, ".cache", "huggingface"))
    lv3 = os.path.join(hf, "hub", "models--Systran--faster-whisper-large-v3")
    if os.path.isdir(lv3):
        linha("ok", "Whisper large-v3")
    else:
        linha("falta", "Whisper large-v3 (~3 GB)", "baixa sozinho no 1º uso do avaliar_voz.py; com modelo menor a conferência da voz erra mais")
    demucs = [os.path.join(hf, "hub", "models--adefossez--HTDemucs"), os.path.join(HOME, ".cache", "torch", "hub", "checkpoints")]
    if any(os.path.isdir(p) and os.listdir(p) for p in demucs):
        linha("ok", "modelo do Demucs")
    else:
        linha("aviso", "modelo do Demucs", "baixa no 1º uso (só peças ASMR e fala do dono)")


def navegador():
    print("\n## Navegador (flyers e banners em PNG)")
    candidatos = ["msedge", "chrome", "google-chrome", "chromium", "chromium-browser",
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    achou = next((c for c in candidatos if shutil.which(c) or os.path.exists(c)), None)
    linha("ok" if achou else "aviso", "Chrome ou Edge", achou or "sem ele não dá para gerar flyer estático (diretrizes/09)")


def skills():
    print("\n## Skills do Claude Code")
    lugares = [os.path.join(REPO, ".claude", "skills"), os.path.join(HOME, ".claude", "skills"), os.path.join(HOME, ".agents", "skills")]
    for s, como in (("editar-video-delivery", "vem com o repositório: abra o Claude Code na raiz desta pasta"),
                    ("senior-copywriter-alimenticio", "vem com o repositório"),
                    ("hyperframes", "bash ferramentas/instalar_skills.sh"),
                    ("hyperframes-cli", "bash ferramentas/instalar_skills.sh"),
                    ("hyperframes-registry", "bash ferramentas/instalar_skills.sh"),
                    ("media-use", "bash ferramentas/instalar_skills.sh")):
        ok = any(os.path.isfile(os.path.join(l, s, "SKILL.md")) for l in lugares)
        linha("ok" if ok else "falta", f"skill {s}", "" if ok else como)


def repositorio():
    print("\n## Repositório")
    out = rodar(["git", "-C", REPO, "fetch", "--dry-run"], timeout=30)
    atras = rodar(["git", "-C", REPO, "rev-list", "--count", "HEAD..@{u}"]).strip()
    if atras.isdigit() and int(atras) > 0:
        linha("falta", f"repositório {atras} commit(s) atrás", "git pull")
    elif atras.isdigit():
        linha("ok", "repositório atualizado com o GitHub (rode git pull antes de começar)")
    else:
        linha("aviso", "não deu para comparar com o GitHub", "rode git pull")
    fontes = os.path.join(REPO, "fontes")
    linha("ok" if os.path.isdir(fontes) and os.listdir(fontes) else "falta", "fontes do repositório", "copie de fontes/ para assets/fonts/ do projeto")


def voicestudio():
    print("\n## VoiceStudio (opcional)")
    try:
        socket.create_connection(("127.0.0.1", 3900), timeout=1).close()
        linha("ok", "VoiceStudio na porta 3900")
    except OSError:
        linha("aviso", "VoiceStudio desligado ou não instalado",
              "as vozes clonadas (ex.: guia local 47e015f2) só existem no PC do Arthur; use ElevenLabs (Mariana, Malu, Ana Alice, Lucas)")


def manual():
    print("\n## Confira à mão (o script não enxerga)")
    for t in ("Modelo do Claude: Opus (no Claude Code, /model). As peças do Arthur saem todas no Opus; Sonnet/Haiku perdem detalhe.",
              "Conector do ElevenLabs ligado, com créditos, e as vozes Mariana, Malu, Ana Alice e Lucas adicionadas (IDs em vozes/catalogo_vozes.md).",
              "Acesso à pasta do Drive 🔒AUDENS EDIÇÃO DE VÍDEO (referências, músicas, efeitos, fontes) e à pasta de takes do cliente.",
              "Para listar takes do Drive: conector do Google Drive ou navegador logado (sessão na nuvem sem navegador tem dificuldade aqui).",
              "Música e efeitos sonoros baixados do Drive (02 e 03) para assets/audio/ do projeto: não vêm pelo Git.",
              "Antes de começar: git pull, e abrir o Claude Code na RAIZ do repositório (senão o CLAUDE.md e as skills não carregam)."):
        print(f"  [ ] {t}")


if __name__ == "__main__":
    print("Conferência do ambiente de edição · Audens\n" + "=" * 44)
    ffmpeg(); node(); python(); modelos(); navegador(); skills(); repositorio(); voicestudio(); manual()
    print("\n" + "=" * 44)
    if FALTAS:
        print(f"Falta(m) {len(FALTAS)} item(ns): " + "; ".join(FALTAS))
        print("Resolva antes de editar: a diferença de qualidade costuma vir daqui.")
    else:
        print("Nada obrigatório faltando.")
    if AVISOS:
        print(f"Avisos: {len(AVISOS)} (opcionais, veja acima).")
    sys.exit(1 if FALTAS else 0)
