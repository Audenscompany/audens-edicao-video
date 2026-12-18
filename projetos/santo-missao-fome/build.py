"""Santo Burger Atibaia (SP): "MISSÃO: MATAR A FOME" v1 (18/12/2026), piloto do modelo 5 (POV videogame) do estudo fora do padrão.
Sem narração: interface de jogo em pixel sobre takes reais, trilha e efeitos 8-bit originais (trilha.py), cortes em 140 BPM.
v2: oferta trocada a pedido do Arthur (a v1 usava um combo caro). 2 Burger Salada + Porção de Batata Frita, R$ 74,90 (de R$ 86,90), nos Destaques
do cardápio de 18/12/2026; o Salada é MAIS PEDIDO. v1 em v1/.
Estética genérica de jogo: nada de personagem, logo ou música de jogo existente. Uso: python build.py [base]"""
import os, subprocess, sys
H_=os.path.dirname(os.path.abspath(__file__)); TAKES=os.path.join(H_,'..','santo-atibaia','takes'); FPS=30; B=60/140
t=lambda b: round(b*B,4)
END=round(44*B,2)
BASE=[('v','G10',4.88,0),('v','G29',1.0,5),('v','N13',4.66,9),('v','V_montagem',1.62,13),('v','V_montagem',3.78,15),('v','V_montagem',6.42,16),('v','R33',1.12,17),('p',None,0,21)]
def base():
    ft=os.path.join(H_,'assets','footage'); ps=[]
    for i,(tp,n,ini,b0) in enumerate(BASE):
        t1=END if i==len(BASE)-1 else BASE[i+1][3]*B; fr=round(t1*FPS)-round(b0*B*FPS); o=f'{ft}/s{i:02d}.mp4'
        if tp=='p': e,vf=['-f','lavfi','-i',f'color=c=0x0b0714:s=1080x1920:r={FPS}'],'format=yuv420p'
        elif tp=='f':
            e=['-loop','1','-framerate',str(FPS),'-i',f'{TAKES}/{n}.jpg']
            vf=f"scale=4320:7680:force_original_aspect_ratio=increase:flags=lanczos,crop=4320:7680,zoompan=z='1.12+0.04*on/{fr}':x='iw/2-iw/zoom/2':y='0':d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p"
        else: e,vf=['-ss',str(ini),'-i',f'{TAKES}/{n}.mp4'],('delogo=x=370:y=1205:w=360:h=150,' if n=='V_montagem' else '')+'setsar=1,format=yuv420p'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*e,'-an','-vf',vf,'-frames:v',str(fr),'-r',str(FPS),'-c:v','libx264','-preset','fast','-crf','14',o],check=True); ps.append(o)
    open(f'{ft}/lista.txt','w').writelines(f"file '{os.path.basename(p)}'\n" for p in ps)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',f'{ft}/lista.txt','-r',str(FPS),'-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',f'{ft}/base.mp4'],check=True)
if 'base' in sys.argv: base()
js=[]; add=js.append
def ligar(s,b): add(f'tl.set("{s}",{{opacity:1}},{t(b)});')
def desligar(s,b): add(f'tl.set("{s}",{{opacity:0}},{t(b)});')
def salta(s,b,de=1.7,d=.24,n=4): add(f'tl.fromTo("{s}",{{opacity:1,scale:{de}}},{{opacity:1,scale:1,duration:{d},ease:"steps({n})",immediateRender:false}},{t(b)});')
def pisca(s,b0,b1,p=.5):
    b=b0; on=True
    while b<b1: (ligar if on else desligar)(s,b); on=not on; b+=p
H=[]; h=H.append
h('<div id="esc"></div><div id="lin"></div>')
# título
h('<div class="c" id="ti"><div class="px s40 ta">!! ALERTA !!</div><div class="px s150 tt">FOME</div><div class="px am s104 tt" id="ti2">NÍVEL 99</div><div class="px s44" id="ti3">SUA MISSÃO:</div><div class="px am s60" id="ti4">MATAR A FOME</div></div>')
# HUD
seg=''.join(f'<i id="f{k}"></i>' for k in range(12))
h(f'<div id="hud"><div class="cx"><span class="px s34">FOME</span><div id="bar">{seg}</div></div></div>')
FS=[('GRELHA','carne','CARNE','',5),('QUEIJO','queijo','QUEIJO','',9),('SALADA','alface','CEBOLA','',13),('FRITURA','fritas','BATATA','',17)]
for k,(n,ic,a,s,b) in enumerate(FS):
    h(f'<div class="fs" id="fs{k}"><span class="px s34 am">FASE {k+1}</span><span class="px s64">{n}</span></div>')
    h(f'<div class="go" id="go{k}"><img src="assets/img/i_{"cebola" if k==2 else ic}.png"/><div class="px s72 am">+1 {a}</div></div>')
    if k==2: h('<div class="go" id="go1b"><img src="assets/img/i_alface.png"/><div class="px s72 am">+1 ALFACE</div></div>')
