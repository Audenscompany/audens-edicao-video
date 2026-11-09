import re, sys, time, vs
txt = open('copy.md', encoding='utf-8').read()
blocos = re.findall(r'## \d\. .*?\n(.+?)\n', txt)
ADS = [('ugc', 'e19257bd', 1.0, blocos[0]), ('conc', '6cb0eb7f', 1.0, blocos[1]), ('dif', '47e015f2', 0.92, blocos[2])]
n0, n1 = int(sys.argv[1]), int(sys.argv[2])
for n in range(n0, n1 + 1):
    for nome, pid, sp, t in ADS:
        t0 = time.time()
        r = vs.fala(t, pid, f'vozes/{nome}_t{n}.wav', speed=sp, steps=64)
        print(nome, n, r, round(time.time() - t0), 's', flush=True)
