#!/bin/bash
# Lê cada take direto do Drive (1080p HLG, rotacionado) e grava só um mezanino SDR 1080x1920. Nada do original fica no disco.
# Conversão spline + gamut perceptual: a mais próxima da miniatura do Drive (09/11/2026, a bt.2390 clareava e alaranjava).
cd "$(dirname "$0")/takes"
while read n id; do
  [ -s "IMG_$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" \
    -c:v libx264 -preset fast -crf 17 -an -movflags +faststart "IMG_$n.tmp.mp4" && mv "IMG_$n.tmp.mp4" "IMG_$n.mp4"
  echo "$n $(du -m IMG_$n.mp4 | cut -f1)MB $(ffprobe -v error -show_entries format=duration -of csv=p=0 IMG_$n.mp4)s"
done < ids_drive.txt
echo FIM; du -sh .
