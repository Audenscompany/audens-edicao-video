import time, urllib.request, vs
for _ in range(60):
    try:
        urllib.request.urlopen("http://127.0.0.1:3900/mcp/", timeout=3)
        break
    except Exception as e:
        if "HTTP Error" in str(e): break
        time.sleep(5)
C = 'Na Alles Búrguer isso é o padrão, e sai a partir de trinta e três reais.'
D = 'Queijo derretendo. Bacon, tomate e cebola roxa. E maionese artesanal.'
for n in (1, 2, 3, 4):
    t = time.time(); vs.fala(C, '6cb0eb7f', f'vozes/v3/conc_{n}.wav', speed=1.0, steps=64); print('conc', n, round(time.time() - t), flush=True)
    t = time.time(); vs.fala(D, '47e015f2', f'vozes/v3/dif_{n}.wav', speed=0.92, steps=64); print('dif', n, round(time.time() - t), flush=True)
