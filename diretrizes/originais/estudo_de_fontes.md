# Estudo de fontes — sistema tipográfico do projeto

Mostruário visual: [fontes/_mostruario/mostruario_fontes.png](fontes/_mostruario/mostruario_fontes.png)
Arquivos para instalar: pasta [fontes/](fontes/) (uma subpasta por família, com a licença).

Todas as fontes são da biblioteca Google Fonts, com licença **SIL Open Font License (OFL)**:
uso comercial livre em vídeos, anúncios e trabalhos para clientes, sem custo e sem crédito
obrigatório. Isso evita o risco de usar uma fonte paga sem licença em material de cliente.

---

## 1. As 5 famílias (+ 1 de apoio)

| # | Família | Tipo | Personalidade | Papel no projeto |
|---|---|---|---|---|
| 01 | **Playfair Display** | Serifa clássica, alto contraste | Elegante, editorial, premium | Títulos e palavra-destaque em itálico (padrão atual) |
| 02 | **Fraunces** | Serifa suave, "artesanal" | Calorosa, acolhedora, feita à mão | Marcas artesanais, padarias, doces, cafés |
| 03 | **Inter** | Sans neutra | Limpa, invisível, muito legível | Legendas de fala, textos de apoio, informações |
| 04 | **Montserrat** | Sans geométrica | Moderna, forte, varejo | Chamadas, combos, ofertas, CTA |
| 05 | **Bebas Neue** | Condensada, só maiúsculas | Impacto, urgência | Palavra-impacto, preço, "NOVO" (1 a 3 palavras) |
| apoio | **IBM Plex Mono** | Monoespaçada | Técnica, discreta | Rótulos pequenos em caixa alta (CAMADA 01) |

### 01 · Playfair Display
- **Autor:** Claus Eggers Sørensen (2011). Inspirada nas serifas de transição do século XVIII.
- **Por que é bonita:** contraste forte entre traços grossos e finos; o itálico é muito
  expressivo e combina com palavras de desejo ("cremoso.", "derretendo.").
- **Pesos na pasta:** Regular, Medium, SemiBold, Bold, ExtraBold, Black + Italic, Medium
  Italic, SemiBold Italic, Bold Italic.
- **Uso ideal:** título em **Bold 700** + destaque em **Medium Italic 500** na cor de destaque.
- **Cuidado:** os traços finos somem abaixo de ~40 px no celular. Nunca em legendas.

### 02 · Fraunces
- **Autor:** Undercase Type, Phaedra Charles e Flavia Zimbardi (2020). Inspirada nas
  serifas "macias" dos anos 1970.
- **Por que é bonita:** cantos arredondados e formas gordinhas que lembram rótulos
  artesanais. Está entre as fontes mais usadas por marcas de comida e café hoje.
- **Pesos na pasta:** Light, Regular, SemiBold, Bold, Black + Light Italic, Italic,
  SemiBold Italic, Bold Italic. Versão gerada no tamanho óptico de título (72) com
  suavidade 50.
- **Uso ideal:** título em **Bold 700** + itálico **Regular 400** no destaque.
- **Cuidado:** é bem característica. Não misturar com Playfair no mesmo vídeo.

### 03 · Inter
- **Autor:** Rasmus Andersson (2017). Desenhada especificamente para telas.
- **Por que é bonita:** é neutra no melhor sentido; deixa a comida e o título aparecerem.
  Excelente acentuação em português.
- **Pesos na pasta:** Regular, Medium, SemiBold, Bold, ExtraBold + Italic, SemiBold Italic.
- **Uso ideal:** legendas de fala em **SemiBold 600**; textos de apoio em **Medium 500**.
- **Cuidado:** não usar como título principal em vídeos premium (fica "corporativo").

### 04 · Montserrat
- **Autora:** Julieta Ulanovsky (2011), inspirada nas placas do bairro Montserrat, em
  Buenos Aires.
- **Por que é bonita:** geométrica, larga e firme; transmite força e clareza em ofertas.
  É uma das fontes mais usadas no varejo e no delivery brasileiros.
- **Pesos na pasta:** Regular, Medium, SemiBold, Bold, ExtraBold, Black + Bold Italic,
  Black Italic.
- **Uso ideal:** chamadas em **Black 900** ou **ExtraBold 800**, em caixa alta;
  informações em **SemiBold 600**.
- **Cuidado:** é larga. Em 9:16, no máximo 2 palavras por linha nos pesos pesados.

### 05 · Bebas Neue
- **Autor:** Ryoichi Tsunekawa / Dharma Type (2010, versão Neue 2014).
- **Por que é bonita:** condensada e alta, ocupa a tela com impacto sem empurrar a comida.
- **Pesos na pasta:** Regular (é a única; já é naturalmente pesada).
- **Uso ideal:** uma palavra grande ("NOVO", "R$ 39,90", "3 QUEIJOS").
- **Cuidado:** nunca em frases ou legendas: o documento mestre pede para evitar fontes
  condensadas em textos longos.

