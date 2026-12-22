from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy import ndimage as ni
S='/tmp/claude-0/s/348437301764/scratchpad/nat2/'
def lim(n,lo=120,k=2,minA=4000,box=None):
    im=Image.open(S+'cut/'+n+'.png').convert('RGBA');a=np.asarray(im).copy();al=a[...,3].astype(float)
    m=al>lo
    if box: b=np.zeros_like(m);x0,y0,x1,y1=[int(v*s) for v,s in zip(box,(im.width,im.height)*2)];b[y0:y1,x0:x1]=1;m&=b
    lb,q=ni.label(m);sz=ni.sum(m,lb,range(1,q+1));keep=np.isin(lb,[i+1 for i in np.argsort(-sz)[:k] if sz[i]>minA*.1]);keep=ni.binary_fill_holes(keep) if n in('luffy','iruka') else keep
    s=ni.gaussian_filter(ni.binary_erosion(keep,iterations=1).astype(float),1.0)
    a[...,3]=(np.clip(s*1.5-.25,0,1)*255).astype('uint8');Image.fromarray(a).save(S+'cut/z_'+n+'.png')
lim('luffy9',lo=88,k=3,box=(.05,0,1,.95));lim('p4',k=4);lim('tanjiro',k=5);lim('iruka',k=2);lim('teuchi',k=1)

im=Image.open(S+'cut/z_luffy9.png');a=np.asarray(im).copy();r,g,b=[a[...,i].astype(int) for i in range(3)]
v=(g>r-6)&(g>b+25)&(g>90);v=ni.binary_dilation(v,iterations=2);v[:, :1000]=0;a[...,3]=np.where(v,0,a[...,3]);Image.fromarray(a).save(S+'cut/z_luffy9.png')
def mexe(n,fn):
    im=Image.open(S+'cut/z_'+n+'.png');a=np.asarray(im).copy();r,g,b=[a[...,i].astype(int) for i in range(3)];Y,X=np.mgrid[:a.shape[0],:a.shape[1]]
    k=fn(r,g,b,X,Y,(r+g+b)/3);k=ni.gaussian_filter(k.astype(float),.7);a[...,3]=(a[...,3]*(1-np.clip(k*1.4,0,1))).astype('uint8');Image.fromarray(a).save(S+'cut/z_'+n+'.png')
mexe('luffy9',lambda r,g,b,X,Y,l:((X>470)&(X<660)&(Y<58)&(r>70)&(r>b+25))|((X>655)&(X<800)&(Y<136-(X-655)*.30)))
mexe('p4',lambda r,g,b,X,Y,l:ni.binary_opening((r>95)&(r>b+45)&(b<105)&(g>60)&(Y<235)&(X<600)&~((r>g+75))&((X>440)|(Y<135)),iterations=1))
mexe('tanjiro',lambda r,g,b,X,Y,l:((X>400)&(X<450)&(Y>150)&(Y<224)&(l<170))|((X>925)&(X<990)&(Y>195)&(Y<262)&(l<205)&(r-b<22)))
