"""Tira de conferência: quadros de um take a cada `passo` segundos, com o tempo escrito. Uso: python tira.py take.mp4 saida.jpg [passo]"""
import subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont
take, saida = sys.argv[1], sys.argv[2]
d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", take]))
passo = float(sys.argv[3]) if len(sys.argv) > 3 else max(1.0, round(d / 12, 2))
ts = [round(i * passo, 2) for i in range(int(d / passo) + 1) if i * passo < d - 0.05][:12]
W, H = 180, 320
sh = Image.new("RGB", (W * len(ts), H), "black"); dr = ImageDraw.Draw(sh); f = ImageFont.truetype("arial.ttf", 24)
for k, t in enumerate(ts):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", take, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "mjpeg", "-"], capture_output=True).stdout
    sh.paste(Image.open(io.BytesIO(raw)), (k * W, 0)); dr.rectangle((k * W, 0, k * W + 70, 30), fill="black"); dr.text((k * W + 4, 2), f"{t:g}", fill="yellow", font=f)
sh.save(saida, quality=80)
