import json
F='/tmp/claude-0/s/348437301764/scratchpad/fonts/'
# [texto, fonte, tamanho, giro, desce, rabisco]
D=[
 [dict(x=62,y=84,r=[[['o','F',74,-6,0],['que','V',62,4,-8],['eu','S',70,-3,4,'risco']],[['queria','O',150,-8,4,'circ']]]),
  dict(x=66,y=1128,r=[[['ter','V',58,-3,-6],['ouvido','F',104,2,0,'sub']],[['antes','S',84,-3,2]]]),dict(n='sério',x=470,y=1284,g=-6,s=[466,1306,436,1290]),dict(o='Your Lie in April',x=84,y=708)],
 [dict(x=588,y=448,r=[[['não','S',92,-4,0,'sub'],['foi','V',62,5,-6]],[['culpa','O',124,-7,0,'circ'],['sua,','F',72,3,0]]]),
  dict(x=476,y=1112,r=[[['você','F',84,-3,0],['era','V',56,4,-8],['só','S',66,-3,0]],[['uma','V',54,3,-10],['criança','O',122,-5,4,'sub']]]),dict(n='nem um pouco',x=800,y=700,g=-5,s=[822,704,790,680]),dict(o='Naruto',x=84,y=62)],
 [dict(x=628,y=78,r=[[['tudo','V',58,-4,-6],['bem','S',66,3,0,'sub']],[['sair','O',134,-7,0,'circ']]]),
  dict(x=66,y=1098,r=[[['de','V',56,4,-6],['onde','F',92,-3,0]],[['te','V',52,-5,-6],['faz','S',54,3,-2],['mal','O',104,-6,4,'sub']]]),dict(n='sem pressa',x=872,y=244,g=-6,t=44),dict(o='Mob Psycho 100',x=84,y=62)],
 [dict(x=556,y=84,r=[[['e','V',58,4,0],['sendo','F',84,-3,0]],[['honesto,','O',132,-6,4,'sub']]]),
  dict(x=62,y=800,r=[[['talvez','S',76,-4,0,'circ']],[['eu','V',62,5,-4],['nem','F',92,-3,0]],[['fosse','V',66,3,0]],[['acreditar','O',90,-6,4,'sub']]]),dict(n='talvez',x=9999,y=0,g=0),dict(o='A Voz do Silêncio',x=84,y=62)],
 [dict(x=692,y=96,r=[[['mas','V',70,-4,0]],[['ainda','F',108,3,0]],[['dá','S',118,-5,0,'risco']],[['tempo','O',122,-7,6,'circ']]]),
  dict(x=500,y=1150,r=[[['de','V',64,4,-10],['ouvir','S',112,-3,0,'sub']]]),dict(n='hoje mesmo',x=846,y=620,g=-6,s=[868,622,842,590]),dict(o='Ranking of Kings',x=84,y=62)],
 [dict(x=74,y=104,r=[[['eu','V',84,-5,-8],['tô','S',118,4,0]]]),
  dict(x=560,y=1078,r=[[['orgulhoso','O',108,-5,0,'circ']],[['de','V',56,4,-8],['você','F',86,-2,0]]]),dict(n='muito',x=334,y=250,g=-8,s=[322,250,282,222]),dict(o='My Hero Academia',x=780,y=62),dict(o='siga @darkgoodvibes',x=572,y=1306)],
]
js=r'''
let sd=5;const R=(a,b)=>{sd=(sd*16807)%2147483647;return a+(b-a)*(sd/2147483647)};
const cam=(p)=>{let d=`M${p[0][0].toFixed(1)},${p[0][1].toFixed(1)}`;for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c,t=.17;d+=` C${(b[0]+(c[0]-a[0])*t).toFixed(1)},${(b[1]+(c[1]-a[1])*t).toFixed(1)} ${(c[0]-(e[0]-b[0])*t).toFixed(1)},${(c[1]-(e[1]-b[1])*t).toFixed(1)} ${c[0].toFixed(1)},${c[1].toFixed(1)}`}return d};
Promise.all(['F','V','O','S','N'].map(f=>document.fonts.load('40px '+f,'aç'))).then(()=>{D.forEach((T,i)=>{const s=document.querySelector('#s'+(i+1)),v=s.querySelector('svg');const put=(p,w=4)=>{const e=document.createElementNS('http://www.w3.org/2000/svg','path');e.setAttribute('d',typeof p=='string'?p:cam(p));e.setAttribute('stroke-width',w);v.append(e)};
 T.forEach(b=>{if(b.r){const d=document.createElement('div');d.className='b';d.style.left=b.x+'px';d.style.top=b.y+'px';b.r.forEach(l=>{const q=document.createElement('div');q.className='l';l.forEach(w=>{const e=document.createElement('span');e.className='w f'+w[1];e.textContent=w[0];e.style.fontSize=w[2]+'px';e.style.transform=`translateY(${w[4]}px) rotate(${w[3]}deg)`;e.dataset.m=w[5]||'';e.dataset.a=w[3];if(w[5]=='risco')e.style.margin='0 26px';q.append(e)});d.append(q)});s.append(d)}
  if(b.n){const e=document.createElement('div');e.className='n';e.textContent=b.n;e.style.cssText=`left:${b.x}px;top:${b.y}px;transform:rotate(${b.g}deg)`;if(b.t)e.style.fontSize=b.t+'px';s.append(e);if(b.s){const[a,c,x,y]=b.s;const an=Math.atan2(y-c,x-a);put([[a,c],[(a+x)/2+6,(c+y)/2+4],[x,y]],3.6);put([[x-22*Math.cos(an-.55),y-22*Math.sin(an-.55)],[x,y],[x-22*Math.cos(an+.55),y-22*Math.sin(an+.55)]],3.6)}}
  if(b.o){const e=document.createElement('div');e.className='obra';e.textContent=b.o;e.style.cssText=`left:${b.x}px;top:${b.y}px`;s.append(e)}});
 const S=s.getBoundingClientRect();s.querySelectorAll('.w').forEach(e=>{const m=e.dataset.m;if(!m)return;const q=e.getBoundingClientRect(),cx=q.x+q.width/2-S.x,cy=q.y+q.height/2-S.y,w=e.offsetWidth,h=parseFloat(e.style.fontSize),an=e.dataset.a*Math.PI/180;const g=(x,y)=>[cx+x*Math.cos(an)-y*Math.sin(an),cy+x*Math.sin(an)+y*Math.cos(an)];
  if(m=='circ'){const p=[];for(let k=0;k<=30;k++){const t=-2.2+k/30*Math.PI*4.25,z=k>15?1.045:1;p.push(g(Math.cos(t)*(w/2+h*.17)*z+R(-3,3),h*.04+Math.sin(t)*h*.55*z+R(-3,3)))}put(p,4.2)}
  if(m=='sub'){const y=h*.50;put([g(-w/2-4,y+3),g(-w/6,y-2),g(w/2+8,y-5),g(w/3,y+4),g(-w/2+14,y+13),g(0,y+11),g(w/2-6,y+9)],4.4)}
  if(m=='aspas'){for(const k of[-1,1])for(const o of[0,13]){const x=k*(w/2+16)+(k>0?o:-o);put([g(x+4,-h*.46),g(x+1,-h*.36),g(x-3,-h*.24)],5.5)}}
  if(m=='risco'){for(const k of[-1,1]){const p=[];for(let j=0;j<7;j++)p.push(g(k*(w/2+20)+(j%2?13:-13)+R(-2,2),-h*.24+j*h*.065));put(p,3.8)}}
 })});document.body.dataset.ready=1})'''
