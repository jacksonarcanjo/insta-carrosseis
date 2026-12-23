import sys,os;sys.path.insert(0,'/tmp/claude-0/s/348437301764/scratchpad/d4')
from comum import *
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
import scipy.ndimage as ni
S='/tmp/claude-0/s/348437301764/scratchpad/n4/';os.chdir(S)
W,H=6480,1350;r=np.random.default_rng(12);X=np.arange(W);Y=np.arange(H)[:,None]
def ru(sy,sx):
    n=ni.zoom(ni.gaussian_filter(r.normal(size=(H//2,W//2)),(sy/2,sx/2)),2,order=1);return n/n.std()
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
im=np.ones((H,W,3))*hx('#fbfaf6')
def pinta(m,c): im[m]=hx(c)
cam=lambda x:1040+70*np.sin(x/760+.6)+35*np.sin(x/330)
base=cam(X)[None]
# relevo de neve em pinceladas
g=ru(5,60);g2=ru(3,38);lo=ru(60,260)
calma=np.zeros((H,W))
for x,y,w,h in((60,390,820,440),(1140,320,800,260),(2220,320,520,360),(3300,320,780,360),(4380,290,780,360),(5460,250,620,380),(5460,1225,640,70)): calma[y:y+h,x:x+w]=1
calma=ni.gaussian_filter(calma[::4,::4],9).repeat(4,0).repeat(4,1)[:H,:W]
lo=lo-calma*5
baixo=np.clip((Y-1130)/220,0,1);alto=np.clip((420-Y)/420,0,1)
pinta(ru(4,70)+lo*.5+baixo*.8>2.35,'#f7e4d8')
pinta(g+lo*.6+baixo*1.5>2.25,'#dbe6fc')
pinta(g2+lo*.6+baixo*1.5>2.75,'#a8c4f8')
pinta(ru(2.5,26)+lo*.6+baixo*1.35>3.15,'#4b82e6')
# folhagem no topo
f=ru(5,7);f2=ru(3,4);prof=np.full(W,-400.)
for c,w,p in((120,420,250),(1500,330,120),(2700,520,235),(4250,360,150),(5250,300,110),(6350,430,270)): prof=np.maximum(prof,(p+400)*np.exp(-((X-c)/w)**2*.55)-400)
q=(prof[None]-Y)/70
pinta((f*.9+f2*.5+q>1.0)&(q>-1.6),'#5b8fec')
pinta((f2*.9+f*.5+q>1.9)&(q>-1.2),'#2f66cf')
pinta((ru(3,5)+q*.4>2.3)&(q>-.6),'#fbfaf6')
P=Image.fromarray(im.astype('uint8')).convert('RGBA');d=ImageDraw.Draw(P)
# bolinhas vermelhas penduradas
for x,y,s in((60,215,15),(215,262,18),(330,170,12),(2560,215,14),(2745,268,18),(2900,190,13),(6150,215,14),(6330,292,19)):
    d.line((x,y-70,x,y),fill='#2f66cf',width=2);d.ellipse((x-s,y-s,x+s,y+s),fill='#d8402f');d.ellipse((x-s*.5,y-s*.6,x-s*.05,y-s*.15),fill='#ffd9cf')
def pe(x,y,ang,t,cor1='#4b82e6',cor2='#b9cffa'):
    k=Image.new('RGBA',(120,120));e=ImageDraw.Draw(k)
    for c,o in((cor2,(0,3)),(cor1,(0,0))):
        e.ellipse((34+o[0],48+o[1],70+o[0],70+o[1]),fill=c);e.ellipse((72+o[0],50+o[1],90+o[0],68+o[1]),fill=c)
    e.ellipse((40,54,66,70),fill=cor2)
    k=k.rotate(-ang,resample=3).resize((max(8,int(120*t)),)*2,Image.LANCZOS);P.alpha_composite(k,(int(x-60*t),int(y-60*t)))
def trilha(x0,x1,off,t=.62,passo=58,ph=0,fn=cam,**k):
    x=x0+ph;i=0
    while x<x1:
        y=fn(x)+off+(9 if i%2 else -9)*t/.62;a=np.degrees(np.arctan((fn(x+5)-fn(x-5))/10));pe(x+r.uniform(-4,4),y+r.uniform(-2,2),a+r.uniform(-7,7),t,**k);x+=passo;i+=1
def gente(n,xc,h,flip,dy=0,fn=cam,pes=None):
    q=Image.open(f'cut/z_{n}.png');q=q.resize((round(q.width*h/q.height),h),Image.LANCZOS)
    if flip:q=q.transpose(0)
    fy=fn(xc)+dy;x=int(xc-q.width/2);y=int(fy-h)
    a=q.getchannel('A');kx,ky=1.15,.42;L=int(q.width+h*kx)+10;M=int(h*ky)+10
    # destino(X,Y): v=Y/ky (altura), u=X-v*kx
    sh=a.transform((L,M),Image.AFFINE,(1,-kx/ky,0,0,-1/ky,h-1),Image.BILINEAR)
    n2=ni.gaussian_filter(r.normal(size=(M,L)),(2,7));n2/=n2.std();s=(np.asarray(sh)/255.>.5+n2*.10)&(n2<2.1)
    c=Image.new('RGBA',(L,M),'#4b82e6');c.putalpha(Image.fromarray((s*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)));P.alpha_composite(c,(x,int(fy)-9))
    P.alpha_composite(q,(x,y))
# trilhas: tres lado a lado, uma sai, sobra uma, funda, e todas voltam no fim
for o,p in((-46,0),(0,20),(46,38)): trilha(-20,600,o,ph=p)
for o,p in((-46,0),(0,22),(46,40)): trilha(1085,1500,o,ph=p)
for o,p in((0,22),(46,40)): trilha(2160,3235,o,ph=p)
sai=lambda x:cam(2330)-46-(x-2330)*.62
trilha(2160,2330,-46)
for i in range(11):
    x=2345+i*46;pe(x+(6 if i%2 else -6),sai(x)+(5 if i%2 else -5),-32,.6-i*.025)
trilha(3240,3900,16);trilha(4320,4960,10,t=.7,passo=66);trilha(5400,5930,10)
gente('asl',740,300,1,26)
gente('jjk',1670,345,1,34)
gente('gojo',2885,260,0,0,fn=lambda x:sai(2850)-6)
gente('naruto',3960,320,0,22)
gente('tanjiro',5010,330,1,18)
gente('luffy',5960,430,0,14)
P=P.convert('RGB');a=np.asarray(P).astype(float)+r.normal(size=(H,W,1))*3.5;P=Image.fromarray(np.clip(a,0,255).astype('uint8'))
for i in range(6):P.crop((i*1080,0,i*1080+1080,1350)).save(f'fx/c{i+1}.png')
J='jost/package/files/jost-latin-{}-italic.woff2'
css=ff('jo',J.format(400),400)+ff('jo',J.format(500),500)+'.j{font:400 70px/1.16 jo;letter-spacing:.015em;color:#15264d}.k{font:500 33px/1 jo;letter-spacing:.03em;color:#15264d}'
T=lambda n,x,y,t,s=70,ex='':f'<section style="background:url(fx/c{n}.png)"><div class="t j" style="left:{x}px;top:{y}px;font-size:{s}px">{t}</div>{ex}</section>'
C=[T(1,90,400,'olha com quem<br>você andou<br>esse ano',112),
 T(2,90,330,'teve quem foi junto<br>o caminho todo',88),
 T(3,90,330,'teve quem<br>seguiu por<br>outro lado',88),
 T(4,90,330,'e sendo honesto,<br>teve trecho que<br>foi só você',88),
 T(5,90,300,'e teve trecho que<br>alguém te levou<br>nas costas',88),
 T(6,90,260,'mas olha só<br>onde você<br>já chegou',96,'<div class="t k" style="left:92px;top:1240px">siga @darkgoodvibes</div>')]
salva('c',css,''.join(C))
