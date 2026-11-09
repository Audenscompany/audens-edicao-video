import vs, time
V={'sampa':'e19257bd','curte':'47e015f2','role':'6cb0eb7f'}
T={'a':'Essa é a Alles Búrguer, lá no Taboão, em Rio do Sul.','b':'Essa é a Áles Búrguer, lá no Taboão, em Rio do Sul.'}
for n,p in V.items():
    for k,t in T.items():
        t0=time.time(); r=vs.fala(t,p,f'vozes/testes/{n}_{k}.wav',speed=1.0,steps=32); print(n,k,r,round(time.time()-t0),flush=True)
