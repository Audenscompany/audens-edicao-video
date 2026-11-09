"""v2 das narrações. UGC: só a pergunta nova (ab2) + take 3 a partir do "Anota". Diferenciais: troca "geleia ... artesanal"
pela frase "Queijo derretendo ... artesanal" do take d1 (a emenda fica no silêncio antes de "Queijo"), com "agridoce" de vogal fechada. Emendas em silêncio ou no vale de energia; volume igualado."""
import subprocess
import numpy as np
SR = 48000
def rd(f):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def env(a, w=240):
    return 20 * np.log10(np.sqrt(np.mean(a[:len(a) // w * w].reshape(-1, w) ** 2, axis=1)) + 1e-9)
def vale(a, t0, t1):
    e = env(a); i0, i1 = int(t0 / .005), int(t1 / .005)
    return (i0 + int(np.argmin(e[i0:i1]))) * .005
voz = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)))
F = int(.008 * SR)
def fades(x):
    x = x.copy(); x[:F] *= np.linspace(0, 1, F); x[-F:] *= np.linspace(1, 0, F); return x
def grava(x, nome):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", nome], input=x.astype(np.float32).tobytes(), check=True)
    print(nome, round(len(x) / SR, 2), "s")
# UGC
t3, ab = rd("vozes/ugc_t3.wav"), rd("vozes/v2/ugc_ab2.wav")
c_ab = vale(ab, .96, 1.22)   # fim da pergunta no take novo
c_t3 = vale(t3, .80, 1.12)   # silêncio antes do "Anota" na v1, que o Arthur aceitou
resto = t3[int(c_t3 * SR):]
abertura = ab[int(.08 * SR):int(c_ab * SR)]
g = voz(resto[:3 * SR]) / voz(abertura)
print("ugc: corte pergunta", c_ab, "corte v1", c_t3, "ganho", round(20 * np.log10(g), 1), "dB")
grava(np.concatenate([fades(abertura * g), np.zeros(int(.06 * SR), np.float32), fades(resto)]), "vozes/ugc_v2.wav")
# diferenciais
fin, d1 = rd("vozes/dif_final.wav"), rd("vozes/v2/dif_d1.wav")
a0 = vale(fin, 5.50, 5.92); a1 = vale(fin, 9.58, 9.68); b0 = 0.10
seg = d1[int(b0 * SR):int(3.71 * SR)]
g = voz(fin[int((a0 - 3) * SR):int(a0 * SR)]) / voz(seg)
print("dif: cortes", a0, a1, "início d1", b0, "ganho", round(20 * np.log10(g), 1), "dB")
z = np.zeros(int(.05 * SR), np.float32)
grava(np.concatenate([fades(fin[:int(a0 * SR)]), z, fades(seg * g), z, fades(fin[int(a1 * SR):])]), "vozes/dif_v2.wav")
