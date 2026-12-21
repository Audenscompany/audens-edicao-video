# Ferramentas

## Nesta pasta
| Script | Para que serve |
|---|---|
| `avaliar_voz.py` | Nota de takes de narração: erros contra o texto, palavras por minuto, pausas, palavras longas (gaguejo), confiança baixa, tom médio e subidas no fim da frase. `VOCAB="Loja, Bairro." python avaliar_voz.py texto.txt take1.wav take2.wav` |
| `conferir_bordas.cjs` | Linha de respiro: mede cada texto, caixinha e card quadro a quadro e aponta o que encosta na borda (mínimo 90 px de cada lado). `node ferramentas/conferir_bordas.cjs <projeto>/index.html` |
| `emendar_trechos.py` | Junta trechos de takes de voz com fade e pausa. `python emendar_trechos.py saida.wav take1.wav 0 14.25 0.22 take2.wav 0.14 fim 0.3` |
| `vs_tts.py` + `vs_mcp.py` | Gera voz no VoiceStudio local direto pelo endpoint MCP (porta 3900), sem depender do MCP da sessão. `python vs_tts.py saida.wav '{"text": "...", "profile_id": "e19257bd", "language": "pt", "steps": 64, "speed": 1.0}'` |
| `conferir_ambiente.py` | Mostra o que falta nesta máquina para editar com a mesma qualidade (ffmpeg com libplacebo, Whisper large-v3, Node, skills, repositório atualizado) e lista o que conferir à mão (modelo Opus, ElevenLabs, Drive). `python ferramentas/conferir_ambiente.py` |
| `exportar_do_edit_v2.py` | Atualiza este repositório a partir da pasta de trabalho, copiando só arquivos leves. |

## Dentro dos projetos (os mais reaproveitáveis)
| Onde | O que faz |
|---|---|
| `projetos/doguito-stories/comum/pipeline.py` | Pipeline completo de story: narração, base de vídeo nos tempos das palavras, fechamento de áudio. |
| `projetos/doguito-stories/comum/hf.py` | Blocos HTML comuns: fontes, card do Instagram, áudio, legendas. |
| `projetos/alles-stories/comum/colar.py` | Prepara a narração sem picotar (tira estalo inicial, encurta só silêncio anormal) e grava os tempos das palavras. |
| `projetos/rubin/comum/colar_junto.py` | Versão "colada" (estilo guia local): corta silêncio só entre palavras, deixando ~0,05 s. |
| `projetos/betao-story/tempos.py` | `start("palavra")` / `end("palavra")`: tempo de cada palavra na linha do tempo do vídeo. |
| `projetos/doguito-stories/mezz.sh` | Puxa takes do Drive direto em 1080x1920, sem baixar o 4K. |
| `projetos/rubin/mezz.sh` | Mesmo, com conversão HDR (HLG) → SDR. |
| `projetos/doguito-stories/medir_vogal.py` | Mede se a vogal tônica saiu aberta ou fechada (F1). |
| `projetos/doguito-stories/conferir.py` | Transcreve takes com confiança por palavra, ppm, pausas e fim. |
| `projetos/doguito-stories/emendar_preco.py` | Troca só a frase do preço num take aprovado. |
| `projetos/doguito-stories/dif/rastrear.py` | Rastreia um ponto do lanche quadro a quadro para as linhas de "raio-x". |
| `projetos/burgerhouse-asmr/build_audio.py` | Som de ASMR limpo com Demucs. |
| `projetos/doguito-stories/comum/mixar_musica.py` | Mixa trilha com sidechain só na voz. |
| `musicas/analisar_musica.py` | BPM, batidas e compassos da trilha (para cortar na batida). |
| `projetos/audens-yt3/` | Fluxo do YouTube: transcrever, montar roteiro de cortes, gráficos em ProRes transparente, capa. |

## Dependências
```bash
pip install numpy faster-whisper pillow-heif demucs
```
O `faster-whisper` baixa o modelo `large-v3` na primeira vez (~3 GB). Roda na CPU com `compute_type="int8"`.
Se faltar memória, rode um take por vez.
