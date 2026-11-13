#!/bin/bash
# Lê cada take direto do Drive (sem baixar o original) e grava só o mezanino 1080x1920 sem áudio.
# Vídeos HLG -> SDR com libplacebo spline + perceptual (cor original); fotos JPG baixadas inteiras (pequenas).
cd "$(dirname "$0")/takes"
U="https://drive.usercontent.google.com/download?export=download&confirm=t&id="
while read n id; do
  case $n in
    V_*) [ -s "$n.mp4" ] && continue
      ffmpeg -nostdin -hide_banner -loglevel error -y -init_hw_device vulkan -i "$U$id" \
        -vf "libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" \
        -an -c:v libx264 -preset fast -crf 16 -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4" ;;
    F*) [ -s "$n.jpg" ] && continue
      curl -sL "$U$id" -o "$n.jpg" ;;
  esac
  echo "$n ok"
done < "${1:-ids_usar.txt}"
echo FIM; du -sh .
