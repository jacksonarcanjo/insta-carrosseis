import numpy as np,sys
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter,shift
import colorsys
def hx(h):return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)/255
def ler(k,H=None):
    m=Image.open(f'cut/{k}.png').convert('RGBA')
    if H:m=m.resize((round(m.width*H/m.height),H),Image.LANCZOS)
    return np.asarray(m).astype(float)/255
def hue(rgb):
    mx,mn=rgb.max(-1),rgb.min(-1);d=mx-mn+1e-6;r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60;return h,np.where(mx>0,d/(mx+1e-6),0),mx
def salva(rgb,a,nome,pad=0):
    o=np.dstack([rgb,a]).clip(0,1);m=Image.fromarray((o*255).astype('uint8'),'RGBA')
    if pad:c=Image.new('RGBA',(m.width+2*pad,m.height+2*pad));c.paste(m,(pad,pad));m=c
    m.save(f'g/{nome}.png');return m.size
from scipy.ndimage import label
def fura(a,mx=.004):
    l,n=label(a<.5);c=np.bincount(l.ravel());o=a.copy()
    for i in range(1,n+1):
        if c[i]<mx*a.size:o[l==i]=1
    return o
def figura(k,nome,H,amb,luz,mix=.5,flip=False,sat=1.05):
    """personagem de pé: cor original banhada pela cor do ambiente, luz vindo da esquerda, sombra à direita"""
    q=ler(k,H)
    if flip:q=q[:,::-1]
    rgb,a=q[...,:3],q[...,3];a=np.clip((a-.42)/.5,0,1)
    if nome=='p3':a=fura(a)
    if nome=='p1':
        w=(rgb.min(-1)>.86)&(rgb.max(-1)-rgb.min(-1)<.07);w[:int(H*.27)]=0;w[int(H*.47):]=0;w[:,:int(q.shape[1]*.68)]=0
        l,nn=label(w);c=np.bincount(l.ravel());print('buracos',[int(v) for v in c[1:] if v>60]);w=np.isin(l,[i for i in range(1,nn+1) if c[i]>60]);a=a*(1-np.clip(gaussian_filter(w.astype(float),1.6)*2.2,0,1))
    L=(rgb@[.3,.59,.11])[...,None]
    amb,luz=hx(amb),hx(luz);duo=amb*(1-L)*.55+luz*L*1.0
    g=L+(rgb-L)*sat;base=g*(1-mix)*(.55+.45*luz)+duo*mix
    # terminador: volume a partir do recorte borrado
    v=gaussian_filter(a,H*.035);dx=np.roll(v,int(H*.030),1)-np.roll(v,-int(H*.030),1) # + à direita
    sh=np.clip(.5+dx*1.1,0,1);sh=gaussian_filter(sh,2)[...,None]
    out=base*(1.24-.52*sh)+duo*0
    rim=np.clip(a-np.roll(a,int(H*.009)+1,1),0,1)*a;rim=gaussian_filter(rim,1.6)[...,None];out=out+luz*rim*.14
    y=np.linspace(0,1,H)[:,None,None];out=out*(1.0+.16*y)
    return salva(out,a,nome)
def sombra(k,nome,H,esc,meio,ac,regra,flip=False,extra=None,niv=(.16,.45)):
    """sombra em 3 tons: escuro, meio-tom e a cor de destaque (regra = faixa de matiz)"""
    q=ler(k,H)
    if flip:q=q[:,::-1]
    rgb,a=q[...,:3],np.clip((q[...,3]-.3)/.4,0,1);h,s,v=hue(rgb);L=rgb@[.3,.59,.11]
    m=np.zeros(L.shape)
    for h0,h1,smin,vmin in regra:
        hh=(h>=h0)&(h<=h1) if h0<=h1 else ((h>=h0)|(h<=h1));m=np.maximum(m,hh&(s>smin)&(v>vmin))
    m=np.clip((gaussian_filter(m.astype(float),H*.0022)-.35)/.3,0,1)[...,None]
    f=lambda t:np.clip((gaussian_filter((L>t).astype(float),H*.0020)-.35)/.3,0,1)[...,None]
    e,mm,c=hx(esc),hx(meio),hx(ac);t1,t2=niv;out=e+(mm-e)*(.45*f(t1)+.55*f(t2));out=out*(1-m)+c*m*(.62+.38*f(t1))
    if extra:out,a=extra(out,a,e)
    return salva(out,a,nome,40)
