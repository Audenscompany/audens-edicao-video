#!/bin/bash
# V_montagem.mp4 (Drive f20aca2a) sem o adesivo "0%/100%" e sem o texto da comanda da bancada (câmera parada, máscaras fixas).
# A dilatação apaga as letras finas e mantém o papel. A comanda não tem dado de cliente, só número de pedido e telefone do 99Food.
V=../santo-atibaia/takes/V_montagem.mp4
D=$(printf 'dilation,%.0s' {1..12})
ffmpeg -nostdin -v error -y -i $V -loop 1 -i assets/img/mascara_comanda.png -loop 1 -i assets/img/mascara_selo.png -filter_complex \
"[0:v]delogo=x=370:y=1205:w=360:h=150,format=yuv420p,split=3[a][b][s];[b]${D}gblur=5[c];[1:v]format=gray[m];[c][m]alphamerge[d];[s]gblur=26[e];[2:v]format=gray[n];[e][n]alphamerge[g];[a][d]overlay=shortest=1[h];[h][g]overlay=shortest=1,format=yuv420p" \
-t 22 -an -r 30 -c:v libx264 -preset veryfast -crf 13 takes/montagem.mp4
