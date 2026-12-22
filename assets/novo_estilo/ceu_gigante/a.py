from comum import *
import os
def P(k): return f'up/{k}.png' if os.path.exists(f'up/{k}.png') else f'src/{k}.png'
css=fig()+ff('Fig','figtree/package/files/figtree-latin-800-normal.woff2',800)+'''
.p{font:600 40px/1 Fig;letter-spacing:-.045em}.g{font:800 118px/.86 Fig;letter-spacing:-.065em}
.bg{position:absolute;inset:0;background-repeat:no-repeat}.v{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(255,255,255,.10),rgba(255,255,255,0) 55%),linear-gradient(180deg,rgba(255,255,255,0) 70%,rgba(20,40,80,.18))}'''
def sl(k,size,pos,txt,sat=1.0):
    return f'''<section><div class=bg style="background-image:url({P(k)});background-size:{size};background-position:{pos};filter:saturate({sat}) contrast(1.03)"></div><div class=bg style="background-image:url({P(k)});background-size:{size};background-position:{pos};filter:blur(26px) brightness(1.15);opacity:.32;mix-blend-mode:screen"></div><div class=v></div>{txt}{grao(.34)}</section>'''
def tx(x,y,p,g,c,gs=118,ps=40,al='left',op=.86):
    return f'<div class=t style="{"left" if al!="right" else "right"}:{x}px;top:{y}px;color:{c};opacity:{op};text-align:{al}"><div class=p style="font-size:{ps}px;padding:0 .12em .16em">{p}</div><div class=g style="font-size:{gs}px">{g}</div></div>'
s=[sl('a1','auto 1350px','-640px 0',tx(300,310,'dá pra ir','devagar.','#2f74cc',136,48)),
 sl('a2','1080px auto','0 -470px',tx(290,300,'nem todo mundo saiu','do mesmo<br>lugar.','#2b78cf',118,46)),
 sl('a3','1080px auto','0 -400px',tx(300,330,'parar pra respirar','não é<br>desistir.','#3a6fc0',122,46)),
 sl('a4','1080px auto','0 -60px',tx(70,250,'e sendo honesto,','eu também<br>me comparo.','#35697b',112,46)),
 sl('a5','1080px auto','0 -570px',tx(64,300,'mas olha o tamanho do céu.','teu atraso<br>é pequeno.','#ffffff',112,44,'right',.95)),
 sl('a7','1080px auto','0 -130px',tx(70,96,'quem chega depois','também<br>chega.','#ffffff',136,48,op=.92)+'<div class=t style="right:70px;bottom:64px;text-align:right;color:#fff;font:600 34px/1.15 Fig;letter-spacing:-.03em;opacity:.95">siga<br><b style="font-weight:800">@darkgoodvibes</b></div>')]
salva('a',css,''.join(s))
