# depois das cenas: junta, escreve as letras, renderiza, mixa. Uso: bash finaliza.sh <n do render> <v do export>
export PYTHONIOENCODING=utf8; O=../../exports/santo_atibaia/santo_atibaia_3d_costume_v$2.mp4
python build.py base && npx --yes hyperframes@0.8.212 render --quality delivery --crf 14 -o renders/render_v$1.mp4 2>&1 | tail -3
python mixar_musica.py renders/render_v$1.mp4 $O
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of csv=p=0 $O
ffmpeg -hide_banner -nostdin -i $O -vf blackdetect=d=0.1:pix_th=0.02,freezedetect=n=-60dB:d=0.5 -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|freeze_end|^ +I:|^ +Peak:" | tail -12
echo fim
