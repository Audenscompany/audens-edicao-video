#!/bin/bash
# Lê cada take direto do Drive e grava só um mezanino 1080x1920 (nada do original fica no disco).
cd "$(dirname "$0")/takes"
while read n id; do
  [ -s "T$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -preset fast -crf 18 -an -movflags +faststart "T$n.tmp.mp4" && mv "T$n.tmp.mp4" "T$n.mp4"
  echo "$n $(du -m T$n.mp4 | cut -f1)MB"
done < ids_drive.txt
echo FIM; du -sh .
