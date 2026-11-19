# 11 · ASMR sem voz (estilo inteiro)

![referência](referencia_tela.jpg)

**Vídeo de referência:** estilo 03 na [lista de estilos](../../estilos.md), [assistir no Drive](https://drive.google.com/file/d/1nthGY58ePm2HPz8xE4D-dxvcdT9uTbUH/view).

Anúncio **sem narração, sem voz e sem música**: só o som original da chapa, a montagem inteira do lanche em planos
de ~1,5 s e texto mínimo. Aprovado pelo Arthur em 09/11/2026 ("gostei muito do estilo"), Rubi'n Burguer,
`exports/rubin/rubin_asmr_v2.mp4`, projeto `rubin-asmr`. Ele pediu para salvar o estilo.
Na v2 ele tirou o **nome do lanche e o preço** do fechamento: ficam só os dias e o horário de funcionamento.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | CSS, blocos e funções GSAP (`bibAsmrSom`, `bibAsmrSussurro`, `bibAsmrFecho`) |
| `som_asmr.py` | Receita do som: áudio dos takes pela URL do Drive, Demucs sem a voz, mixagem nivelada por plano e export |
| `previa.html` | Toca o estilo sobre quadros do Rubi'n (sem som); clique repete |
| `referencia_*.jpg` | Quadros do vídeo aprovado (som ligado, sussurros, fechamento) e a grade `referencia_tela.jpg` |
| `assets/` | Inter (Medium, SemiBold, ExtraBold), Instrument Serif itálico, logo de exemplo e 6 fundos |

## Roteiro de planos (~23 s, 13 planos)
A ordem é a do preparo, e **abre com o som mais forte** dos takes (no Rubi'n, o cheddar soltando vapor).
1. Abertura: o plano mais barulhento (vapor, chapa estourando), 2 s, com "som ligado".
2. Proteína indo pra chapa, carne virada, bacon chiando de perto, bacon tostando (1,4–1,7 s cada).
3. Queijo caindo na carne, cobertura por cima (1,5–1,8 s).
4. Pão na chapa estalando (1,7 s), molho no pão, tampa fechando (1,3–1,4 s).
5. Corte com o queijo escorrendo (2,4 s), metades (1,5 s).
6. Lanche pronto girando (3,2 s): fechamento.

Planos fora da chapa (montagem, corte) soam bem mais baixos: nivelar 3 a 5 dB abaixo dos de chapa, não subir até
igualar (subiria o ruído da cozinha).

## Corte e imagem
- **Corte seco**, velocidade normal (os takes do iPhone vêm a 30 fps: câmera lenta trava). Sem flash, sem transição.
- **Take sem zoom (19/11/2026).** O vídeo entra exatamente como foi gravado: sem zoom, sem filtro de nitidez ou ruído, sem grade.
  O zoom lento por quadro do ffmpeg anda em degraus de 2 px e deixava os planos "tremidos" (5 a 8x o tremido do take, medido
  com `medir_tremor.py`). Só foto parada pode ter zoom suave, feito a 4x (`foto()` no `cortes_zoom.py`).
  (O Rubi'n ASMR v2 aprovado ainda tinha zoom; a Artesanato da Pizza ASMR v3 já saiu sem.)
- **Cor original** dos takes (HLG convertido com libplacebo spline + perceptual), sem grade nem LUT.

## Som (`som_asmr.py`)
- Ler só o áudio de cada take direto do Drive e separar com o Demucs (`htdemucs`). Usar **bateria + baixo + outros**,
  ou seja, tudo menos a voz.
- Cada plano toca o som **do próprio take, no mesmo trecho da imagem**. Cruzamento de 40 ms entre planos.
  Passa-alta em 90 Hz (tira o ronco da coifa). Nível por plano: -21 a -23 dB na chapa, -24 a -26 dB fora dela.
- **Leito contínuo** de chapa vazia a -36 dB (no Rubi'n, IMG_5483) por baixo de tudo, para não ter buraco.
- Fade de 1 s no fim. Mix em -16 LUFS; o export troca o áudio do render (que sai ~-20) e fecha em **~-15,7 LUFS**.
- **Conferir fala:** transcrever o mix. O whisper alucina "Tchau"/"Obrigado" em cima do vapor; nesse caso medir o
  `vocals.wav` do trecho (no Rubi'n, -64 dB). Antes de montar, transcrever os brutos e evitar os trechos com fala.

## Letras e fontes
| Camada | Fonte | Tamanho / cor | Posição | Entrada e saída |
|---|---|---|---|---|
| "som ligado" | Inter SemiBold 600 | 36 px branco, pílula escura com borda | `top: 900px`, centro | sobe 24 px saindo do desfoque (0,4 s) a 0,15 s; sai 0,3 s antes do 1º corte |
| Sussurro (até 2) | Instrument Serif itálico | 92 px creme `#f3e6c4`, minúscula, com ponto final, sombra forte | `top: 1240px` | sai do desfoque em 0,7 s (`expo.out`) 0,25–0,3 s depois do corte; some com desfoque 0,12–0,2 s antes do corte |
| Dias de funcionamento | Instrument Serif itálico | 124 px creme ("aberto todos os dias") | `top: 1150px` | mesma entrada do sussurro, 0,1 s depois do último corte |
| Horário | Inter SemiBold 600 | 34 px branco, maiúsculas, `0.16em` ("DAS 18H ÀS 23H20") | `top: 1320px` | sobe 16 px, 0,45 s depois dos dias |
| Fechamento | card do Instagram (biblioteca 01) | | `top: 1480px` | 0,9 s depois do último corte |

- Os sussurros dizem só o que o plano mostra ("escuta esse bacon." no bacon chiando, "agora olha o cheddar." no corte).
  Ficam em planos de fundo escuro; em fundo claro (papel branco) a sombra forte segura a leitura.
- **Sem nome do lanche e sem preço.** Os dias e o horário vêm do Instagram/cardápio da loja no dia da produção.

## Combina com
02 já está embutido (som ligado) e 01 no fechamento. Não misturar com 05, 09 ou 10, que são estilos narrados e rápidos.
