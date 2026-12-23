import sys
F='/tmp/claude-0/s/348437301764/scratchpad/fonts/bricolage-grotesque/package/files/bricolage-grotesque-latin-'
css=''.join(f"@font-face{{font-family:B;font-weight:{w};src:url(file://{F}{w}-normal.woff2)}}" for w in(600,700,800))
INK='#1a1420';CR='#fff6e6'
# personagem: (arquivo, largura, x do centro, y do topo)
D=[
 dict(a='na-7b',aw=800,ax=640,ay=52,b='nb-14',bw=640,bx=640,by=48,c1='#ff7a1f',c1b='#ffa243',c2='#152a63',c2b='#24469a',t1=CR,w='BEM',u='cansado<br>de parecer',d='e nem sempre<br>estar',dica=1),
 dict(a='ka-5',aw=800,ax=650,ay=58,b='kb-15',bw=690,bx=650,by=52,c1='#3fc9b4',c1b='#7fe6d3',c2='#8c1024',c2b='#c21f35',t1=INK,w='SONO',u='deve ser só',d='já dormi.<br>e não era'),
 dict(a='ia-3',aw=880,ax=646,ay=60,b='ib-13',bw=960,bx=650,by=30,c1='#ffc91f',c1b='#ffe066',c2='#0a5145',c2b='#15806b',t1=INK,w='NADA',u='não foi',d='foi tudo,<br>menos'),
 dict(a='la-2',aw=800,ax=650,ay=48,b='lb-5b',bw=790,bx=692,by=70,flip=1,c1='#1f8fff',c1b='#5cb4ff',c2='#c23a12',c2b='#f0601f',t1=CR,w='REAL',u='e sendo honesto,<br>tem riso que é',d='e tem cansaço<br>que também é'),
 dict(a='ta-14',aw=735,ax=672,ay=50,b='tb-14',bw=760,bx=650,by=50,c1='#ff8fb0',c1b='#ffb9cd',c2='#24306b',c2b='#3b4da3',t1=INK,w='LEVE',u='pra não pesar,<br>eu finjo que é',d='dividindo,<br>fica mais'),
 dict(a='fa-4b',aw=930,ax=640,ay=112,b='fa-4b',bw=930,bx=640,by=112,c1='#ffb84d',c1b='#ffd489',c2='#ffb84d',c2b='#ffd489',t1=INK,t2=INK,w='SER',u='hoje pode só',d='hoje pode só',siga=1)]
K=62 # inclinacao da emenda
def lado(s,q,cor,cb,tc,im,w,x,y,txt):
    fl=';transform:scaleX(-1)' if q and s.get('flip') else ''
    clip=f'polygon(0 0,1080px 0,1080px {675-K}px,0 {675+K}px)' if q==0 else f'polygon(0 0,1080px 0,1080px {675-K}px,0 {675+K}px)'
    let=''.join(f'<i>{c}</i>' for c in s['w'])
    return f'''<div class="h" style="{'transform:rotate(180deg);' if q else ''}clip-path:{clip};background:radial-gradient(circle at 60% 26%,{cb},{cor} 62%)">
<img src="cut/{im}.png" style="width:{w}px;left:{x-w/2}px;top:{y}px{fl}"><div class="tx" style="color:{tc}"><p>{txt}</p><b>{let}</b></div></div>'''
h=''
for i,s in enumerate(D):
    h+=f'<section id=s{i+1}>'+lado(s,0,s['c1'],s['c1b'],s['t1'],s['a'],s['aw'],s['ax'],s['ay'],s['u'])+lado(s,1,s['c2'],s['c2b'],s.get('t2',CR),s['b'],s['bw'],s['bx'],s['by'],s['d'])
    if s.get('dica'):h+='<div class=dica>vira o celular</div>'
    if s.get('siga'):h+=f'<div class=siga>siga <b>@darkgoodvibes</b></div>'
    h+='<div class=gr></div></section>'
open('carta.html','w').write(f'''<!doctype html><meta charset=utf8><style>{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#000}}section{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.h{{position:absolute;inset:0}}.h img{{position:absolute;display:block}}.tx{{position:absolute;left:58px;top:52px;font-family:B}}.tx p{{font-weight:700;font-size:47px;line-height:1.02;letter-spacing:-.025em;white-space:nowrap}}
.tx b{{display:flex;flex-direction:column;margin-top:14px;font-weight:800;font-size:150px;line-height:.77;width:118px;align-items:center}}.tx i{{font-style:normal;display:block}}
.dica{{position:absolute;left:58px;top:655px;font:700 30px B;color:{CR};transform:rotate(-6.55deg);transform-origin:0 50%}}
.siga{{position:absolute;left:58px;bottom:52px;font:600 34px B;color:{INK}}}.siga b{{font-weight:800}}
.gr{{position:absolute;inset:0;opacity:.20;mix-blend-mode:overlay;background:url(gr.png)}}</style>{h}<script>document.fonts.ready.then(()=>document.body.dataset.ready=1)</script>''')
import numpy as np
from PIL import Image
Image.fromarray(np.random.default_rng(3).normal(128,46,(540,540)).clip(0,255).astype('uint8')).save('gr.png')
