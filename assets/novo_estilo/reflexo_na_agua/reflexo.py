# nº 1: personagem em pé no cenário; na água aparece quem mudou ele
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1, map_coordinates
W,H=1080,1350
def im(p,m='RGB'): return Image.open(p).convert(m)
def boneco(k,alt,flip=False,topo=0,pe=1.0):
    c=im(f'cut/{k}.png','RGBA');a=np.asarray(c)[...,3];y=np.where((a>60).sum(1)>2)[0];x=np.where((a>60).sum(0)>2)[0]
    c=c.crop((x[0],y[0],x[-1]+1,y[-1]+1));c=c.resize((max(1,round(c.width*alt/c.height)),alt),3)
    if flip: c=c.transpose(0)
    v=np.asarray(c,float).copy();al=v[...,3]/255;al=np.clip((gf(al,.7)-.42)/.42,0,1)
    return v[...,:3]/255,al
def poe(F,A,b,cx,pe):
    v,a=b;h,w=a.shape;x=round(cx-w/2);y=pe-h;x1,x2=max(0,x),min(W,x+w);y1=max(0,y)
    a=a[y1-y:,x1-x:x2-x];v=v[y1-y:,x1-x:x2-x];s=np.s_[y1:pe,x1:x2]
    F[s]=F[s]*(1-a[...,None])+v*a[...,None];A[s]=A[s]*(1-a)+a
