import sys,os;sys.path.insert(0,'/tmp/claude-0/s/348437301764/scratchpad/d4')
from comum import *
import numpy as np
from PIL import Image
import scipy.ndimage as ni
S='/tmp/claude-0/s/348437301764/scratchpad/n4/';os.chdir(S);os.makedirs('fx',exist_ok=True)
F='{0}/package/files/{0}-latin-{1}.woff2'
IS='fontsource-instrument-serif-5.3.1'
isf=[os.path.relpath(p,'/tmp/claude-0/s/348437301764/scratchpad/fonts') for p in glob.glob('/tmp/claude-0/s/348437301764/scratchpad/fonts/'+IS+'/**/instrument-serif-latin-400-normal.woff2',recursive=True)][0]
def cob(src,W,H,fx=.5,fy=.5,z=1):
    im=Image.open(src).convert('RGB');s=max(W/im.width,H/im.height)*z;im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);x=int((im.width-W)*fx);y=int((im.height-H)*fy);return np.asarray(im.crop((x,y,x+W,y+H))).astype(float)
def grad(cs,H,W):
    p=np.linspace(0,1,H);ys=[c[0] for c in cs];return np.repeat(np.stack([np.interp(p,ys,[c[1][i] for c in cs]) for i in range(3)],-1)[:,None],W,1)
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
# ---------- 1: titulo com curvas ----------
def ceu(n,src,top,fx=.5,z=1,fy=.5,tinta=0,topo='#0a2a9c',meio='#2f6fd8',fade=230):
    H=1350-top;im=cob(src,1080,H,fx,fy,z)
    if tinta:
        l=im.mean(-1)/255;l=np.clip((l-np.percentile(l,1))/(np.percentile(l,99)-np.percentile(l,1)),0,1);g=np.stack([np.interp(l,[0,.35,.7,1],[hx(c)[i] for c in('#081c5e','#2c62c4','#a9ccf5','#ffffff')]) for i in range(3)],-1)
        sat=im.max(-1)-im.min(-1);k=np.clip((sat-55)/50,0,1)[...,None]*(1 if tinta<1 else 0);im=g*(1-k*.9)+im*k*.9
    sky=grad([(0,hx(topo)),(.42,hx(meio)),(1,im[:40].mean((0,1)) if True else 0)],1350,1080)
    a=np.clip(np.arange(H)/fade,0,1);a=(a*a*(3-2*a))[:,None,None];o=sky.copy();o[top:]=sky[top:]*(1-a)+im*a
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(f'fx/a{n}.png')
ceu(1,'up/a3_6.png',600,fx=.5,z=1.0,fade=130)
ceu(2,'src/a3_5.png',470,fx=.72,tinta=1)
ceu(3,'up/a3_14.png',420,fx=.35,fade=300)
ceu(4,'src/a3_0.png',520,fx=.22,tinta=.8)
ceu(5,'up/a3_1.png',500,fx=.42,fade=260)
ceu(6,'up/a3_8.png',500,fx=.62,fade=260,topo='#16309c',meio='#4a6fd8')
css=ff('mon',F.format('monsieur-la-doulaise','400-normal'))+ff('imp',F.format('imperial-script','400-normal'))+ff('ins',isf)+fig((500,))+'''.w{color:#fff}.i{font-family:ins;transform-origin:0 0}.m{font-family:mon;-webkit-text-stroke:2.5px #fff}.p{font-family:imp;-webkit-text-stroke:1.5px #fff}.s{font:500 25px/1 Fig;letter-spacing:.02em;color:#fff}'''
def T(c,t,x,y,s,sx=1,rot=0): return f'<div class="t w {c}" style="left:{x}px;top:{y}px;font-size:{s}px;line-height:1;transform:scaleX({sx}) rotate({rot}deg)">{t}</div>'
def secA(n,b,s1='@darkgoodvibes',s2='25 de dezembro'):
    return f'<section style="background:url(fx/a{n}.png)">'+f'<div class="t s" style="left:60px;top:54px">{s1}</div><div class="t s" style="right:60px;top:54px">{s2}</div>'+b+grao(.2,'soft-light')+'</section>'
