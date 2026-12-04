# Guia de estilo — extraído de `referencias/`

Análise feita em 2026-10-28 sobre `ref (1).mp4` e `ref (2).mp4`.

## O que são as referências

| Arquivo | Conteúdo | Formato | Duração | Áudio |
|---|---|---|---|---|
| ref (1).mp4 | Vídeo de lançamento do mdfor.dev (editor de markdown) | 1920x1080, 60 fps, 16:9 | 30 s | Só trilha, sem fala; começa em ~2,5 s, estável em ~-13 LUFS |
| ref (2).mp4 | Vídeo de lançamento do app Peggy (assistente para pais) | 1920x1080, 60 fps, 16:9 | 18 s | Só trilha, sem fala; começa em ~2,5 s, ~-14 LUFS |

Atenção: **nenhuma das duas é de comida.** São motion graphics de produto digital,
feitos inteiramente com gráficos (sem filmagem). Daqui saem o sistema tipográfico,
o ritmo e a linguagem de motion. Color grading de alimentos, sound design de
crocância e montagem de takes reais não têm referência e seguem o documento mestre.

## Padrões recorrentes (definem o estilo)

1. **Bloco de texto em três níveis**, sempre igual:
   - Rótulo pequeno em fonte mono, caixa alta, espaçado, na cor de destaque
     (`01 — LIVE PREVIEW`, `SMART INBOX`).
   - Título grande, 2 linhas, sendo a 2ª linha (ou 1–2 palavras) na cor de destaque.
     ref 1: serifa pesada + itálico serifado em terracota. ref 2: sans geométrica
     extra-bold + marca-texto pastel atrás da palavra-chave.
   - Linha de apoio curta, sans regular, cinza médio.
2. **Uma ideia por cena.** Texto à esquerda, objeto (UI, ícone) à direita ou centro.
   Muito espaço negativo. Nunca mais de um elemento animado disputando atenção.
3. **Fundo off-white quente** com manchas de gradiente desfocadas e muito suaves.
   Uma passagem para modo escuro perto do final como virada de ritmo.
4. **Paleta restrita:** neutro escuro + uma cor de destaque (terracota na ref 1, azul
   na ref 2) + no máximo um pastel de apoio.
5. **Entrada do texto:** palavra por palavra, subindo de baixo para dentro de uma
   máscara, com desfoque de movimento e desaceleração forte (ease-out). A linha de
   apoio entra por último, por opacidade.
6. **Ritmo:** cenas de ~3–4 s, uma por beat musical; estrutura
   gancho (2–4 s) → 4–5 benefícios → palavras de impacto isoladas (`Private.` `Themed.`
   `Free.`, ~1 s cada) → assinatura com logo e pílulas de recursos.
7. **Áudio:** trilha instrumental contínua, sem locução, efeitos discretos sob as
   animações. Nível integrado perto de -14 LUFS, pico em -1 dBTP.

## Recursos específicos (usar só quando couber)

- Máquina de escrever com cursor (ref 1, abertura) — combina com produto "digitado".
- Explosão radial de linhas/partículas na transição para o logo (ref 1) — só uma vez,
  como clímax; contradiz a regra geral de discrição se repetida.
- Confete (ref 2, "All caught up!") — exceção pontual, não reproduzir por padrão.
- Mascote/ícones flutuando — específico da marca Peggy.

## Tradução para food content

- Rótulo mono → nome do ingrediente/etapa (`02 — CHEDDAR`, `MOLHO DA CASA`).
- Título 2 linhas com destaque → benefício real do produto ("Queijo / *derretendo.*").
- Texto à esquerda + objeto à direita → texto no espaço negativo do take, comida livre.
- Palavras de impacto isoladas → sequência rápida de closes no clímax.
- Assinatura final → logo do estabelecimento + pílulas (delivery, endereço, @), só com
  informação confirmada pelo cliente.
- Cor de destaque → tirada da marca do cliente ou de um tom do próprio alimento.
- Em 9:16, o bloco de texto vai para o terço superior ou inferior livre, respeitando
  as áreas de interface do Reels/TikTok.

## Referência visual 3 · tipografia cinética editorial (28/10/2026)

Fonte: `referencias/scottadavi_…mp4` (vídeo narrativo de 37 s) e duas capturas do mesmo estilo
("MOISÉS passou pelo DESERTO", "ISRAEL atravessou").

**O que define o estilo**
1. **Legenda palavra por palavra, pequena e limpa.** Sans branca (tipo Helvetica/Inter), sem caixa,
   sem contorno, sem sombra pesada. Uma ou poucas palavras por vez, sincronizadas com a fala.
2. **Palavra-chave gigante.** O termo central da frase ("TALVEZ", "DEUS", "MOISÉS", "ISRAEL", "JESUS")
   entra em sans condensada e pesada, em vermelho puro, ocupando quase toda a largura da tela.
3. **Mistura de famílias dentro da mesma frase.** Palavras soltas trocam para serifa itálica
   ("não *seja* o lugar *onde*", "antes de *voltar*"). Uma palavra emocional pode virar serifa itálica
   gigante em branco ("*DESERTO*").
4. **Profundidade: texto atrás da pessoa.** A palavra gigante fica entre o fundo e o personagem
   (a cabeça e o cajado passam na frente das letras). Isso pede recorte da pessoa (matte).
5. **Composição espalhada.** As palavras pequenas se distribuem pelo quadro, em alturas e lados
   diferentes, ao redor do sujeito; não ficam presas a uma linha fixa de legenda.
6. **Uma cor de destaque só** (vermelho) + branco. Nenhum outro elemento gráfico na tela.
7. **Ritmo de montagem:** abertura com 4 cortes no primeiro segundo (desfoque, close de olho,
   plano aberto) e depois planos de 1,2 a 2,5 s; cor quente e cinematográfica.

