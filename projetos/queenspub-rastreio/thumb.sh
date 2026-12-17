#!/bin/bash
# miniatura: 4 quadros (10/35/60/85%) de um take HLG do iPhone, lidos direto do Drive, já convertidos para SDR
n=$1; id=$2; export http_proxy=${http_proxy:-$HTTPS_PROXY} VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.json  # sem GPU: lavapipe (apt mesa-vulkan-drivers)
u="https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$u")
for p in 10 35 60 85; do
  t=$(python3 -c "print($d*$p/100)")
  ffmpeg -nostdin -v error -y -init_hw_device vulkan=vk:0 -filter_hw_device vk -ss $t -i "$u" -frames:v 1 -vf "libplacebo=w=216:h=384:force_original_aspect_ratio=decrease:tonemapping=spline:gamut_mode=perceptual:contrast_recovery=0:colorspace=bt709:color_primaries=bt709:color_trc=bt709:format=yuv420p,pad=216:384:(ow-iw)/2:(oh-ih)/2" thumbs/${n}_$p.jpg
done
ffmpeg -nostdin -v error -y -i thumbs/${n}_10.jpg -i thumbs/${n}_35.jpg -i thumbs/${n}_60.jpg -i thumbs/${n}_85.jpg -filter_complex "hstack=4,drawtext=text='$n  ${d%.*}s':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black" thumbs/sheet_$n.jpg
echo "$n $d"
