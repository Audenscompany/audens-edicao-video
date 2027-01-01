# folha de teste das cenas 3D: bash ver.sh <saida.jpg> "cena q1,q2" "cena q1" ...   (2 Blenders por vez)
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; O=$1; shift; D=$(dirname $O)/t_$$; mkdir -p $D; i=0
for x in "$@"; do set -- $x; timeout 90 "$B" -b -noaudio -P blender/cenas.py -- $1 $D --teste $2 --escala 40 2>&1 | grep -iE "^Error|Traceback|line [0-9]+, in|Error:" | head -6 & i=$((i+1)); [ $((i%1)) = 0 ] && wait; done; wait
python - $D $O <<'P'
import sys,glob,os
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+"/*.png"),key=os.path.getmtime); n=8
s=Image.new("RGB",(260*n,462*((len(f)+n-1)//n)))
for i,x in enumerate(f): s.paste(Image.open(x).convert("RGB").resize((256,455)),((i%n)*260,(i//n)*462))
s.save(sys.argv[2],quality=88); print(len(f),"quadros")
P
