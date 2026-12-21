# Conferência e entrega

Tudo **no arquivo exportado**, não na prévia do HyperFrames: o render já perdeu elemento que aparecia no preview
(degradê sem `data-start`) e a voz já saiu cortada sem que a prévia mostrasse.

## Checklist antes de mandar
- [ ] **Fatos:** cada produto e preço conferido no cardápio de hoje, com fonte no `copy.md`.
- [ ] **Voz:** transcrição do export bate com o texto; nenhuma palavra trocada; nome da loja e da cidade certos.
- [ ] **Início e fim da voz:** sem estalo antes da primeira palavra; a última sílaba cai até o silêncio
      (veja o volume dos últimos 0,5 s).
- [ ] **Quadros:** extraia quadros nos momentos de cada grafismo e no fim (`ffmpeg -ss T -i export.mp4 -frames:v 1`)
      e olhe: texto legível, nada cortado, card do Instagram no plano final.
- [ ] **Bordas:** `node ferramentas/conferir_bordas.cjs <projeto>/index.html` sem nenhum item FORA (mínimo de 90 px de cada lado).
- [ ] **Dados de cliente:** nenhuma comanda, tela ou papel com nome, telefone ou endereço legível.
- [ ] **Sem congelamento:** diferença entre quadros seguidos nunca zera no meio de um plano.
- [ ] **Nitidez e luz:** nenhum trecho desfocado ou escuro.
- [ ] **Volume:** -14 LUFS (`ffmpeg -i export.mp4 -af ebur128 -f null -`).
- [ ] **Som:** narrado sem som original dos takes; música combina com o produto, o público e a narração (anotada no `copy.md`).
- [ ] `npx --yes hyperframes@0.8.212 check` sem erros.

## Nomes e pastas
- Export: `exports/<cliente>/<cliente>_<peca>_vN.mp4` (ex.: `exports/betao/betao_story_ugc_v4.mp4`).
- Render bruto (antes do loudnorm): `projetos/<projeto>/renders/`.
- **Guarde só as duas últimas versões de cada peça**, em `exports/` e em `renders/`. As antigas vão para a
  lixeira (não apague direto: tem que dar para desfazer). Peças diferentes do mesmo cliente guardam cada uma
  as suas duas.
- Não mexa em arquivo que não segue o padrão de nome (pode ser do Arthur) nem em peça que outra pessoa está editando.

## Registrar
- No `copy.md` do projeto: o que mudou na versão, por quê (com a frase do feedback) e o resultado das medições
  (ppm, LUFS, duração).
- Depois da aprovação: anote "Aprovado em DD/MM/AAAA" no `copy.md`, atualize a [ficha do cliente](../clientes/fichas.md)
  e, se a peça trouxe uma regra nova, escreva aqui em `diretrizes/`. Se o vídeo aprovado num **estilo novo** ganha o próximo número da lista (o próximo está em `diretrizes/07_estilos_aprovados.md`; em 21/12/2026 é o 23): suba o MP4 para a pasta [01 - REFERÊNCIAS DE ESTILO](https://drive.google.com/drive/folders/1Q2g-4DCYMPR_uqr3ZDQB1zwyrs5LdHEH) do Drive com o nome `NN - Nome do estilo - Cliente.mp4` e acrescente a linha em `diretrizes/07_estilos_aprovados.md` com o link do vídeo. Número não muda nem é reaproveitado.