h('<div id="inv">'+''.join(f'<div class="sl"><img id="sl{k}" src="assets/img/i_{f[1]}.png"/></div>' for k,f in enumerate(FS))+'</div>')
h('<div class="px" id="cb">COMBO x3</div>')
# carregando
h('<div class="c" id="ld"><div class="px s44">JUNTANDO ITENS</div><div id="lb">'+''.join(f'<i id="l{k}"></i>' for k in range(12))+'</div><div class="px am s60" id="lp">'+''.join(f'<b id="p{k}">{v}%</b>' for k,v in enumerate((0,9,18,27,35,44,52,61,70,82,91,99)))+'</div></div>')
# item lendário
h('<div id="raio"></div><div id="raio2"></div>')
h('<div class="c" id="le"><div class="px s40 ta" id="le0">MAIS PEDIDO</div><div class="px s92 tt" id="le1">BURGER<br/><span class="am">SALADA</span></div></div>')
h('<div id="bg">'+''.join(f'<img id="b{k}" src="assets/img/{n}.png"/>' for k,n in enumerate(('salada_14','salada_28','salada_56','salada')))+'</div>')
ST=[('CARNE','160 G',8),('QUEIJO','MAX',8),('MAIONESE','DA CASA',8)]
h('<div id="st">'+''.join(f'<div class="ln" id="s{k}"><span class="px s34">{a}</span><div class="pw">{"<i></i>"*c}</div><span class="px s34 am">{v}</span></div>' for k,(a,v,c) in enumerate(ST))+'</div>')
# combo
h('<div class="c" id="co"><div class="px s60 am" id="co0">COMBO PRA 2</div></div>')
h('<div class="it" id="i0"><img src="assets/img/salada.png" class="bb b1"/><img src="assets/img/salada.png" class="bb b2"/><span class="px s40 lb">2 BURGERS SALADA</span></div>')
h('<div class="it" id="i1"><img src="assets/img/r_fritas.jpg" class="ft"/><span class="px s40 lb">+ BATATA FRITA</span></div>')
h('<div class="px" id="pr">R$ 74,90</div><div class="c" id="ec"><div class="px s40 tv">ECONOMIA DE R$ 12</div></div>')
# continuar?
h('<div id="dupla"><img src="assets/img/salada.png"/><img src="assets/img/salada.png"/></div><div id="es2"></div><div class="c" id="fi"><div class="px s60">CONTINUAR?</div></div>')
h('<div id="mn"><div class="op" id="o0"><b class="px am s44 cu" id="c0">▶</b><span class="px s44" id="o0t">SIM, PEDIR JÁ</span></div><div class="op" id="o1"><b class="px am s44 cu" id="c1">▶</b><span class="px s44">NÃO, PASSAR FOME</span></div></div>')
h('<div id="of"><div class="in of1">2 BURGERS SALADA + BATATA FRITA</div><div class="px am s92">R$ 74,90</div><div class="in of2">SEX, SÁB E DOM · A PARTIR DAS 18H</div></div>')
h('<div class="igr"><div class="ig" id="ig"><div class="rg"><img src="assets/img/perfil.jpg"/></div><div><div class="in hd">@santoburgeratibaia</div><div class="in sb">peça no link abaixo</div></div></div></div>')
h('<div id="fl"></div>')
# --- linha do tempo (em tempos da música)
add('tl.set("#ti",{opacity:1},0);'); add('tl.set(["#ti3","#ti4"],{opacity:0},0);')
add(f'tl.fromTo("#ti .s150",{{scale:1.05}},{{scale:1,duration:.2,ease:"steps(3)",immediateRender:false}},0);')
pisca('#ti2',0,2,.5); ligar('#ti2',2); ligar('#ti3',2); salta('#ti4',2.5); desligar('#ti',5)
ligar('#hud',5); ligar('#inv',5)
for k in range(12): add(f'tl.set("#f{k}",{{backgroundColor:"#ff3b30"}},0);')
nv=[(7,10),(11,7),(14,6),(15,5),(16,3),(19,1)]; ant=12
for b,n in nv:
    for k in range(n,ant): add(f'tl.set("#f{k}",{{backgroundColor:"#ffffff"}},{t(b)});'); add(f'tl.set("#f{k}",{{backgroundColor:"#3a2a2a"}},{t(b+.25)});')
    ant=n
