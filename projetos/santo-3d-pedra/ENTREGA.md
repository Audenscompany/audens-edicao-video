# Santo Burger Atibaia · "Atibaia tem a Pedra Grande" · animação 3D com copy agressiva v2 (01/01/2027)

Export: `exports/santo_atibaia/santo_atibaia_3d_pedra_grande_v2.mp4` (31,9 s, 1080x1920). Aprovado em 01/01/2027, na v2 = estilo 25 (Copy em 3D). A v2 só abaixa os estrondos (na v1, o da pedra cobria o "Por que").

- Pedido do Arthur: "vamos testar uma animação 3D como anúncio focado em copy também, falando de atibaia, concorrentes, etc. Gatilhos de copy agressivo",
  no estilo de dois reels do Instagram (Dg7pFtEIWGH e DhLUy5loRGN). Deles saiu só a linguagem: preto e branco, um objeto 3D ou uma frase por ideia, letra apertada, humor seco. Nada do material foi usado.
- Ideia: o mundo dos outros é preto e branco; a cor só entra com o Santo Burger.
- Narração: "Atibaia, deixa eu te fazer uma pergunta. Você mora do lado da Pedra Grande. Por que é que ainda aceita hambúrguer pequeno? Porque, olha só: tem lugar que,
  na foto, o hambúrguer é um monumento. Aí você abre a caixa... e é um aperitivo! Agora, no Santo Burger, cada carne tem cento e sessenta gramas. Queijo derretido, tomate,
  cebola roxa, alface e pão selado na manteiga. E vêm dois! Com batata. Separado, dá noventa e quatro e setenta. No combo, setenta e quatro e noventa.
  O concorrente não vai curtir esse vídeo. A sua fome vai. Pede agora no Santo Burger. Ou continua no aperitivo, né?"
- Nenhum concorrente é citado pelo nome (regra da Meta e do CONAR).
- Voz: Lucas - Social Media Voice (eleven_v4), 1 geração, guarda "Valeu!" cortada, colada em 1 passada (30,85 s). O clone do Arthur não estava mais na conta do ElevenLabs.
- Cardápio conferido em 01/01/2027 (sexta): 2 Burger Salada + batata M R$ 74,90; separado 2 x 34,90 + 24,90 = 94,70. Em 21/12 (segunda) o mesmo combo estava R$ 86,90:
  **rodar de sexta a domingo** e reconferir o preço antes de subir.
- 3D: Blender 5.3 (EEVEE), tudo modelado por código em `blender/pecas.py` e `blender/cenas.py`. Fecho com o Burger Salada de verdade (santo-salada-narrado/takes/montagem.mp4).
- Trilha: Boom Bap Trap 3 (instrumental, 102 BPM) - Vinicius Fabri, favoritas/Trap.
- Refazer: `python tempos.py`, `bash render3d.sh` (~2 s por quadro, ~30 min), `python build.py base`, `npx hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_vN.mp4`,
  `python mixar_musica.py renders/render_vN.mp4 <saida>`. Trocar a voz muda os tempos: refaz tudo a partir de `tempos.py`.
