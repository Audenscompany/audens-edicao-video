"""Mix final: voz + efeitos (render) + chiado original dos takes + trilha só na oferta (BURGER SHACK, 127 BPM).
No food porn não tem música: é só a chapa. Uso: python mixar.py <render.mp4> <saida.mp4>"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, "assets", "audio")
T = json.load(open(os.path.join(H, "tempos.json")))
MUS, CH, VB = (os.path.join(A, n) for n in ("musica.mp3", "chapa.wav", "voz_b.wav"))
def lufs(a):
    e = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *a, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
v, out = sys.argv[1:3]
END, IN = T["END"], T["VB"]
g = lufs(["-i", VB]) - 2.8 - lufs(["-t", "16", "-i", MUS])
pre = os.path.join(H, "renders", "_pre.wav")
fc = (f"[1:a]atrim=0:{END-IN:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={g:.2f}dB,equalizer=f=2500:t=o:w=1.5:g=-4,"
      f"afade=t=in:d=0.05,afade=t=out:st={END-IN-1.2:.3f}:d=1.2,adelay={int(IN*1000)}:all=1,apad=whole_dur={END}[m];"
      f"[3:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(IN*1000)}:all=1,apad=whole_dur={END}[k];"
      "[m][k]sidechaincompress=threshold=0.03:ratio=2.2:attack=30:release=350:makeup=1[d];[0:a]aresample=48000,aformat=channel_layouts=stereo[v];"
      "[2:a]aresample=48000[c];[v][d][c]amix=inputs=3:duration=first:normalize=0[o]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", v, "-i", MUS, "-i", CH, "-i", VB, "-filter_complex", fc, "-map", "[o]", "-t", str(END), pre], check=True)
ganho = -14 - lufs(["-i", pre])
for _ in range(2):      # ganho fixo + limitador: não bombeia o chiado como o loudnorm de 1 passada
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", v, "-i", pre, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={ganho:.2f}dB,alimiter=limit=0.8:level=0",
                    "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-t", str(END), "-movflags", "+faststart", out], check=True)
    ganho += -14 - lufs(["-i", out])
for n, a, b in (("aviso", 0, T["FOOD"]), ("food porn", T["FOOD"], IN), ("oferta", IN, END)):
    print(n, lufs(["-ss", str(a), "-t", str(b - a), "-i", out]), "LUFS")
print("total", lufs(["-i", out]))
os.remove(pre)
