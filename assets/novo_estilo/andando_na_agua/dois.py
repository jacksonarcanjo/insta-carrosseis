import json
F='../fonts/'
def ff(n,p,w,st='normal'): return f"@font-face{{font-family:'{n}';src:url('{F}{p}');font-weight:{w};font-style:{st}}}"
css=ff('B','bodoni-moda/package/files/bodoni-moda-latin-600-normal.woff2',600)+ff('B','bodoni-moda/package/files/bodoni-moda-latin-600-italic.woff2',600,'italic')+ff('I','instrument-sans/package/files/instrument-sans-latin-600-italic.woff2',600,'italic')+ff('I','instrument-sans/package/files/instrument-sans-latin-600-normal.woff2',600)
css+='''*{margin:0;box-sizing:border-box}body{background:#333}section{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff}
section>img{position:absolute;inset:0;width:100%;height:100%}
.p{position:absolute;left:0;right:0;top:128px;text-align:center;font:italic 600 37px/1.15 I;letter-spacing:-.01em}
.t{position:absolute;left:50%;top:178px;white-space:nowrap;font:600 200px/1 B;transform-origin:50% 0;background:linear-gradient(180deg,#fff 35%,rgba(255,255,255,.80));-webkit-background-clip:text;color:transparent;padding:38px 14px 30px}
.t i{font-style:italic}.s{position:absolute;left:0;right:0;bottom:70px;text-align:center;font:600 30px I}
section:after{content:"";position:absolute;inset:0;background:url(grao.png);mix-blend-mode:overlay;opacity:.38}'''
P=[("aprendendo a ficar","S<i>O</i>ZIN<i>H</i>O",""),("no começo o silêncio","<i>A</i>SSUST<i>A</i>",""),("e sendo honesto, tem dia que","FA<i>Z</i> FA<i>L</i>TA",""),("mas tem coisa que você só ouve no","S<i>I</i>LÊNC<i>I</i>O",""),("estar sozinho não é estar","V<i>A</i>Z<i>I</i>O",""),("você também é","COMP<i>A</i>NH<i>I</i>A","siga @darkgoodvibes")]
h=''.join(f'<section id=s{i+1}><img src=a/{i+1}.png><div class=p>{a}</div><div class=t>{b}</div>{f"<div class=s>{c}</div>" if c else ""}</section>' for i,(a,b,c) in enumerate(P))
js='''document.fonts.ready.then(()=>{document.querySelectorAll('.t').forEach(t=>{const w=t.offsetWidth-28;const sx=Math.min(.74,860/w);t.style.marginLeft=(-t.offsetWidth/2)+'px';t.style.transform=`scale(${sx},${Math.min(1.22,sx*2.05)})`});document.body.dataset.ready=1})'''
open('dois.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}<script>{js}</script>')
