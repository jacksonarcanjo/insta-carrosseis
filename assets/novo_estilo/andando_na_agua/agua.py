import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
W,H=1080,1350
def cor(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)/255
def ruido(sh,s,seed):
    r=np.random.default_rng(seed).standard_normal(sh);n=nd.gaussian_filter(r,s,mode='wrap');return n/n.std()
def cena(fig,pal,pe=(540,900),alt=470,seed=1,saida='x.png',claro='FFFFFF',flip=False,inc=0):
    # plano d'água visto de cima (~30°): z cresce para longe
    Y,X=np.mgrid[0:H,0:W].astype(float)
    hor=-900.; f=1500.
    def mundo(y,x):
        z=f*420/(y-hor); return (x-W/2)*z/f, z
    wx,wz=mundo(Y,X); px,pz=mundo(pe[1],pe[0])
    dx=wx-px; dz=(wz-pz)*1.55; r=np.hypot(dx,dz)
    # anéis: comprimento de onda cresce de leve, some com a distância
    amp=np.exp(-(r/112)**1.7)*np.clip(r/9,0,1)*(.72+.28*np.cos(r/17+seed))
    ang=np.arctan2(dz,dx);fase=2*np.pi*(r+.9*np.sin(3*ang+seed)+.5*np.sin(7*ang))/(7.4+r*.012)
    aneis=np.sin(fase)*amp
    # ondulação de fundo, esticada na horizontal (perspectiva)
    n1=ruido((900,700),(3.2,11),seed);n2=ruido((900,700),(1.4,5),seed+7);n3=ruido((900,700),(9,30),seed+3)
    gy=np.clip((wz-wz.min())/(wz.max()-wz.min())*899,0,899);gx=np.clip((wx-wx.min())/(wx.max()-wx.min())*699,0,699)
    am=lambda n:nd.map_coordinates(n,[gy,gx],order=1)
    fundo=.42*am(n1)+.24*am(n2)+.45*am(n3)
    calma=1-.75*np.exp(-(r/95)**2)
    h=aneis*1.15+fundo*.5*calma
    gyy,gxx=np.gradient(h);slope=gyy*.9+gxx*.62
    s=slope/np.percentile(abs(slope),99.2)
    # cor base: degradê vertical da paleta + luz pela inclinação
    ys=Y/H; stops=[cor(c) for c in pal]; t=ys*(len(stops)-1); i=np.clip(t.astype(int),0,len(stops)-2); k=(t-i)[...,None]
    st=np.array(stops); base=st[i]*(1-k)+st[i+1]*k
    luz=cor(claro)
    m=np.clip(s,-1.3,1.3)[...,None]
    img=base*(1+np.minimum(m,0)*.42)+np.maximum(m,0)*(luz-base)*.36
    # reflexo do personagem
    g=Image.open(fig).convert('RGBA')
    if flip:g=g.transpose(0)
    g=g.resize((int(g.width*alt/g.height),alt),3)
    G=np.zeros((H,W,4));gx0=pe[0]-g.width//2+inc;gy0=pe[1]-alt+6
    a=np.asarray(g,float)/255
    bx=np.where(a[-max(6,alt//40):,:,3].max(0)>.5)[0];gx0=pe[0]-int(bx.mean())+inc
    def cola(arr,x,y):
        L=np.zeros((H,W,4));y0=max(y,0);y1=min(y+arr.shape[0],H);x0=max(x,0);x1=min(x+arr.shape[1],W)
        L[y0:y1,x0:x1]=arr[y0-y:y1-y,x0-x:x1-x];return L
    ref=cola(np.asarray(g.transpose(1).resize((g.width,int(alt*.82)),3),float)/255,gx0,pe[1]-10)
    ref[...,:3]*=ref[...,3:]
    dd=nd.gaussian_filter(s,1.0)*(6+ (Y-pe[1]).clip(0)*.085); 
    R=np.stack([nd.map_coordinates(nd.gaussian_filter(ref[...,c],(2.2,1.1)),[Y+dd*1.3,X+dd*.95],order=1) for c in range(4)],-1)
    fade=np.clip(1-(Y-pe[1])/(alt*.80),0,1)**1.1*.78
    ra=(R[...,3]*fade)[...,None]; rc=R[...,:3]/np.maximum(R[...,3:],1e-3)
    rc=rc*.62*(.45+.55*base/base.max()) ; img=img*(1-ra)+rc*(1+m*.35)*ra
    # sombra de contato
    c=np.exp(-((X-pe[0])/ (alt*.13))**2-((Y-pe[1]+2)/9)**2)*.55; img*=1-c[...,None]
    # personagem com a luz da cena
    al=a[...,3]; q=a[...,:3]; amb=stops[1]/stops[1].max()
    q=q*(.80+.20*amb); q=q*.94+stops[1]*.06
    yy=np.linspace(0,1,alt)[:,None,None]; q=q*(1-.20*yy**2)
    L=cola(np.dstack([q,nd.gaussian_filter(al,.5)]),gx0,gy0)
    img=img*(1-L[...,3:])+L[...,:3]*L[...,3:]
    # espuminha onde o pé toca
    rr=np.hypot((X-pe[0])/(alt*.085),(Y-pe[1])/(alt*.028));gl=np.exp(-((rr-1)/.16)**2)*.5*(Y>pe[1]-3); img=img+(luz-img)*gl[...,None]
    Image.fromarray((np.clip(img,0,1)*255).astype('uint8')).save(saida)
if __name__=='__main__':
    import json
    exec(sys.argv[1])
