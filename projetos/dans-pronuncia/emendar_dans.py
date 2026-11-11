"""Troca as frases com "Dan's" (lidas "dens") pelas mesmas frases regeradas com a grafia "Dans" (A aberto, escolhida pelo Arthur).
Cada corte cai no ponto mais baixo de uma pausa entre frases; volume da frase nova igualado ao do trecho trocado; fades de 20 ms.
Grava <projeto>/vozes/<voz>_dans.wav. Depois: colar_junto.py com o texto de sempre."""
import subprocess, wave
import numpy as np
SR = 48000
def pcm(f):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)
def vale(y, a, b):
    """Meio do trecho silencioso mais longo da janela (quadros até 6 dB acima do mínimo)."""
    w = int(.01*SR); s = y[int(a*SR):int(b*SR)]
    e = 20*np.log10(np.sqrt(np.mean(s[:len(s)//w*w].reshape(-1,w)**2, axis=1)) + 1e-3)
    baixo = e < e.min() + 6
    melhor, ini = (0, 0), None
    for i, v in enumerate(list(baixo) + [False]):
        if v and ini is None: ini = i
        if not v and ini is not None:
            if i - ini > melhor[1] - melhor[0]: melhor = (ini, i)
            ini = None
    return int(a*SR) + ((melhor[0] + melhor[1]) // 2) * w + w//2
def fala_rms(y):
    w = int(.02*SR); f = y[:len(y)//w*w].reshape(-1,w); r = np.sqrt(np.mean(f**2,axis=1))
    return np.sqrt(np.mean(r[r > r.max()*0.1]**2))
def fade(x):
    f = int(.02*SR); x = x.copy(); x[:f] *= np.linspace(0,1,f); x[-f:] *= np.linspace(1,0,f); return x
# projeto: (take A, frase nova B, saída, [(janela início A, janela fim A, janela início B, janela fim B)]); None = começo do arquivo
P = {
 "promo":   ("../dans-promo/vozes/mariana_take1.mp3", "B_promo.mp3", "../dans-promo/vozes/mariana_dans.wav", [(None,(2.84,3.10),None,(2.58,3.68))]),
 "dividir": ("../dans-dividir/vozes/mariana_emendada.wav", "B_dividir.mp3", "../dans-dividir/vozes/mariana_dans.wav", [((4.0,4.36),(11.08,11.30),None,(6.58,7.5))]),
 "zap":     ("../dans-zap/vozes/malu_emendada.wav", "B_zap.mp3", "../dans-zap/vozes/malu_dans.wav", [(None,(1.54,1.68),None,(1.42,3.44))]),
 "rastreio":("../dans-rastreio/vozes/mariana_cortada.wav", "B_rastreio.mp3", "../dans-rastreio/vozes/mariana_dans.wav",
             [(None,(2.30,2.56),None,(3.22,4.28)), ((17.94,18.44),(21.32,21.54),(3.22,4.28),(7.7,8.38))]),
 "time":    ("../dans-time/vozes/malu_cortada.wav", "B_time.mp3", "../dans-time/vozes/malu_dans.wav", [(None,(1.78,2.40),None,(1.56,6.72))]),
}
if __name__ == "__main__":
  for nome, (fa, fb, out, trocas) in P.items():
      A, B = pcm(fa), pcm(fb)
      pedacos, pos = [], 0
      for ja0, ja1, jb0, jb1 in trocas:
          a0 = 0 if ja0 is None else vale(A, *ja0); a1 = vale(A, *ja1)
          b0 = 0 if jb0 is None else vale(B, *jb0); b1 = vale(B, *jb1)
          nova = B[b0:b1] * (fala_rms(A[a0:a1]) / fala_rms(B[b0:b1]))
          pedacos += [fade(A[pos:a0]) if a0 > pos else np.zeros(0), fade(nova)]
          pos = a1
          print(nome, f"A {a0/SR:.2f}-{a1/SR:.2f} -> B {b0/SR:.2f}-{b1/SR:.2f}")
      pedacos.append(fade(A[pos:]))
      y = np.concatenate(pedacos).clip(-32768, 32767).astype(np.int16)
      with wave.open(out, "wb") as w:
          w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
      print(nome, "->", out, round(len(y)/SR, 2), "s")
