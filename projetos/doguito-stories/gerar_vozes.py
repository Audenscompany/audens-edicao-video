import re, sys, time, vs
txt = open('copy.md', encoding='utf-8').read()
blocos = re.findall(r'## \d\. .*?\n(.+?)\n', txt)
ADS = [('ugc', '8cc55e0b', 0.93, blocos[0]), ('conc', 'e19257bd', 0.95, blocos[1]), ('dif', '47e015f2', 0.97, blocos[2])]
perfis = {v.get('id', ''): v.get('id') for v in []}
n0, n1 = int(sys.argv[1]), int(sys.argv[2])
so = sys.argv[3:] 
for n in range(n0, n1 + 1):
    for nome, pid, sp, t in ADS:
        if so and nome not in so: continue
        t0 = time.time()
        t = t.replace('vinagrete', 'vinagréti')  # a grafia força o é aberto; sem acento a voz diz vinagrête
        r = vs.fala(t, pid, f'vozes/{nome}_t{n}.wav', speed=sp, steps=64)
        print(nome, n, r, round(time.time() - t0), 's', flush=True)