A=[secA(1,T('p','M',45,100,370)+T('i','ais um',505,170,225,.95)+T('p','N',170,325,400)+T('i','atal',545,410,240,.95)),
 secA(2,T('i','O ano',90,150,220,.95)+T('p','V',250,300,410)+T('i','oou',570,392,235,.95)),
 secA(3,T('p','T',60,95,360)+T('i','eve quem',330,165,205,.92)+T('p','P',225,350,360)+T('i','artiu',490,425,225,.95)),
 secA(4,T('p','E',70,85,300)+T('i','sendo honesto,',290,150,150,.92)+T('i','dá',90,350,225,.95)+T('p','S',330,240,400)+T('i','audade',590,350,200,.86)),
 secA(5,T('p','M',50,90,330)+T('i','as teve',455,150,210,.95)+T('i','quem',90,405,210,.88)+T('p','C',470,325,350)+T('i','hegou',700,405,195,.8)),
 secA(6,T('p','F',70,90,350)+T('i','eliz',345,150,225,.95)+T('p','N',190,325,390)+T('i','atal',560,405,235,.95),s2='siga pra mais')]
salva('a',css,''.join(A))
# ---------- 2: cartaz de filme ----------
def campo(n,src,cor,alt,fx=.5,z=1,fy=.5,seed=1,neve='#ffffff'):
    im=cob(src,1080,alt+90,fx,fy,z);r=np.random.default_rng(seed);X=np.arange(1080)
    e=alt+14*np.sin(X/210+seed)+ni.gaussian_filter1d(r.normal(size=1080),45)*70+ni.gaussian_filter1d(r.normal(size=1080),7)*9+ni.gaussian_filter1d(r.normal(size=1080),1.6)*2
    Y=np.arange(1350)[:,None];c=np.array(hx(cor),float);g=np.linspace(1.08,.90,1350)[:,None,None];f=np.clip(c*g,0,255)*np.ones((1350,1080,1))
    d=Y-e[None];gl=np.exp(-np.clip(d,0,None)/26)[...,None]*.5;t=ni.gaussian_filter(r.normal(size=(1350,1080)),(2,5));t/=t.std()
    f=f*(1-gl)+np.array(hx(neve),float)*gl;f+=(t*np.exp(-np.clip(d,0,None)/60)*7)[...,None]
    o=f.copy();a=np.clip(.5-d/2.2,0,1)[...,None];b=np.zeros((1350,1080,3));b[:alt+90]=im;o=f*(1-a)+b*a;o+=r.normal(size=(1350,1080,1))*4.5
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(f'fx/b{n}.png')
campo(1,'up/b1_0.png','#5f86bd',540,fy=1,seed=1,neve='#ffe9d2')
campo(2,'src/b4_14.png','#5a4f9e',520,fy=.55,seed=2,neve='#d9c9ff')
campo(3,'src/b4_13.png','#6fa79f',520,fy=.75,seed=3)
campo(4,'up/b3_0.png','#3f4f6b',520,fy=.7,seed=4,neve='#c6d6ee')
campo(5,'src/b3_5.png','#b4472c',540,fy=.3,seed=5,neve='#ffc98a')
campo(6,'up/b3_1.png','#8a55b8',520,fy=.55,seed=6,neve='#ffd3f1')
import random
def corte(txt,s,seed):
    r=random.Random(seed);o=''
    for ch in txt:
        o+='&nbsp;' if ch==' ' else f'<span style="display:inline-block;transform:translateY({r.uniform(-.045,.045)*s:.1f}px) rotate({r.uniform(-5,5):.1f}deg) scale({r.uniform(.93,1.08):.2f},{r.uniform(.92,1.1):.2f});margin-right:{r.uniform(.01,.05)*s:.1f}px">{ch}</span>'
    return o
css=ff('lon',F.format('londrina-solid','400-normal'))+fig((500,600))+'.l{font-family:lon;color:#fffdf6;left:0;width:1080px;text-align:center;line-height:1}.c{font:500 33px/1.45 Fig;color:#fffdf6;left:0;width:1080px;text-align:center}'
def secB(n,ls,cr,y,s=150):
    h=''.join(f'<div class="t l" style="top:{y+i*s*1.0:.0f}px;font-size:{s}px">{corte(l,s,n*10+i)}</div>' for i,l in enumerate(ls))
    return f'<section style="background:url(fx/b{n}.png)">{h}<div class="t c" style="top:{y+len(ls)*s+44:.0f}px">{cr}</div></section>'
B=[secB(1,['volta','pra casa'],'todo fim de ano passa de novo,<br>e todo fim de ano pega a gente',735,178),
 secB(2,['tem gente','no caminho'],'com mala, sono e um pote<br>que não pode virar',760,150),
 secB(3,['tem gente','esperando'],'olhando a hora<br>de cinco em cinco minutos',760,150),
 secB(4,['e sendo honesto,','nem todo mundo','tem pra onde ir'],'e hoje isso pesa mais',735,124),
 secB(5,['mas casa','também é gente'],'às vezes é uma barraca,<br>três pessoas e uma panela',770,146),
 secB(6,['chega bem.'],'feliz natal<br>siga @darkgoodvibes',830,190)]
salva('b',css,''.join(B))
