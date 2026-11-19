#!/bin/bash
# 19/11/2026: refaz as peças entregues sem o zoom animado (tremia). Uso: bash refazer_sem_zoom.sh projeto saída [projeto saída ...]
# Render em qualidade alta e export com a mesma mixagem de cada projeto.
E=../../exports
while [ $# -gt 1 ]; do
  p=$1; out=$2; shift 2
  cd "$(dirname "$0")/$p" || continue
  python build.py > /dev/null
  npx --yes hyperframes@0.8.212 render --quality delivery --crf 14 -f 30 -o renders/render_semzoom.mp4 > renders/render_semzoom.log 2>&1 || { echo "$p: RENDER FALHOU"; cd ..; continue; }
  if [ "$p" = "rubin-asmr" ]; then
    python -c "import sys; sys.path.insert(0,'../biblioteca/11_asmr_sem_voz'); from som_asmr import exportar; exportar('renders/render_semzoom.mp4','assets/audio/asmr.wav','$E/$out')"
    echo "$p: $out ok"
  else
    python mixar_musica.py renders/render_semzoom.mp4 "$E/$out"
  fi
  cd ..
done
echo FIM
