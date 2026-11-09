#!/bin/bash
# Lê cada take direto do Drive e grava só um mezanino 1080x1920 (nenhum original 4K vai para o disco).
# Uso: bash mezz.sh [lista de ids, padrão ids_drive.txt]
cd "$(dirname "$0")/takes"
while read n id; do
  [ -s "IMG_$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -preset fast -crf 18 -c:a aac -b:a 160k -movflags +faststart "IMG_$n.tmp.mp4" && mv "IMG_$n.tmp.mp4" "IMG_$n.mp4"
  echo "$n $(du -m IMG_$n.mp4 | cut -f1)MB"
done < "${1:-ids_drive.txt}"
echo FIM; du -sh .
