#!/bin/bash
# Recortes fixos do 4K da montagem (cor HDR convertida, sem zoom). O quadro termina ACIMA das comandas da bancada,
# que trazem nome, telefone e endereço de cliente e o preço de outro dia (R$ 75).   nome início duração larg:alt:x:y
export R="C:/Users/pes1m/Downloads/Montagem trio bruto .MOV"
rc(){ ffmpeg -nostdin -v error -y -ss $2 -t $3 -i "$R" -an -vf "libplacebo=w=2160:h=3840:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p,crop=$4,scale=1080:1920:flags=lanczos,fps=30,setsar=1" -c:v libx264 -preset veryfast -crf 13 -pix_fmt yuv420p takes/$1.mp4; }
export -f rc
printf '%s\n' "fecho 166.9 3.6 1620:2880:120:240" "salada_mao 463.0 2.3 1418:2520:742:0" "embala 315.6 1.5 1620:2880:200:0" "cansado 176.6 2.7 1620:2880:120:180" \
 "santo 139.6 1.2 1620:2880:120:180" "marca 330.95 1.1 1620:2880:460:0" "sacola 333.35 2.6 1620:2880:460:0" "pronto 134.1 1.1 1080:1920:878:960" \
 "alface 59.2 1 1080:1920:856:1090" "tomate 66.3 1 1080:1920:856:1090" "maionese 21.0 1.3 1350:2400:500:640" "aneis 272.1 1.3 1080:1920:560:1000" \
 "barbecue 286.95 1.1 900:1600:640:1320" "bacon 172.0 2.2 1620:2880:120:240" "mini 142.5 2.3 1620:2880:120:180" "tres 507.5 1.5 1350:2400:420:100" | xargs -P 3 -I{} bash -c 'rc {}'
