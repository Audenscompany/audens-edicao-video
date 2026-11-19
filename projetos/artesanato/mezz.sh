#!/bin/bash
# Lê cada take direto do Drive e grava só o mezanino 1080x1920 30 fps (com áudio, para o ASMR).
# Todos são iPhone HLG em pé (rotação ±90): libplacebo spline+perceptual = cor original (memória cor-original-hdr).
# Colunas: nome id início duração(0 = inteiro)
cd "$(dirname "$0")/takes"
U="https://drive.usercontent.google.com/download?export=download&confirm=t&id="
run() {
  n=$1; id=$2; ss=$3; t=$4
  [ -s "$n.mp4" ] && return
  win=""; [ "$t" != "0" ] && win="-ss $ss -t $t"
  ffmpeg -nostdin -hide_banner -loglevel error -y -init_hw_device vulkan $win -i "$U$id" \
    -vf "libplacebo=w=1080:h=1920:tonemapping=spline:gamut_mode=perceptual:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p,fps=30" \
    -c:v libx264 -preset fast -crf 16 -c:a aac -b:a 192k -ac 2 -movflags +faststart "$n.tmp.mp4" && mv "$n.tmp.mp4" "$n.mp4"
  echo "$n $(du -m $n.mp4 | cut -f1)MB"
}
export -f run; export U
xargs -P 4 -n 4 bash -c 'run "$@"' _ < "${1:-ids_usar.txt}"
# fotos do salão (JPG originais, pequenas)
for f in "SF1 1a60NkjSp4W-w1NU1xoeSAJTi8t4L5xZr" "SF2 1Mw_Z75FZ-EqmIZbUG_hgW67yV-iuSH2p" "SF3 1WEhnRj5-4P3TPADdKkJ8BD6_EVDhqJ6H" "SF4 1QrRMDMwy-YTdlQBaoC-KyIXg3kde0m7u" "SF5 1eM3F3sRTi3qYKILGC9ymlpM5H44kg8gQ"; do
  set -- $f; [ -s "$1.jpg" ] || curl -sL -o "$1.jpg" "$U$2"
done
echo FIM; du -sh .
