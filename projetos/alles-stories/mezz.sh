#!/bin/bash
# 4K 60 fps verticais -> 1080x1920 30 fps sem áudio, a partir da pasta temporária
SRC="../../materiais_brutos/alles_temp"
for f in "$SRC"/*.MOV; do b=$(basename "$f" .MOV); [ -f comum/mezz/$b.mp4 ] || ffmpeg -nostdin -v error -y -i "$f" -an -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset fast -crf 15 comum/mezz/$b.mp4; done
ffmpeg -nostdin -v error -y -i "$SRC/IMG_0354.MOV" -vn -ac 1 -ar 48000 comum/maçarico_0354.wav
echo pronto
