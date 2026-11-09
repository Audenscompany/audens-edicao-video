# 04 · Selo de gancho (marca-texto)

![referência](referencia.jpg)

Recorte de público ou promessa no começo do vídeo ("PRA QUEM NUNCA PEDIU"). Aprovado pelo Arthur em 30/10/2026 (Burger House UGC cliente novo v2, `exports/burgerhouse/burgerhouse_ugc_cliente_novo_v2.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, som `pop.mp3` |

## Regras de uso
- **Posição:** topo (`top: 200px`), centralizado, inclinado -2°.
- **Tempo:** entra logo no início (0,15 s) e fica até o primeiro corte.
- **Animação:** estoura de 40% girando (`back.out(2.4)`, 0,35 s); sai subindo.
- **Som:** `pop.mp3`, volume 0,26, na entrada.
- **Texto:** curto, caixa alta, 2 a 5 palavras. Cor do marca-texto em `--bib-gancho-cor` (padrão amarelo #ffe45c).
