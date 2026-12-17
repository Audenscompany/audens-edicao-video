#!/bin/bash
# Lê cada take direto do Drive (iPhone 4K HLG bt2020, rotacionado) e grava só um mezanino SDR 1080x1920. Nada do original fica no disco.
# HDR -> bt709 com libplacebo spline + gamut perceptual (regra da casa). contrast_recovery=0: no lavapipe o padrão (0,3) desenha um xadrez na imagem. Sem GPU: lavapipe (apt mesa-vulkan-drivers) e device explícito.
cd "$(dirname "$0")/takes"
export http_proxy=${http_proxy:-$HTTPS_PROXY} VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.json
one() {
  n=$1; id=$2; [ -s "$n.mp4" ] && return
  # baixa o original para um temporário (ler devagar direto do Drive faz a conexão cair e o take sair cortado) e apaga logo depois
  src=$(mktemp --suffix=.mov); curl -sSL --retry 4 -o "$src" "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" || { rm -f "$src"; return; }
  ffmpeg -nostdin -hide_banner -loglevel error -y -init_hw_device vulkan=vk:0 -filter_hw_device vk \
    -i "$src" \
    -vf "libplacebo=w=1080:h=1920:fps=30:tonemapping=spline:gamut_mode=perceptual:contrast_recovery=0:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" \
    -c:v libx264 -preset fast -crf 17 -an -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"; rm -f "$src"
  echo "$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $n.mp4)s"
}
export -f one
xargs -P 4 -L 1 bash -c 'one "$@"' _ < ../ids_drive.txt
echo FIM; du -sh .
