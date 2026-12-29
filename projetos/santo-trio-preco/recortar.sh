#!/bin/bash
# Takes de AÇÃO da gravação "Montagem trio bruto" (4K), em enquadramento natural (nada de macro), cor puxada para casar com os takes do Drive.
# As comandas da bancada (dados de cliente) saem borradas só onde aparecem.   nome início duração larg:alt:x:y máscara
cd "$(dirname "$0")"; mkdir -p takes
python - <<'P'
from PIL import Image, ImageDraw, ImageFilter
D = 100      # o recorte dos anéis começa 100 px abaixo do que foi medido
M = {"anel": [[(275, 1080), (655, 980), (715, 1040), (345, 1180)]], "molho": [[(205, 1115), (440, 1040), (440, 1135), (255, 1205)], [(640, 985), (700, 1000), (725, 1060), (660, 1065)]]}
for n, ps in M.items():
    m = Image.new("L", (1080, 1920)); d = ImageDraw.Draw(m)
    for p in ps: d.polygon([(x, y - D) for x, y in p], fill=255)
    d.rectangle((0, 1840, 1080, 1920), fill=255)
    m.filter(ImageFilter.GaussianBlur(7)).save(f"assets/img/m_{n}.png")
Image.new("L", (1080, 1920)).save("assets/img/m_nada.png")
P
export R="C:/Users/pes1m/Downloads/Montagem trio bruto .MOV"
rc(){ ffmpeg -nostdin -v error -y -ss $2 -t $3 -i "$R" -loop 1 -i assets/img/m_$5.png -an -filter_complex "[0]libplacebo=w=2160:h=3840:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p,crop=$4,scale=1080:1920:flags=lanczos,fps=30,setsar=1,eq=contrast=1.10:saturation=1.26:brightness=-0.015,colorbalance=rm=.06:gm=-.02:bm=-.07:rh=.03:bh=-.05,split[a][b];[b]gblur=sigma=12[t];[1]format=gray[m];[t][m]alphamerge[k];[a][k]overlay=shortest=1,format=yuv420p" -r 30 -c:v libx264 -preset veryfast -crf 13 takes/$1.mp4; }
export -f rc
printf '%s\n' "bacon 172.55 0.8 1620:2880:440:160 nada" "anel 274.5 1.6 1080:1920:560:1100 anel" "molho 287.8 0.9 1080:1920:560:1100 molho" \
 "mostra 166.7 1.4 1620:2880:0:160 nada" "vem 142.5 2.5 1620:2880:120:160 nada" "sacola 332.10 1.7 1620:2880:460:0 nada" | xargs -P 3 -I{} bash -c 'rc {}'
