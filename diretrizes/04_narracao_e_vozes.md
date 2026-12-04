# Narração e vozes

## Como deve soar
- **Contínua:** acabou uma frase, começa a outra, como no vídeo de guia local de referência (~220 palavras por
  minuto). Narração "travada, com muito espaçamento" foi reprovada.
- **Mas não picotada:** cortar toda pausa acima de 0,08 s deixou a voz robótica. Padrão: escolher um take que já
  sai corrido (≥ 220 ppm) e só encurtar silêncio anormal (mais de 0,45 s vira 0,25 s).
- **Calma não é lenta:** speed 0,90 no guia local; 1,05 já pareceu corrido demais. O ritmo da peça vem da voz e da
  duração dos planos.
- **Sem subir o tom no fim da frase.** Meça (`ferramentas/avaliar_voz.py` conta as subidas).
- **Do dia a dia, enérgica, não de locutor.** No ElevenLabs, filtre vozes conversacionais/sociais e pule tudo que
  seja "announcer", "locução", "radio", "VSL" ou "commercial narrator". Para cliente novo ou troca de voz, mande
  ao Arthur uma lista curta com prévias e só gere depois que ele escolher.

## Escolher a voz
- **Região:** a "Narrador guia local" (VoiceStudio 47e015f2) **não pode** em BH, Contagem e região. Fora dali,
  pode (já usada em Avaré, Rio Preto, Rio do Sul).
- Vozes clonadas e IDs: [catálogo de vozes](../vozes/catalogo_vozes.md). Uso autorizado pelos donos.
- Peças do mesmo cliente com estilos diferentes podem usar vozes diferentes (ex.: UGC com @guiacapixaba,
  concorrência com @sampadicas, diferenciais com o guia local).
- **Voz padrão (10/11/2026): ElevenLabs "Mariana - Bright and expressive"** (`tZ2oxQJXfOrGrN7iKnta`, eleven_v3,
  `[excited]`, 1 geração, colar em 1 passada).
- **Voz padrão (11/11/2026): ElevenLabs "Malu - Casual Explainer"** (`fhtZMBwha5du5OxuvexO`, eleven_v3, 1 geração),
  casual e explicada. As duas são padrão: Mariana para oferta e fome (mais enérgica), Malu para descoberta, diferenciais
  e passo a passo. Outra voz só quando o Arthur pedir ou a peça exigir. A Malu ainda não foi usada numa peça nossa:
  no primeiro uso, conferir tudo no Whisper.
- **Opções para troca de voz (12/11/2026)**, todas casuais, de rede social (prévias em `vozes/amostras/`):
  - **"Ana Alice - Friendly and Clear"** (`ORgG8rwdAiMYRug8RJwR`), feminina e clara: **aprovada**, escolhida pelo Arthur
    na oferta do combo da Rota da Pizza; 1º take limpo, preço por extenso lido inteiro, fim sem corte.
  - "Lucas - Social Media Voice" (`7lu3ze7orhWaNeSPowWx`), masculina jovem: opção quando a peça pedir voz de homem.
  - "Alice - Brazilian Creator" (`xMGbstDe7gGBMg3DqxOc`), feminina jovem e enérgica.
  Quando o Arthur pedir outra voz, mande estas prévias (e a padrão que não está em uso) e gere só depois da escolha.
- ElevenLabs aprovado: "Will - For VSL" (paulista, eleven_v3) na Mutinga. O "Gabriel — Friendly Brazilian Ad
  Voice" foi reprovado por parecer locutor de rádio.

## Gerar
- **Uma geração por vez** (ElevenLabs `generations_count: 1`). Revise o texto antes (vírgulas, palavras de risco,
  ver [copy](03_copy_e_cardapio.md)); se sair com erro, corrija e gere outra.
- ElevenLabs v3: a tag `[excited]` no início e frases sem vírgula picotada dão o ritmo dinâmico.
- VoiceStudio: `language "pt"`, `steps 64` (mais natural que 32), `speed 1.0` (@sampadicas) ou `0.9` (guia local).
  Cliente MCP direto em `ferramentas/vs_tts.py` quando o MCP da sessão não conecta. O backend leva ~1 min para
  subir depois de abrir o app (porta 3900 responde 503 enquanto isso): espere, não reabra.
- **O VoiceStudio decide a duração pelo tamanho do texto.** Se todos os takes do mesmo texto saem com a mesma
  duração exata, a última palavra pode vir cortada. Texto longo (~70 palavras): gere em dois trechos e emende
  numa pausa de fim de frase.

## Conferir (sempre, em todo take)
Não dá para confiar só no ouvido de quem gerou. Transcreva e meça:

```bash
VOCAB="Nome da Loja, Bairro, Nome do Lanche." python ferramentas/avaliar_voz.py texto.txt take1.wav
```

| O que olhar | Sinal de problema |
|---|---|
| Palavras contra o texto | qualquer troca ("Taboão" → "tabuão", "Se você" → "Você") |
| Duração de cada palavra | > 0,55–0,6 s costuma ser gaguejo ("ci ci cinquenta") |
| Confiança baixa (< 0,75) | pronúncia estranha, mesmo quando a palavra está certa |
| Início do take | estalo de ~0,3 s antes da 1ª palavra (o `colar` tira; no ElevenLabs, desligue isso: cortou o "Em") |
| Fim do take | a última sílaba precisa cair até o silêncio; marque o fim pelo som, não pelo Whisper |
| Vogal aberta/fechada | F1 da vogal tônica (`projetos/doguito-stories/medir_vogal.py`) |

- Whisper: `faster-whisper large-v3`, CPU `int8`, com prompt **curto** só com nomes próprios (prompt longo faz
  ele pular palavras e mascara erro).
- O Whisper transcreve "Alles" como "Alice": é assim que se lê, não é troca.
- **Whisper sem pista também inventa** (03/12/2026): ouviu "Tibaia" no lugar de "Atibaia" e criou um "Entendeu?" em cima do fim
  do "seu" num take da Malu; numa fala real ouviu "Vamos lá" onde era a deixa do entrevistador. Antes de cortar ou refazer por
  causa de uma palavra suspeita, recorte só aquele trecho, transcreva **com o texto como pista** e olhe o envelope do volume. Se a
  sílaba está lá, o take fica.
- Lucas (eleven_v3) engoliu o M de "Montada" depois de uma pausa ("Untada"): evite frase começando com M depois de pausa, ou confira
  o início da palavra no envelope.

## Consertar sem refazer tudo
- Mude só a frase reprovada e mantenha o resto do take aprovado. Retake da frase inteira pode estragar outra
  palavra que estava boa.
- Emende numa pausa de fim de frase, nunca colado numa hesitação (`ferramentas/emendar_trechos.py`).
- Queda de volume nem sempre é pausa: pode ser o fechamento de um "t" ou "d" dentro da palavra. Transcreva o
  resultado de toda emenda.
- O fim da narração vem do som (último trecho acima de -38 dB + 0,2 s), nunca de `fim_do_whisper + 0,15 s`:
  isso já cortou "aqui embaixo" e "depois me conta".

Mais detalhes (formatos de narração, ganchos, CTAs, modelos prontos): [guia de narração](originais/guia_narracao.md).
