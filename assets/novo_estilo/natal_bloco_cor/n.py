import sys;sys.path.insert(0,'/tmp/claude-0/s/348437301764/scratchpad/d4')
from comum import *
from PIL import Image
FNT=sys.argv[1] if len(sys.argv)>1 else 'inst'
fo={'inst':('fontsource-instrument-serif-5.3.1/package/files/instrument-serif-latin-400-normal.woff2',400),'bod':('bodoni-moda/package/files/bodoni-moda-latin-600-normal.woff2',600),'play':('playfair/package/files/playfair-latin-600-normal.woff2',600)}[FNT]
css=ff('T',*fo)+ff('Fig','figtree/package/files/figtree-latin-700-normal.woff2',700)+'''.w{position:absolute;white-space:nowrap;font-family:T;font-size:200px;line-height:1;transform-origin:0 0}'''
R,G,C='#b5121b','#0d4f38','#f4ead8'
def im(src,W,x,y,clip=''): return f'<img class=a src="{src}" style="width:{W}px;left:{x}px;top:{y}px;{clip}">'
def cena(src,W,x,y,e): return f'<div class=a style="left:0;right:0;top:{e}px;bottom:0;overflow:hidden">{im(src,W,x,y-e)}</div>'
def cut(src,W,x,y,e): return f'<div class=a style="left:0;top:0;width:1080px;height:{e+1}px;overflow:hidden">{im(src,W,x,y)}</div>'
def tx(ls,cor):  # (texto, topo, altura da caixa alta, largura, x)
    return ''.join(f'<div class=w data-t={t} data-h={h} data-l={l} data-x={x} style="color:{cor}">{s}</div>' for s,t,h,l,x in ls)
def sec(bg,cor,ls,body,ex='',pre=''): return f'<section style="background:{bg}">{pre}{tx(ls,cor)}{body}{ex}{grao(.13,"multiply")}{grao(.10)}</section>'
M=56;L=1080-2*M
s=[]
f=.675
s.append(sec(R,C,[('Natal é',68,168,L,M),('barulho.',282,178,L,M)],cena('up/i_9.png',2400*f,-284,452,562)+cut('cut/z_luffy9.png',1368*f,-284+.18*2400*f,452,562)))
s.append(sec(G,C,[('Todo mundo',66,152,L,M),('falando junto.',262,152,L,M)],cena('src/p_12.png',1080,0,362,530)+'@MEG'))
s.append(sec(C,R,[('E quem',70,190,L,M),('faz falta.',312,190,L,M)],cena('src/m2_7.png',1560,-245,10,590)+cut('cut/z_tanjiro.png',1560*.8,-245+156,10+312,590)))
s.append(sec(G,C,[('E sendo honesto,',74,168,L,M),('tem ano que pesa.',302,168,L,M)],cena('up/l_2.png',1210,0,150,556),pre='@CORDA'))
W5=1200;y5=1350-W5
s.append(sec(C,G,[('Aí alguém puxa',70,180,L,M),('uma cadeira.',306,180,L,M)],cena('src/j_2.png',W5,-46,y5,int(y5+W5*.888))+f'{im("cut/z_iruka.png",W5,-46,y5+W5*.25)}'))
s.append(sec(R,C,[('Sempre cabe',70,175,L,M),('mais um.',300,185,L-96,M+96)],cena('src/j_8.png',1130,-20,352,540)+cut('cut/z_teuchi.png',1130*.3,-20,352,540),'<div class=a style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,rgba(60,4,8,0),rgba(60,4,8,.88))"></div><div class=t style="left:56px;bottom:52px;color:#f4ead8;font:700 40px/1 Fig;letter-spacing:-.02em">feliz natal. siga @darkgoodvibes</div>'))
h=''.join(s)
import json;r,mx,my=json.load(open('meg.json'))
h=h.replace('@MEG',cut('src/_vazio.png',10,0,0,1)+f'<div class=a style="left:0;top:0;width:1080px;height:1350px;clip-path:polygon(36% 0,68% 0,68% 582px,36% 582px)">{im("cut/z_p4.png",1200*r,mx,362+my)}</div>'+'@YUJI')
h=h.replace('@YUJI',f'<div class=a style="left:0;top:0;width:36%;height:700px;overflow:hidden">{im("cut/z_p4.png",1200*r,mx,362+my)}</div>')
h=h.replace('@CORDA',''.join(f'<svg class=a style="left:0;top:0" width=1080 height=558><line x1={a} y1=0 x2={b} y2=558 stroke="#0b1f1d" stroke-width={w} /></svg>' for a,b,w in((252,252,17),(414,416,14))))
salva('n',css,h+'''<script>document.fonts.ready.then(()=>{const c=document.createElement('canvas').getContext('2d');document.querySelectorAll('.w').forEach(e=>{c.font=getComputedStyle(e).fontWeight+' 200px T';const m=c.measureText(e.textContent),A=c.measureText('N').actualBoundingBoxAscent;const inkL=m.actualBoundingBoxLeft,ink=m.actualBoundingBoxRight+inkL;const sx=(+e.dataset.l)/ink,sy=(+e.dataset.h)/A;const lead=(200-(m.fontBoundingBoxAscent+m.fontBoundingBoxDescent))/2;const top=lead+m.fontBoundingBoxAscent-A;e.style.transform=`scale(${sx},${sy})`;e.style.left=((+e.dataset.x)+inkL*sx)+'px';e.style.top=((+e.dataset.t)-top*sy)+'px';console.log(e.textContent,(sy/sx).toFixed(2))})})</script>''')
