#!/bin/bash
# Lote 2 (25/11, pasta "Celular Arthur - Pizzas & Cozinha"): mezanino 1080x1920 30 fps COM áudio (falas do Ronaldo e som do ASMR).
# iPhone HLG em pé: libplacebo spline+perceptual (cor original). Uso: bash mezz2.sh [lista de códigos, ex.: 0767 0768]
cd "$(dirname "$0")/takes2"
U="https://drive.usercontent.google.com/download?export=download&confirm=t&id="
run() {
  n=$1; [ -s "$n.mp4" ] && return
  id=$(grep -E "(C_)?IMG_$n\.(MOV|mov) " ids_drive.txt | awk '{print $2}')
  ffmpeg -nostdin -hide_banner -loglevel error -y -init_hw_device vulkan -i "$U$id" \
    -vf "libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p,fps=30" \
    -c:v libx264 -preset fast -crf 16 -c:a aac -b:a 192k -ac 2 -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"
  echo "$n $(du -m $n.mp4 | cut -f1)MB"
}
export -f run; export U
printf '%s\n' "$@" | xargs -P 4 -n 1 bash -c 'run "$@"' _
echo FIM; du -sh .
