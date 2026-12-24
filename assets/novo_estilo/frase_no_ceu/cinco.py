F='../fonts/'
def ff(n,p,w,st='normal'): return f"@font-face{{font-family:'{n}';src:url('{F}{p}');font-weight:{w};font-style:{st}}}"
css=ff('H','hanken-grotesk/package/files/hanken-grotesk-latin-900-normal.woff2',900)+ff('H','hanken-grotesk/package/files/hanken-grotesk-latin-800-normal.woff2',800)
css+='''*{margin:0;box-sizing:border-box}body{background:#333}section{width:1080px;height:1350px;position:relative;overflow:hidden}
section>img{position:absolute;inset:0;width:100%;height:100%}
.x{position:absolute;left:0;right:0;text-align:center;letter-spacing:-.055em}
.p{font:800 50px/1.1 H;letter-spacing:-.045em}.t{font:900 150px/.98 H;letter-spacing:-.062em;padding:6px 20px 34px;white-space:nowrap;-webkit-background-clip:text;color:transparent;margin-top:-4px}
.t span{display:inline-block}.s{position:absolute;left:0;right:0;bottom:54px;text-align:center;font:800 32px H;letter-spacing:-.03em}
section:after{content:"";position:absolute;inset:0;background:url(grao.png);mix-blend-mode:overlay;opacity:.30}'''
# (linha 1, frase, topo, cor de cima, cor de baixo, mistura)
P=[("ninguém levou fé na gente,","a gente levou.",196,"rgba(96,30,8,.95)","rgba(150,58,16,.42)","multiply",""),
("riram do sonho dele,","eles embarcaram.",170,"rgba(8,18,84,.95)","rgba(14,34,130,.62)","multiply",""),
("o caminho era longo,","a conversa também.",84,"rgba(255,250,205,1)","rgba(232,244,170,.62)","normal",""),
("e sendo honesto,","nem todo mundo fica.",250,"rgba(14,34,128,.95)","rgba(40,70,180,.40)","multiply",""),
("mas no meu pior dia,","você ficou.",62,"rgba(38,36,50,.96)","rgba(70,74,92,.58)","multiply",""),
("chegar foi bom,","chegar junto<br>foi melhor.",92,"rgba(18,58,104,.95)","rgba(60,120,170,.45)","multiply","siga @darkgoodvibes")]
h=''
for i,(a,b,y,c1,c2,mb,s) in enumerate(P):
    h+=f'<section id=s{i+1}><img src=c5/{i+1}.png><div class=x style="top:{y}px;mix-blend-mode:{mb}"><div class=p style="color:{c1}">{a}</div><div class=t style="background-image:linear-gradient(180deg,{c1} 22%,{c2} 88%)"><span>{b}</span></div></div>'+(f'<div class=s style="color:#fff;right:auto;width:470px;left:0">{s}</div>' if s else '')+'</section>'
js='''document.fonts.ready.then(()=>{document.querySelectorAll('.t').forEach(t=>{const e=t.firstElementChild;let f=150;const lim=t.innerHTML.includes('<br>')?860:t.innerHTML.includes('ficou')?800:930;f=Math.min(205,150*lim/e.offsetWidth);t.style.fontSize=f+'px'});document.body.dataset.ready=1})'''
open('cinco.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}<script>{js}</script>')
