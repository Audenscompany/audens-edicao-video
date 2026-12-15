#!/bin/bash
# Lê cada take direto do Drive e grava só um mezanino SDR 1080x1920 (os brutos da Cabral já são bt709, sem HDR).
# Nada do original fica no disco. Cor original, sem filtro. Na nuvem o ffmpeg precisa do proxy em http_proxy.
cd "$(dirname "$0")/takes"
export http_proxy=${http_proxy:-$HTTPS_PROXY}
while read n id; do
  [ -s "$n.mp4" ] && continue
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p" \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset fast -crf 17 -an -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"
  echo "$n $(du -m $n.mp4 | cut -f1)MB $(ffprobe -v error -show_entries format=duration -of csv=p=0 $n.mp4)s"
done < ../ids_drive.txt
echo FIM; du -sh .
