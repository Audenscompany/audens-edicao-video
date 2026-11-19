#!/bin/bash
# Lê cada take direto do Drive e grava só um mezanino 1080x1920, sem áudio (peça narrada).
cd "$(dirname "$0")/takes"
while read n id _; do
  [ -s "R$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -an -c:v libx264 -preset fast -crf 17 -movflags +faststart "R$n.tmp.mp4" && mv "R$n.tmp.mp4" "R$n.mp4"
  echo "$n $(du -m R$n.mp4 | cut -f1)MB"
done < "${1:-ids_drive.txt}"
echo FIM; du -sh .