W=lambda n,p,w='400',st='normal':f"@font-face{{font-family:{n};src:url(file://{F}{p})}}"
h='<!doctype html><meta charset=utf8><style>'+W('F','fredoka/package/files/fredoka-latin-600-normal.woff2')+W('V','varela-round/package/files/varela-round-latin-400-normal.woff2')+W('O','oleo-script/package/files/oleo-script-latin-700-normal.woff2')+W('S','syne/package/files/syne-latin-800-normal.woff2')+W('N','reenie-beanie/package/files/reenie-beanie-latin-400-normal.woff2')+'''
*{margin:0}body{background:#fff}section{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff}svg{position:absolute;inset:0;overflow:visible}svg path{fill:none;stroke:#0000ff;stroke-linecap:round;stroke-linejoin:round}
.b{position:absolute;color:#000;white-space:nowrap}.l{display:flex;align-items:baseline;gap:20px;margin-bottom:10px}.w{display:inline-block;line-height:1.0}.fF{font-family:F}.fV{font-family:V;-webkit-text-stroke:2px #000}.fO{font-family:O}.fS{font-family:S;letter-spacing:-.03em}
.n{position:absolute;white-space:nowrap;font:54px/1 N;color:#0000ff;-webkit-text-stroke:.8px #00f}.obra{position:absolute;font:26px/1 V;color:#0000ff}</style>'''
for i in range(1,7): h+=f'<section id=s{i}><svg width=1080 height=1350></svg></section>'
open('letra.html','w').write(h+f'<script>const D={json.dumps(D,ensure_ascii=False)};{js}</script>')
