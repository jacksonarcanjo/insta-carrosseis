import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import binary_dilation,label,gaussian_filter
SS=2
def poly(size,pts,blur=.8):
    m=Image.new('L',(size[0]*4,size[1]*4),0);ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in pts],fill=255);return m.resize(size,Image.LANCZOS)
def big(a):
    l,n=label(a>40)
    if n<2:return a
    c=np.bincount(l.ravel());c[0]=0;return np.where(l==c.argmax(),a,0)
def gam(m,y,sat=1,tint=(1,1,1)):
    a=(np.asarray(m.convert('RGB'))/255.)**y;g=a.mean(-1,keepdims=True);a=np.clip((g+(a-g)*sat)*np.array(tint),0,1);return Image.fromarray((a*255).astype('uint8'))
def sai(k,rgb,a):
    a=np.asarray(a).astype(float);a=np.clip((a-70)*255/130,0,255).astype('uint8');o=rgb.convert('RGB').copy();o.putalpha(Image.fromarray(a));b=o.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox();o=o.crop(b);o.save(f'cut/{k}.png');print(k,o.size)
def simples(k,up=None):
    a=big(np.asarray(Image.open(f'cut/{k}_m.png').convert('L')));m=Image.open(up or f'o/{k}.img').convert('RGB');sai(k,m,Image.fromarray(a).resize(m.size,Image.LANCZOS))
