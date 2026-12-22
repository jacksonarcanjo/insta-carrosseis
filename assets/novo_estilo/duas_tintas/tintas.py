# separa cada personagem numa tinta (vermelho/azul) e gera máscara de papel pra texto passar atrás
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,os,sys
S='/tmp/claude-0/s/348437301764/scratchpad/d4/'
R=(222,38,36);B=(30,72,176)
def left(line): # polígono à esquerda da linha
    return [(0,0)]+[(line[0][0],0)]+line+[(line[-1][0],1),(0,1)]
P={'b1':left([(.53,.1),(.53,.9)]),
'b2':left([(.49,.45),(.49,.8),(.475,.82),(.475,.93)]),
'b3':left([(.60,0),(.62,.12),(.612,.2),(.595,.3),(.592,.36),(.56,.42),(.55,.5),(.54,.7),(.45,.85)]),
'b4':left([(.55,0),(.55,1)]),
'b5':left([(.51,.1),(.53,.22),(.545,.3),(.54,.4),(.50,.5),(.49,.8),(.53,.84)]),
'b6':[(.57,.262),(.62,.27),(.665,.30),(.69,.34),(.69,.375),(.678,.41),(.668,.45),(.665,.466),(.62,.472),(.575,.471),(.545,.462),(.535,.468),(.57,.488),(.605,.519),(.65,.525),(.685,.557),(.70,.568),(.735,.570),(.735,.548),(.775,.57),(.775,.635),(.73,.657),(.68,.656),(.56,.668),(.555,.69),(.515,.785),(.485,.85),(.44,.885),(.385,.865),(.40,1),(.18,1),(.18,.8),(.215,.765),(.25,.70),(.22,.70),(.225,.65),(.29,.58),(.355,.548),(.42,.45),(.442,.41),(.445,.35),(.48,.29),(.52,.266)]}
W={'b1':1700,'b2':1870,'b3':2090,'b4':1660,'b5':2250,'b6':2020}
for k in P:
    f=S+'up/'+k+'.png' if k not in('b2','b3') else ''
    if not os.path.exists(f): f=S+'src/'+k+'.png'
    im=Image.open(f).convert('L');im=im.resize((W[k],round(im.height*W[k]/im.width)),Image.LANCZOS)
    w,h=im.size;d=ImageDraw.Draw(im)
    if k=='b2': d.rectangle((0,0,w,int(h*.474)),fill=255)
    if k=='b6': d.rectangle((int(.39*w),int(.40*h),int(.415*w),int(.43*h)),fill=255)
    a=np.asarray(im).astype(float);ink=np.clip((232-a)/(232-70),0,1)
    # papel vs figura: preenche o fundo a partir das bordas
    t=Image.fromarray(((ink>.35)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    t=ImageDraw.Draw(t) and t
    pad=Image.new('L',(w+2,h+2),0);pad.paste(t,(1,1))
    # fecha a base (figura cortada embaixo) pra não vazar
    dd=ImageDraw.Draw(pad);
    if k in('b3','b6'): dd.line([(w*.1,h),(w*.98,h)],fill=255,width=3)
    ImageDraw.floodfill(pad,(0,0),128)
    m=np.asarray(pad)[1:-1,1:-1]!=128
    pm=Image.new('L',(w,h),0);ImageDraw.Draw(pm).polygon([(x*w,y*h) for x,y in P[k]],fill=255)
    r=np.asarray(pm)[...,None]/255.
    rng=np.random.default_rng(3);g=np.asarray(Image.fromarray((rng.random((h//2+1,w//2+1))*255).astype('uint8')).resize((w,h),Image.BICUBIC))/255.
    ink=ink*(1-.10*(g>.80))           # tinta falhada
    col=r*np.array(R)+(1-r)*np.array(B)
    rgb=255*(1-ink[...,None])+col*ink[...,None]
    al=np.maximum(m*1.,ink)
    o=np.dstack([rgb,al*255]).clip(0,255).astype('uint8');Image.fromarray(o,'RGBA').save(f'{S}cut/{k}.png');print(k,w,h)
