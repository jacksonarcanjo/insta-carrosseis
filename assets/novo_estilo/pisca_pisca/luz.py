# letras de pisca-pisca: esqueleto do texto -> fio + lâmpadas; luz derrama na cena; neve por cima
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as ni
from skimage.morphology import skeletonize
S='/tmp/claude-0/s/348437301764/scratchpad/nat/';W,H=2160,2700
def P(k): return Image.open(f'{S}up/{k}.png' if os.path.exists(f'{S}up/{k}.png') else f'{S}src/{k}.png').convert('RGB')
def bg(k,w,x,y,cor,topo,noite=0,mul=(1,1,1)):
    global FIG;FIG=None
    if os.path.exists(f'{S}cut/{k}.png'):
        c=Image.open(f'{S}cut/{k}.png').split()[3];w2=w*2;c=c.resize((w2,round(c.height*w2/c.width)),Image.LANCZOS);q=Image.new('L',(W,H),0);q.paste(c,(x*2,y*2));FIG=np.clip((np.asarray(q).astype(np.float32)-110)/90,0,1)[...,None]
    """w,x,y em 1080; cor do topo; topo=(y0,y1) do degradê; mul escurece a cena toda"""
    im=P(k);w*=2;im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    o=Image.new('RGB',(W,H),cor);o.paste(im,(x*2,y*2));a=np.asarray(o).astype(np.float32)/255*np.array(mul,np.float32)
    yy=np.arange(H,dtype=np.float32)[:,None,None]/2;t=np.clip((yy-topo[0])/(topo[1]-topo[0]),0,1);t=t*t*(3-2*t)
    t=1-(1-t)*topo[2];c=np.array(cor,np.float32)/255
    v=a*t+c*(1-t)
    if FIG is not None: v=v*(1-FIG)+a*FIG
    return v
CEN={1:lambda:bg('j5',1080,0,95,(9,14,42),(430,820,.92)),
2:lambda:bg('l11',1180,-60,347,(12,14,24),(360,560,1.)),
3:lambda:bg('k10',1080,0,-60,(16,24,48),(380,640,.62)),
4:lambda:bg('n7',1080,0,20,(8,14,34),(420,800,.80)),
5:lambda:bg('m5',1330,-150,574,(34,10,8),(560,800,1.)),
6:lambda:bg('g8',1080,0,-185,(12,17,48),(400,800,.93))}
VAR={'q':[(255,196,92)],'c':[(255,72,60),(255,190,60),(60,214,120),(70,160,255),(255,110,190)]}
O,R,G,B,K=(255,178,62),(255,52,44),(48,214,104),(96,176,255),(255,96,176)
LIN={1:[O,R],2:[G,O],3:[O,O],4:[B,B,B],5:[R,O],6:[O,R]}
PAL={1:'c',2:'c',3:'q',4:'f',5:'c',6:'c'};VAR['f']=[B]
def add(can,px,py,cor,r,f):
    R=int(r*3.2);y0,x0=int(py)-R,int(px)-R
    g=np.mgrid[-R:R+1,-R:R+1].astype(np.float32);d=(g[0]**2+g[1]**2)
    s=np.exp(-d/(2*r*r))*f
    ys,ye,xs,xe=max(y0,0),min(y0+2*R+1,H),max(x0,0),min(x0+2*R+1,W)
    if ys<ye and xs<xe: can[ys:ye,xs:xe]+=s[ys-y0:ye-y0,xs-x0:xe-x0,None]*np.array(cor,np.float32)/255
