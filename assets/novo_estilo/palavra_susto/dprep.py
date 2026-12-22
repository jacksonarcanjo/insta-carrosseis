# recortes do estilo 11: máscara + traços de "susto" subindo do cabelo
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,os
S='/tmp/claude-0/s/348437301764/scratchpad/d4/'
U=[(0,1080),(0,690),(25,640),(55,500),(90,400),(160,280),(257,182),(235,150),(240,115),(270,92),(310,87),(340,102),(348,122),(420,95),(520,78),(600,84),(700,110),(810,160),(900,215),(962,263),(1000,244),(1040,262),(1063,310),(1060,360),(1030,386),(1052,470),(1057,580),(1040,690),(1000,800),(960,895),(918,975),(935,1080)]
def spl(P,n=12):
    P=np.array(P,float);o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)))
    return o
# k: (largura final, faixa x dos traços em fração)
C={'d1':(1250,(.47,.80)),'d2':(1080,(.25,.95)),'d3':(1240,(.34,.74)),'d8':(1300,(.3,.75)),'d5':(1330,(.2,.82)),'d6':(1180,(.2,.9))}
rng=np.random.default_rng(7)
for k,(W,fx) in C.items():
    src=Image.open(S+'src/'+k+'.png');m=Image.open(S+'cut/'+k+'.png').split()[3]
    if k=='d2':
        m=Image.new('L',(src.width*2,src.height*2),0);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in spl(U)],fill=255)
    up=S+'up/'+k+'.png'
    rgb=Image.open(up).convert('RGB') if os.path.exists(up) else src
    H=round(src.height*W/src.width);rgb=rgb.resize((W,H),Image.LANCZOS)
    m=m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:max(0,min(255,int((v-150)*3.2))))
    PAD=130;o=Image.new('RGBA',(W,H+PAD),(0,0,0,0));rgb.putalpha(m);
    a=np.asarray(rgb);al=a[...,3]>128;tr=Image.new('RGBA',o.size,(0,0,0,0));d=ImageDraw.Draw(tr)
    for x in sorted(rng.choice(np.arange(int(fx[0]*W),int(fx[1]*W)),int((fx[1]-fx[0])*W/11),replace=False)):
        ys=np.flatnonzero(al[:,x])
        if len(ys)==0: continue
        y=ys[0]+PAD;L=int(rng.gamma(2.2,16)+8);L=min(L,115)
        c=(22,14,20,255) if rng.random()<.62 else tuple(int(v*.8) for v in a[min(ys[0]+14,H-1),x,:3])+(255,)
        w=int(rng.integers(2,5));d.line([(x,y-L),(x,y+int(rng.integers(10,46)))],fill=c,width=w)
    o.paste(rgb,(0,PAD),rgb);o=Image.alpha_composite(o,tr);o.save(S+'cut/z'+k+'.png');print(k,o.size,os.path.exists(up))
