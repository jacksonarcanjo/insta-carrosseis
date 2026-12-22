from comum import *
css=fig()+ff('Fig','figtree/package/files/figtree-latin-800-normal.woff2',800)+ff('Anton','anton/package/files/anton-latin-400-normal.woff2')+'''
.w{position:absolute;left:50%;white-space:nowrap;font:400 300px/1 Anton;transform-origin:50% 0;letter-spacing:-.01em}
.f{position:absolute;left:0;width:1080px;text-align:center;font:800 62px/1.0 Fig;letter-spacing:-.045em;paint-order:stroke fill;-webkit-text-stroke-linejoin:round}
.gh{position:absolute;white-space:nowrap;font:400 900px/1 Anton;opacity:.13}'''
GF=grao(.30)
def sl(k,W,x,y,word,f,bg,bg2,neon,dark,fy=1150,H=600,ex='',ty=64):
    luz=f'background:linear-gradient(118deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.20) 30.3%,rgba(255,255,255,.05) 52%,rgba(255,255,255,0) 52.3%),linear-gradient(62deg,rgba(0,0,0,.10) 22%,rgba(0,0,0,0) 22.3%),radial-gradient(ellipse at 50% 35%,{bg},{bg2})'
    return f'''<section style="{luz}"><div class=gh style="left:-120px;top:330px;color:#fff">{word}</div>
<div class=w data-h={H} data-t={ty} style="top:{ty}px;color:{neon};-webkit-text-stroke:5px {dark};paint-order:stroke fill;text-shadow:9px 10px 0 {dark}">{word}</div>
<img class=a src=cut/z{k}.png style="width:{W}px;left:{x}px;top:{y-130*W/{'d1':1250,'d2':1080,'d3':1240,'d8':1300,'d5':1330,'d6':1180}[k]:.0f}px">
<div class=a style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(180deg,rgba(0,0,0,0),{dark}cc)"></div>
<div class=f style="top:{fy}px;color:{neon};-webkit-text-stroke:12px {dark};">{f}</div>{ex}{GF}</section>'''
s=[sl('d1',1250,-218,340,'AMANHÃ','eu começo.<br>dessa vez é sério.','#ff8a1f','#e85a08','#fff04a','#4a1500',H=520),
 sl('d2',1080,0,400,'CINCO','minutinhos<br>e eu levanto.','#2fb4ff','#0c6fe0','#d8ff3c','#06245c'),
 sl('d3',1200,-70,470,'DEPOIS','eu respondo.<br>(faz três semanas)','#ff5fa8','#e0247e','#fff36b','#4d0530'),
 sl('d8',1240,-95,420,'NUNCA','mais compro nada<br>esse mês.','#8a4dff','#5a1fd6','#baff38','#1d0653'),
 sl('d5',1040,20,312,'HOJE','e sendo honesto, eu fiz metade.<br>metade já conta.','#18c98b','#078a63','#fff25a','#033b2b'),
 sl('d6',1000,46,350,'BORA','prometer menos<br>e rir mais.','#ffc81f','#f59a00','#ff3d7f','#4d1500',fy=1110,ex='<div class=t style="left:0;width:1080px;top:1262px;text-align:center;color:#fff;font:700 34px/1 Fig;letter-spacing:-.02em">siga @darkgoodvibes</div>')]
salva('d',css,''.join(s)+'''<script>document.fonts.ready.then(()=>{document.querySelectorAll('.w').forEach(e=>{const r=e.getBoundingClientRect();const c=document.createElement('canvas').getContext('2d');c.font='300px Anton';const m=c.measureText(e.textContent);const A=c.measureText('H').actualBoundingBoxAscent;const sx=940/r.width,sy=(+e.dataset.h)/A;e.style.transform=`translateX(-50%) scale(${sx},${sy})`;const temAc=/[ÃÊ]/.test(e.textContent);
// topo da caixa alta em data-t
const base=e.offsetTop;const hb=document.createRange();const asc=m.fontBoundingBoxAscent,des=m.fontBoundingBoxDescent;const lead=(300-(asc+des))/2;const topo=(lead+asc-A)*sy;e.style.top=((+e.dataset.t)-topo+(temAc?150:0))+'px'})})</script>''')
