"""Copia da pasta de trabalho ("Edição Food", que até 24/11/2026 se chamava edit-v2) só o que é leve e útil para o time: código, templates, textos,
biblioteca de elementos e fontes. Vídeo, áudio, renders, takes e caches ficam de fora.

Rodar de novo sempre que quiser atualizar o repositório com o que mudou na edit-v2:
    python ferramentas/exportar_do_edit_v2.py "C:/Users/pes1m/Desktop/Edição Food"
Depois conferir com `git status` e commitar.

Só reescreve as pastas que vêm da edit-v2 (projetos/, biblioteca/, fontes/, musicas/, vozes/, referencias/,
diretrizes/originais/). O que foi escrito à mão no repositório (README, diretrizes/, clientes/) não é tocado.
"""
import os
import shutil
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEXTO = {".py", ".sh", ".md", ".html", ".css", ".js", ".json", ".txt", ".csv", ".svg"}
IMAGEM = {".png", ".jpg", ".jpeg", ".webp"}
# pastas de mídia, cache ou saída: nunca entram
PULAR_PASTAS = {"node_modules", ".hyperframes", "renders", "takes", "mezz", "fotos", "footage", "audio", "frames",
                "transcricoes", "amostras", "testes", "faixas", "__pycache__", "alternativas_voz", "cor", ".media",
                ".thumbnails", "pratica", "pratica2", "rostos"}  # quadros tirados do vídeo
PULAR_ARQUIVOS = {"AGENTS.md"}  # cópia idêntica do CLAUDE.md que o HyperFrames gera em cada projeto
MAX_TEXTO = 300_000  # logs e transcrições grandes ficam de fora
MAX_IMAGEM = 400_000  # logos, fotos de perfil e prévias entram; quadros de vídeo grandes não
CONVERTIDAS = set()  # nomes de .png da biblioteca que viraram .jpg


def copiar_arvore(origem, destino, imagens=True):
    n = 0
    for raiz, pastas, arquivos in os.walk(origem):
        pastas[:] = [p for p in pastas if p not in PULAR_PASTAS]
        for a in arquivos:
            ext = os.path.splitext(a)[1].lower()
            src = os.path.join(raiz, a)
            tam = os.path.getsize(src)
            if a in PULAR_ARQUIVOS or a.startswith("log"):
                continue
            if ext in TEXTO and tam <= MAX_TEXTO:
                pass
            elif imagens and ext in IMAGEM and tam <= MAX_IMAGEM:
                pass
            elif imagens and ext in IMAGEM and "biblioteca" in origem:
                # referências grandes da biblioteca viram jpg 1080 de largura máxima
                dst = os.path.join(destino, os.path.relpath(src, origem))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                jpg = os.path.splitext(dst)[0] + ".jpg"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale='min(1080,iw)':-2",
                                "-q:v", "4", jpg], check=True)
                CONVERTIDAS.add(a)
                n += 1
                continue
            else:
                continue
            dst = os.path.join(destino, os.path.relpath(src, origem))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            n += 1
    return n


def limpar(p):
    if os.path.isdir(p):
        shutil.rmtree(p)


def main(edit):
    el = os.path.join(edit, "elementos_do_projeto")
    # projetos de cliente: cada pasta de elementos_do_projeto que não é recurso compartilhado
    compartilhado = {"biblioteca", "fontes", "musicas", "vozes", "youtube", "voz-arthur-teste"}  # o último é teste interno: não vai
    limpar(os.path.join(REPO, "projetos"))
    total = 0
    for nome in sorted(os.listdir(el)):
        src = os.path.join(el, nome)
        if not os.path.isdir(src) or nome in compartilhado:
            continue
        n = copiar_arvore(src, os.path.join(REPO, "projetos", nome))
        total += n
        print(f"projetos/{nome}: {n} arquivos")

    for nome, imagens in (("biblioteca", True), ("musicas", False), ("vozes", False)):
        limpar(os.path.join(REPO, nome))
        print(f"{nome}: {copiar_arvore(os.path.join(el, nome), os.path.join(REPO, nome), imagens)} arquivos")
    # na biblioteca as referências grandes viraram .jpg: corrigir os nomes citados nos textos
    for raiz, _, arquivos in os.walk(os.path.join(REPO, "biblioteca")):
        for a in arquivos:
            if a.endswith((".md", ".html")):
                p = os.path.join(raiz, a)
                t = open(p, encoding="utf-8").read()
                for png in CONVERTIDAS:
                    t = t.replace(png, os.path.splitext(png)[0] + ".jpg")
                open(p, "w", encoding="utf-8").write(t)

    # fontes livres (OFL): só as estáticas, que os templates usam
    limpar(os.path.join(REPO, "fontes"))
    fontes = os.path.join(el, "fontes")
    for raiz, pastas, arquivos in os.walk(fontes):
        pastas[:] = [p for p in pastas if p not in ("_mostruario", "_variaveis")]  # variáveis: baixar no Google Fonts se precisar
        for a in arquivos:
            if a.lower().endswith((".ttf", ".otf", ".txt")):
                dst = os.path.join(REPO, "fontes", os.path.relpath(os.path.join(raiz, a), fontes))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(os.path.join(raiz, a), dst)

    # guias escritos na edit-v2, guardados como estão (as diretrizes do time apontam para eles)
    orig = os.path.join(REPO, "diretrizes", "originais")
    limpar(orig)
    os.makedirs(orig)
    for a in ("guia_de_estilo.md", "guia_narracao.md", "capcut_transicoes.md", "estudo_de_fontes.md"):
        shutil.copy2(os.path.join(el, a), orig)
    shutil.copy2(os.path.join(el, "youtube", "guia_de_estilo_youtube.md"), orig)

    # referências: só o roteiro de gravação das vozes próprias (os vídeos são de terceiros e não vão)
    limpar(os.path.join(REPO, "referencias"))
    os.makedirs(os.path.join(REPO, "referencias"))
    rot = os.path.join(edit, "referencias", "referencias_narracao", "vozes_proprias", "ROTEIRO_GRAVACAO.md")
    if os.path.exists(rot):
        shutil.copy2(rot, os.path.join(REPO, "referencias", "ROTEIRO_GRAVACAO_VOZ.md"))
    print(f"projetos: {total} arquivos no total")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\pes1m\Desktop\Edição Food")
