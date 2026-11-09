#!/bin/bash
# Lê cada take direto do Drive e grava só a cópia de trabalho 1080x1920 30 fps, sem áudio (nenhum original vai para o disco).
cd "$(dirname "$0")/mezz"
while read n id; do
  [ -s "IMG_$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" -c:v libx264 -preset fast -crf 15 "IMG_$n.tmp.mp4" && mv "IMG_$n.tmp.mp4" "IMG_$n.mp4"
  echo "$n $(du -m IMG_$n.mp4 | cut -f1)MB $(ffprobe -v error -show_entries format=duration -of csv=p=0 IMG_$n.mp4)s"
done < ../ids_v3.txt
echo FIM; du -sh .
