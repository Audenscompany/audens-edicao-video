# 03 · Notificação do celular

![referência](referencia.jpg)

Oferta ou benefício entrando como notificação do app da loja (desconto, pontos, cupom). Aprovado pelo Arthur em 30/10/2026 (Burger House UGC cliente novo v2, `exports/burgerhouse/burgerhouse_ugc_cliente_novo_v2.mp4`).
Quadro inteiro de referência: `referencia_tela.jpg`.

## Arquivos
| Arquivo | Para quê |
|---|---|
| `componente.html` | Estilo, estrutura e animação prontos para colar no template do projeto |
| `previa.html` | Abre no navegador e mostra o elemento animado sobre um quadro de exemplo (clique repete) |
| `referencia.jpg` / `referencia_tela.jpg` | Como ficou no vídeo aprovado |
| `assets/` | Fundo de exemplo, som `notification.mp3` |

## Regras de uso
- **Posição:** topo da tela (`top: 110px`), como uma notificação real.
- **Tempo:** entra ~0,2 s antes da palavra da oferta na narração ("cinco", "cinquenta") e sai antes do corte seguinte.
  Duas notificações seguidas funcionam (uma por benefício).
- **Animação:** desce de -320 px com rebote (`back.out(1.4)`, 0,5 s); sobe em 0,3 s.
- **Som:** `notification.mp3`, volume 0,34, no instante da entrada.
- **O que trocar:** nome da loja (caixa alta), título com o número em destaque (`<b>`), linha de apoio, cor do ícone
  (`--bib-notif-cor`, padrão vermelho) e o ícone (hambúrguer; trocar por pizza, dog etc.).
- **Texto:** só oferta real do cliente.
