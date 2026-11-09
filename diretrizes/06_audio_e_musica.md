# Áudio e música

## Som original dos takes
- **Vídeo narrado (que não é ASMR): nada do som original.** Nem chiado de chapa como leito baixo: ele compete com
  a voz. O take entra mudo (`muted`). Fica só voz, efeitos sonoros e música.
- Os brutos quase sempre têm a equipe falando por cima; os exports do cliente costumam ter música.

## Peça ASMR
- O som da comida (chiado, queijo, faca, mordida) é a proposta. Para limpar a voz da equipe, rode o Demucs
  (`python -m demucs -n htdemucs`) em cada trecho e fique com tudo menos `vocals`; confira com o Whisper que não
  sobrou fala.
- Tabela de stems com vocals ≈ -75 dB: o take já está limpo. Bass/drums por volta de -20 dB num `.mp4` editado:
  é música, use só a imagem.
- Iguale o volume de cada plano e use um leito contínuo de chiado baixo para não ter buracos.
- Exemplo completo: `projetos/burgerhouse-asmr/build_audio.py`. Para o ASMR sem voz (sem narração nem música),
  a receita pronta é a `biblioteca/11_asmr_sem_voz/som_asmr.py`: áudio dos takes lido direto do Drive, passa-alta em
  90 Hz contra a coifa, chapa -21 a -23 dB, montagem -24 a -26 dB, export em ~-15,7 LUFS.
- O Whisper alucina "Tchau"/"Obrigado" em cima de chiado e vapor. Antes de cortar, meça o `vocals.wav` do trecho:
  abaixo de ~-55 dB não tem fala.

## Efeitos sonoros
- Pop, clique, digitação, whoosh e impacto discretos nos títulos e figurinhas, em volume baixo (0,16 a 0,35).
  Títulos grandes sem som pareceram vazios.
- Cada efeito é um `<audio class="clip">` com `data-start` no tempo do elemento.
- Os arquivos ficam no Drive, em [03 - EFEITOS SONOROS](https://drive.google.com/drive/folders/1QfcO9qbJTaaFydKuDAH2nycT5xmFx6t5). Efeito novo que entrar num vídeo aprovado sobe
  para lá com o mesmo nome usado no projeto.

## Música
- **Anúncio vira mídia paga no Meta: música sem licença é silenciada ou bloqueada pelo Rights Manager.**
- Sem pedido explícito do Arthur, só música com licença registrada no
  [`musicas/catalogo.csv`](../musicas/catalogo.csv) (licença, comprovante, `usado_em`).
- O cache de músicas do CapCut só vale dentro do CapCut/TikTok. Usar fora disso é decisão do Arthur, por vídeo,
  e fica registrada no `copy.md`. As faixas estão no Drive em [02 - MÚSICAS/CAPCUT](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI), uma pasta por estilo
  musical, com BPM e ritmo no nome; comece por `00 - ★ FAVORITOS DO ARTHUR` (as que ele favoritou, com nome real e por tema). O estilo
  das outras é medido pelo som e é aproximado; o BPM também é medido por computador: confira de ouvido, o BPM sai pela metade ou pelo dobro em ~1 de cada 7.
- Alternativa com licença: trilha gerada no ElevenLabs Music (instrumental). Registre no catálogo.
- As faixas liberadas ficam no Drive, em [02 - MÚSICAS](https://drive.google.com/drive/folders/1sVygmoZZi4ZaL3xN-Fn20JpjmBbo59MI), na pasta do clima. Faixa nova: sobe para a pasta
  do clima **e** ganha linha no `catalogo.csv` (das duas cópias, a do Drive e a do repositório).
- Escolha por medição: BPM, pulso, grave, e Demucs para conferir que não tem voz cantada (várias faixas têm vocal
  a -20 dB). `musicas/analisar_musica.py` grava as batidas para cortar no tempo; o detector erra o contratempo em
  ~1 de cada 7 faixas, então gere o `--clique` e ouça.
- Mixagem: leito a -19/-20 LUFS antes de abaixar, ~12–13 dB sob a voz, sidechain só com a voz, fade no fim.
  A chave do sidechain precisa de `apad` até o fim do vídeo, senão a música morre junto com a voz.
  Exemplos: `projetos/doguito-stories/comum/mixar_musica.py`, `projetos/rubin/mixar_musica.py`.

## Volume final
- `loudnorm=I=-14:TP=-1.5:LRA=11` no export. Confira com `ebur128` (alvo -14 LUFS, ±0,5).
