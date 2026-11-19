#!/bin/bash
# Lê cada take direto do Drive da Doguito e grava só um mezanino 1080x1920 (nenhum original vai para o disco).
cd "$(dirname "$0")/takes"
while read n id; do
  [ -s "IMG_$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -preset fast -crf 18 -an -movflags +faststart "IMG_$n.tmp.mp4" && mv "IMG_$n.tmp.mp4" "IMG_$n.mp4"
  echo "$n $(du -m IMG_$n.mp4 | cut -f1)MB"
done < ids_drive.txt
echo FIM
