import time, vs
U = 'Você é de Rio do Sul? Anota essa hamburgueria aqui no Taboão.'
for n, sp in enumerate((0.92, 0.92, 0.92, 0.85, 0.85, 0.85), 1):
    t = time.time(); vs.fala(U, 'e19257bd', f'vozes/v2/ugc_ab{n}.wav', speed=sp, steps=64); print('ugc', n, sp, round(time.time() - t), flush=True)
D = 'Queijo derretendo. Geleia de pimenta {}. E maionese artesanal.'
for nome, x in (('ref_doce', 'doce'), ('a', 'agridôce'), ('b', 'agri-dôce'), ('c', 'agri dôce'), ('d', 'agridoce')):
    for n in (1, 2, 3):
        t = time.time(); vs.fala(D.format(x), '47e015f2', f'vozes/v2/dif_{nome}{n}.wav', speed=0.92, steps=64); print(nome, n, round(time.time() - t), flush=True)