for k,f in enumerate(FS):
    b=f[4]; salta(f'#fs{k}',b,1.5); desligar(f'#fs{k}',b+4)
    g=(7,11,14,19)[k]
    salta(f'#go{k}',g,.4,.2); add(f'tl.to("#go{k}",{{y:-70,duration:{1.4*B:.3f},ease:"steps(6)"}},{t(g+.5)});'); desligar(f'#go{k}',min(g+1.9,b+3.98) if k!=2 else 15)
    ligar(f'#sl{k}',g); add(f'tl.fromTo("#sl{k}",{{scale:1.7}},{{scale:1,duration:.2,ease:"steps(4)",immediateRender:false}},{t(g)});')
salta('#go1b',15,.6,.2); desligar('#go1b',16)
salta('#cb',16,1.15,.2,3); desligar('#cb',17)
for s in('#hud','#inv'): desligar(s,21)
add(f'tl.set("#esc",{{opacity:0}},{t(21)});')
ligar('#ld',21)
for k in range(12):
    ligar(f'#l{k}',21+k/4); ligar(f'#p{k}',21+k/4)
    if k<11: desligar(f'#p{k}',21+(k+1)/4)
desligar('#ld',24)
flash=lambda b,o=.9: add(f'tl.fromTo("#fl",{{opacity:{o}}},{{opacity:0,duration:.18,ease:"steps(4)",immediateRender:false}},{t(b)});')
flash(24,.8); ligar('#raio',24); ligar('#raio2',24)
add(f'tl.fromTo("#raio",{{rotation:0}},{{rotation:70,duration:{20*B:.3f},ease:"none",immediateRender:false}},{t(24)});')
ligar('#bg',24)
for k,b in enumerate((24,24.5,25,25.5)):
    ligar(f'#b{k}',b)
    if k: desligar(f'#b{k-1}',b)
    add(f'tl.fromTo("#bg",{{scale:{1.12 if k<3 else 1.28}}},{{scale:1,duration:{.16 if k<3 else .3},ease:"steps(4)",immediateRender:false}},{t(b)});')
