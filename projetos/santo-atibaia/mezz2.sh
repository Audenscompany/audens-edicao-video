#!/bin/bash
# Peça 2 (rastreio): lê cada take direto do Drive e grava só o mezanino 1080x1920 sem áudio.
# H = iPhone HLG (libplacebo spline+perceptual, cor original), S = SDR vertical (DJI e IMG_02xx vêm 1920x1080 com rotação: são verticais, usar S), L:x = paisagem de verdade 1920x1080 recortada em 9:16 centrada em x (fração da largura).
cd "$(dirname "$0")/takes"
U="https://drive.usercontent.google.com/download?export=download&confirm=t&id="
while read n id tipo; do
  [ -s "$n.mp4" ] && continue
  case $tipo in
    H) vf="libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p"; hw="-init_hw_device vulkan" ;;
    S) vf="scale=1080:1920:flags=lanczos,format=yuv420p"; hw="" ;;
    L:*) x=${tipo#L:}; vf="crop=608:1080:'min(max(iw*$x-304,0),iw-608)':0,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"; hw="" ;;
  esac
  ffmpeg -nostdin -hide_banner -loglevel error -y $hw -i "$U$id" -vf "$vf" -r 30 -an -c:v libx264 -preset fast -crf 16 -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"
  echo "$n $(du -m $n.mp4 | cut -f1)MB"
done < "${1:-ids_v2_usar.txt}"
echo FIM; du -sh .
