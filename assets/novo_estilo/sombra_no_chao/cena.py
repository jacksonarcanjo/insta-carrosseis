F='/tmp/claude-0/s/348437301764/scratchpad/fonts/'
import json
def pagina(D,saida):
    css=f"@font-face{{font-family:A;font-weight:800;src:url(file://{F}big-shoulders-display/package/files/big-shoulders-display-latin-800-normal.woff2)}}@font-face{{font-family:J;font-weight:600;src:url(file://{F}jost/package/files/jost-latin-600-normal.woff2)}}"
    h=''
    for i,s in enumerate(D):
        lin=''.join(f'<div class=l style="font-size:{z}px;font-family:{f};{x}">{t}</div>' for t,z,f,x in s['txt'])
        W=s.get('bw',560)
        h+=f'''<section id=s{i+1} style="--ox:{s.get('ox',300)}px;--oy:{s.get('oy',640)}px;--dg:{'270deg' if s.get('esp') else '90deg'};--ch:{s['ch']};--ch2:{s['ch2']};--fa:{s['fa']};--fa2:{s['fa2']};--tx:{s['tx']}">
<div class=mundo style="transform:rotateX({s.get('rx',50)}deg) rotateZ({s['rz']}deg)">
 <div class=chao></div><div class=tabua></div>
 <div class=facho style="height:{W}px;top:{-W/2}px"></div>
 <div class=somb style="left:{s.get('sx',0)}px;top:{s.get('sy',0)}px;transform:translate(0,-50%) scaleX({-s.get('est',1.2) if s.get('esp') else s.get('est',1.2)})"><img src="g/{s['s']}.png" style="height:{s['sh']}px;transform:rotate(90deg)" class=gira></div>
 <div class="txt{' esq' if s.get('esp') else ''}" data-z="{s.get('zmax',1.6)}" style="left:0;top:{-W/2-s.get('tg',6)}px">{lin}</div>
 <i class=pe></i>
</div>
<img class=fig src="g/{s['p']}.png" data-h="{s['ph']}" data-g="{s.get('gap','')}" data-dx="{s.get('dx',0)}" data-dy="{s.get('dy',0)}" style="height:{s['ph']}px">
<div class=vin></div>{s.get('ex','')}<div class=gr></div></section>'''
    open(saida,'w').write(f'''<!doctype html><meta charset=utf8><style>{css}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#000}}
section{{position:relative;width:1080px;height:1350px;overflow:hidden;perspective:2100px;perspective-origin:50% 0%;background:var(--ch2)}}
.mundo{{position:absolute;left:var(--ox);top:var(--oy);width:0;height:0;transform-style:preserve-3d}}.mundo>*{{position:absolute}}
.chao{{left:-3000px;top:-3000px;width:6000px;height:6000px;background:radial-gradient(circle at 54% 50%,var(--ch),var(--ch2) 32%)}}
.tabua{{left:-3000px;top:-3000px;width:6000px;height:6000px;opacity:.16;background:repeating-linear-gradient(0deg,#000 0 3px,transparent 3px 190px)}}
.facho{{left:-3000px;width:6000px;background:linear-gradient(var(--dg),var(--fa) 0%,var(--fa) 52%,var(--fa2) 78%);filter:blur(2px)}}
.somb{{transform-origin:0 50%}}.somb img{{display:block;filter:blur(.8px)}}
.txt{{color:var(--tx);white-space:nowrap;transform:translateY(-100%);text-shadow:0 0 18px color-mix(in srgb,var(--tx) 40%,transparent)}}.l{{line-height:1.09}}
.fig{{position:absolute;display:block}}
.vin{{position:absolute;inset:0;background:radial-gradient(ellipse at 45% 55%,transparent 45%,rgba(0,0,0,.22) 110%)}}
.gr{{position:absolute;inset:0;opacity:.22;mix-blend-mode:overlay;background:url(gr.png)}}
.siga{{position:absolute;font:600 34px J;color:var(--tx)}}
</style>{h}<script>
const go=async()=>{{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));
document.querySelectorAll('.gira').forEach(m=>{{const w=m.offsetWidth,h=m.offsetHeight,p=m.parentNode;p.style.width=h+'px';p.style.height=w+'px';m.style.position='absolute';m.style.left=(h-w)/2+'px';m.style.top=(w-h)/2+'px'}});
document.querySelectorAll('section').forEach(s=>{{const o=s.getBoundingClientRect(),r=s.querySelector('.pe').getBoundingClientRect(),f=s.querySelector('.fig');f.style.left=(r.left-o.left-f.offsetWidth/2+ +f.dataset.dx)+'px';f.style.top=(r.top-o.top-f.offsetHeight+ +f.dataset.dy)+'px';
const t=s.querySelector('.txt'),e=t.classList.contains('esq'),fr=f.getBoundingClientRect(),fl=fr.left-o.left,fd=fr.right-o.left;const L=[...t.children].map(x=>[x,parseFloat(x.style.fontSize)]);
const pos=k=>{{L.forEach(([x,z])=>x.style.fontSize=z*k+'px');const al=e?34:fd+ +(f.dataset.g||10);let a=-1500,b=1500;for(let i=0;i<30;i++){{const m=(a+b)/2;t.style.left=m+'px';(t.getBoundingClientRect().left-o.left<al)?a=m:b=m}}return t.getBoundingClientRect().right-o.left}};
let a=.4,b=+t.dataset.z;for(let i=0;i<18;i++){{const m=(a+b)/2;pos(m)<=(e?fl-10+ +(f.dataset.g||0):1062)?a=m:b=m}}pos(a);console.log(s.id,a.toFixed(2))}});document.body.dataset.ready=1}};go()</script>''')
import os
if not os.path.exists('gr.png'):
    import numpy as np;from PIL import Image
    Image.fromarray(np.random.default_rng(3).normal(128,50,(700,700)).clip(0,255).astype('uint8')).save('gr.png')
