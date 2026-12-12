import sys,numpy as np
from PIL import Image,ImageFilter,ImageOps
D=sys.argv[1];W,H=1080,1350
rng=np.random.default_rng(7)
def L(k,flip=False):
    im=Image.open(f'{D}/up/{k}.png').convert('RGB')
    return ImageOps.mirror(im) if flip else im
def arr(im): return np.asarray(im).astype(np.float32)/255
def place(canvas,im,x,y,w,mask,mode='normal',op=1.0):
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    a=arr(im);h=a.shape[0]
    m=mask(a.shape[1],h)*op
    x0,y0=max(x,0),max(y,0);x1,y1=min(x+a.shape[1],W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    src=a[y0-y:y1-y,x0-x:x1-x];mm=m[y0-y:y1-y,x0-x:x1-x][...,None];dst=canvas[y0:y1,x0:x1]
    if mode=='screen': out=1-(1-dst)*(1-src)
    elif mode=='multiply': out=dst*src
    elif mode=='lighten': out=np.maximum(dst,src)
    else: out=src
    canvas[y0:y1,x0:x1]=dst*(1-mm)+out*mm
def lin(t0,t1,axis='y',inv=False):
    def f(w,h):
        n=h if axis=='y' else w;t=np.clip((np.arange(n)/n-t0)/(t1-t0),0,1);t=t*t*(3-2*t)
        if inv: t=1-t
        return np.broadcast_to(t[:,None],(h,w)).copy() if axis=='y' else np.broadcast_to(t[None,:],(h,w)).copy()
    return f
def mul(*fs):
    def f(w,h):
        m=np.ones((h,w),np.float32)
        for g in fs: m*=g(w,h)
        return m
    return f
def rad(cx,cy,r0,r1):
    def f(w,h):
        yy,xx=np.mgrid[0:h,0:w];d=np.sqrt(((xx/w-cx)/1)**2+((yy/h-cy)*h/w)**2)
        t=np.clip((r1-d)/(r1-r0),0,1);return t*t*(3-2*t)
    return f
def base(top=(8,12,28),bot=(14,22,48),glow=None):
    t=np.linspace(0,1,H)[:,None,None];c=np.array(top)/255*(1-t)+np.array(bot)/255*t
    c=np.broadcast_to(c,(H,W,3)).copy()
    if glow:
        gy,col,s=glow;yy=np.arange(H)[:,None];g=np.exp(-((yy-gy)/s)**2)[...,None]
        c=c*(1-g)+np.array(col)/255*g
    return c
def tint(a,col,amt):
    return a*(1-amt)+ (a.mean(-1,keepdims=True)*np.array(col)/255*1.6)*amt
def fx(c,name,glitch=(1040,1260)):
    # grade
    c=np.clip(c,0,1);c=0.04+c*0.96
    c[...,2]=np.clip(c[...,2]*1.04+0.02,0,1)
    # bloom
    im=Image.fromarray((c*255).astype(np.uint8));lum=c.mean(-1)
    hi=np.clip((lum-0.55)/0.45,0,1)[...,None]*c
    b=arr(Image.fromarray((hi*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28)))
    c=1-(1-c)*(1-b*0.9)
    # glitch band
    g0,g1=glitch;y=g0
    while y<g1:
        hgt=int(rng.integers(2,10));sh=int(rng.integers(-38,38))
        if rng.random()<0.55: c[y:y+hgt]=np.roll(c[y:y+hgt],sh,axis=1)
        y+=hgt+int(rng.integers(0,8))
    band=Image.fromarray((c[g0:g1]*255).astype(np.uint8)).filter(ImageFilter.BoxBlur(0))
    sm=np.asarray(band.resize((W//14,g1-g0),Image.BILINEAR).resize((W,g1-g0),Image.BILINEAR)).astype(np.float32)/255
    c[g0:g1]=c[g0:g1]*0.75+sm*0.25
    # chromatic aberration
    r=np.roll(c[...,0],-5,axis=1);bch=np.roll(c[...,2],5,axis=1);c=np.stack([r,c[...,1],bch],-1)
    # vignette
    yy,xx=np.mgrid[0:H,0:W];d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    c*=(1-np.clip((d-0.75)/0.7,0,1)*0.55)[...,None]
    c+=rng.normal(0,0.018,(H,W))[...,None]
    Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'{D}/out7/{name}.jpg',quality=94)

# 1 cover: Geto left, Gojo right, Gojo&Geto backs in white light bottom
c=base(glow=(1180,(205,215,240),190))
place(c,L('f_geto'),-250,-60,700,mul(lin(.5,1,'x',True),lin(.55,1,'y',True)),op=.95)
place(c,L('f_gojo'),620,-20,700,mul(lin(0,.5,'x'),lin(.55,1,'y',True)),op=.95)
place(c,L('b_light'),150,700,780,mul(lin(0,.3,'y')),mode='multiply')
fx(c,'s1',(1120,1300))
# 2 group silhouettes + gojo looking up
c=base();place(c,L('b_group'),0,0,1080,lambda w,h:np.ones((h,w)))
place(c,L('f_gojo2'),-260,-40,980,mul(rad(.45,.35,.18,.5),lin(.5,.95,'y',True)),mode='screen',op=.55)
fx(c,'s2',(1050,1230))
# 3 gojo grin top + hill sunset bottom
c=base(glow=(1000,(60,40,70),260))
place(c,L('f_gojo3'),-20,-60,1120,mul(lin(.45,.85,'y',True),rad(.5,.3,.25,.62)),op=.95)
hill=L('b_hill').crop((180,0,1300,941));place(c,hill,-10,470,1100,lin(0,.35,'y'))
fx(c,'s3',(1060,1240))
# 4 geto shadow top + underwater beam bottom
c=base()
place(c,L('f_geto2'),380,-140,860,mul(lin(.5,.9,'y',True),lin(0,.35,'x')),op=.92)
place(c,L('b_under'),-110,660,1300,lin(0,.5,'y'))
fx(c,'s4',(1040,1200))
# 5 yuji hood top + sitting together bottom
c=base()
place(c,L('f_yuji'),-330,-120,960,mul(lin(.48,.88,'y',True),lin(.62,1,'x',True)),op=.95)
place(c,L('b_sit'),-180,600,1440,lin(0,.42,'y'))
fx(c,'s5',(1130,1290))
# 6 moon group + faint gojo
c=base();place(c,L('b_moon'),0,0,1080,lambda w,h:np.ones((h,w)))
place(c,L('f_gojo4'),-300,-60,900,mul(rad(.5,.35,.15,.45),lin(.4,.8,'y',True)),mode='screen',op=.5)
fx(c,'s6',(1080,1250))
