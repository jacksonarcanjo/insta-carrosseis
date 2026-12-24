from PIL import Image
F='../fonts/'
css=f'''@font-face{{font-family:G;src:url('{F}gilda-display/package/files/gilda-display-latin-400-normal.woff2')}}@font-face{{font-family:J;font-weight:300;src:url('{F}host-grotesk/package/files/host-grotesk-latin-300-normal.woff2')}}'''
css+=f'''@font-face{{font-family:J;font-weight:600;src:url('{F}host-grotesk/package/files/host-grotesk-latin-600-normal.woff2')}}'''
css+='''*{margin:0;box-sizing:border-box}body{background:#333}section{width:1080px;height:1350px;position:relative;overflow:hidden;color:#FBEFDC}
section>*{position:absolute}.gh{opacity:.20;mix-blend-mode:multiply;filter:grayscale(1) contrast(1.35)}
.u{left:0;right:0;text-align:center;font:300 48px/1.1 J;letter-spacing:-.035em}.t{left:0;right:0;text-align:center;font:400 200px/.93 G;letter-spacing:-.045em}.t span{display:block;white-space:nowrap;transform-origin:50% 50%}
.arco{left:76px;width:928px;top:690px;height:700px;border-radius:300px 300px 0 0/190px 190px 0 0;overflow:hidden}.arco img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.arco:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.10),rgba(0,0,0,.42))}
.f{filter:drop-shadow(0 6px 22px rgba(0,0,0,.42))}.s{left:0;right:0;bottom:0;padding:120px 0 44px;text-align:center;font:600 38px J;background:linear-gradient(180deg,transparent,rgba(0,0,0,.72))}
section:after{content:"";position:absolute;inset:0;background:url(grao.png);mix-blend-mode:overlay;opacity:.55}'''
# cor, cenário, fantasma(arquivo,x,y,h), sub, linhas, fecho, figuras (arquivo, x centro, topo, altura, espelha)
P=[('#EE5A24','k1-14',('d4-5',120,-60,2600),'obrigado a',['TODAS AS','VERSÕES'],'(que te trouxeram até aqui)',[('d4-13',846,700,1330,0),('d4-5',520,668,1330,0),('d4-6',205,820,900,0)],''),
('#E4588A','k2-2',('d7-5',60,-80,2500),'a que só queria',['SER','ESCOLHIDA'],'(e aprendeu a se escolher)',[('d7-5',545,672,1230,0),('d7-12b',225,800,1010,0),('d7-14',850,694,1330,0)],''),
('#2E6FB5','k3-8',('d1-2',-120,60,1700),'a que viveu',['COM','RAIVA'],'(porque não sabia dizer que doía)',[('d1-2',540,672,860,0),('d2-14',205,834,520,0),('d2-7',865,764,590,0)],''),
('#A3262C','k4-5',('l1-3',60,-40,2100),'e sendo honesto, teve uma que',['ERROU','FEIO'],'(e ela também te ensinou)',[('er',525,672,767,0),('d3-15',215,800,1130,0),('l1-3b',856,690,930,0)],''),
('#1F8A5B','k6-8',('j2-5',-60,-60,2300),'a que perdeu e',['TENTOU','DE NOVO'],'(com mais cicatriz e mais força)',[('j2-1',452,672,1330,0),('j1-10',190,672,950,0),('j2-5',866,690,1230,0)],''),
('#F0A51E','k5-8',('h3-1',-60,120,1500),'e a próxima',['JÁ TÁ','VINDO'],'(vai te agradecer por não ter parado)',[('h3-1',540,664,740,0),('h1-15',200,840,980,0),('h2-6',868,700,1240,0)],'siga @darkgoodvibes')]
h=''
for i,(cor,cen,g,u,L,z,figs,s) in enumerate(P):
    f=''
    for a,x,y,H,fl in figs:
        w,hh=Image.open(f'cut/{a}.png').size;W=H*w/hh
        f+=f'<img class=f src=cut/{a}.png style="left:{x-W/2:.0f}px;top:{y}px;height:{H}px{";transform:scaleX(-1)" if fl else ""}">'
    h+=f'<section id=s{i+1} style="background:{cor}"><img class=gh src=cut/{g[0]}.png style="left:{g[1]}px;top:{g[2]}px;height:{g[3]}px"><div class=u style="top:64px">{u}</div><div class=t style="top:152px">'+''.join(f'<span>{x}</span>' for x in L)+f'</div><div class=u style="top:572px">{z}</div><div class=arco><img src=o/{cen}.jpg></div>{f}'+(f'<div class=s>{s}</div>' if s else '')+'</section>'
js="document.fonts.ready.then(()=>{document.querySelectorAll('.t').forEach(t=>{const A=[...t.children].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width});const sx=Math.min(.86,930/Math.max(...A));[...t.children].forEach(e=>e.style.transform=`scaleX(${sx})`)});document.body.dataset.ready=1})"
import os
for p in P: Image.open(f'o/{p[1]}.img').convert('RGB').resize((lambda q:(int(1300*q),1300))(Image.open(f'o/{p[1]}.img').width/Image.open(f'o/{p[1]}.img').height),3).save(f'o/{p[1]}.jpg',quality=92)
open('nove.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}<script>{js}</script>')
