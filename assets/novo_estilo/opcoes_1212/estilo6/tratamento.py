import sys,numpy as np
from PIL import Image,ImageFilter
D=sys.argv[1]
W,H=1080,1350
def fitw(im,w): return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
def cropc(im,cx,cy=0.5):
    # crop to 4:5 cover
    r=W/H
    if im.width/im.height>r:
        h=im.height;w=round(h*r);x=int(min(max(cx*im.width-w/2,0),im.width-w));im=im.crop((x,0,x+w,h))
    else:
        w=im.width;h=round(w/r);y=int(min(max(cy*im.height-h/2,0),im.height-h));im=im.crop((0,y,w,y+h))
    return im.resize((W,H),Image.LANCZOS)
def extend_top(im,pad,dark=0.0):
    im=fitw(im,W);a=np.asarray(im).astype(np.float32)
    row=a[:30].mean(0);row=np.asarray(Image.fromarray(row[None].astype(np.uint8)).resize((W,1)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32)[0]
    mean=row.mean(0)
    t=np.linspace(0,1,pad+150)[:,None,None]
    fill=(mean*(1-dark))*(1-t)+row[None]*t
    top=Image.fromarray(np.clip(fill,0,255).astype(np.uint8))
    c=Image.new('RGB',(W,H));c.paste(top,(0,0))
    g=np.ones((im.height,W),np.uint8)*255;g[:150]=(np.linspace(0,1,150)**1.5*255)[:,None].astype(np.uint8)
    c.paste(im,(0,pad),Image.fromarray(g));return c
def duo(im):
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255
    L=0.3*a[...,0]+0.59*a[...,1]+0.11*a[...,2]
    L=np.clip((L-0.04)/0.9,0,1)**0.95
    st=np.array([0,.35,.7,1.0]);cols=np.array([[20,30,44],[62,84,102],[136,158,172],[192,207,214]],np.float32)
    out=np.stack([np.interp(L,st,cols[:,c]) for c in range(3)],-1)
    return out,L
def halftone(L,cell=13,ss=2):
    h,w=L.shape;Ls=np.asarray(Image.fromarray((L*255).astype(np.uint8)).resize((w*ss,h*ss),Image.BILINEAR)).astype(np.float32)/255
    Lb=np.asarray(Image.fromarray((Ls*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(cell/2))).astype(np.float32)/255
    yy,xx=np.mgrid[0:h*ss,0:w*ss]
    # 45 degree grid
    u=(xx+yy)/np.sqrt(2);v=(xx-yy)/np.sqrt(2)
    du=(u%cell)-cell/2;dv=(v%cell)-cell/2;dist=np.sqrt(du**2+dv**2)
    r=(cell*0.62)*np.sqrt(np.clip(1-Lb,0,1))
    m=np.clip(r-dist+0.8,0,1.6)/1.6
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(np.float32)/255
    return m
def finish(im,name):
    out,L=duo(im);m=halftone(L)
    out=out*(1-0.40*m[...,None])+ (1-m[...,None])*6
    rng=np.random.default_rng(1);out+=rng.normal(0,5,out.shape[:2])[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'{D}/out6/{name}.jpg',quality=94)
o=lambda k:Image.open(f'{D}/up/{k}.png').convert('RGB')
finish(extend_top(o('a1').crop((90,0,o('a1').width-90,o('a1').height)),300),'s1')
finish(cropc(o('a2'),0.51),'s2')
finish(extend_top(o('a3b'),380),'s3')
finish(extend_top(o('a4'),250),'s4')
finish(cropc(o('a5'),0.5),'s5')
finish(cropc(o('a6'),0.52),'s6')
