import os,glob
F='/tmp/claude-0/s/348437301764/scratchpad/fonts/'
def ff(n,p,w=400,st='normal'):
    p=F+p; assert os.path.exists(p),p
    return f"@font-face{{font-family:'{n}';src:url(file://{p});font-weight:{w};font-style:{st}}}"
def dm(ws=(400,500,600,700)): return ''.join(ff('DM',f'dm-sans/package/files/dm-sans-latin-{w}-normal.woff2',w) for w in ws)
def fig(ws=(400,500,600,700)): return ''.join(ff('Fig',f'figtree/package/files/figtree-latin-{w}-normal.woff2',w) for w in ws)
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px}section{position:relative;width:1080px;height:1350px;overflow:hidden;-webkit-font-smoothing:antialiased}.a{position:absolute}.t{position:absolute;white-space:nowrap}'''
GR='''<svg width=0 height=0 style="position:absolute"><filter id=gr x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".8" numOctaves=2 seed=4 /><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  1.6 0 0 0 -.62"/></filter><filter id=gn x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".75" numOctaves=2 seed=9 /><feColorMatrix type=saturate values=0 /><feComponentTransfer><feFuncA type=linear slope=0 intercept=1 /></feComponentTransfer></filter></svg>'''
def grao(op=.22,mode='overlay'): return f'<div class=a style="inset:0;filter:url(#gn);opacity:{op};mix-blend-mode:{mode}"></div>'
def salva(n,css,body): open(n+'.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}{BASE}</style>{GR}{body}<script>document.fonts.ready.then(()=>document.body.dataset.ready=1)</script>')
