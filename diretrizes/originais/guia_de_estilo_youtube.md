# Divisão YouTube — guia de estilo

Criado em 03/11/2026 para os vídeos do canal **Lucas Siqueira | Delivery, Marketing e Gestão**
(youtube.com/@LucasRamong), que também divulga o **Audens Finance** (precificação, fluxo de caixa e DRE
para delivery). Vale para todo vídeo deste canal até o Arthur pedir outro estilo.

Este guia é separado do `guia_de_estilo.md` da raiz (anúncios verticais de comida). Nada daqui
substitui aquele: são duas divisões com linguagens diferentes.

## Ponto de partida

O vídeo de referência (v2, "Como precificar sem tomar prejuízo", 47 min, 863 mil views) é praticamente bruto:
câmera na mão, Lucas na cozinha, contas no papel, planilha filmada da tela. Nenhum grafismo.
O que funciona nele e fica: a fala direta, o ambiente real da cozinha, as contas feitas na hora.
O que a nova edição acrescenta: ordem limpa (sem os erros e regravações), ritmo contínuo e grafismo
só onde ele ajuda a entender um número ou um passo.

## Dois modos

| | Vídeo longo (aula, 10 min+) | Vídeo curto (Shorts/corte, até 3 min) |
|---|---|---|
| Formato | 16:9, 1920x1080, 30 fps | 16:9 deitado; versão 9:16 só se pedirem |
| Cortes | Só erro, falso começo, regravação e silêncio morto (>1,2 s vira ~0,3 s) | Pausas >0,45 s viram ~0,2 s |
| Disfarce de corte | Corte seco quando o plano muda sozinho; zoom 1,00 ↔ 1,10 só quando o pulo aparece no rosto | Punch-in alternado em toda emenda |
| Grafismo | 1 a cada 1–3 min, só em ponto-chave | Frequente, um por ideia |
| Legenda queimada | Não (o YouTube faz a legenda) | Sim, até 3 palavras |
| Música | Desligada por padrão | Trilha leve, só com licença do catálogo |
| Efeitos sonoros | Desligados por padrão | Pop/whoosh baixos nas entradas |

## Identidade (vem do site audensfinance.com.br)

- Tinta: `#161424` · fundo escuro: `#0B1120` · roxo Audens: `#5B3DF5` (roxo fundo `#4A2FD0`) ·
  laranja só para CTA: `#FF7A18` · branco gelo `#F5F4FA`.
- Títulos, texto e números: **Inter** (800 nos títulos, 600/700 no resto, números tabulares). O site usa
  Bricolage Grotesque nos títulos; ela não está em `fontes/`, então o kit usa Inter ExtraBold até alguém baixar o arquivo.
- Ícone do Audens Finance: o kit desenha uma versão em SVG do ícone do site (quadrado escuro + "A" roxo com seta).
  Trocar pelo PNG oficial quando ele estiver na pasta.
- Uma cor de destaque por grafismo (roxo). Laranja aparece só no CTA do Audens Finance.

## Grafismos do modo longo (o kit)

Todos entram por cima do vídeo, com fundo transparente, sem tapar o rosto do Lucas.
Painéis claros com vidro leve (branco 92 %, borda 1 px, sombra suave, canto 20 px).

1. **Nome na abertura** (lower third): "Lucas Siqueira" + ícone do Instagram e @lucasramong_. Uma vez.
2. **Capítulo**: cartão no canto superior esquerdo com número e nome ("01 · Custo dos insumos"). Entra quando o
   assunto muda. Também viram os capítulos da descrição do YouTube.
3. **Número-chave**: valor grande (ex.: "R$ 0,40") com rótulo curto embaixo, ao lado do Lucas.
4. **Conta/fórmula**: a conta que ele escreve no papel, montada passo a passo no painel
   (ex.: Markup = 100 ÷ (100 − CF − CV − ML)). Só quando a conta é o assunto.
5. **Lista de passos**: até 4 itens que acendem conforme ele fala.
6. **CTA Audens Finance**: ícone + "audensfinance.com.br" + botão laranja "link na descrição". No máximo 2 vezes.
7. **Ficha**: itens com valor e linha pontilhada que acendem enquanto ele fala, com total opcional
   (ficha técnica que fecha no CMV, custos sobre o faturamento, cenários de desconto).

O código do kit é o `elementos_do_projeto/audens-yt3/graficos/gerar.py` (primeiro vídeo da divisão): copiar a pasta `graficos/` e os
scripts para o próximo projeto e trocar só as listas em `montar_roteiro.py` e `montar_graficos.py`.
Cartões de número/conta ficam do lado oposto ao rosto; nos closes (papel, calculadora, tela) podem ficar onde
houver área vazia. Conferir tudo com `revisar.py` antes de exportar: o Lucas se mexe e pode entrar embaixo do cartão.

Regras: nunca dois grafismos ao mesmo tempo; mínimo de 4 s na tela (o tempo de ler duas vezes);
saída por opacidade + 12 px para baixo; entrada palavra a palavra subindo de máscara com ease-out (power3.out, 0,5 s).
Nada de confete, glitch, emoji animado, seta piscando ou transição chamativa entre planos.

## Imagem e som

- Bruto do iPhone em HLG (HDR): converter para SDR Rec.709 com `libplacebo` (`tonemapping=bt.2390:gamut_mode=relative`,
  precisa de `-init_hw_device vulkan`). Não usar o `tonemap=mobius` do projeto zone neste material: ele estourou a pele,
  lavou as tatuagens e amarelou os brancos (Arthur reprovou a v1). `gamut_mode=perceptual` deixa o laranja amarelo.
- **Imagem original: nenhum filtro, LUT, contraste ou saturação.** O Arthur testou e tirou o Aprimorar do CapCut na v2 da
  aula 3.0 ("tire todo o filtro, deixe original"). Só fica a conversão técnica acima, porque o bruto é HDR.
- Voz em −14 LUFS, pico −1 dBTP, passa-alta em 80 Hz. Sem trilha por padrão.
- Exportação: H.264 High, CRF 18, AAC 192 kbps, `exports/<cliente>/<peça>_vN.mp4` (só as 2 últimas versões).

## Capa

Molde da capa da 2ª aula: Lucas sorrindo à direita, quadro com brilho dourado à esquerda mostrando a prática, seta branca
saindo da faixa e faixa preta com filetes dourados, 1ª linha branca e 2ª amarela em Anton. Os dois prints saem do próprio vídeo.
1920x1080, JPG abaixo de 2 MB. Script: `audens-yt3/capa/fazer_capa.py`. Conferir em tamanho pequeno (168 px de largura).

## Fluxo de trabalho

1. Transcrever todos os takes com tempo por palavra (`transcrever.py`, Whisper large-v3-turbo na CPU: esta máquina
   não tem as DLLs do CUDA; ~1,5x tempo real). Copiar os brutos do Drive para `materiais_brutos/<cliente>` antes.
2. Montar o roteiro real: cada trecho com take, início e fim; marcar erros e regravações (fica sempre a última versão boa).
3. Montar a base contínua com ffmpeg (corte + HDR→SDR + zoom de disfarce + voz normalizada).
4. Grafismos: um clipe HyperFrames curto e transparente por ponto-chave, sobreposto na base com ffmpeg.
5. Revisar trechos de 10–15 s em cada emenda e cada grafismo; depois o vídeo inteiro.
6. Entregar o vídeo + lista de capítulos para a descrição.
