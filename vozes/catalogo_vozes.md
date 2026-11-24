# Catálogo de vozes

## ★ Voz padrão · ElevenLabs Mariana (desde 10/11/2026)
**Mariana - Bright and expressive**, voice_id `tZ2oxQJXfOrGrN7iKnta`, modelo `eleven_v3`, tag `[excited]` no início,
`generations_count: 1`. Feminina, enérgica e do dia a dia (não é locutora). O Arthur pediu para salvar como padrão
depois da promo do Dan's Burger ("gostei muito"), já aprovada antes no estilo 01 fome (Rubi'n fome v2).
- Amostra aprovada: `vozes/amostras/elevenlabs_mariana_dans_promo.mp3` (take cru) e o export `exports/dans/dans_promo_2burgers_v1.mp4`.
- Padrão junto com a Malu (abaixo); outra voz só se o Arthur pedir ou o estilo exigir (ex.: voz masculina, voz do guia local).
- Colar com `colar_junto.py` em **1 passada** (a 2ª passada fez o Whisper pular metade do take na Rubi'n).
- Cuidados: ela já cortou a última palavra ("pede o s...") numa geração: conferir o envelope do fim; "Dan's" sai em inglês ("Dance").

## ★ Voz padrão · ElevenLabs Malu (desde 11/11/2026)
**Malu - Casual Explainer**, voice_id `fhtZMBwha5du5OxuvexO`, modelo `eleven_v3`, `generations_count: 1`. Feminina, jovem,
casual, de quem explica (tutorial, receita, rede social), sem tom formal. O Arthur pediu para salvar como padrão
depois de ver um vídeo de um amigo feito com ela. Ainda não usada numa peça nossa: no primeiro uso, conferir no Whisper
(palavras, fim da última palavra, ritmo) como na Mariana.
- Prévia oficial: `vozes/amostras/elevenlabs_malu_previa.mp3`.
- As duas são padrão: Mariana é mais enérgica ("animada", bom para oferta e fome); Malu é mais tranquila e explicada
  (descoberta, diferenciais, passo a passo). Escolher pela peça; outra voz só se o Arthur pedir.

## Opções ElevenLabs para troca de voz (salvas em 12/11/2026)
Lista testada quando o Arthur pediu "outra voz" no combo da Rota da Pizza. Todas casuais, de rede social, não locutor.
Quando ele pedir troca de voz, mandar estas prévias primeiro (mais a padrão que não está em uso) e gerar só depois da escolha.

| Voz | voice_id | Perfil | Prévia |
|---|---|---|---|
| **Ana Alice - Friendly and Clear** ✔ aprovada | `ORgG8rwdAiMYRug8RJwR` | Feminina, clara, simpática, casual | `amostras/elevenlabs_ana_alice_previa.mp3` |
| Lucas - Social Media Voice | `7lu3ze7orhWaNeSPowWx` | **Masculina**, jovem, de rede social | `amostras/elevenlabs_lucas_previa.mp3` |
| Alice - Brazilian Creator | `xMGbstDe7gGBMg3DqxOc` | Feminina, jovem, enérgica, de criadora | `amostras/elevenlabs_alice_creator_previa.mp3` |

- **Ana Alice** foi a escolhida pelo Arthur e usada no `exports/rota/rota_combo_v1.mp4` (peça de oferta, estilo 11):
  eleven_v3, `[excited]`, 1 geração com guarda "[pause] Valeu!" cortada. Primeiro take limpo: 57 palavras certas,
  preço por extenso lido inteiro ("quarenta e nove e noventa e nove"), fim decai em silêncio sem cortar a última palavra.
  Take cru: `amostras/elevenlabs_ana_alice_rota_combo.mp3`.
- **Lucas** é a opção masculina casual quando a peça pedir voz de homem (antes de cair no Will, que é mais de VSL).
- Lucas e Alice Creator ainda não foram usados numa peça: no primeiro uso, conferir tudo no Whisper.

## ElevenLabs · clone autorizado "Narrador Black Tia Penha" (24/11/2026)
voice_id `L64gZux0CID4ryb0PIQT` (Instant Voice Clone, conta Starter). Masculina, enérgica, de criador de vídeo do YouTube
(comentário de cinema), tom médio ~225 Hz. **Uso autorizado pelo dono da voz** (confirmado no pedido de 24/11/2026).
- Amostra: 130 s de fala do vídeo enviado (trechos 09:00-10:00, 05:30-06:07, 02:00-02:33), voz separada da trilha com
  Demucs htdemucs, mono, loudnorm -18. Melhor parte: 09:00-10:00 (frases curtas e enérgicas).
- Primeiro uso: Black da Tia Penha (`projetos/tiapenha-black`), eleven_v3 + `[excited]` + `language_code: pt`, 1 geração:
  193 ppm, todas as palavras certas, fim sem corte, tom igual ao da amostra (229 x 225 Hz).
- Cuidados: o "de" de "Angus de cem" saiu colado ("Angusdicem"); o Whisper não o pega. Conferir de ouvido.

# VoiceStudio (vozes clonadas)

Perfis clonados a partir de `referencias/referencias_narracao/` em 28/10/2026.
Uso autorizado pelos donos das vozes (confirmado por Arthur em 28/10/2026).

Cada amostra: ~15 s de fala limpa, voz separada da música com Demucs (htdemucs),
mono 24 kHz, transcrição de referência feita pelo próprio VoiceStudio.
Testes com a mesma frase em `vozes/testes/` (ouça antes de escolher).

| Perfil no VoiceStudio | ID | Origem da amostra | Estilo de fala |
|---|---|---|---|
| Narrador guia local (ref mp4) | 47e015f2 | REF_NARRADO (2).mp4, 0 a 14 s | Guia local, ~219 ppm (usado na Black Week da Turco) |
| Narrador anúncio depoimento (ref .mov) | 8b2b2ea9 | REF_NARRADO (2).mov, a partir de 3,2 s | Depoimento em 1ª pessoa, muito rápido (~279 ppm) |
| Narrador @armaeutaubate | 88b2a0df | vídeo do mega feirão (…2711047…), 0 a 16 s | Oferta/evento, rápido e informativo |
| Narrador @gabrielbruno | 9c69c0e6 | pizza mais barata x mais cara (…3218885…), 0 a 16 s | Review em cena, conversado |
| Narrador @goianiaeregiao | 06f1cb79 | Super Discão (…2607908…), 0 a 15 s | Guia local Goiânia, ~200 ppm |
| Narradora @guiacapixaba | 8cc55e0b | Florada Café (…1933396…), 0 a 16 s | Guia local, voz feminina |
| Narrador @rolezandocuritiba | 6cb0eb7f | Kenzuki (…1320844…), 0 a 15 s | Guia local, didático |
| Narrador @sampadicas | e19257bd | italiano Marina (…0722879…), 0 a 15 s | Guia/review, opinativo |
| **Equipe · Arthur (masculina) v3** | 5c4f6c67 | `vozes_proprias/Voz Arthur Masculina.ogg`, bloco 1 (0 a 15,7 s) | Voz própria da equipe, guia local |
| **Equipe · Bárbara (feminina) v2** | 7abf1777 | `vozes_proprias/Voz Bárbara Feminina.ogg`, bloco 1 + 1ª frase do 2 (0 a 18,2 s) | Voz própria da equipe, feminina |
| **Equipe · Arthur calmo (premium)** | 03ceb50a | `vozes_proprias/Voz Arthur Masculina.ogg`, bloco 6 (87,9 a 97,5 s) | Mais calma e grave, para marcas premium/artesanais |

Vozes da equipe (28/10/2026): gravação limpa (sem música, ruído de fundo ~ -87 dB), sem necessidade de
Demucs; amostras normalizadas a -18 LUFS. As gravações não trazem o Bloco 0 (frase de autorização):
guardar a autorização por escrito.

**Avaliação de uso (28/10/2026):** no anúncio da Perto do Fogo, a narração com a Bárbara (7abf1777) foi
reprovada pelo Arthur por soar pouco natural; a versão final usou o Arthur v3 (5c4f6c67). Antes de usar a Bárbara
de novo, regravar a amostra dela com mais energia ou testar outro trecho do áudio.

**Perto do Fogo v3 (29/10/2026):** narração final com @rolezandocuritiba (6cb0eb7f), speed 1.05, sem pausas.
Na mesma rodada, @goianiaeregiao comeu o "Se" inicial nas 2 versões e @sampadicas trocou "Tio Mucufa" por
"de um Mucufa". As vozes clonadas já saem contínuas; as pausas das versões anteriores vinham do encaixe
frase a frase na edição, que foi abandonado (ver regra de narração contínua).

**Perto do Fogo v4 (29/10/2026):** teste com Arthur v3 (5c4f6c67), speed 1.05, narração contínua. De 3 takes,
o take 3 falou tudo certo; o 1 tropeçou em "Tio Mucufa" e o 2 em "Ponta Grossa"/"Tio Mucufa". Para conferir takes,
usar faster-whisper medium com a copy como `initial_prompt` (o small junta e troca palavras).

**Doguito v1 (29/10/2026):** @sampadicas (e19257bd) engole o "Se" inicial ("Se você é de..." vira "Você é de...")
nas 3 tentativas; escrever o gancho já como pergunta ("Você é de Rio do Sul?") resolve. Em 1 de 2 takes trocou
"lá no Taboão" por "lá não tá bom": sempre conferir nomes de lugar na transcrição (medium, sem initial_prompt).

**Doguito contagem (29/10/2026):** @guiacapixaba (8cc55e0b) em lista curta de palavras: take 1 trocou "ketchup"
por "cachorro", take 2 trocou "Pão" por "São"; take 3 limpo. Para conferir takes, o faster-whisper `large-v3`
roda local no CPU e é o mais confiável (o medium e o small erram nomes de ingredientes).
Palavra estrangeira: "ketchup" saiu estranho; escrever "quétchup" no texto resolve. Quando nenhum take sai
inteiro, emendar dois takes no ponto final entre frases (mesma voz, volume igualado, fade de 50 ms).

**Burger House depoimento (30/10/2026):** "Narrador anúncio depoimento" (8b2b2ea9) em speed 0.90 pode gaguejar
em número por extenso ("ci ci cinquenta") e soltar um "né?" entre frases. A transcrição não mostra o gaguejo
como palavra extra: ele aparece como palavra longa demais (cinquenta com 0,62 s contra 0,30 s normal). Conferir
a duração de cada palavra (>0,55 s é suspeito) e trocar o trecho por outro take (emendar_trechos.py).

**Ruído antes da primeira palavra (30/10/2026):** a @guiacapixaba (8cc55e0b) soltou um estalo de ~0,3 s no início
dos 4 takes, antes do "Gente", com um silêncio curto entre os dois. O whisper marca a primeira palavra a partir de
0,0 s e esconde o ruído. Checar o envelope de volume dos primeiros 0,8 s de todo take; o colar_narracao.py da
burgerhouse-ugc já remove sozinho (tirar_ruido_inicial). Copiar essa função para os próximos projetos.

**Entonação de pergunta (30/10/2026):** as vozes clonadas costumam ler "Primeira vez na X?" como afirmação (tom
cai no fim). Pergunta com verbo no começo ("É a sua primeira vez na X?") subiu em 1 de 3 takes do @rolezandocuritiba.
Gerar 3+ takes só da pergunta e medir a subida do tom no fim (scratchpad pitch.py: >1,05x = pergunta).

**Fluidez (30/10/2026, Cabral):** o Arthur achou a @gabrielbruno (9c69c0e6) "travada" em fala corrida de anúncio
(arrasta palavras, ~195 ppm, muitas pausas). Narrador guia local (47e015f2) em speed 1.0 deu 237 ppm sem nenhuma
pausa para cortar e foi a escolha. Para anúncio de fala corrida, preferir guia local; medir ppm e pausas na conferência.

**Perfis com defeito (apagar no VoiceStudio):** `Equipe · Arthur (masculina)` 6a9082ac e
`Equipe · Bárbara (feminina)` 085d678a não geram fala (amostra acima de 20 s), e
`Equipe · Arthur (masculina) v2` 253163cd pula a primeira frase do texto.

**Regra para clonar no VoiceStudio:** amostra de até 19 s. Acima de 20 s ele descarta o texto de referência
e exige um modelo de transcrição; sem ele, a voz não gera fala.

## Resultado do teste (mesma frase, 28/10/2026)
Frase: "Se você é de Goiânia, anota essa. A hamburgueria fica ali no Setor Oeste e o burger que mais
sai leva abacaxi grelhado no mel e queijo tostado na chapa. Então já marca quem vai com você."

Todas as 8 vozes falaram a frase inteira de forma inteligível (conferido por transcrição).
Pontos para regravar quando usar:
- @guiacapixaba: "Setor Oeste" saiu parecido com "centro-oeste".
- @goianiaeregiao: "hamburgueria" saiu parecido com "umburgueria".
- Narrador guia local: "Setor Oeste" com leve tropeço ("Sestor").
- @armaeutaubate: engoliu o "Se" do começo ("E você de Goiânia").

Duração da frase: 8,1 s (depoimento, a mais rápida) a 11,0 s (@gabrielbruno, a mais lenta).

## Como usar
- MCP do VoiceStudio: `generate_speech` com `profile_id` acima, `language: "pt"`, `steps: 32`.
- Ritmo e estrutura de texto: ver `guia_narracao.md`.
- Gere 3 versões e confira o nome da marca na transcrição antes de editar.

## Arquivos de origem das amostras
`elementos_do_projeto/vozes/amostras/ref_<perfil>.wav` (voz isolada usada no clone).

**Doguito stories (04/11/2026):** speed medida contra a meta de 200 a 230 ppm. Com steps 64: @guiacapixaba 1.0 deu 236 ppm e 0.93 deu 230;
@sampadicas 1.05 deu 248 e 0.95 deu 223; guia local 0.97 deu 228. Takes do mesmo texto saem com a mesma duração exata e sem corte no fim
quando o texto tem até ~72 palavras. Whisper large-v3 ouve "Doguito" e "Taboão" certo; o medium ouve "Dogito" e "Tabuão", então não usar o medium para julgar.
Rodar Demucs junto com o VoiceStudio numa GPU de 4 GB travou a geração (574 s num take que leva 30 s): um de cada vez.

**Vinagrete (04/11/2026):** @sampadicas, @guiacapixaba e guia local leem "vinagrete" com "ê" fechado, reprovado pelo Arthur. Escrever "vinagréti" no texto gerado abre a vogal
(F1 da tônica de ~380 para ~470 Hz). Medir com doguito-stories/medir_vogal.py e conferir o resto do texto: o take com F1 mais alto às vezes troca outra palavra.

**ElevenLabs (06/11/2026, Mutinga):** "Will - For VSL" (NNbmtunmMPGBeyrKu6KD, sotaque paulista), modelo eleven_v3: 2 takes de 88 palavras sem nenhuma troca de palavra, 29,4 s, números por extenso lidos certo. O take 1 cai no fim das frases, o take 2 subiu em "assim" (1,39x).