def ruido(n,s,rng): r=gf(rng.normal(0,1,n),s,mode='wrap');return r/np.abs(r).max()
def slide(p,i):
    rng=np.random.default_rng(100+i);pe=p.get('pe',872)
    b=im(p['bg']);z=p['z'];b=b.resize((round(b.width*z),round(b.height*z)),3);x0=p['x'];top=p['base']-b.height
    a=np.asarray(b.crop((x0,0,x0+W,b.height)),float)/255
    S=np.zeros((H,W,3));t=max(0,top);S[t:p['base']]=a[t-top:]
    if top>0: S[:top]=a[:1]
    if p['base']<H:                                  # chão continua pra baixo (espelhado) nas beiradas da poça
        n=H-p['base'];e=a[::-1][:n];S[p['base']:p['base']+len(e)]=e
    if p.get('clona'):                               # apaga gente do cenário copiando o lado
        x1,x2,y1,y2,dx_=p['clona'];m=np.zeros((H,W));m[y1:y2,x1:x2]=1;m=gf(m,3)[...,None];S=S*(1-m)+np.roll(S,-dx_,1)*m
    if p.get('risco'):                               # apaga riscos vermelhos do chão
        m=((S[...,0]>S[...,1]+.13)&(S[...,0]>.26)).astype(float);m[:p['risco']]=0;m=np.clip(gf(m,3)*9,0,1)[...,None];bl=gf(S*(1-m),(9,9,0))/np.maximum(gf(1-m,(9,9,0)),1e-3);S=S*(1-m)+bl*m
    S=S*np.array(p.get('luz_bg',(1,1,1)))
    dark=np.linspace(p.get('ceu',.0),0,520)[:,None,None];S[:520]*=1-dark
    fundo=S.copy()
    def cena(gente,sombra=True,fr=.75,luz=None):
        F=np.zeros((H,W,3));A=np.zeros((H,W))
        for g in gente: poe(F,A,boneco(g[0],g[1],g[3] if len(g)>3 else False),g[2],pe+(g[4] if len(g)>4 else 0))
        yy=np.linspace(0,1,H)[:,None];C=F*np.array(luz or p['luz'])
        # luz de contorno vinda do céu
        ed=np.clip(gf(A,1.2)-gf(np.roll(A,(5,p.get('lado',-4)),(0,1)),2.2),0,1)*A;C=C+ed[...,None]*np.array(p['rim'])*fr
        base=np.clip((np.arange(H)-(pe-190))/190,0,1)[:,None,None]*.28;C=C*(1-base)
        o=fundo.copy()
        if sombra:
            s=np.zeros((H,W))
            for g in gente:
                xx,yy2=np.meshgrid(np.arange(W),np.arange(H));w=g[1]*.2
                s=np.maximum(s,np.clip(1-((xx-g[2])/w)**2-((yy2-(pe-5))/15)**2,0,1))
            o=o*(1-gf(s,5)[...,None]*.62)
        o=o*(1-A[...,None])+C*A[...,None];return o,A
    real,A=cena(p['gente']);outro,_=cena(p['reflexo'],False,.25,p.get('luz_r',tuple(min(1.12,v*1.12) for v in p['luz'])))
    # capim na frente do pé
    if p.get('capim'):
        from PIL import ImageDraw
        G=Image.new('RGBA',(W*3,H*3));dg=ImageDraw.Draw(G);bs=np.where(A[pe-26:pe+2].max(0)>.3)[0]
        for _ in range(int(p['capim'][1])):
            cx=float(rng.choice(bs))+rng.normal(0,16);y0=pe+rng.uniform(2,15);h_=p['capim'][0]*rng.uniform(.45,1.25);w_=rng.uniform(1.6,3.4);inc=rng.normal(p['capim'][2],.32)*h_
            q=np.linspace(0,1,9);xs=cx+inc*q**1.7;ys=y0-h_*q;ww=w_*(1-q)**.7
            c=fundo[int(np.clip(pe-rng.uniform(6,95),0,H-1)),int(np.clip(cx+rng.uniform(-150,150),0,W-1))]*rng.uniform(.85,1.12)
            pol=[(x*3,y*3) for x,y in zip(xs-ww,ys)]+[(x*3,y*3) for x,y in zip((xs+ww)[::-1],ys[::-1])]
            dg.polygon(pol,fill=tuple(int(255*v) for v in np.clip(c,0,1))+(255,))
        G=np.asarray(G.resize((W,H),1),float)/255;ag=G[...,3:];real=real*(1-ag)+np.where(ag>0,G[...,:3]/np.maximum(ag,1e-3)*ag,0) if False else real*(1-ag)+G[...,:3]*ag
    # reflexo: vira a cena, ondula, desfoca com a distância
    yy,xx=np.meshgrid(np.arange(H),np.arange(W),indexing='ij');d=np.clip(yy-pe,0,None).astype(float)
    on=(np.sin(yy/5.3+np.sin(xx/170)*2.2)+.7*np.sin(yy/11.7+xx/260+1.3)+.5*np.sin(yy/2.9+xx/90))
    dx=on*(1.0+d/420);sy=np.clip(pe-d*p.get('comp',1.13)+on*.5,0,H-1);sx=np.clip(xx+dx,0,W-1)
    R=np.stack([map_coordinates(outro[...,c],[sy,sx],order=1) for c in range(3)],-1)
    R1=gf(R,(.7,.4,0));R2=gf(R,(3.5,1.4,0));k=np.clip((d-150)/330,0,1)[...,None]*.25;R=R1*(1-k)+R2*k
    tint=np.array(p['agua']);R=(R-.5)*1.06+.5;R=R*.86*np.array([.94,1,1.04])+tint*.06
    R*=1-np.clip((d-330)/500,0,1)[...,None]*.35
    br=np.clip(on-1.3,0,1)*np.clip(d/60,0,1)*np.clip(gf(rng.normal(0,1,(H,W)),(2.5,60))*28,0,1);R+=br[...,None]*np.array(p['rim'])*.13
    # margem irregular
    x=np.linspace(-1,1,W);sh=pe+15+ruido(W,42,rng)*11+ruido(W,9,rng)*4+ruido(W,2.5,rng)*1.5+np.clip(np.abs(x)-.62,0,1)**1.35*p.get('curva',330)
    m=np.clip((yy-sh[None])/2.2,0,1)
    ed=np.clip(1-np.abs(yy-sh[None]-3)/7,0,1);dk=np.clip(1-np.clip(sh[None]-yy,0,None)/26,0,1)*(yy<=sh[None])
    g=real*(1-dk[...,None]*p.get('margem',.42));o=g*(1-m[...,None])+R*m[...,None]
    sm=np.clip(1-(yy-sh[None])/46,0,1)*m;o=o*(1-sm[...,None]*p.get('margem',.42))
    li=np.clip(1-np.abs(yy-sh[None]-2)/1.6,0,1)*np.clip(ruido(W,14,rng)*2,0,1)[None];o+=li[...,None]*np.array(p['rim'])*.5
    # pétalas/luzes soltas
    from PIL import ImageDraw
    L=Image.new('RGBA',(W*2,H*2));dr=ImageDraw.Draw(L)
    for _ in range(p.get('petalas',0)):
        u,v=rng.uniform(0,W*2),rng.uniform(300,H*2-200);r=rng.uniform(5,13);t_=Image.new('RGBA',(60,60));ImageDraw.Draw(t_).ellipse((30-r,30-r*.48,30+r,30+r*.48),fill=tuple(p['pcor'])+(int(rng.uniform(150,240)),));t_=t_.rotate(rng.uniform(0,180),3).filter(ImageFilter.GaussianBlur(float(rng.choice([.6,1.2,2.6]))));L.alpha_composite(t_,(int(min(max(u,0),W*2-60)),int(v)))
    L=np.asarray(L.resize((W,H),1),float)/255;o=o*(1-L[...,3:])+L[...,:3]*L[...,3:]
    # brilho geral + vinheta + grão
    gl=gf(np.clip(o-.62,0,1),(26,26,0));o=1-(1-o.clip(0,1))*(1-gl*.55)
    vi=1-.26*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.5)-.2,0,1)[...,None]*1.8;o=o*vi
    o=o+gf(rng.normal(0,1,(H,W)),.7)[...,None]*.022
    Image.fromarray((o.clip(0,1)*255).astype('uint8')).save(f'k1/{i}.png')
