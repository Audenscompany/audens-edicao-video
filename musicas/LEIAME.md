# Biblioteca de músicas

Trilhas para usar nas edições dos clientes. Cada faixa fica numa pasta por clima, com a licença registrada no
`catalogo.csv` e as batidas medidas em `<nome>.batidas.json`, para cortar na batida.

**Para o time:** as faixas liberadas ficam no Drive, em [02 - MÚSICAS](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI), nas mesmas pastas de clima.
Faixa nova entra lá e no `catalogo.csv`. O cache do CapCut está em `02 - MÚSICAS/CAPCUT/`.
**`00 - ★ FAVORITOS DO ARTHUR`** tem as favoritas dele no CapCut **com o nome real**, por tema (Forró piseiro, Funk,
Hamburgueria, Pizzaria, Pop, Rock, Samba, Trap): `Título - Artista - BPM - duração - código.mp3`, com ligação exata
pelo id da música no CapCut. Comece por elas; a mesma pasta está em `favoritas_capcut/`.
O resto do cache fica numa pasta por estilo musical (Pop, Latino, Alegre, Trap, Eletrônica, Rock, Lo-fi, Forró piseiro,
Funk, Calmo e piano, Cinematográfico, Jazz e soul, Sertanejo, Acústico, Curtos) com BPM e ritmo no nome. Esse estilo é
medido pelo som (`estilo_capcut.py`, CLAP) e é aproximado: nas 21 favoritas com título acertou ~6. Tema (pizzaria,
hamburgueria) só pelo título. `capcut_ritmos.csv` liga tudo ao arquivo do cache.
Favorita nova: no CapCut, adicionar com o **+** num projeto (tocar só para ouvir não baixa), anotar artista e tema em
`favoritos_titulos.json` e rodar `python favoritos_capcut.py "<pasta do projeto>"`. Ele lê o `key_value.json` do projeto
(id e nome de cada favorita), acha o arquivo pelo md5 do id no `downLoadcfg` do cache e arruma Drive, pasta local e CSV. A regra de licença abaixo continua: em anúncio pago, só
com o OK do Arthur para aquela peça.

## Regra de licença (ler antes de baixar)
- **Só entra faixa com licença que cubra anúncio de cliente.** Vídeo de cliente vira anúncio pago no Meta, e o
  sistema de direitos autorais do Meta (Rights Manager) silencia ou bloqueia o vídeo quando reconhece a música.
- **Cache do CapCut não serve.** As músicas em `AppData\Local\CapCut\User Data\Cache\music` são licenciadas só para
  uso dentro do CapCut e do TikTok. Tirar o arquivo de lá vai contra os termos do CapCut.
- Música em alta do TikTok, Reels e Spotify também fica de fora, mesmo em trecho curto.
- Guardar o comprovante: o certificado ou licença da faixa (PDF ou print) vai na pasta da faixa, e o nome dele
  vai na coluna `comprovante`.

**Onde buscar:**

| Fonte | Custo | Observação |
|---|---|---|
| Artlist / Epidemic Sound (plano business) | Pago | Cobre trabalho para cliente e anúncio pago. Melhor opção para assessoria. |
| Meta Sound Collection | Grátis | Feita para vídeos do Facebook e do Instagram. Conferir os termos para anúncio pago. |
| YouTube Audio Library | Grátis | Algumas faixas pedem crédito no texto; anotar na coluna `observacoes`. |
| Pixabay Music | Grátis | Às vezes gera reivindicação de direitos; guardar a página da faixa. |
| Música gerada por IA (Higgsfield `generate_audio`) | Créditos | Trilha original. Conferir os termos de uso comercial do plano. |

## Pastas por clima

| Pasta | Para quê | Estilo da [biblioteca de elementos](../biblioteca/README.md) |
|---|---|---|
| `faixas/energetica/` | Oferta, promoção, UGC agressivo, depoimento | UGC agressivo / depoimento |
| `faixas/leve/` | TikTok nativo, UGC leve, guia local | TikTok nativo / UGC leve, guia local |
| `faixas/fundo_narracao/` | Leito sem vocal, por baixo da voz | Qualquer vídeo narrado |
| `faixas/fundo_asmr/` | Ambiente bem baixo, não compete com o som da comida | Editorial / ASMR |
| `faixas/premium/` | Jazz, lo-fi, cinematográfico, para marca artesanal | Qualidade / premium |

## Catálogo (`catalogo.csv`)
Abre no Excel (separador `;`). O script preenche sozinho `bpm`, `duracao` e `lufs`; o resto é à mão:

| Coluna | O que vai |
|---|---|
| `arquivo` | Caminho a partir desta pasta (`faixas/leve/nome.mp3`) |
| `clima` | Nome da pasta (preenchido ao entrar) |
| `titulo`, `artista` | Como está na fonte |
| `fonte`, `licenca` | Ex.: `Artlist` · `Artlist Social` |
| `comprovante` | Nome do PDF ou print da licença |
| `tem_voz` | `sim` / `não`. Faixa com vocal não vai por baixo de narração |
| `usado_em` | Clientes e vídeos onde já entrou, ex.: `Cabral v2 (31/10)`. Evita repetir trilha em concorrentes da mesma cidade |
| `observacoes` | Crédito exigido, trecho bom, etc. |

## Como adicionar uma faixa
1. Baixar da fonte, com licença, e salvar em `faixas/<clima>/`, com nome curto sem espaço
   (`artista_titulo.mp3`). O comprovante vai junto.
2. Rodar `python analisar_musica.py --clique` nesta pasta. Ele analisa tudo em `faixas/`, cria a linha no catálogo
   e grava `<nome>.batidas.json` e `<nome>.clique.wav`.
3. Ouvir o `.clique.wav`: o tique tem que cair em cada batida (o mais grave é o 1 do compasso). Se errou:
   - tiques no dobro, na metade ou num ritmo estranho → rodar de novo com `--bpm <o certo>` só nessa faixa;
   - tiques no ritmo certo mas entre as batidas → rodar de novo com `--meio-tempo`.
4. Preencher título, fonte, licença, comprovante e `tem_voz` no catálogo. Apagar o `.clique.wav`.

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
BAT = json.load(open(r"...\musicas\faixas\energetica\x.batidas.json"))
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
