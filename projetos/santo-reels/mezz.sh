#!/bin/bash
# Santo Burger Linhares: takes escolhidos pelas miniaturas (11/11/2026); lista em takes/ids_drive.txt.
# Lê cada take direto do Drive e grava só um mezanino SDR 1080x1920, sem áudio (peça narrada). Nada do original fica no disco.
# hdr   = iPhone HLG (bt2020): conversão técnica spline + perceptual, a mais próxima da miniatura do Drive.
# sdr43 = iPhone bt709 em 4:3 (1440x1920 já rotacionado): recorte central 1080x1920, sem escala, sem filtro.
# sdr43w = o mesmo take inteiro em 1440x1920 (IMG_NNNNw.mp4); o build recorta 9:16 em volta do lanche.
cd "$(dirname "$0")/takes"
while read n id tipo; do
  saida="IMG_$n"; case $tipo in sdr43w|hdrw|sdrw) saida="IMG_${n}w" ;; esac
  [ -s "$saida.mp4" ] && continue
  case $tipo in
    hdr)   vf="libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" ;;
    sdr43) vf="crop=1080:1920:(iw-1080)/2:0,format=yuv420p" ;;
    sdr43w) vf="format=yuv420p" ;;   # 1440x1920 inteiro: sobra largura para centralizar o lanche no plano (v4)
    # v2 do Santo (11/11/2026): 4K em 1440x2560 (IMG_NNNNw.mp4) para o build recentralizar o lanche sem perder nitidez
    hdrw)  vf="libplacebo=w=1440:h=2560:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" ;;
    sdrw)  vf="scale=1440:2560:flags=lanczos,format=yuv420p" ;;
    *)     vf="scale=1080:1920:flags=lanczos,format=yuv420p" ;;
  esac
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "https://drive.usercontent.google.com/download?export=download&confirm=t&id=$id" \
    -vf "$vf" -r 30 -c:v libx264 -preset fast -crf 17 -an -movflags +faststart "$saida.tmp.mp4" && mv "$saida.tmp.mp4" "$saida.mp4"
  echo "$saida $(du -m $saida.mp4 | cut -f1)MB $(ffprobe -v error -show_entries format=duration -of csv=p=0 $saida.mp4)s"
done < "${1:-ids_drive.txt}"
echo FIM; du -sh .
