# Biblioteca de elementos padrão

Elementos que o Arthur aprovou em vídeos entregues e quer reaproveitar. Antes de criar um grafismo novo para
uma função que já existe aqui (fechamento, oferta, legenda...), usar o da biblioteca e só adaptar o conteúdo.

Cada elemento tem a própria pasta numerada com:
- `LEIAME.md`: o que é, quando usar, o que trocar, posição, tempo de animação e som;
- `componente.html`: código pronto para colar num projeto HyperFrames (classes com prefixo `bib-`);
- `previa.html`: abre no navegador e mostra o elemento animado;
- `referencia_*.png/jpg`: como ficou no vídeo aprovado;
- `assets/`: arquivos de exemplo e o som do elemento.

## Elementos

| # | Elemento | Função | Aprovado em |
|---|---|---|---|
| 01 | [Card do Instagram](01_card_instagram/LEIAME.md) | Fechamento: foto do perfil + @ + "peça no link abaixo" | 30/10/2026 · Burger House ASMR v4 |
| 02 | [Selo "som ligado"](02_selo_som_ligado/LEIAME.md) | Abertura de vídeo com som (ASMR): pede para ligar o som | 30/10/2026 · Burger House ASMR v4 |
| 03 | [Notificação do celular](03_notificacao_celular/LEIAME.md) | Oferta/benefício como notificação do app da loja | 30/10/2026 · Burger House UGC v2 |
| 04 | [Selo de gancho](04_selo_gancho/LEIAME.md) | Recorte de público no começo ("PRA QUEM NUNCA PEDIU") | 30/10/2026 · Burger House UGC v2 |
| 05 | [Selos de oferta empilhados](05_selos_oferta/LEIAME.md) | Número gigante entre duas etiquetas ("FIDELIDADE / +50 / PONTOS PRA TROCAR") | 30/10/2026 · Burger House depoimento v3 |
| 06 | [Lista de ingredientes](06_lista_ingredientes/LEIAME.md) | Etiquetas com check, uma por item falado | 29/10/2026 · Doguito v1 |
| 07 | [Cartão de lista](07_cartao_lista/LEIAME.md) | Variedade do cardápio num cartão escuro ("e ainda tem / DOG DE / ...") | 29/10/2026 · Doguito v1 |
| 08 | [Ficha de qualidade](08_ficha_qualidade/LEIAME.md) | Diferenciais como itens numerados (rótulo mono + serifa grande + itálico), faixa no topo que acende por item | 31/10/2026 · Cabral ficha de qualidade v2 |
| 09 | [Teste do hambúrguer](09_teste_hamburguer/LEIAME.md) | Formato de concorrência: 3 perguntas numa lista que se marca, dor em fundo escuro, flash + placar "3/3" + preço + endereço | 09/11/2026 · Alles Burguer concorrência v2 |
| 10 | [Edição "fome"](10_edicao_fome/LEIAME.md) | Estilo inteiro de desejo/UGC narrado: corte seco ~1 s com o take original (sem zoom), flash em 3 cortes, legenda Inter palavra a palavra, gigante Anton **amarela**, sensação em serifa creme, um preço | 09/11/2026 · Rubi'n Burguer fome v2 |
| 11 | [ASMR sem voz](11_asmr_sem_voz/LEIAME.md) | Estilo inteiro sem narração nem música: só o som original da chapa (Demucs sem a voz), montagem do lanche em planos de ~1,5 s com o take original (sem zoom), "som ligado", 2 sussurros em serifa creme, fechamento com dias/horário + Instagram (sem preço) | 09/11/2026 · Rubi'n Burguer ASMR v2 |

**Combinações por estilo** (para não misturar linguagens no mesmo vídeo):
- Editorial / ASMR (calmo): 01, 02. ASMR sem voz completo: 11 (já traz o 02 e fecha com o 01).
- TikTok nativo / UGC leve: 01, 03, 04.
- UGC agressivo / depoimento: 05 (+ 01 no fechamento).
- Guia local / cardápio (Anton + mostarda e ketchup): 06, 07 (+ 01 no fechamento).
- Qualidade / premium (escuro, cor do logo): 08 (+ 01 no fechamento).
- Concorrência / teste (Anton + Inter, cor do logo e cor de apoio): 09 (+ 01 no fechamento).
- Desejo / fome (cortes rápidos, Inter + Anton amarelo + Instrument Serif creme): 10 (+ 01 no fechamento).

## Como adicionar um elemento
1. Só entra o que foi aprovado num vídeo entregue.
2. Criar a pasta com o próximo número (`02_nome/`), copiar a estrutura do 01.
3. Recortar a referência do vídeo exportado e registrar de qual vídeo e data veio.
4. Atualizar a tabela acima.
