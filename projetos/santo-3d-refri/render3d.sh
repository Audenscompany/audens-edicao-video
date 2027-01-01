# Renderiza as cenas 3D em 1080x1920, uma por vez (a placa de vídeo só aguenta uma), e junta cada uma em mp4. Uso: bash render3d.sh [cena ...]
# Cena que já tem todos os quadros não é refeita: para refazer, use outra pasta em SEQ.
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; SEQ=${SEQ:-renders/seq}; mkdir -p $SEQ
for c in ${@:-espera motinho seco refri pagou estrelas monta dois preco moeda fecho}; do
  t=$SECONDS; n=$(python -c "import json;print(json.load(open('tempos.json'))['$c']['quadros'])"); mkdir -p $SEQ/$c
  "$B" -b -noaudio -P blender/cenas.py -- $c "$(pwd -W)/$SEQ/$c" 2>&1 | grep -E "^Error|Traceback|Error:" | head -5
  k=$(ls $SEQ/$c | wc -l)
  ffmpeg -v error -y -framerate 30 -start_number 1 -i $SEQ/$c/${c}_%04d.png -frames:v $n -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p -g 15 assets/footage/$c.mp4
  echo "$c: $k de $n quadros, $((SECONDS-t)) s"
done; echo fim