P=[
 dict(bg='o/g1-0.img',z=1.36,x=560,base=1060,luz=(1.0,.99,.92),rim=(1,.98,.8),agua=(.2,.5,.8),capim=(34,330,.12),petalas=40,pcor=(255,255,255),ceu=.12,
   gente=[('fern',418,372),('stark',446,716),('frieren',362,545,False,6)],reflexo=[('heroisx',446,556)]),
 dict(bg='up/g2-15.png',z=.372,x=192,base=950,clona=(485,600,560,888,-156),luz=(.86,.66,.60),rim=(1,.62,.35),agua=(.6,.25,.3),ceu=.18,
   gente=[('narutoc',452,540)],reflexo=[('jira',478,540)]),
 dict(bg='o/g3-1.img',z=1.12,x=352,base=985,luz=(.90,.84,1.0),rim=(.85,.75,1),agua=(.35,.3,.7),petalas=46,pcor=(214,176,255),ceu=.25,
   gente=[('c5-13',430,540)],reflexo=[('c6-0',462,540)]),
 dict(bg='o/g4-1.img',z=.98,x=330,base=985,luz=(1.02,.86,.72),rim=(1,.82,.5),agua=(.7,.55,.25),capim=(62,260,.25),petalas=14,pcor=(255,236,170),luz_bg=(1.04,.80,.66),ceu=.2,
   gente=[('thorx',430,540)],reflexo=[('c10x',476,540)]),
 dict(bg='o/g5-0.img',margem=.2,z=.92,x=560,base=1050,luz=(1.0,.98,.94),rim=(1,1,.95),agua=(.1,.6,.7),ceu=.16,
   gente=[('c11-2',470,540)],reflexo=[('c12-3',474,540)]),
 dict(bg='up/g6-4.png',z=.52,x=205,base=1000,risco=700,luz_r=(.95,1.0,1.15),luz=(.72,.80,.98),rim=(.45,.95,1),agua=(.1,.2,.5),ceu=.1,luz_bg=(.86,.88,.95),
   gente=[('c8-4',470,540)],reflexo=[('c7-0',462,540)]),
]
if __name__=='__main__':
    for i in map(int,sys.argv[1].split(',')): slide(P[i-1],i)
