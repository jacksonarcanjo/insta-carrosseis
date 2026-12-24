F='../fonts/'
def ff(n,p,w,st='normal'): return f"@font-face{{font-family:'{n}';src:url('{F}{p}');font-weight:{w};font-style:{st}}}"
css=ff('V','vujahday-script/package/files/vujahday-script-latin-400-normal.woff2',400)+ff('T','forum/package/files/forum-latin-400-normal.woff2',400)
css+='''*{margin:0;box-sizing:border-box}body{background:#333}section{width:1080px;height:1350px;position:relative;overflow:hidden}
section>img{position:absolute;inset:0;width:100%;height:100%}
.c{position:absolute;top:74px;left:96px;right:96px;display:flex;justify-content:space-between;font:400 38px T;color:#fff;text-shadow:0 0 18px rgba(0,0,0,.45)}
.t{position:absolute;left:0;right:0;transform-origin:50% 50%;transform:rotate(-7deg)}
.t span{position:absolute;white-space:nowrap;font:400 260px/1 V}
.s{position:absolute;left:0;right:0;bottom:78px;text-align:center;font:400 36px T;color:#fff;text-shadow:0 0 14px rgba(0,0,0,.6)}'''
# colunas, linhas (texto, x, y, corpo), cor, brilho
P=[(("te disseram","quando","criança"),[("Engole",80,772,300),("o choro",290,1030,315)],"#8FF0FF","#19b9e6",""),
(("você","engoliu","mas"),[("Ele não",80,170,330),("some",430,390,350)],"#D9FFE4","#3be39a",""),
(("com","os","anos"),[("Vira",90,700,330),("silêncio",215,975,350)],"#FFB3A6","#ff3a48",""),
(("e","sendo","honesto"),[("Chorar",80,745,250),("nem sempre",200,935,250),("resolve",420,1100,250)],"#BFE0FF","#4a8cff",""),
(("mas","com alguém","do lado"),[("Alivia",130,900,440)],"#FFF3C2","#ff9d2e",""),
(("hoje","você","pode"),[("Deixar",80,700,360),("cair",410,905,380)],"#FFE6B8","#ff7fb0","siga @darkgoodvibes")]
h=''
for i,(c,L,cor,br,s) in enumerate(P):
    sp=''.join(f'<span style="left:{x}px;top:{y}px;font-size:{f}px">{t}</span>' for t,x,y,f in L)
    h+=f'<section id=s{i+1}><img src=c4/{i+1}.png><div class=t style="top:0;height:1350px;color:{cor};text-shadow:0 0 14px {br}99,0 0 60px {br}55,0 3px 22px rgba(0,0,0,.45);-webkit-text-stroke:1.2px {cor}">{sp}</div><div class=c>'+''.join(f'<b style="font-weight:400">{w}</b>' for w in c)+'</div>'+(f'<div class=s>{s}</div>' if s else '')+'</section>'
js="document.fonts.ready.then(()=>{document.querySelectorAll('.t span').forEach(e=>{const m=950-e.offsetLeft;const k=Math.min(1,m/e.offsetWidth);e.style.fontSize=parseFloat(e.style.fontSize)*k+'px'});document.body.dataset.ready=1})"
open('quatro.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}<script>{js}</script>')
