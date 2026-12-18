"""Recorte do Burger Bacon (foto 106 do Drive, IMG de 4284x5712) e ícones em pixel dos itens."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
S=r"<pasta com cut/ e full/: fotos baixadas do Drive>"; H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,'assets','img')
T=os.path.join(H,'..','santo-atibaia','takes')
a=Image.open(T+'/F63.jpg').convert('RGB').crop((100,600,1179,1700)); W,HH=a.size
P=[(100,372),(97,335),(112,290),(150,238),(205,188),(270,143),(345,103),(420,77),(520,59),(620,61),(700,81),(780,116),(850,157),(900,207),(935,257),(951,298),(967,322),(980,357),(983,400),(970,430),(950,462),(946,498),(963,545),(963,588),(948,598),(948,644),(944,662),(957,692),(968,732),(964,800),(953,850),(923,900),(860,950),(780,988),(700,1003),(560,1007),(450,1002),(350,982),(270,957),(200,922),(132,868),(97,815),(82,760),(84,715),(95,682),(122,660),(135,672),(112,612),(112,578),(102,578),(110,540),(107,505),(97,466),(100,446),(112,430),(122,402),(105,386)]
m=Image.new('L',(W*4,HH*4),0); ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in P],fill=255); m=m.resize((W,HH),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.3))
a=a.convert('RGBA'); a.putalpha(m); a=a.crop(a.getbbox()); a.save(O+'/salada.png'); print(a.size)
def pixel(im,n,nome,esc=1400):
    k=n/im.width; p=im.resize((n,max(1,round(im.height*k))),Image.BOX); al=p.getchannel('A').point(lambda v:255 if v>150 else 0)
    q=p.convert('RGB').quantize(28,dither=0).convert('RGBA'); q.putalpha(al); q.resize((esc,round(esc*q.height/q.width)),Image.NEAREST).save(O+'/'+nome)
for n in (14,28,56): pixel(a,n,f'salada_{n}.png')
T=os.path.join(H,'..','santo-atibaia','takes')
import subprocess
def quadro(t,s): 
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',f'{T}/{t}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return Image.frombytes('RGB',(1080,1920),b)
C={'.':None,'k':'#1a0e08','m':'#7a3f22','n':'#5a2a14','l':'#a35a32','r':'#b5302a','p':'#f2a08a','d':'#7d1a1a','y':'#ffd23f','o':'#f0a21c','w':'#fff3c4','v':'#f3ead6','u':'#c4b18c','z':'#2b2320','c':'#3a1a10','b':'#6b3420','q':'#8e2a6b','e':'#5d1747','h':'#f2cfe6','j':'#5fbf3a','s':'#3f8f27','t':'#e8f7c8','g':'#ffffff'}
G={'carne':"""................
................
................
....kkkkkkkk....
..kkmllmmllmkk..
.kmlnmmnlmmnlmk.
.kmmmnlmmnlmmmk.
kmlmmmnmmmnmmlmk
kmmnlmmmnlmmmnmk
knmmmnmmmmnmmmnk
kkmmmmnmmmmnmmkk
kbnnmmmmmmmmnnbk
.kbbnnnnnnnnbbk.
..kkbbbbbbbbkk..
....kkkkkkkk....
................""",
'cbacon':"""................
..kkk.......kk..
.kprrkk...kkrpk.
.krpprrkkkrrpprk
.kdrrpprrrpprrdk
..kddrrpprrddkk.
...kkddrrddkk...
.....kkkkkk.....
..kkk.......kk..
.kprrkk...kkrpk.
.krpprrkkkrrpprk
.kdrrpprrrpprrdk
..kddrrpprrddkk.
...kkddrrddkk...
.....kkkkkk.....
................""",
'cebola':"""................
................
.....kkkkkk.....
...kkeqqqqekk...
..keqqhhhhqqek..
..kqhheeeehhqk..
.keqhekkkkehqek.
.kqhek....kehqk.
.kqhek....kehqk.
.keqhekkkkehqek.
..kqhheeeehhqk..
..keqqhhhhqqek..
...kkeqqqqekk...
.....kkkkkk.....
................
................""",
'alface':"""................
......kkkk......
...kkkjjjjkkk...
..kjjsjjjjsjjk..
.kjsjjjttjjjsjk.
.kjjjstttsjjjjk.
kjsjjjttttjjjsjk
kjjjsjjttjjsjjjk
kjsjjsjttjsjjsjk
.kjjjjsttsjjjjk.
.kjsjjjttjjjsjk.
..kjjsjttjsjjk..
...kkjjttjjkk...
.....kkttkk.....
......kttk......
.......kk.......""",
'queijo':"""................
................
..........kkk...
.......kkkwyyk..
.....kkwwyyyyk..
...kkwwyyyyyyyk.
..kwwyyyyyooyyk.
.kkkkkkkkkkkkkkk
.kyyyyyyyyyyyyok
.kyyooyyyyyyyyok
.kyoooyyyooyyyok
.kyyooyyoooyyyok
.kyyyyyyyooyyyok
.kooooooooooooook
.kkkkkkkkkkkkkkk
................""",
'fritas':"""................
....kk..kk.kk...
.kk.kyk.kyk.kyk.
.kykkyykkyykkyk.
.kyykyokyyokyok.
..kyokyokyokyok.
..kyokyokyokyok.
.kkyokyokyokyokk
.kvvvvvvvvvvvvuk
.kzvzvzvzvzvzvuk
.kvzvzvzvzvzvzuk
..kvvvvvvvvvvuk.
..kvvvvvvvvvvuk.
..kvvvvvvvvvvuk.
...kkkkkkkkkkk..
................"""}
from PIL import ImageColor
for n,g in G.items():
    L=[(x+'.'*16)[:16] for x in g.split('\n')]; im=Image.new('RGBA',(16,16),(0,0,0,0))
    for y,l in enumerate(L):
        for x,ch in enumerate(l):
            if C[ch]: im.putpixel((x,y),ImageColor.getrgb(C[ch])+(255,))
    im.resize((320,320),Image.NEAREST).save(f'{O}/i_{n}.png')
ImageOps.exif_transpose(Image.open(S+'/full/50.bin')).convert('RGB').crop((20,1055,980,1467)).resize((886,380),Image.LANCZOS).save(O+'/r_fritas.jpg',quality=94)
v=Image.new('RGB',(1500,760),(40,10,60)); 
for i,n in enumerate(('salada_14.png','salada_28.png','salada_56.png','salada.png')):
    z=Image.open(O+'/'+n).convert('RGBA'); z.thumbnail((360,360)); v.paste(z,(i*375,0),z)
for i,n in enumerate(('i_carne.png','i_queijo.png','i_cebola.png','i_alface.png','i_fritas.png','r_fritas.jpg')):
    z=Image.open(O+'/'+n).convert('RGBA').resize((240,240)); v.paste(z,(i*250,400),z)
v.save(S+'/itens.jpg')