simples('ka-5','up/ka-5.png');simples('la-2','up/la-2.png');simples('ta-14','up/ta-14.png');simples('tb-14');simples('ib-7')
# Frieren: tira a pedra da direita
a=np.asarray(Image.open('cut/fa-4_m.png').convert('L')).copy();h,w=a.shape;print('fa',w,h)
m=Image.open('up/fa-4.png').convert('RGB');sai('fa-4',m,Image.fromarray(big(a)).resize(m.size,Image.LANCZOS))
# Naruto chorando
m=Image.open('o/nb-14.img').convert('RGB');W,H=m.size;T=190;c=gam(m,.62,1.12)
hair=tuple(int(v) for v in np.asarray(c)[40:90,400:600].reshape(-1,3).mean(0));C=Image.new('RGB',(W,H+T),hair);C.paste(c,(0,T))
A=np.asarray(Image.open('cut/nb-14a_m.png').convert('L')).copy();sh=np.asarray(poly((W,H),[(330,745),(325,830),(312,935),(200,985),(100,1020),(0,1050),(0,1055),(981,1055),(981,1016),(880,982),(765,938),(768,880),(758,745)]));A=np.maximum(A,sh);A[:14]=0
hp=[(270,75),(235,2),(196,-78),(300,-42),(345,-40),(372,-150),(452,-68),(505,-82),(560,-185),(618,-78),(680,-62),(765,-138),(772,-40),(768,14),(905,6),(912,9),(845,108),(840,140),(300,140)]
M=Image.new('L',(W,H+T),0);M.paste(Image.fromarray(A),(0,T));M=Image.fromarray(np.maximum(np.asarray(M),np.asarray(poly((W,H+T),[(x,y+T) for x,y in hp]))))
Z=C.resize((W*2,(H+T)*2),Image.LANCZOS);d=ImageDraw.Draw(Z);ol=[(270,75)]+hp[1:15];d.line([(x*2,(y+T)*2) for x,y in hp[:14]],fill=(74,48,22),width=8,joint='curve')
for p in ([(420,-60),(452,-10),(470,60)],[(620,-70),(612,-10),(600,50)],[(345,-36),(372,30)]):d.line([(x*2,(y+T)*2) for x,y in p],fill=(110,76,36),width=6,joint='curve')
sai('nb-14',Z.resize(C.size,Image.LANCZOS),M)
# Kaneki branco com corpo escuro
m=gam(Image.open('o/kb-15.img').convert('RGB'),.72);W,H=m.size;T=14;C=Image.new('RGB',(W,H+T+260),(17,15,20));C.paste(m,(0,T))
A=np.asarray(Image.open('cut/kb-15a_m.png').convert('L')).copy();A[:3]=0
cap=[(300,18),(330,3),(362,-5),(395,-8),(430,-3),(462,8),(490,24)];d=ImageDraw.Draw(C);d.polygon([(x,y+T) for x,y in cap],fill=(226,226,228))
bp=[(300,486),(262,540),(205,575),(110,612),(30,668),(-20,760),(-60,H+T+260),(W+60,H+T+260),(W+20,760),(706,668),(628,612),(535,575),(492,540),(468,486)]
B=np.asarray(poly((W,H+T+260),[(x,y+T) for x,y in bp]));F=Image.new('L',B.shape[::-1],0);F.paste(Image.fromarray(A),(0,T));F=np.asarray(F);cp=np.asarray(poly(B.shape[::-1],[(x,y+T) for x,y in cap]))
q=np.asarray(C).astype(float);yy=np.arange(B.shape[0])[:,None];body=np.array([22,18,26.])+np.clip(1-abs(yy-640)/220,0,1)[...,None]*np.array([14,8,12.]);kf=np.clip(np.maximum(F,cp)/255.,0,1)[...,None];q=q*kf+body*(1-kf)
sai('kb-15',Image.fromarray(q.astype('uint8')),Image.fromarray(np.maximum(np.maximum(F,cp),B)))
# Itadori rindo: tira a pessoa atras
m=Image.open('o/ia-3.img').convert('RGB');W,H=m.size;A=np.asarray(Image.open('cut/ia-3_m.png').convert('L')).copy()
ex=np.asarray(poly((W,H),[(0,0),(640,0),(640,60),(600,120),(560,130),(330,130),(296,150),(262,196),(238,235),(222,262),(187,395),(207,440),(140,560),(52,690),(92,830),(150,1025),(0,1025)]))>128
q=np.asarray(m).astype(int);pink=(q[...,0]>150)&(q[...,0]-q[...,1]>14)&(np.arange(H)[:,None]<215)&(np.arange(W)[None,:]>285);pink=binary_dilation(pink,iterations=3)
A=np.where(ex&~pink,0,A);A=np.maximum(A,(pink&(np.arange(H)[:,None]<140))*255).astype('uint8');sai('ia-3',m,Image.fromarray(big(A)).filter(ImageFilter.GaussianBlur(.8)))
# Luffy exausto
m=gam(Image.open('o/lb-5.img').convert('RGB'),.66,1.25);W,H=m.size;T,Rr=150,60;hc=tuple(int(v) for v in np.asarray(m)[20:80,420:600].reshape(-1,3).mean(0));C=Image.new('RGB',(W+Rr,H+T),hc);C.paste(m,(0,T));d=ImageDraw.Draw(C)
for x,y,r in((344,111,13),(273,173,8),(774,250,14),(811,208,8)):d.ellipse([x-r,y+T-r,x+r,y+T+r],fill=hc)
P=[(0,716),(0,318),(38,255),(82,206),(130,176),(172,152),(178,142),(205,133),(225,118),(240,98),(255,65),(268,35),(285,12),(298,-6),(318,-50),(352,-66),(392,-122),(428,-92),(492,-142),(538,-108),(612,-140),(652,-100),(728,-116),(758,-68),(838,-70),(832,-34),(880,-8),(908,29),(822,3),(850,30),(880,75),(900,100),(925,122),(952,138),(990,147),(952,148),(896,139),(905,165),(928,210),(966,274),(945,266),(915,246),(890,220),(897,250),(915,290),(935,342),(905,315),(880,292),(865,279),(867,330),(875,375),(895,410),(920,434),(912,436),(920,465),(932,505),(938,560),(940,640),(936,716)]
sai('lb-5',C,poly(C.size,[(x,y+T) for x,y in P]))
