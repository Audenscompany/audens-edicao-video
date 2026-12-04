#!/bin/bash
# Remonta os 5 vídeos do Dan's com a narração corrigida ("Dans" com A) e exporta a próxima versão de cada um.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"   # elementos_do_projeto, qualquer que seja o nome da pasta
HF="npx --yes hyperframes@0.8.212 render --skill=hyperframes"
cd $R/dans-promo && python build.py base && $HF -o renders/render_v2.mp4 && python mixar_musica.py renders/render_v2.mp4 ../../exports/dans/dans_promo_2burgers_v2.mp4
cd $R/dans-dividir && python build.py base && $HF -o renders/render_v2.mp4 && python mixar_musica.py renders/render_v2.mp4 ../../exports/dans/dans_dividir_v2.mp4
cd $R/dans-zap && python build_base.py && python build_overlay.py && $HF -o renders/render_v2.mp4 && python mixar_musica.py renders/render_v2.mp4 ../../exports/dans/dans_zap_cliente_novo_v2.mp4
cd $R/dans-rastreio && python build.py base && $HF -o renders/render_v3.mp4 && python mixar_musica.py renders/render_v3.mp4 ../../exports/dans/dans_rastreio_v3.mp4
cd $R/dans-time && python build.py base && $HF -o renders/render_v2.mp4 && python mixar_musica.py renders/render_v2.mp4 ../../exports/dans/dans_time_v2.mp4
echo TUDO-OK
