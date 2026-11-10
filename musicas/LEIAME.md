# Biblioteca de músicas

## Regra do time (10/11/2026)
- **Use as músicas do Drive** ([02 - MÚSICAS](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI)), **sem restrição de uso**.
- **Prioridade: `CAPCUT/00 - ★ FAVORITOS`**, as favoritas do Arthur com o nome real, por tema (Forró piseiro, Funk,
  Hamburgueria, Pizzaria, Pop, Rock, Samba, Trap). A mesma pasta está aqui em `favoritas_capcut/`.
- **Flexível:** se outra música casar melhor com o vídeo, troque, inclusive por música de fora (Instagram, YouTube,
  TikTok, Spotify…). Anote no `copy.md` do projeto qual música entrou e de onde veio.
- **A música precisa casar com o vídeo.** Todas as favoritas são boas, mas nem toda combina com todo vídeo: produto
  (pizza ou hambúrguer), público e região, época, narração por cima (instrumental x cantada), ritmo dos cortes e clima
  do estilo. Leia o **[guia das favoritas](GUIA_FAVORITAS.md)** antes de escolher: tem a análise por tema, faixa a faixa
  (BPM, duração, voz) e por estilo de edição (01 a 16).
- Se o Meta silenciar ou bloquear um anúncio por causa da música, troque por outra favorita e reexporte.

## O que tem no Drive (02 - MÚSICAS)
| Pasta | O que tem |
|---|---|
| `CAPCUT/00 - ★ FAVORITOS/<tema>/` | As 30 favoritas: `Título - Artista - BPM - duração - código.mp3` |
| `CAPCUT/<estilo>/` | O resto do cache do CapCut, sem título, por estilo musical aproximado (medido pelo som com `estilo_capcut.py`; nas favoritas com título acertou ~6 de 21), com `BPM - ritmo - duração - código.mp3`. `Curtos` = efeitos e vinhetas |
| `fundo_narracao/` | Duas trilhas funk-pop instrumentais geradas no ElevenLabs para a Rubi'n (A e B) |
| `capcut_ritmos.csv`, `catalogo.csv` | Planilhas: tudo do CapCut ligado ao arquivo do cache; faixas de fora do CapCut |

Pasta nova só quando um estilo novo for usado: a música que entrou num vídeo aprovado sobe para o Drive na pasta do
tema dela e ganha uma linha no [guia](GUIA_FAVORITAS.md). Pastas vazias não ficam no Drive.

**Favorita nova do CapCut:** adicionar com o **+** num projeto (tocar só para ouvir não baixa), anotar artista e tema
em `favoritos_titulos.json` e rodar `python favoritos_capcut.py "<pasta do projeto>"`. Ele lê o `key_value.json` do
projeto (id e nome de cada favorita), acha o arquivo pelo md5 do id no `downLoadcfg` do cache e arruma Drive, pasta
local e CSV.

## Catálogo (`catalogo.csv`)
Abre no Excel (separador `;`). O script preenche sozinho `bpm`, `duracao` e `lufs`; o resto é à mão:

| Coluna | O que vai |
|---|---|
| `arquivo` | Caminho a partir desta pasta (`faixas/<tema>/nome.mp3`) |
| `clima` | Tema ou pasta (preenchido ao entrar) |
| `titulo`, `artista` | Como está na fonte |
| `fonte`, `licenca` | De onde veio (CapCut, YouTube, Instagram, ElevenLabs…); licença se houver |
| `comprovante` | Opcional: link ou print da origem |
| `tem_voz` | `sim` / `não`. Faixa com vocal não vai por baixo de narração |
| `usado_em` | Clientes e vídeos onde já entrou, ex.: `Cabral v2 (31/10)`. Evita repetir trilha em concorrentes da mesma cidade |
| `observacoes` | Crédito exigido, trecho bom, etc. |

## Como adicionar uma faixa
1. Salvar em `faixas/<tema>/`, com nome curto sem espaço (`artista_titulo.mp3`). Pode vir de qualquer fonte.
2. Rodar `python analisar_musica.py --clique` nesta pasta. Ele analisa tudo em `faixas/`, cria a linha no catálogo
   e grava `<nome>.batidas.json` e `<nome>.clique.wav`.
3. Ouvir o `.clique.wav`: o tique tem que cair em cada batida (o mais grave é o 1 do compasso). Se errou:
   - tiques no dobro, na metade ou num ritmo estranho → rodar de novo com `--bpm <o certo>` só nessa faixa;
   - tiques no ritmo certo mas entre as batidas → rodar de novo com `--meio-tempo`.
4. Preencher título, fonte e `tem_voz` no catálogo. Apagar o `.clique.wav`.
5. Subir para o Drive em `02 - MÚSICAS/<tema>/` e acrescentar a faixa no [guia](GUIA_FAVORITAS.md).

## O `.batidas.json`
```jsonc
{
 "bpm": 128.2,
 "lufs": -9.1,
 "batidas": [0.42, 0.89, ...],          // segundos de cada batida
 "compassos": [0.42, 2.29, ...],        // o 1 de cada compasso (de 4 em 4 batidas)
 "trecho_mais_forte": [61.3, 76.2]      // 8 compassos de maior volume: bom para começar a música no refrão
}
```

**Cortar na batida** (no `tempos.py` do projeto):
```python
import json
BAT = json.load(open(r"...\musicas\faixas\<tema>\x.batidas.json"))
INICIO = BAT["trecho_mais_forte"][0]        # de onde a música começa a tocar no vídeo

def na_batida(t, grade="batidas"):
    """Tempo do vídeo mais próximo de t que cai numa batida (ou num compasso) da música."""
    return min((b - INICIO for b in BAT[grade] if b >= INICIO), key=lambda b: abs(b - t))
```
No HyperFrames a trilha entra como `<audio>` próprio, com `data-start` e o corte de início em `INICIO`.

## Precisão do detector
Comparado com as marcações de batida do próprio CapCut em 30 faixas (02/11/2026): o BPM bateu, ou deu exatamente
metade ou dobro, em 26. Nas outras 4, ritmos 3+3+2 de funk e reggaeton ou compasso ternário deram um tempo
em 2/3 ou 3/4 do certo. Em 4 faixas a grade caiu no contratempo; o `--meio-tempo` corrige (testado: de 0% para 97%
de batidas certas). Por isso o passo 3 (ouvir o clique) não é opcional.