flash(25.5,1)
add(f'tl.to("#bg",{{y:-22,duration:{B:.3f},ease:"sine.inOut",repeat:2,yoyo:true}},{t(26.2)});')
ligar('#le',25.5); salta('#le1',26)
for k in range(3): salta(f'#s{k}',26.5+k*.5,1.1,.16,3)
for s in('#le','#st','#bg'): desligar(s,30)
salta('#co0',30,1.4); ligar('#co',30)
for k in range(2): salta(f'#i{k}',30+k,.5,.22)
salta('#ec',34,1.5,.2)
salta('#pr',33,2.4,.26,5); flash(33,.7)
for s in('#co','#i0','#i1','#pr','#ec'): desligar(s,36)
ligar('#dupla',36); add(f'tl.fromTo("#dupla",{{y:0}},{{y:-16,duration:{2*B:.3f},ease:"sine.inOut",repeat:3,yoyo:true,immediateRender:false}},{t(36)});')
ligar('#es2',36); ligar('#fi',36); ligar('#mn',36); ligar('#of',36)
ligar('#c1',36); desligar('#c0',36); ligar('#c0',38); desligar('#c1',38); ligar('#c1',39); desligar('#c0',39); ligar('#c0',40); desligar('#c1',40)
add(f'tl.set("#o0",{{backgroundColor:"#ffd23f",borderColor:"#ffffff"}},{t(40)});'); add(f'tl.set(["#o0t","#c0"],{{color:"#170d08",textShadow:"none"}},{t(40)});')
salta('#o0',40,1.12,.2,3); add(f'tl.to("#o1",{{opacity:.35,duration:.1}},{t(40)});')
add(f'tl.fromTo("#ig",{{opacity:0,y:36}},{{opacity:1,y:0,duration:.3,ease:"steps(5)",immediateRender:false}},{t(40.5)});')
CSS='''
.px{font-family:"Press Start 2P",monospace;color:#fff;line-height:1.25;white-space:nowrap;text-shadow:.07em .07em 0 #170d08,-.05em .05em 0 #170d08,.05em -.05em 0 #170d08,-.05em -.05em 0 #170d08,.07em .16em 0 #170d08}
.in{font-family:Inter,sans-serif;font-weight:800;color:#fff;white-space:nowrap}
.ta{background:#e0281c;border:5px solid #fff;padding:16px 24px 12px;box-shadow:0 0 0 5px #170d08}.am{color:#ffd23f}.ve{color:#ff4b3e}
.s34{font-size:34px}.s40{font-size:40px}.s44{font-size:44px}.s60{font-size:60px}.s64{font-size:64px}.s72{font-size:72px}.s92{font-size:112px}.s104{font-size:118px}.s150{font-size:232px}
.c{position:absolute;left:0;right:0;z-index:5;display:flex;flex-direction:column;align-items:center;text-align:center;opacity:0}
#esc{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(8,4,14,.62),rgba(8,4,14,0) 34%,rgba(8,4,14,0) 58%,rgba(8,4,14,.6))}
#lin{position:absolute;inset:0;z-index:8;background:repeating-linear-gradient(0deg,rgba(0,0,0,.13) 0 3px,rgba(0,0,0,0) 3px 7px)}
#ti{top:430px}#ti .s40{margin-bottom:44px}#ti2{margin-top:6px}#ti3{margin-top:150px}#ti4{margin-top:26px}
.cx{display:flex;align-items:center;gap:26px;background:#170d08;border:6px solid #fff;padding:20px 26px;box-shadow:0 0 0 6px #170d08}
#hud{position:absolute;left:0;right:0;top:214px;z-index:5;display:flex;justify-content:center;opacity:0}
#bar,#lb{display:flex;gap:6px}#bar i{width:42px;height:44px;display:block}
.fs{position:absolute;left:0;right:0;top:372px;z-index:5;display:flex;flex-direction:column;align-items:center;gap:18px;opacity:0}
.go{position:absolute;left:0;right:0;top:850px;z-index:6;display:flex;flex-direction:column;align-items:center;gap:10px;opacity:0}
.go img{width:224px;height:224px;image-rendering:pixelated;filter:drop-shadow(0 10px 0 rgba(0,0,0,.45))}
#inv{position:absolute;left:0;right:0;top:1300px;z-index:5;display:flex;justify-content:center;gap:22px;opacity:0}
.sl{width:150px;height:150px;background:rgba(23,13,8,.82);border:6px solid #fff;box-shadow:0 0 0 6px #170d08;display:flex;align-items:center;justify-content:center}
.sl img{width:118px;height:118px;image-rendering:pixelated;opacity:0}
#cb{position:absolute;left:0;right:0;top:1066px;text-align:center;z-index:7;font-size:112px;color:#ffd23f;opacity:0}
#ld{top:780px;gap:46px}#lb{background:#170d08;border:6px solid #fff;padding:12px;width:780px}#lb i{width:57px;height:58px;background:#ffd23f;opacity:0}#lp{position:relative;height:80px;width:300px}#lp b{position:absolute;left:0;right:0;text-align:center;opacity:0;font-weight:400}
#raio,#raio2{position:absolute;opacity:0}
#raio{left:-860px;top:-440px;width:2800px;height:2800px;z-index:2;background:repeating-conic-gradient(from 0deg,#b3541e 0 12deg,#8f3b14 12deg 24deg)}
#raio2{inset:0;z-index:3;background:radial-gradient(circle at 50% 50%,rgba(255,210,63,.55) 0,rgba(255,170,40,.18) 34%,rgba(20,6,2,.72) 78%)}
#le{top:196px}#le1{margin-top:26px;line-height:1.16}
#bg{position:absolute;left:170px;top:590px;width:740px;height:800px;z-index:5;opacity:0}#bg img{position:absolute;left:0;top:0;width:740px;opacity:0;image-rendering:pixelated;filter:drop-shadow(0 26px 0 rgba(0,0,0,.35))}#bg #b3{image-rendering:auto;filter:drop-shadow(0 30px 34px rgba(0,0,0,.55))}
#st{position:absolute;left:0;right:0;top:1412px;z-index:6;display:flex;flex-direction:column;align-items:center;gap:16px}
.ln{display:flex;align-items:center;gap:22px;opacity:0;background:#170d08;border:5px solid #fff;padding:15px 22px;width:900px;box-sizing:border-box}.ln .s34:first-child{width:290px}.pw{display:flex;gap:5px;flex:1}.pw i{width:29px;height:34px;background:#58d05a}
#co{top:210px}
.it{position:absolute;z-index:5;opacity:0;background:rgba(23,13,8,.88);border:7px solid #fff;box-shadow:0 0 0 7px #170d08}
#i0{left:90px;top:316px;width:886px;height:500px}.bb{position:absolute;width:400px}.b1{left:36px;top:16px}.b2{right:36px;top:16px}
#i1{left:90px;top:852px;width:886px;height:380px}.ft{width:886px;height:380px;display:block}
.lb{position:absolute;left:0;right:0;bottom:14px;text-align:center}
#pr{position:absolute;left:0;right:0;top:1268px;z-index:7;text-align:center;font-size:124px;color:#ffd23f;opacity:0}
#ec{top:1440px;z-index:7}.tv{background:#1f9d3a;border:5px solid #fff;padding:18px 26px 14px;box-shadow:0 0 0 5px #170d08}
#dupla{position:absolute;left:0;right:0;top:884px;height:640px;z-index:4;opacity:0}#dupla img{position:absolute;width:560px;top:0;filter:drop-shadow(0 26px 26px rgba(0,0,0,.55))}#dupla img:first-child{left:10px}#dupla img:last-child{right:10px}
#es2{position:absolute;inset:0;z-index:2;opacity:0;background:linear-gradient(180deg,rgba(8,4,14,.86) 0,rgba(8,4,14,.84) 42%,rgba(8,4,14,.08) 53%,rgba(8,4,14,0) 72%,rgba(8,4,14,.7) 84%)}
#fi{top:206px}
#mn{position:absolute;left:100px;right:100px;top:322px;z-index:5;display:flex;flex-direction:column;gap:20px;opacity:0}
.op{display:flex;align-items:center;gap:22px;background:#170d08;border:6px solid #fff;padding:26px 24px}.cu{width:52px;font-weight:400}
#of{position:absolute;left:0;right:0;top:618px;z-index:5;display:flex;flex-direction:column;align-items:center;gap:16px;opacity:0}
.of1{font-size:44px;text-shadow:0 3px 14px #000}.of2{font-size:38px;color:#170d08;background:#fff3c4;padding:12px 26px}
#fl{position:absolute;inset:0;z-index:9;background:#fff;opacity:0}
.igr{position:absolute;left:0;right:0;top:1478px;display:flex;justify-content:center;z-index:7}
.ig{display:flex;align-items:center;gap:22px;padding:16px 36px 16px 16px;border-radius:999px;opacity:0;background:rgba(11,9,8,.88);border:2px solid rgba(255,255,255,.25)}
.rg{width:124px;height:124px;border-radius:50%;padding:5px;background:conic-gradient(from 210deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5,#feda75);box-sizing:border-box}.rg img{width:106px;height:106px;border-radius:50%;border:4px solid #0b0908;display:block}
.hd{font-size:42px}.sb{font-size:32px;font-weight:500;margin-top:4px}
'''
open(os.path.join(H_,'index.html'),'w',encoding='utf-8').write(f'''<!doctype html><html lang="pt-BR" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=block"/>
<style>@font-face{{font-family:Inter;src:url("assets/fonts/Inter-Medium.ttf");font-weight:500}}@font-face{{font-family:Inter;src:url("assets/fonts/Inter-ExtraBold.ttf");font-weight:800}}
html,body{{margin:0;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}#base{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:0}}
{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<video id="base" class="clip" src="assets/footage/base.mp4" data-start="0" data-duration="{END}" data-track-index="0" muted playsinline></video>
{chr(10).join(H)}
<audio id="tr" class="clip" src="assets/audio/trilha.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>''')
print('duração',END)
