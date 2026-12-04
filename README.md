# Edição de vídeo · Audens

Diretrizes, ferramentas e modelos que usamos para editar anúncios de delivery (hamburgueria, pizzaria, hot dog)
e os vídeos do YouTube. Tudo aqui saiu de peças reais que foram aprovadas ou reprovadas pelo Arthur: cada regra
tem um motivo.

O repositório **não tem vídeo nem áudio**. Referências de estilo, músicas, efeitos e fontes ficam no
[Drive da edição](#material-no-drive-vídeo-música-efeitos-fontes); takes, narrações e exports ficam no Drive do cliente e na
máquina de quem edita. Aqui fica só o que é leve e reaproveitável (≈17 MB).

## Por onde começar

1. Leia [as regras de ouro](diretrizes/01_regras_de_ouro.md): é uma página e evita as reprovações mais comuns.
2. Siga [o fluxo de produção](diretrizes/02_fluxo_de_producao.md), do briefing à entrega.
   Ideias fora do padrão, pasta de referências virais, peça com o dono falando e flyer estático estão em
   [ideias, referências e flyers](diretrizes/09_ideias_referencias_e_flyers.md).
3. Antes de criar qualquer grafismo, abra a [biblioteca de elementos](biblioteca/README.md).
4. Para escolher o formato, veja [os estilos numerados](diretrizes/07_estilos_aprovados.md) (01 a 19): cada um tem o projeto
   modelo e o vídeo de referência na pasta do Drive [🔒AUDENS EDIÇÃO DE VÍDEO](https://drive.google.com/drive/folders/1_GpiD3nkls5TGortTQs_0Aep4cmzv8Wr).

## O que tem em cada pasta

| Pasta | O que é |
|---|---|
| [`diretrizes/`](diretrizes) | As regras do time, em ordem de uso. `originais/` guarda os guias de estilo, narração, fontes e transições. |
| [`clientes/`](clientes/fichas.md) | Ficha de cada cliente: cidade, Instagram, cardápio, voz permitida, o que já foi feito e o que evitar. |
| [`biblioteca/`](biblioteca/README.md) | Elementos aprovados (card do Instagram, selos, ficha de qualidade…), prontos para colar no HyperFrames. |
| [`projetos/`](projetos) | O código de cada peça entregue (scripts de montagem, templates HTML, `copy.md`). Servem de modelo. |
| [`ferramentas/`](ferramentas/README.md) | Scripts avulsos: nota de take de voz, emenda de trechos, cliente do VoiceStudio, exportação deste repositório. |
| [`fontes/`](fontes) | As fontes livres (licença OFL) do sistema tipográfico. |
| [`musicas/`](musicas/LEIAME.md) | Guia das favoritas (qual música em qual vídeo), catálogo e detector de batida. As faixas ficam no Drive ([02 - MÚSICAS](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI)). |
| [`vozes/`](vozes/catalogo_vozes.md) | Catálogo das vozes clonadas do VoiceStudio (só os IDs e o uso, sem áudio). |

## Material no Drive (vídeo, música, efeitos, fontes)

Tudo na pasta [🔒AUDENS EDIÇÃO DE VÍDEO](https://drive.google.com/drive/folders/1_GpiD3nkls5TGortTQs_0Aep4cmzv8Wr) (o `LEIA-ME.txt` de lá explica):

| Pasta do Drive | O que tem |
|---|---|
| [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH) | Um vídeo aprovado por estilo, com o número da [lista](diretrizes/07_estilos_aprovados.md): `NN - Nome do estilo - Cliente.mp4` |
| [02 - MÚSICAS](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI) | Sem restrição de uso. **Comece por `CAPCUT/00 - ★ FAVORITOS`** (as favoritas do Arthur com nome real, por tema: piseiro, hamburgueria, pizzaria, funk, rock, trap…) e escolha pelo [guia](musicas/GUIA_FAVORITAS.md). O resto do CapCut está por estilo musical com BPM no nome; `fundo_narracao/` tem 2 trilhas do ElevenLabs |
| [03 - EFEITOS SONOROS](https://drive.google.com/drive/folders/1QfcO9qbJTaaFydKuDAH2nycT5xmFx6t5) | Os sons dos vídeos aprovados (pop, whoosh, impact, click, riser, typing…); `whatsapp/` tem os do estilo 12 |
| [04 - FONTES](https://drive.google.com/drive/folders/1lilolMqytjwovoZvKqx0GeJDhV2eTFqm) | As famílias do sistema tipográfico (OFL), para instalar no computador e usar no CapCut |

Material novo segue a mesma regra: referência de estilo com o próximo número, música nova na pasta do tema e no
[guia das favoritas](musicas/GUIA_FAVORITAS.md), efeito com o mesmo nome usado nos projetos.

## Ferramentas que cada editor precisa ter

> **Resultado diferente do PC do Arthur? Comece por aqui.** Rode `python ferramentas/conferir_ambiente.py` na raiz do
> repositório: ele mostra o que falta nesta máquina (ou nuvem) e como resolver. Na conferência de 04/12/2026, quase toda a
> diferença de qualidade vinha do ambiente, não das regras.

| Item | Por que importa |
|---|---|
| **Claude no modelo Opus** (`/model` no Claude Code) | Todas as peças aprovadas saíram no Opus. Sonnet e Haiku pulam conferências e perdem detalhe. |
| **Abrir o Claude Code na raiz do repositório** e `git pull` antes | Só assim o `CLAUDE.md` e as skills do time carregam, com as regras e fichas do dia. |
| **ffmpeg com `libplacebo` e `loudnorm`** (Windows: build *full* do gyan.dev) | Sem `libplacebo` a cor dos takes HDR do iPhone sai lavada. |
| **Python 3.12** com `numpy`, `faster-whisper` (modelo `large-v3`, ~3 GB), `pillow-heif` e `demucs` | O Whisper grande é a "orelha" que confere cada take de voz; modelo menor deixa passar erro. |
| **Node 20+** para o [HyperFrames](https://hyperframes.heygen.com) (`npx --yes hyperframes@0.8.212 ...`) | Grafismos e render. |
| **Conector do ElevenLabs** com créditos e as vozes Mariana, Malu, Ana Alice e Lucas ([catálogo](vozes/catalogo_vozes.md)) | São as vozes aprovadas. O **VoiceStudio** (porta 3900) e as vozes clonadas dele (ex.: guia local) só existem no PC do Arthur. |
| **Acesso ao Drive** (conector do Google Drive ou navegador logado) | Para listar e puxar os takes; sessão na nuvem sem navegador tem dificuldade aqui. Músicas e efeitos (pastas 02 e 03) também vêm do Drive. |
| **Chrome ou Edge** | Gerar flyer e banner em PNG ([diretrizes/09](diretrizes/09_ideias_referencias_e_flyers.md)). |

## Skills do Claude Code

| Skill | O que faz | Como chega até você |
|---|---|---|
| `editar-video-delivery` | O fluxo do time, do cardápio ao export conferido, apontando para as diretrizes. | Já está em `.claude/skills/`: o Claude Code carrega ao abrir esta pasta. |
| `senior-copywriter-alimenticio` | Copy de resposta direta para food service, sem cara de IA. Use para escrever a narração. | Já está em `.claude/skills/`. |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry` | Como montar, checar e renderizar vídeo no HyperFrames. | `bash ferramentas/instalar_skills.sh` (vem da HeyGen) |
| `media-use` | Tratamento de footage, efeitos sonoros (pop, whoosh, digitação), mixagem. | Mesmo comando acima. |

Depois de instalar, reinicie o Claude Code. Para pedir um vídeo, basta descrever ("faz um story UGC da
hamburgueria X"): a skill `editar-video-delivery` entra sozinha.

## Como os projetos rodam

Cada pasta em `projetos/` é um projeto HyperFrames. Os scripts esperam os takes em `assets/footage/` (ou
`takes/`), a narração em `assets/audio/` e as fontes em `assets/fonts/`. Nada disso está no Git: para reabrir
uma peça, rode o `mezz.sh` do projeto (puxa os takes do Drive em 1080p) ou copie os takes da pasta do cliente,
copie as fontes de `fontes/` e gere a narração de novo.

Ponto de partida recomendado para uma peça nova: `projetos/doguito-stories/` (três stories com pipeline comum
em `comum/`) ou `projetos/alles-stories/`.

## Atualizar este repositório

O conteúdo de `projetos/`, `biblioteca/`, `fontes/`, `musicas/`, `vozes/` e `diretrizes/originais/` é copiado da
pasta de trabalho do Arthur:

```bash
python ferramentas/exportar_do_edit_v2.py "C:/Users/pes1m/Desktop/Edição Food"
```

O resto (este README, `diretrizes/`, `clientes/`, `ferramentas/`) é escrito à mão: atualize quando surgir regra nova.
