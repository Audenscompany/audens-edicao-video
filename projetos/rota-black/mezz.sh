#!/bin/bash
# Lê cada take direto do Drive e grava só um mezanino 1080x1920 30 fps, sem áudio (peça narrada). O original não toca o disco.
cd "$(dirname "$0")/takes"
while read n id _; do
  [ -s "$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "fps=30,scale=1080:1920:flags=lanczos,format=yuv420p" -an -c:v libx264 -preset fast -crf 17 -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"
  echo "$n $(du -m $n.mp4 | cut -f1)MB"
done < "${1:-ids_novos.txt}"
echo FIM; du -sh .
