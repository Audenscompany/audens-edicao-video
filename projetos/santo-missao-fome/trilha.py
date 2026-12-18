"""Trilha e efeitos 8-bit originais, sintetizados aqui (ondas quadrada, triangular e ruído). 140 BPM, 44 tempos.
Mais o chiado original dos takes bem baixo. Grava assets/audio/trilha.wav (mix final, -14 LUFS)."""
import os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(H,'assets','audio'); SR=48000; B=60/140; N=44
tot=int(N*B*SR); mus=np.zeros(tot+SR); fx=np.zeros(tot+SR); rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def env(n,a=.004,d=.12,s=.45,r=.03):
    t=np.arange(n)/SR; e=np.where(t<a,t/a,s+(1-s)*np.exp(-(t-a)/d)); k=min(int(r*SR),n); e[-k:]*=np.linspace(1,0,k); return e
def quad(fr,n,duty=.25):
    ph=np.cumsum(np.full(n,fr) if np.isscalar(fr) else fr)/SR%1; y=np.where(ph<duty,1.,-1.); return y-y.mean()
def tri(fr,n):
    ph=np.cumsum(np.full(n,fr) if np.isscalar(fr) else fr)/SR%1; return np.round((4*np.abs(ph-.5)-1)*8)/8
def ruido(n,div): return np.repeat(rng.choice([-1.,1.],n//div+1),div)[:n]
def poe(b,t,y,v): i=int(t*SR); j=min(i+len(y),len(b)); b[i:j]+=y[:j-i]*v
def nota(b,m,dur,v,duty=.25,dst=mus,d=.12): n=int(dur*B*SR*.94); poe(dst,b*B,quad(f(m),n,duty)*env(n,d=d),v)
def baixo(b,m,dur,v=.34): n=int(dur*B*SR*.9); poe(mus,b*B,tri(f(m),n)*env(n,d=.3,s=.8),v)
def bumbo(b,v=.5): n=int(.12*SR); t=np.arange(n)/SR; poe(mus,b*B,tri(150*np.exp(-t*26)+42,n)*np.exp(-t*20),v)
def caixa(b,v=.2): n=int(.11*SR); poe(mus,b*B,ruido(n,5)*np.exp(-np.arange(n)/SR*34),v)
def chimbal(b,v=.06): n=int(.03*SR); poe(mus,b*B,ruido(n,1)*np.exp(-np.arange(n)/SR*130),v)
AC={'Dm':(50,[62,65,69,74]),'Bb':(46,[58,62,65,70]),'F':(53,[60,65,69,72]),'C':(48,[60,64,67,72]),'Gm':(43,[58,62,67,70]),'A':(45,[61,64,69,73]),'D':(50,[62,66,69,74])}
def batida(b0,ac,nb=4):
    r,ch=AC[ac]
    for i in range(nb*2): baixo(b0+i/2,r-12+(12 if i%2 else 0),.5)
    for i in range(nb*4): nota(b0+i/4,ch[(0,2,1,3)[i%4]]+12,.25,.055,.125,d=.05)
    for i in range(nb): bumbo(b0+i) if i%2==0 else caixa(b0+i); chimbal(b0+i+.5)
# abertura (0-5): pergunta curta e tensa
for b,m,d in [(0,74,.5),(.5,74,.25),(1,77,.5),(1.5,76,.5),(2,69,1),(3,74,.5),(3.5,77,.5),(4,81,.9)]: nota(b,m,d,.16)
for b in range(5): baixo(b,38,.5); baixo(b+.5,38,.4); bumbo(b)
for i in range(4): caixa(4+i/4,.12+.03*i)
# fases (5-21)
for k,ac in enumerate(('Dm','Bb','F','C')): batida(5+4*k,ac)
for b,m,d in [(5,81,.75),(5.75,79,.25),(6,77,.5),(6.5,74,.5),(7,77,.5),(7.5,79,.5),(8,81,1),
              (9,82,.75),(9.75,81,.25),(10,79,.5),(10.5,77,.5),(11,74,.5),(11.5,77,.5),(12,70,1),
              (13,84,.75),(13.75,82,.25),(14,81,.5),(14.5,77,.5),(15,81,.5),(15.5,84,.5),(16,86,1),
              (17,88,.5),(17.5,86,.5),(18,84,.5),(18.5,79,.5),(19,84,.5),(19.5,86,.5),(20,88,.5),(20.5,91,.5)]: nota(b,m,d,.13)
# carregando (21-24): para tudo, só o tique
for i in range(12): n=int(.035*SR); poe(fx,(21+i/4)*B,quad(f(60+i),n,.5)*env(n),.10)
n=int(1.0*B*SR); poe(fx,23*B,quad(np.linspace(200,1500,n),n,.5)*np.linspace(0,1,n),.09)
# desbloqueou (24-36): fanfarra em ré maior
for b,m,d in [(24,74,.25),(24.25,78,.25),(24.5,81,.25),(24.75,86,1.25)]:
    nota(b,m,d,.17); nota(b,m-5 if m!=86 else 81,d,.09,.5)
for k,(b,ac) in enumerate(((24,'D'),(28,'Bb'),(32,'C'))): batida(b,ac)
for b,m,d in [(28,86,.5),(28.5,89,.5),(29,86,.5),(29.5,82,.5),(30,84,.5),(30.5,86,.5),(31,89,1),(32,88,.5),(32.5,91,.5),(33,88,.5),(33.5,84,.5),(34,86,.5),(34.5,88,.5),(35,91,1)]: nota(b,m,d,.12)
# continuar? (36-44)
batida(36,'Dm'); batida(40,'Bb',2)
for b,m,d in [(36,81,.75),(36.75,79,.25),(37,77,.5),(37.5,74,.5),(38,77,.5),(38.5,79,.5),(39,81,1),(40,82,.5),(40.5,84,.5),(41,86,.5),(41.5,89,.5)]: nota(b,m,d,.12)
for m in (62,66,69,74,78): nota(42,m,2,.075,.5,d=.5)
baixo(42,38,2); bumbo(42); caixa(42,.14)
# efeitos: golpe de título, item coletado, fase, revelação em pixel, preço, cursor, confirmar
def golpe(b,v=.34): n=int(.28*SR); t=np.arange(n)/SR; poe(fx,b*B,(ruido(n,9)*.6+tri(90*np.exp(-t*9)+35,n))*np.exp(-t*11),v)
def item(b,k=0):
    for i,m in enumerate((79,84,91)): n=int((.05 if i<2 else .2)*SR); poe(fx,b*B+.05*i,quad(f(m+k),n,.5)*env(n,d=.07,s=.2),.17)
def fase(b): n=int(.16*SR); poe(fx,b*B,quad(np.linspace(260,900,n),n,.25)*env(n),.11)
golpe(0); golpe(2,.26)
for k in range(4): fase(5+4*k); 
for b,k in ((7,0),(11,2),(14,0),(15,2),(16,4),(19,7)): item(b,k)
for i,b in enumerate((24,24.5,25,25.5)): golpe(b,.2+.06*i)
for b in (30,31): item(b,3)
item(34,5); item(34.25,8)
golpe(33,.4)
for i,m in enumerate((86,90,93,98,102,105)): n=int(.06*SR); poe(fx,33*B+.045*i,quad(f(m),n,.125)*env(n),.12)
for b in (38,39): n=int(.05*SR); poe(fx,b*B,quad(f(81),n,.5)*env(n),.16)
for i,m in enumerate((81,88)): n=int((.07 if i==0 else .22)*SR); poe(fx,40*B+.07*i,quad(f(m),n,.5)*env(n,s=.3),.18)
# chiado original dos takes, baixinho
ch=np.zeros(tot+SR)
def ler(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{A}/sem_voz/{n}.wav','-af','highpass=f=200','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
for n,ini,b0,b1 in (('K05',0,0,5),('G29',1,5,9),('K05',2,9,13),('G29',3,13,17),('R33',1.2,17,21)):
    s=ler(n)[int(ini*SR):]; L=int((b1-b0)*B*SR); s=np.resize(s,L).copy(); s*=10**(-27/20)/np.sqrt((s**2).mean()); k=1500; s[:k]*=np.linspace(0,1,k); s[-k:]*=np.linspace(1,0,k); poe(ch,b0*B,s,1)
y=mus*.62+fx*.8+ch; y=y[:tot]; k=int(.25*SR); y[-k:]*=np.linspace(1,0,k)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','lowpass=f=11000,acompressor=threshold=0.25:ratio=2.5:attack=5:release=120,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',A+'/trilha.wav'],input=y.astype(np.float32).tobytes(),check=True)
print('trilha',round(tot/SR,2),'s')
