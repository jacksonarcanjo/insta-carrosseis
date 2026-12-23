import numpy as np,os
from PIL import Image
import scipy.ndimage as ni
S='/tmp/claude-0/s/348437301764/scratchpad/n4/'
def L(n):
    return np.asarray(Image.open(S+n)).copy()
def sv(a,n):
    im=Image.fromarray(a.astype('uint8'),'RGBA');im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());im.save(S+'cut/z_'+n+'.png');print(n,im.size)
def borda(rgb,cor,tol,semente='all'):
    d=np.abs(rgb.astype(int)-np.array(cor)).max(-1)<tol;l,k=ni.label(d);b=set(l[0])|set(l[:,0])|set(l[:,-1])|(set(l[-1]) if semente=='all' else set());b.discard(0);return np.isin(l,list(b))
def soft(m,s=.8): return np.clip(ni.gaussian_filter(m.astype(float),s)*2-1+.45,0,1)*255
def maior(m,k=1):
    l,n=ni.label(m);sz=ni.sum(m,l,range(1,n+1));return np.isin(l,1+np.argsort(sz)[::-1][:k])
# itachi: fundo branco
a=L('up/e1_2.png')[...,:3];m=~borda(a,(255,255,255),14,'top');m=maior(ni.binary_erosion(m,iterations=5));sv(np.dstack([a,soft(m)]),'itachi')
# jiraiya: fundo laranja chapado dentro de moldura branca
a=L('src/e2_12.png')[...,:3];c=L('cut/e2_12.png')[...,3];print('fundo',a[90,150],a[200,1100],a.shape)
bg=np.abs(a.astype(int)-a[200,200]).max(-1)<16;br=np.abs(a.astype(int)-255).max(-1)<6
l,k=ni.label(bg);sz=ni.sum(bg,l,range(1,k+1));m=~np.isin(l,1+np.where(sz>600)[0]);yy,xx=np.where(bg);m[:yy.min()+3]=0;m[yy.max()-2:]=0;m[:,:xx.min()+3]=0;m[:,xx.max()-2:]=0
sv(np.dstack([a,soft(maior(ni.binary_erosion(m,iterations=3)))]),'jiraiya')
def lim(n,o,lo=128,k=1,box=None):
    a=L('cut/'+n+'.png');m=a[...,3]>lo
    if box: h,w=m.shape;t=np.zeros_like(m);t[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)]=1;m&=t
    m=maior(m,k);q=ni.binary_dilation(m,iterations=2);a[...,3]=np.where(q,np.clip((a[...,3].astype(int)-lo*.5)/(255-lo*.5)*255,0,255),0);sv(a,o)
lim('d4_7','loid');lim('f1_6','gojomeg');lim('e4_0','time7');lim('f3_12','shanks');lim('e3_13','asl',k=3)
lim('c1_1','luffy');lim('c1_15','gojo');lim('c3_1','tanjiro',150);lim('c1_9','yuji',k=1,box=(.55,0,1,1));lim('c2_14','t7',205,k=3)
a=L('cut/z_jiraiya.png');w=(a[...,:3].min(-1)>238);h,W=w.shape;m=a[...,3]>40
m[:, :50]&=~w[:, :50];m[h-70:]&=~w[h-70:];l,k=ni.label(ni.binary_opening(m,iterations=2));z=ni.sum(m,l,range(1,k+1));q=ni.binary_dilation(l==1+z.argmax(),iterations=3)&m;a[...,3]=np.where(q,a[...,3],0);sv(a,'jiraiya')
a=L('cut/z_shanks.png');h,W=a.shape[:2];Y,X=np.mgrid[:h,:W];l=a[...,:3].astype(int).mean(-1);k=(Y>h*.735)&(Y<h*.80)&(X>W*.66)&(l>95);k=ni.binary_dilation(k&(a[...,3]>0),iterations=2)&(X>W*.66)&(Y>h*.73)&(Y<h*.80);m=ni.binary_opening((a[...,3]>60)&~k,iterations=6);m=ni.binary_closing(m,iterations=5);sk=(X<W*.79)&(Y>h*.70);a[...,3]=np.where((Y>h*.71)&(Y<h*.82)&(X>W*.66)&~sk,np.minimum(a[...,3],soft(m,1.2)),a[...,3]);sv(a,'shanks')

a=L('src/g2_0.png')[...,:3];m=~borda(a,(255,255,255),12);m=ni.binary_erosion(m,iterations=2);l,k=ni.label(m);z=ni.sum(m,l,range(1,k+1));m=np.isin(l,1+np.where(z>8000)[0]);sv(np.dstack([a,soft(m)]),'jjk')
a=L('src/g3_5.png')[...,:3];h,W=a.shape[:2];a=a[:,int(W*.655):];m=~borda(a,(255,255,255),12);m=maior(ni.binary_erosion(m,iterations=2));sv(np.dstack([a,soft(m)]),'naruto')
def tira(n,h,x,sx,sy,raio,tol=26,y=0):
    a=L('cut/z_'+n+'.png');e=a.shape[0]/h;w=a.shape[1]/e;px=int((sx-(x-w/2))*e);py=int((sy-(1350-h+y))*e);R=int(raio*e)
    c=a[max(0,py-6):py+7,max(0,px-6):px+7];c=c[c[...,3]>100][:,:3];
    if not len(c):print(n,'vazio');return
    c=np.median(c,0);m=(np.abs(a[...,:3].astype(int)-c).max(-1)<tol)&(a[...,3]>30);Y,X=np.mgrid[:a.shape[0],:a.shape[1]];m&=(abs(Y-py)<R)&(abs(X-px)<R)
    l,k=ni.label(m);q=l[max(0,py-6):py+7,max(0,px-6):px+7];q=q[q>0];
    if not len(q):print(n,'nada');return
    m=ni.binary_dilation(l==np.bincount(q).argmax(),iterations=3);print(n,c,m.sum());a[...,3]=np.where(m,0,a[...,3]);sv(a,n)
tira('shanks',870,560,745,1162,45,60,14);tira('itachi',1010,540,703,935,40);tira('loid',975,560,193,1012,40,30)