def faz(n):
    rng=np.random.default_rng(n*11);base=CEN[n]();FG=base.copy()
    LM=[]
    while os.path.exists(f'{S}m/l_{n}_{len(LM)}.png'): LM.append(np.asarray(Image.open(f'{S}m/l_{n}_{len(LM)}.png').convert('L'))>110)
    m=np.any(LM,0);SK=[skeletonize(q) for q in LM];sk=np.any(SK,0)
    # percorre cada componente para espaçar lâmpadas ao longo do fio
    pts=[];D=25
    for li,s0 in enumerate(SK):
        gridc={};ys,xs=np.nonzero(s0);S1=set(zip(ys.tolist(),xs.tolist()))
        def longe(y,x):
            gy,gx=y//D,x//D
            return all((y-a)**2+(x-b)**2>=(D*.92)**2 for i in(-1,0,1) for j in(-1,0,1) for a,b in gridc.get((gy+i,gx+j),()))
        while S1:
            s=min(S1,key=lambda p:p[1]);st=[s];S1.discard(s)
            while st:
                y,x=st.pop()
                if longe(y,x): pts.append((y,x,li));gridc.setdefault((y//D,x//D),[]).append((y,x))
                for i in(-1,0,1):
                    for j in(-1,0,1):
                        p=(y+i,x+j)
                        if p in S1: S1.discard(p);st.append(p)
    # varal: entra e sai na mesma altura (continua no próximo slide)
    vx=np.arange(-20,W+20);vy=2*(34+44*np.sin(np.pi*np.clip(vx/W,0,1))**1.0)
    var=[(int(np.interp(x,vx,vy))+12,int(x)) for x in np.arange(30,W,60)]
    # sombra das letras + fio
    fio=Image.new('L',(W,H),0);d=ImageDraw.Draw(fio);d.line(list(zip(vx.tolist(),vy.tolist())),fill=255,width=5)
    dil=ni.binary_dilation(sk,iterations=3);f=np.maximum(np.asarray(fio)/255.,ni.gaussian_filter(dil.astype(np.float32),.8))[...,None]
    sh=np.asarray(Image.fromarray((np.clip(ni.zoom(ni.gaussian_filter(m[::4,::4].astype(np.float32),9),4,order=1)[:H,:W]*2.2,0,1)*255).astype(np.uint8))).astype(np.float32)[...,None]/255
    base=base*(1-.42*sh);base=base*(1-f)+np.array((.13,.17,.13),np.float32)*f
    can=np.zeros((H,W,3),np.float32);cores=VAR[PAL[n]];C=[]
    
    for i,(y,x,li) in enumerate(pts):
        ap=n==4 and rng.random()<(.17 if li==2 else .05)
        C.append((y,x,(84,132,184) if ap else LIN[n][li],.8 if ap else 1.0))
    for i,(y,x) in enumerate(var): C.append((y,x,cores[(i*2+1)%len(cores)],1.35))
    halo=np.zeros((H//4,W//4,3),np.float32)
    for y,x,c,k in C:
        c=np.array(c,np.float32);halo[min(y//4,H//4-1),min(x//4,W//4-1)]+=c/255*k
        add(can,x,y,c,7.6*k,1.1);add(can,x,y,(255,244,224),3.5*k,.95 if k>.7 else .15)
    lar=sum(ni.gaussian_filter(halo,(s,s,0))*(s*s*6.28)*w for s,w in((4,.16),(14,.030),(48,.011)))
    lar=np.stack([ni.zoom(lar[...,i],4,order=1) for i in range(3)],-1)
    lar=1-np.exp(-lar);can=np.clip(can,0,1.6)
    o=1-(1-np.clip(base,0,1))*(1-lar*.75);o=o*(1-np.clip(can.max(-1,keepdims=True),0,1))+np.clip(can,0,1)*np.clip(can.max(-1,keepdims=True),0,1) if False else 1-(1-o)*(1-np.clip(can,0,1))
    if FIG is not None:  # personagem na frente das letras, com a luz batendo de leve
        fr=FG*(1-FIG*0);fr=1-(1-fr)*(1-lar*.28);o=o*(1-FIG)+fr*FIG
    if n==6:
        yy=np.arange(H,dtype=np.float32)[:,None,None]/2;t=np.clip((yy-1080)/220,0,1);o=o*(1-.72*t)
        o=np.maximum(o,np.asarray(Image.open(S+'m/siga.png').convert('L')).astype(np.float32)[...,None]/255*np.array((1,.97,.9),np.float32))
    # neve
    nv=Image.new('L',(W,H),0);nd=ImageDraw.Draw(nv)
    if n!=5:
        for _ in range(130):
            r=rng.gamma(2,1.7)+1.5;x,y=rng.integers(0,W),rng.integers(0,H);nd.ellipse((x-r,y-r,x+r,y+r),fill=int(rng.integers(90,215)))
        nv=nv.filter(ImageFilter.GaussianBlur(1.6));n2=Image.new('L',(W,H),0);nd=ImageDraw.Draw(n2)
        for _ in range(12):
            r=rng.integers(14,30);x,y=rng.integers(0,W),rng.integers(900,H);nd.ellipse((x-r,y-r,x+r,y+r),fill=105)
        s=(np.asarray(nv).astype(np.float32)+np.asarray(n2.filter(ImageFilter.GaussianBlur(9))))/255
        o=1-(1-o)*(1-np.clip(s,0,1)[...,None]*.85)
    g=rng.normal(0,.022,(H//2,W//2)).astype(np.float32);
    im=Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).resize((1080,1350),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)/255+g[...,None];Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(f'{S}out/n_{n}.png')
faz(int(sys.argv[1]))
