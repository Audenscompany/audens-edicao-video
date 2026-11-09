"""v3 das narrações (09/11/2026). Concorrência: troca "Na Alles ... vinte e oito reais" do take 2 por "... trinta e três reais"
(v3/conc_4). Diferenciais: troca "Queijo derretendo ... artesanal" (geleia de pimenta) por "Queijo derretendo, bacon, tomate,
cebola roxa e maionese artesanal" (v3/dif_2), para casar com o Alles Salada. Emendas no vale de energia, volume igualado."""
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
def fim_fala(a):
    e = env(a); idx = np.where(e > -40)[0]
    return (idx[-1] + 1) * .005
def ini_fala(a):
    e = env(a); return max(int(np.argmax(e > -45)) * .005 - .02, 0)
voz = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2)))
F = int(.008 * SR)
def fades(x):
    x = x.copy(); x[:F] *= np.linspace(0, 1, F); x[-F:] *= np.linspace(1, 0, F); return x
def grava(x, nome):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", nome], input=x.astype(np.float32).tobytes(), check=True)
    print(nome, round(len(x) / SR, 2), "s")
def troca(base, a0, a1, novo, nome, rotulo):
    i, f = ini_fala(novo), fim_fala(novo) + .12
    seg = novo[int(i * SR):int(f * SR)]
    g = voz(base[int((a0 - 3) * SR):int(a0 * SR)]) / voz(seg)
    print(rotulo, "cortes", a0, a1, "trecho novo", round(i, 3), "-", round(f, 3), "ganho", round(20 * np.log10(g), 1), "dB")
    z = np.zeros(int(.06 * SR), np.float32)
    grava(np.concatenate([fades(base[:int(a0 * SR)]), z, fades(seg * g), z, fades(base[int(a1 * SR):])]), nome)
c = rd("vozes/conc_t2.wav")
troca(c, vale(c, 9.95, 10.36), vale(c, 13.40, 13.80), rd("vozes/v3/conc_4.wav"), "vozes/conc_v3.wav", "conc:")
d = rd("vozes/dif_final.wav")
troca(d, vale(d, 5.50, 5.92), vale(d, 9.58, 9.68), rd("vozes/v3/dif_2.wav"), "vozes/dif_v3.wav", "dif:")
