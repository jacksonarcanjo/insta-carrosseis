F='/tmp/claude-0/s/348437301764/scratchpad/fonts/'
T=[(('GENTE QUE','TE MUDOU'),'e nem ficou sabendo',94,'20,60,110'),
   (('QUEM','ACREDITOU'),'quando nem você acreditava',84,'60,16,24'),
   (('QUEM FICOU','POUCO'),'e mudou o caminho inteiro',118,'30,16,70'),
   (('QUEM','MACHUCOU'),'e sendo honesto, esse também te mudou',118,'110,46,14'),
   (('QUEM FOI','EMBORA'),'e deixou um sonho com você',58,'0,50,100'),
   (('E VOCÊ',),'também já mudou alguém<br>e nem ficou sabendo',112,'4,8,40')]
h=f'''<meta charset=utf8><style>@font-face{{font-family:E;font-weight:500;src:url(file://{F}eb-garamond/package/files/eb-garamond-latin-500-normal.woff2)}}@font-face{{font-family:E;font-weight:600;font-style:italic;src:url(file://{F}eb-garamond/package/files/eb-garamond-latin-600-italic.woff2)}}
*{{margin:0;box-sizing:border-box}}section{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:E;font-weight:500;text-align:center;color:#fff4d8}}section>img{{position:absolute;inset:0;width:100%}}
.v{{position:absolute;left:0;right:0;top:0;height:640px;background:radial-gradient(ellipse 62% 50% at 50% 42%,rgba(var(--c),.58),rgba(var(--c),.42) 48%,rgba(var(--c),0) 78%)}}
.t{{position:absolute;left:0;right:0;}}h1{{font-weight:500;font-size:106px;line-height:1.02;letter-spacing:.13em;padding-left:.13em;text-shadow:0 0 5px rgba(255,238,190,.55),0 0 26px rgba(255,226,160,.6),0 3px 14px rgba(var(--c),.75)}}
.l{{display:flex;align-items:center;justify-content:center;gap:16px;margin:16px auto 10px;width:560px;filter:drop-shadow(0 0 7px rgba(255,230,170,.8))}}.l i{{flex:1;height:2.5px;background:linear-gradient(90deg,transparent,#fff4d8)}}.l i:last-child{{transform:scaleX(-1)}}
p{{font-style:italic;font-weight:600;font-size:48px;color:#fffaea;line-height:1.12;text-shadow:0 0 12px rgba(255,232,180,.55),0 2px 7px rgb(var(--c)),0 0 5px rgb(var(--c)),0 0 16px rgb(var(--c))}}.s{{position:absolute;left:0;right:0;bottom:44px;font-style:italic;font-size:42px;text-shadow:0 0 12px rgba(255,232,180,.5),0 2px 8px #04082a,0 0 5px #04082a}}</style>'''
star='<svg width=26 height=26 viewBox="-13 -13 26 26"><path d="M0-12Q1.6-1.6 12 0Q1.6 1.6 0 12Q-1.6 1.6-12 0Q-1.6-1.6 0-12Z" fill="#fff4d8"/></svg>'
for i,(a,b,y,c) in enumerate(T,1):
    h+=f'<section id=s{i} style="--c:{c}"><img src=k1/{i}.png><div class=v></div><div class=t style="top:{y}px"><h1>{"<br>".join(a)}</h1><div class=l><i></i>{star}<i></i></div><p>{b}</p></div>'+('<div class=s>siga @darkgoodvibes</div>' if i==6 else '')+'</section>'
open('reflexo.html','w').write(h+'<script>document.fonts.ready.then(()=>document.body.dataset.ready=1)</script>')
