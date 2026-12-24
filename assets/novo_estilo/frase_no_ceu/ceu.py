# estende o céu para cima: espelha a faixa do topo, estica e desfoca aos poucos
import numpy as np
from PIL import Image,ImageFilter
def quadro(src,box,out,faixa=200,sharp=60):
    m=Image.open(src).convert('RGB').crop(box);s=1080/m.width;m=m.resize((1080,round(m.height*s)),3)
    if s>1.05:m=m.filter(ImageFilter.UnsharpMask(1.6,sharp,2))
    d=1350-m.height
    if d>0:
        t=m.crop((0,0,1080,min(faixa,m.height))).transpose(1).resize((1080,d+40),3)
        b=t.filter(ImageFilter.GaussianBlur(14));g=np.linspace(1,0,d+40)[:,None,None]**.8
        a=np.asarray(t,float)*(1-g)+np.asarray(b,float)*g
        n=Image.new('RGB',(1080,1350));n.paste(Image.fromarray(a.astype('uint8')),(0,0))
        mk=Image.fromarray(np.repeat(np.concatenate([np.linspace(0,255,40),np.full(m.height-40,255)])[:,None],1080,1).astype('uint8'))
        n.paste(m,(0,d),mk) if False else n.paste(m,(0,d))
        m=n
    else:m=m.crop((0,0,1080,1350)) if d==0 else m.crop((0,-d,1080,1350-d))
    m.save(out);print(out,round(s,2),d)
if __name__=='__main__':
    import os;os.makedirs('c5',exist_ok=True)
    quadro('o/e3-7.img',(140,6,1080,811),'c5/1.png',165)
    w=Image.open('o/i3-7.img');print('i3-7',w.size);W,H=w.size;h=int(W*1.25);quadro('o/i3-7.img',(0,H-h,W,H),'c5/2.png')
    w=Image.open('up/e2-3.png');W,H=w.size;quadro('up/e2-3.png',(int(W*.145),0,int(W*.145)+int((H-20)*.8),H-20),'c5/3.png')
    w=Image.open('o/i2-11.img');print('i2-11',w.size);W,H=w.size;h=int(W*1.25);quadro('o/i2-11.img',(0,H-h-40,W,H-40),'c5/4.png')
    quadro('o/g3-7.img',(60,8,1380,1440),'c5/5.png',58)
    quadro('o/e1-3.img',(110,6,1130,939),'c5/6.png',140)
    # 5: mais névoa em cima, sem o mato espelhado
    m=Image.open('o/g3-7.img').convert('RGB').crop((40,8,1400,1440));s=1080/1360;m=m.resize((1080,round(1432*s)),3);d=1350-m.height+30
    a=np.asarray(m.crop((0,0,1080,m.height)),float);topo=np.asarray(m.crop((0,110,560,370)).transpose(1).resize((1080,d+120),3).filter(ImageFilter.GaussianBlur(9)),float)
    n=np.zeros((m.height+d,1080,3));n[d:]=a;g=np.clip((np.arange(d+110)-(d-10))/120,0,1)[:,None,None];n[:d+110]=topo[:d+110]*(1-g)+n[:d+110]*g
    Y,X=np.mgrid[0:d+110,0:1080];cab=np.exp(-(((X-(1130-40)*s)/95)**2))*np.clip((Y-d-10)/25,0,1);cab=cab[...,None];n[:d+110]=n[:d+110]*(1-cab)+np.vstack([topo[:d],a[:110]])*cab
    Image.fromarray(n[:1350].clip(0,255).astype('uint8')).save('c5/5.png')
