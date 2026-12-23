import sys,os;sys.path.insert(0,'/tmp/claude-0/s/348437301764/scratchpad/d4')
from comum import *
from PIL import Image
S='/tmp/claude-0/s/348437301764/scratchpad/n4/';os.chdir(S)
F='{0}/package/files/{0}-latin-{1}.woff2'
css=fig((400,500,600))+ff('gel',F.format('gelasio','700-italic'),700,'italic')+'''.a1{font:500 58px/1 Fig;letter-spacing:-.02em;left:0;width:1080px;text-align:center}.a2{font:italic 700 90px/.98 gel;letter-spacing:-.02em;left:0;width:1080px;text-align:center}.g{position:absolute;filter:grayscale(1) contrast(1.1);mix-blend-mode:multiply}'''
BL=['M-60 1010 C-60 760 150 760 190 560 C230 330 470 300 600 470 C730 640 1150 520 1150 900 L1150 1400 L-60 1400Z','M1140 1000 C1140 760 930 780 880 560 C830 330 590 300 470 470 C350 650 -70 560 -70 920 L-70 1400 L1140 1400Z']
def sec(n,l1,l2,img,h,x,cor,esc,s2=90,s1=58,ghost=None,fim='',y=0,flip=0,b=0):
    im=Image.open(f'cut/z_{img}.png');w=im.width*h/im.height;top=1350-h+y;gi=ghost or img
    sh=f'filter:drop-shadow(-9px -3px 0 #140d0b) drop-shadow(-5px 2px 0 #140d0b)'
    return f'''<section style="background:radial-gradient(circle at 50% 30%,#f3f1ee,#dcd8d3)">
<img class=g src="cut/z_{gi}.png" style="height:1250px;left:{-330 if b else 430}px;top:60px;opacity:.10"><img class=g src="cut/z_{gi}.png" style="height:900px;left:{560 if b else -260}px;top:480px;opacity:.07;transform:scaleX(-1)">
<svg class=a width=1080 height=1350><defs><linearGradient id=k{n} x1=0 y1=0 x2=.7 y2=1><stop offset=0 stop-color="{cor[0]}"/><stop offset=1 stop-color="{cor[1]}"/></linearGradient></defs><path d="{BL[b]}" fill="url(#k{n})"/></svg>
<div class=a style="inset:0;filter:url(#gn);opacity:.28;mix-blend-mode:soft-light"></div>
<img class=a src="cut/z_{img}.png" style="height:{h}px;left:{x-w/2:.0f}px;top:{top}px;{sh}">
<div class=t style="left:60px;top:58px;font:600 25px/1 Fig;color:{cor[1]}">@darkgoodvibes</div><div class=a style="left:270px;right:{60 if not fim else 330}px;top:71px;height:2px;background:{cor[1]}"></div>{fim}
<div class="t a1" style="top:150px;font-size:{s1}px;color:{esc}">{l1}</div>
<div class="t a2" style="top:{150+s1+16}px;font-size:{s2}px;padding-bottom:20px;background:linear-gradient(100deg,{cor[1]} 12%,{esc} 48%);-webkit-background-clip:text;color:transparent">{l2}</div></section>'''
D=[sec(1,'O melhor presente','NUNCA VEIO<br>EMBRULHADO',"shanks",870,560,('#ffb52e','#d9261c'),'#3a0f0a',s2=104,b=0,y=14),
 sec(2,'Foi alguém que','TE CARREGOU',"itachi",1010,540,('#8f7bff','#4b2bb0'),'#1c1140',s2=112,b=1,y=0),
 sec(3,'Que te ensinou','SEM COBRAR NADA',"jiraiya",980,392,('#ffb03a','#e8590c'),'#3d1605',s2=90,b=0,y=0),
 sec(4,'E sendo honesto,','A GENTE QUASE<br>NEM AGRADECE',"gojomeg",880,540,('#7fe0ea','#1579a8'),'#06283d',s2=98,b=1,y=0),
 sec(5,'Se ainda dá tempo,','FALA HOJE',"loid",975,560,('#ff9fbe','#dd3a6e'),'#470d23',s2=122,b=0,y=0),
 sec(6,'Feliz Natal','PRA QUEM FICOU',"time7",970,672,('#9be08a','#12804a'),'#06331d',s2=104,b=1,y=0,fim='<div class=t style="right:60px;top:58px;font:600 25px/1 Fig;color:#12804a">siga pra ver mais</div>')]
salva('d',css,''.join(D))
