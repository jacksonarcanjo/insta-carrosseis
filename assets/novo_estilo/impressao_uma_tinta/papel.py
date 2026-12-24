import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
W,H=1080,1350
def papel(seed,base=(231,224,212)):
    r=np.random.default_rng(seed);Y,X=np.mgrid[0:H,0:W].astype(float);z=np.zeros((H,W))
    # vincos: planos dobrados com aresta marcada
    for i in range(26):
        a=r.uniform(0,np.pi);cx,cy=r.uniform(0,W),r.uniform(0,H);d=(X-cx)*np.cos(a)+(Y-cy)*np.sin(a)+7*nd.gaussian_filter1d(r.standard_normal(H),40)[:,None]*6
        t=-(X-cx)*np.sin(a)+(Y-cy)*np.cos(a);L=r.uniform(130,520);w=np.exp(-(t/L)**4)
        z+=w*r.uniform(.4,1.)*(np.exp(-abs(d)/3.0)*np.sign(d)*.9+np.exp(-abs(d)/60)*np.sign(d)*.38)*r.choice([-1,1])
    z+=.55*sum(nd.gaussian_filter(r.standard_normal((H,W)),s)*s*k for s,k in((3,.28),(14,.30),(45,.32)))
    f=nd.gaussian_filter(r.standard_normal((H,W)),.7);f/=f.std()
    p=np.array(base,float)[None,None]*(1+.062*np.clip(z,-1.7,1.7)+.014*f)[...,None]
    return p.clip(0,255),z,f
def imprime(cinza,tinta,out,seed=1):
    k=1-np.asarray(Image.open(cinza).convert('L').resize((W,H),3),float)/255
    p,z,f=papel(seed);r=np.random.default_rng(seed+50)
    n=nd.gaussian_filter(r.standard_normal((H,W)),1.1);n/=n.std();g=nd.gaussian_filter(r.standard_normal((H,W)),60);g/=g.std()
    gasto=np.clip(1-.10*np.clip(n-1.0,0,2)-.05*np.clip(g,-1,1.5)-.30*np.clip(abs(z)-1.15,0,1),.35,1)
    # tinta falha exatamente nos vincos mais fortes
    k=(nd.gaussian_filter(k,.45)*gasto*.96)[...,None]
    t=np.array([int(tinta[i:i+2],16) for i in(0,2,4)],float)*(1+.05*np.clip(z,-1.5,1.5)+.02*f)[...,None]
    Image.fromarray((p*(1-k)+t*k).clip(0,255).astype('uint8')).save(out,quality=95)
def reticula(src,box,wh,out,cel=6.2,gam=1.,ang=45,cont=1.25,flip=False):
    m=Image.open(src).convert('L').crop(box)
    if flip:m=m.transpose(0)
    w,h=wh[0]*2,wh[1]*2;m=m.resize((w,h),3);a=np.asarray(m,float)/255;lo,hi=np.percentile(a,1.5),np.percentile(a,98.5);a=((a-lo)/(hi-lo)).clip(0,1)**gam
    a=((a-.5)*cont+.5).clip(0,1);Y,X=np.mgrid[0:h,0:w];c=cel*2;t=np.radians(ang);u=(X*np.cos(t)+Y*np.sin(t))*np.pi/c;v=(-X*np.sin(t)+Y*np.cos(t))*np.pi/c
    s=(np.cos(u)*np.cos(v)+1)/2 # 0..1
    b=np.clip((a-(.06+.88*s))*7+.5,0,1);b=np.where(a<.10,b*.2,b)
    Image.fromarray((b*255).astype('uint8')).save(out)
if __name__=='__main__':
    import os;os.makedirs('c10',exist_ok=True)
    J=[(('o/c1-5.img',(60,330,1200,790)),('o/c6-3.img',(150,360,850,840)),{}),
       (('o/c2-7.img',(0,40,736,337)),('o/c2-8.img',(60,100,620,484)),{}),
       (('o/c3-14.img',(0,130,888,489)),('o/h6-14.img',(150,60,1050,675)),{}),
       (('o/c4-13.img',(0,200,1900,968)),('o/c4-14.img',(260,330,1060,877)),{}),
       (('o/c5-0.img',(0,60,1580,700)),('o/c5-12.img',None),{}),
       (('o/c3-8.img',(0,42,800,365)),('o/c6-10.img',None),{})]
    for i,(A,B,o) in enumerate(J):
        reticula(A[0],A[1],(1020,412),f'c10/a{i+1}.png')
        bb=B[1]
        if bb is None:
            q=Image.open(B[0]);w=min(q.width,int(q.height*1.463));bb=((q.width-w)//2,0,(q.width+w)//2,int(w/1.463))
        reticula(B[0],bb,(420,287),f'c10/b{i+1}.png',cel=4.6)
