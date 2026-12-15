# Cabral Villa Gourmet · estilo 01 "Edição fome" (15/12/2026)

**Aprovado em 15/12/2026** (v1, sem ajustes).

Quarta peça da Cabral e primeira no estilo 01 (já tinha descoberta, áudio de WhatsApp e ficha de qualidade).
Desejo narrado, sem preço, fecha com dias e horário + card do Instagram (biblioteca 01).
Export: `exports/cabral/cabral_fome_v1.mp4` (25,8 s, 1080x1920, 30 fps, -14,3 LUFS, trilha 13 dB sob a voz).

## Narração
Se você tá com fome, nem assiste esse vídeo. Tarde demais. Olha essa pizza saindo do forno, o queijo dourando,
borbulhando. Agora o barbecue defumado, desenhado em cima da copa lombo desfiada. Corta, e o queijo vem junto,
puxando. Isso é Cabral Villa Gourmet, lá no Cabral, em Contagem. De quinta a domingo, à noite. Clica no link e
garante a tua pro jantar.

Ângulo: Produto/apetite (#34 Demonstração + #43 Especificidade) com gancho de psicologia reversa (#78). Termina em
"jantar" (oxítona) para a voz não engolir a última sílaba.

## De onde vem cada afirmação (cardápio app.cardapioweb.com/cabral_villa_gourmet, lido em 15/12/2026)
- Cabral, Contagem/MG: endereço do perfil (Alameda dos Pelicanos, 500, Cabral, Contagem).
- Barbecue defumado sobre copa lombo desfiada: "Pizza Copa Lombo, Requeijão Cremoso e Barbecue (021)": "copa lombo
  assado e desfiado, generosas camadas de requeijão cremoso, cebola roxa, molho barbecue defumado".
- "De quinta a domingo, à noite": horário do cardápio: qui e sex 17h–23h; sáb e dom 9h–15h e 18h–23h (seg a qua fechado).
- Sem preço e sem promoção. (Existe o cupom ativo "Entrega Grátis" até 3 km, não usado nesta peça.)
- O cardápio antigo da ficha (cabralvg.menudino.com) não foi usado: o cliente passou o Cardápio Web.

## Voz
ElevenLabs Mariana (`tZ2oxQJXfOrGrN7iKnta`), eleven_v3, `[excited]`, 1 geração, com guarda "[pause] Valeu!" cortada.
Take cru: `vozes/mariana_take1.mp3` (26,4 s). `avaliar_voz.py`: 1 "erro" (Whisper ouviu "tá de" em "Tarde");
o trecho transcrito sozinho deu "Tarde" com confiança 0,94, então o take ficou. 0/8 subidas no fim de frase.
Preparada com `colar.py` (novo, segue a regra atual: só silêncio > 0,45 s vira 0,25 s; fim pelo som, antes da guarda):
26,3 → 24,2 s, 3 silêncios encurtados. Transcrição do export = texto, palavra por palavra; fim cai até -81 dB.

## Takes (pasta do cliente no Drive, `ids_drive.txt`, cor original, sem zoom)
Plano por fala: FOME 20260523_212139 · nem assiste 20260509_230432 · tarde demais 20260604_183328 ·
saindo do forno 20260510_181833 (esteira) · do forno 20260509_230358 (pá na frente do forno) · QUEIJO dourando
20260523_212139 · borbulhando 20260509_230432 · BARBECUE 20260613_184047 (bisnaga) · defumado 20260830_203438 ·
desenhado 20260620_200026 · copa lombo 20260510_220641 · desfiada 20260510_220815 · corta 20260815_202452 ·
queijo puxando 20260509_230420 · Cabral Villa Gourmet 20260523_215632 (caixa) · lá no Cabral 20260919_203157 ·
em Contagem 20260905_213945 · quinta a domingo 20260604_183328 · fechamento 20260919_194234 (pizza inteira, plano aberto).
Os brutos da Cabral já são SDR bt709 (Samsung): `mezz.sh` só redimensiona, sem tonemapping.

## Grafismo, som e música
- Legenda Inter branca; FOME, QUEIJO e BARBECUE em Anton #f6b928 (amarelo-dourado do logo); dourando, borbulhando,
  defumado, desfiada e puxando em Instrument Serif creme grande; flash nos cortes de "saindo", "barbecue" e "e o queijo".
- Card do Instagram (biblioteca 01) com o logo do Cardápio Web, a partir de "Clica".
- Efeitos do Drive (03): whoosh-short, pop, impact-bass-1, click-soft.
- Música: "Clima Italia - Caos no Beat - 135 BPM" (Drive 02, CAPCUT/00 - ★ FAVORITOS), pizzaria + cortes rápidos.
  `mixar_musica.py` com ALVO -27 (com -21 a trilha ficou só 7 dB sob a voz).
- GSAP 3.14.2 local em `assets/js/` (a CDN não abre na sessão na nuvem).

## Refazer
`bash mezz.sh` → `python colar.py vozes/mariana_take1.mp3 vozes/texto.txt` → `python build.py base` →
`npx --yes hyperframes@0.8.212 check` → `npx --yes hyperframes@0.8.212 render -q delivery -f 30 -o renders/cabral_fome_v1.mp4` →
`python mixar_musica.py renders/cabral_fome_v1.mp4 ../../exports/cabral/cabral_fome_v1.mp4`.

## Para subir
- Link do anúncio: https://app.cardapioweb.com/cabral_villa_gourmet
