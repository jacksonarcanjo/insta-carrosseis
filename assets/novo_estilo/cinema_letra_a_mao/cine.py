import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
W,H=1080,1350
def hx(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)/255
def cine(src,box,pal,out,fantasma=None,mant=.30,borr=1.6,seed=1,gam=1.,fpos=(0,0),fa=.5):
    m=Image.open(src).convert('RGB').crop(box).resize((W,H),3);a=np.asarray(m,float)/255
    rng=np.random.default_rng(seed)
    if fantasma:
        f,b,op=fantasma;g=np.asarray(Image.open(f).convert('RGB').crop(b).resize((W,H),3),float)/255
        g=nd.gaussian_filter(g,(16,5,0));Y,X=np.mgrid[0:H,0:W];k=np.clip((Y/H-.45)/.35,0,1)*np.clip(1.15-abs(X/W-op)/.55,0,1);k=nd.gaussian_filter(k,40)[...,None]*fa
        a=a*(1-k)+g*k
    # foco suave + arrasto vertical nas bordas
    a=nd.gaussian_filter(a,(borr,borr,0));v=nd.uniform_filter1d(nd.uniform_filter1d(a,150,axis=0,mode='nearest'),90,axis=0,mode='nearest')
    X=np.mgrid[0:H,0:W][1]/W;Y=np.mgrid[0:H,0:W][0]/H
    fx=nd.gaussian_filter1d(rng.standard_normal(W),16);fx=fx/abs(fx).max()
    b=np.clip(abs(X-.5)*2.0-.26+fx[None]*.55,0,1)*.85;b=np.maximum(b,np.clip((Y-.80)/.22,0,1)*.7);b=b[...,None];a=a*(1-b)+v*b
    L=(a@np.array([.3,.59,.11]))**gam;L=np.clip((L-np.percentile(L,1))/(np.percentile(L,99)-np.percentile(L,1)),0,1)
    st=np.array([hx(c) for c in pal]);t=L*(len(st)-1);i=np.clip(t.astype(int),0,len(st)-2);k=(t-i)[...,None];d=st[i]*(1-k)+st[i+1]*k
    a=d*(1-mant)+a*mant*np.array([1,1,1])
    # riscos de luz verticais (vidro molhado) e brilho
    r=nd.gaussian_filter1d(rng.standard_normal((1,W)),3,axis=1);r=np.clip(r/r.std()-1.1,0,3);r2=nd.gaussian_filter(rng.standard_normal((H,W)),(120,2));r2=np.clip(r2/r2.std()-.4,0,2)
    a=a+(r*r2*.045)[...,None]*st[-1]*np.clip(abs(X-.5)*2.2,.12,1)[...,None]
    bl=nd.gaussian_filter(np.clip(a-.55,0,1),(26,26,0));a=1-(1-a)*(1-bl*.9)
    a*=(1-.42*((X-.5)**2+(Y-.5)**2)*1.5)[...,None]
    g=nd.gaussian_filter(rng.standard_normal((H,W)),.6);a=a+(g/g.std()*.040)[...,None]
    Image.fromarray((a.clip(0,1)*255).astype('uint8')).save(out)
if __name__=='__main__':
    import os,sys;os.makedirs('c4',exist_ok=True)
    def bx(w,h,cx,lar,y0=0): 
        al=lar*1.25;x=int(cx-lar/2);return (x,int(y0),int(x+lar),int(y0+al))
    J={1:lambda:cine('o/a1-5.img',bx(0,0,690,576),['04141C','0E3F55','3F92A6','D6F2F2'],'c4/1.png',seed=1),
       2:lambda:cine('o/a3-11.img',bx(0,0,560,318,9),['031410','0F4A3C','3F9074','A6DDB8'],'c4/2.png',seed=2),
       3:lambda:cine('o/a6-1.img',(3,0,1080,1346),['16020A','6A0E24','D2394A','FFD9CC'],'c4/3.png',seed=3,mant=.12,gam=.62),
       4:lambda:cine('o/a1-4.img',(0,388,736,1308),['050A2E','1E3C9A','6FA0F0','EAF2FF'],'c4/4.png',seed=4,mant=.35,gam=.72),
       5:lambda:cine('o/a7-0.img',bx(0,0,440,368),['2A0C06','A23E12','F09A3A','FFF0C4'],'c4/5.png',seed=5,mant=.38),
       6:lambda:cine('o/a3-6.img',bx(0,0,430,371),['12061E','5A1F6A','E07AA8','FFE9C2'],'c4/6.png',seed=6,mant=.42)}
    for k in sys.argv[1].split(','):J[int(k)]()