### Apoio · IBM Plex Mono
- **Autor:** Mike Abbink com Bold Monday, para a IBM (2017).
- **Uso:** só rótulos pequenos em caixa alta, com espaçamento largo (0,14–0,18 em),
  **Medium 500**. Já é o rótulo "CAMADA 01" do vídeo do burger.

---

## 2. Combinações aprovadas (um sistema por vídeo)

Cada vídeo usa **um** destes sistemas. Isso dá variedade entre clientes sem gerar
divergência dentro de um mesmo vídeo.

| Sistema | Fontes | Para quem | Exemplo |
|---|---|---|---|
| **A · Premium editorial** (padrão atual) | Playfair Display + Inter + IBM Plex Mono | Hamburguerias premium, restaurantes, pratos autorais | "CAMADA 01 / Cheddar *cremoso.*" |
| **B · Artesanal acolhedor** | Fraunces + Inter | Padarias, confeitarias, cafés, pizzarias de fermentação natural | "FEITO NA CASA / Cheddar *da casa.*" |
| **C · Promo / delivery** | Bebas Neue + Montserrat | Ofertas, combos, lançamentos, campanhas de delivery | "NOVO / CHEDDAR BACON DUPLO" |
| **D · Editorial cinematográfico** | Anton + Inter + Instrument Serif Italic | Vídeos narrados com história, lançamentos, marcas com atitude | "*derretendo*" pequena + "CHEDDAR" gigante atrás do burger |

O Sistema D vem da referência visual 3 (tipografia cinética editorial, ver `guia_de_estilo.md`).
Anton e Instrument Serif estão em `fontes/Anton` e `fontes/InstrumentSerif` (licença OFL), ainda não
instaladas no Windows.

Combinações que **não** fazer: Playfair + Fraunces (duas serifas com personalidade
competindo); Bebas + Playfair (choque de tom); mais de 3 famílias no mesmo vídeo.

---

## 3. Tamanhos de referência (vídeo 1080 × 1920)

| Nível | Tamanho | Peso típico |
|---|---|---|
| Palavra-impacto (Bebas) | 160–240 px | Regular |
| Título principal | 104–128 px | Bold 700 (serifas) / Black 900 (Montserrat) |
| Destaque em itálico | mesmo tamanho do título | Medium/Regular Italic |
| Legenda de fala | 52–64 px | Inter SemiBold 600 |
| Texto de apoio | 34–40 px | Inter Medium 500 |
| Rótulo (eyebrow) | 28–32 px, espaçamento 0,18 em | IBM Plex Mono Medium 500 |

Nada abaixo de 28 px. Texto sempre entre 168 px e 1330 px de altura (fora da interface
do Reels/TikTok).

---

## 4. Regras rápidas

1. **Um sistema por vídeo**, no máximo 3 famílias (contando a mono).
2. **Contraste vem do peso e do itálico**, não de mais fontes.
3. **Uma palavra destacada por frase**, na cor de destaque.
4. **Caixa alta só** em Bebas, Montserrat de chamada e nos rótulos mono.
5. **Sem contorno grosso e sem sombra pesada:** no máximo uma sombra suave para leitura.
6. **Revisar acentos** (ã, õ, ç, é) antes de exportar: todas as fontes da pasta têm o
   português completo.

---

## 5. Referências famosas do mercado e os equivalentes livres

Fontes pagas que aparecem muito em marcas de comida, e o que usamos no lugar:

| Fonte famosa (paga) | Onde aparece | Equivalente livre na pasta |
|---|---|---|
| Didot / Bodoni / Canela | Moda, restaurantes finos, editorial | Playfair Display |
| Recoleta / Cooper | Cafés, padarias, marcas artesanais | Fraunces |
| Helvetica / SF Pro / Neue Haas | Apps, marcas neutras | Inter |
| Gotham / Proxima Nova / Futura | Varejo, fast food, delivery | Montserrat |
| Knockout / Impact / Druk | Promoções, esportes, impacto | Bebas Neue |

Se um cliente já tiver fonte de marca licenciada, ela substitui a família equivalente
do sistema.

---

## 6. Como instalar e usar

- **Windows (para CapCut, Photoshop, etc.):** abra a subpasta da família em
  `fontes/`, selecione todos os `.ttf`, clique com o botão direito e escolha
  **Instalar para todos os usuários**. Feche e reabra o programa.
- **CapCut:** depois de instalar no Windows, a fonte deve aparecer na lista de fontes do
  painel Texto. Se não aparecer, verifique se a sua versão permite importar uma fonte
  local pelo próprio painel de texto.
- **HyperFrames (nosso editor de código):** Playfair Display, Inter, Montserrat e IBM
  Plex Mono já vêm embutidas. Fraunces e Bebas Neue precisam de `@font-face` apontando
  para os arquivos em `assets/fonts/` do projeto.
- **`fontes/_variaveis/`:** versões variáveis originais (um arquivo com todos os pesos).
  Melhores para web e HyperFrames; para CapCut, use as estáticas das subpastas.
