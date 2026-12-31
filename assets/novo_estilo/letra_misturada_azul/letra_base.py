# nº 10: papel xerocado + quadros de mangá em uma tinta azul só + figura em traço na frente
import sys,os,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf
W,H=1080,1350
PAP=np.array([.945,.945,.95]);AZ=np.array([.235,.305,.63])
def cinza(k,cx=None):
    p=f'up/{k}.png' if os.path.exists(f'up/{k}.png') else f'o/{k}.img'
    m=Image.open(p).convert('L')
    if cx: w,h=m.size;m=m.crop((int(cx[0]*w),int(cx[1]*h),int(cx[2]*w),int(cx[3]*h)))
    return m
def nivel(a,lo=.12,hi=.86): return np.clip((a-lo)/(hi-lo),0,1)
def monta(p,i):
    rng=np.random.default_rng(40+i);yy,xx=np.mgrid[0:H,0:W]
    # papel: grão, manchas claras de xerox e vincos
    pa=np.ones((H,W))+gf(rng.normal(0,1,(H,W)),.8)*.030+gf(rng.normal(0,1,(H,W)),40)*.9*.35
    for _ in range(5):
        a=rng.uniform(0,np.pi);d=(xx-rng.uniform(100,980))*np.cos(a)+(yy-rng.uniform(100,1250))*np.sin(a)+gf(rng.normal(0,1,(H,W)),30)*60
        pa+=np.exp(-(d/2.2)**2)*.022-np.exp(-((d-4)/5)**2)*.028
    pa-=(gf(rng.random((H,W)),.7)>.80)*.05
    papel=PAP*pa[...,None]
    tinta=np.zeros((H,W))                                    # 1 = azul cheio
    for q in p['q']:
        m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
        for r in q['r']: d.rectangle(r,fill=255)
        m=gf(np.asarray(m)/255.,17)+gf(rng.normal(0,1,(H,W)),1.4)*.10;m=np.clip((m-.5)*5+.5,0,1)
        x0,y0,x1,y1=q['cx'];g=cinza(q['k'],q.get('c'));z=max((x1-x0)/g.width,(y1-y0)/g.height);g=g.resize((round(g.width*z)+1,round(g.height*z)+1),1 if z<1 else 3)
        ox=round((g.width-(x1-x0))*q.get('ax',.5));oy=round((g.height-(y1-y0))*q.get('ay',.5));a=np.ones((H,W))*q.get('fora',1);G_=np.asarray(g,float)[:,::-1] if q.get('v') else np.asarray(g,float);a[y0:y1,x0:x1]=G_[oy:oy+y1-y0,ox:ox+x1-x0]/255
        t=nivel(a,*q.get('n',(.12,.86)));v=(t if q['m']=='neg' else 1-t)
        if q['m']=='neg': v=.10+.86*v
        else: v=.04+.94*v
        tinta=tinta*(1-m)+v*m
    fig=p.get('f')
    for f in fig or []:
        c=Image.open(f"cut/{f['k']}.png").convert('RGBA');al=np.asarray(c)[...,3];g=c.convert('RGB').convert('L')
        if f.get('c'):
            a_=al.copy();h_,w_=al.shape;q=f['c'];mk=np.zeros_like(al);mk[int(q[1]*h_):int(q[3]*h_),int(q[0]*w_):int(q[2]*w_)]=1;al=a_*mk
        ys=np.where((al>90).sum(1)>2)[0];xs=np.where((al>90).sum(0)>2)[0];h_,w_=al.shape;b=(xs[0]/w_,ys[0]/h_,(xs[-1]+1)/w_,(ys[-1]+1)/h_)
        al=Image.fromarray(al).crop((xs[0],ys[0],xs[-1]+1,ys[-1]+1));g=g.crop((int(b[0]*g.width),int(b[1]*g.height),int(b[2]*g.width),int(b[3]*g.height)))
        hh=f['h'];ww=round(al.width*hh/al.height);al=np.asarray(al.resize((ww,hh),3),float)/255;g=np.asarray(g.resize((ww,hh),1 if g.height>hh else 3),float)/255
        if f.get('v'): al=al[:,::-1];g=g[:,::-1]
        al=np.clip((gf(al,.8)-.45)/.3,0,1);X,Y=f['x']-ww//2,f['y'];x1,x2=max(0,X),min(W,X+ww);y1,y2=max(0,Y),min(H,Y+hh);s=np.s_[y1:y2,x1:x2];s2=np.s_[y1-Y:y2-Y,x1-X:x2-X]
        v=(1-nivel(g,*f.get('n',(.18,.80))))*.95
        AL=np.zeros((H,W));AL[s]=al[s2];V=np.zeros((H,W));V[s]=v[s2]
        halo=np.clip(gf(AL,3.2)*4,0,1);tinta=tinta*(1-halo)                 # respiro de papel em volta do traço
        tinta=tinta*(1-AL)+V*AL
    # textura de impressão: linhas finas, falhas e retícula leve
    lin=.93+.07*np.sin(yy*2*np.pi/3.2+gf(rng.normal(0,1,(H,W)),6)*3)
    fa=np.clip(1-np.clip(gf(rng.normal(0,1,(H,W)),1.0)*2.6-.55,0,1)*.55,0,1)*np.clip(1-np.clip(gf(rng.normal(0,1,(H,W)),70)*70-.35,0,1)*.30,.6,1)
    T=tinta*lin*fa
    im=papel*(1-T[...,None])+AZ*pa[...,None]*T[...,None]
    np.save(f'k3/{i}.npy',im.astype('float32'));Image.fromarray((im.clip(0,1)*255).astype('uint8')).save(f'k3/{i}.png')
from letra_dados import P
if __name__=='__main__':
    os.makedirs('k3',exist_ok=True)
    for i in map(int,sys.argv[1].split(',')): monta(P[i-1],i)