**Como traduzir para food content**
- Palavra-chave gigante = o ingrediente ou o gatilho ("CHEDDAR", "30%", "TODOS", "BACON"),
  na cor da marca, com o hambúrguer ou a mão **na frente** das letras.
- Legenda base pequena em Inter/Montserrat, sem caixa amarela (versão mais sofisticada que o
  karaokê da Turco v3).
- Palavras de sensação em serifa itálica: "*derretendo*", "*crocante*", "*na brasa*".
- Usar com moderação: 3 a 5 palavras gigantes por vídeo de 30 s; o resto é legenda pequena.
- Combinação de fontes: **Anton** (palavra gigante) + **Inter** (legenda) + **Instrument Serif
  Italic** (palavra de sensação). Ver Sistema D em `estudo_de_fontes.md`.
- O texto atrás do produto exige recorte do objeto/pessoa por plano
  (`npx hyperframes remove-background`): funciona melhor em planos com o sujeito destacado do fundo.

## Referência visual 4 · legendas de editores (28/10/2026)

Fonte: `referencias/fernandoluz.d_…` (2 vídeos: "efeito de texto" e "3 ajustes que vão melhorar sua legenda")
e `referencias/jeffoeditor_…` ("3 efeitos sonoros que tu não acha"). Tutoriais de edição no CapCut.

**Regras explícitas dos tutoriais**
1. **Duas tipografias:** uma fonte base para quase todo o texto e uma fonte diferente só para as palavras
   que precisam "cravar na cabeça". Texto uniforme (mesma fonte, cor e tamanho) não destaca nada.
2. **Posição varia, mas alinhada:** dá para mudar o texto de lugar para dar dinâmica, desde que fique
   organizado (mesma coluna central, zonas fixas). Nada de jogar texto aleatório na tela.
   Zonas usadas: altura do peito (padrão) e acima da cabeça (destaque).
3. **Efeito sonoro em palavra-chave:** click ou pop junto com a palavra importante. "Só não exagera na dose."

**O que se vê nos vídeos**
- **Base:** sans pequena branca (tipo Inter/Montserrat Medium), uma palavra ou poucas por vez.
- **Destaque A:** serifa itálica fina e grande, em **creme/off-white** (`#f3e6c4`), não em amarelo forte
  ("*melhorar*", "*capcut*", "*tutorial*", "*aleatória*").
- **Destaque B:** sans extra-bold grande ("BASE", "texto", "DESTAQUE"), às vezes com uma palavra pequena
  em cima ou embaixo, formando um **bloco tipográfico** (ex.: "efeito de" pequeno + "texto" enorme).
- **Número + palavra:** "2 *tipografias*", "3 *ajustes*": numeral grande em serifa ao lado de palavra pequena.
- **Cartelas de capítulo:** tela cheia em cor sólida (branco ou verde-escuro) com "nº1", "nº2"
  em serifa itálica + rótulo pequeno ("palavras-chave", "posição", "efeito sonoro"). Separam blocos.
- **Pausa dramática:** o quadro vira preto e branco por 1 a 2 s numa piada/ressalva ("na dose", "feio").
- **Título de gancho (jeffoeditor):** condensada amarela no topo + linha manuscrita pequena embaixo;
  palavra repetida espalhada ("Esse, Esse, Esse") com um som em cada aparição.

**Sons citados (biblioteca do CapCut)**
| Nome no CapCut | Uso |
|---|---|
| "Decision / choice / stat…" (nome cortado na tela) | Texto entrando na tela; um a cada palavra/bloco |
| "Metallic Riser" (Pro) | Suspense antes de uma revelação ou da próxima parte |
| "Gear" | Sequência de cenas rápidas (montagem de cortes curtos) |

**Como aplicar em food content**
- Base Inter branca + destaque em Instrument Serif Italic creme para palavras de sensação
  ("*derretendo*", "*crocante*"), e Anton/Montserrat Black para preço e números.
- Cartelas de capítulo para vídeos de cardápio com etapas ("nº1 · o pão", "nº2 · a carne").
- Riser antes da revelação do burger pronto; "gear" nas montagens rápidas de ingredientes;
  pop/click só nas 3 a 5 palavras mais importantes.

## Estilos numerados

Os estilos de edição aprovados estão numerados (01 a 19, o próximo é 20) em [estilos.md](../07_estilos_aprovados.md), cada um com
o vídeo de referência no Drive (pasta [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH), dentro de [🔒AUDENS EDIÇÃO DE VÍDEO](https://drive.google.com/drive/folders/1_GpiD3nkls5TGortTQs_0Aep4cmzv8Wr),
que também guarda as músicas (comece pelas favoritas, ver musicas/GUIA_FAVORITAS.md), efeitos sonoros e fontes).
Vídeo aprovado num estilo novo ganha o próximo número e sobe para a pasta 01 como `NN - Nome do estilo - Cliente.mp4`.

## Tipografia

Sistema completo de fontes (5 famílias + apoio, combinações e tamanhos) em
[estudo_de_fontes.md](estudo_de_fontes.md). Transições do CapCut em
[capcut_transicoes.md](capcut_transicoes.md). Narração (ritmo, estrutura, ganchos, CTA e vozes)
em [guia_narracao.md](guia_narracao.md).

## Ambiente de execução verificado

ffmpeg/ffprobe 9.0.2, Python 3.12 e Node instalados. Whisper não está instalado
(necessário só se houver fala para transcrever).

## Biblioteca de elementos aprovados

Elementos que o Arthur aprovou e quer reaproveitar ficam em `biblioteca/` (índice em `biblioteca/README.md`).
Antes de criar um grafismo para uma função que já existe lá (fechamento, oferta, legenda...), usar o da biblioteca.
