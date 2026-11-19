# Rubi'n Burguer · vídeo inicial de diferenciais (09/11/2026)

Vídeo: exports/rubin/rubin_diferenciais_v3.mp4 (1080x1920, 31,4 s, -14,1 LUFS). Aguardando retorno.

## v3 (09/11/2026): voz Isabel, falas coladas, cor original
- Voz Gabriel reprovada ("parece locutor de rádio"). Arthur escolheu a Isabel (6hkkfs8V3kXPsN2SsF3W) entre 4 femininas; uma geração, [excited].
  Ele gostou da voz e pediu as falas coladas, estilo Curte BH: comum/colar_junto.py corta todo trecho abaixo de -36 dB por 0,12 s ou mais
  e deixa 0,05 s (duas passadas, 31,8 → 28,7 s). Prova: a transcrição com o texto como pista bate palavra por palavra antes e depois.
  Sem pista o Whisper lê "Rubem Brio"/"Fica no link": já estava assim no take aprovado.
- Cor: os takes eram HLG; a bt.2390 clareava e alaranjava. Refeitos com libplacebo spline + perceptual, comparados com a miniatura do Drive
  (comparacao_cor.jpg). Sem filtro por cima.
- Trilha 13,4 dB sob a voz (ALVO -21,5).

## v2 (09/11/2026): narração refeita
Arthur pediu voz mais dinâmica, sem a pausa em "na chapa, na hora" e sem o "dôra" do bacon. Texto: "montado na hora direto na chapa", "O bacon tostando do lado"; tag [excited]; **uma** geração só (regra dele). O take saiu mais expressivo (faixa de tom 11,8 contra 9,9 semitons) mas lento (150 ppm), então foi acelerado 1,12x (atempo) e as pausas >0,3 s viraram 0,18 s (comum/colar_rapido.py): 174 ppm. Trilha 12,8 dB sob a voz.
v1 (exports/rubin/rubin_diferenciais_v1.mp4) tinha o take 2, 160 ppm.
Cliente, fontes e copy: copy.md. Montagem e grafismo: build.py (`python build.py base` remonta o fundo). Trilha: mixar_musica.py.

## O que é
A montagem do **Rubi'n Grill** (R$ 22,99 no cardápio de 09/11/2026) na chapa vira uma ficha de qualidade
(biblioteca 08, laranja do logo #f28a1a): 01 carne artesanal 120 g, 02 bacon, 03 cheddar, 04 brioche, 05 maionese grill e picles.
Depois nome + preço no corte, letreiro neon da loja com "todo dia, a partir das 18h", entrega em Padre Bernardo e card do Instagram (biblioteca 01).

## Voz e trilha
- ElevenLabs "Gabriel — Friendly Brazilian Ad Voice" (WPgqgCVa3mD38JuyODU6), eleven_v3, take 2 (o take 1 falou "Pé de Bernardo").
  Só duas pausas longas encurtadas (>0,45 s → 0,25 s). A limpeza de clique inicial do colar.py comia o "Em": desligada para ElevenLabs.
- Trilha ElevenLabs Music v2.5, instrumental gerada para a peça (musica_a.mp3, ~100 BPM), registrada em musicas/catalogo.csv.
  Leito -23 LUFS antes do sidechain, fica 11,4 dB sob a voz. Nenhum som dos takes.

## Takes
Drive "Rubin burguer": IMG_5482-5510 (1080p HLG, convertidos para SDR no mezz.sh com libplacebo bt.2390) e a pasta Fotos.
Usados: 5485, 5487, 5488, 5491, 5497-5500, 5502, 5508-5510 e a foto IMG-20251108-WA0242 (letreiro neon). Ids em takes/drive_lista.txt.
Os VID_2025* são stories antigos com texto queimado; ficaram fora.

## Conferir antes de subir
- Preço R$ 22,99 lido no anota.ai em 09/11/2026: reconferir se o anúncio demorar a subir.
- A foto do letreiro tem um outro burger (duplo com salada) e uma lata de Fanta ao fundo.
- O cardápio do anota.ai não tem pizza, embora o Instagram anuncie; pizza ficou fora.

## Sem zoom (19/11/2026)
Arthur viu os takes "tremidos": o zoom lento por quadro andava em degraus de 2 px. `base()` agora usa enquadramento fixo
(o mais aberto dos dois zooms, na prática o take original); fotos com avanço suave feito a 4x (zoompan). Mesma montagem,
voz, textos e trilha da versão aprovada; render `--quality delivery --crf 14`. Export: `exports/rubin/rubin_diferenciais_v4.mp4`. Refazer:
`bash ../refazer_sem_zoom.sh rubin <cliente>/<arquivo>.mp4` (depois de `python build.py base`).
