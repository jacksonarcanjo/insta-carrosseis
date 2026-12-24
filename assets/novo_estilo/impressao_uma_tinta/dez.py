F='../fonts/hanken-grotesk/package/files/hanken-grotesk-latin-'
css=''.join(f"@font-face{{font-family:H;src:url('{F}{w}-{s}.woff2');font-weight:{w};font-style:{s}}}" for w in(300,500,800,900) for s in('normal','italic'))
css+='''*{margin:0;box-sizing:border-box}body{background:#fff;color:#000;font-family:H}section{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff}
section>*{position:absolute}.ln{height:5px;background:#000}.pill{background:#000;color:#fff;font:italic 800 31px/46px H;border-radius:30px;width:196px;text-align:center;left:442px;top:36px}
.bars{display:flex;gap:7px;align-items:center;top:30px;height:58px}.bars i{background:#000;border-radius:8px;width:9px}
.im{width:1020px;height:412px;top:106px;object-fit:cover}.q{top:541px;left:46px;right:46px;display:flex;align-items:center;gap:18px;font:500 38px/1.1 H;letter-spacing:-.025em;white-space:nowrap}.q u{flex:1;height:4px;background:#000}
.q b{font-weight:900}.t{left:0;right:0;top:572px;text-align:center;font:italic 900 180px/1.12 H;letter-spacing:-.062em;white-space:nowrap}.t span{display:inline-block}
.pp{left:46px;right:46px;top:796px;font:500 38px/1.26 H;letter-spacing:-.018em;text-wrap:balance}.pp em{font-weight:800}
.th{width:420px;height:287px;top:998px}.g{top:998px;width:530px}.bar{height:26px;border:4px solid #000;border-radius:20px;position:relative}.bar:after{content:"";position:absolute;right:-2px;top:-2px;width:52px;height:22px;background:#000;border-radius:20px}
.w{font:300 78px/.98 H;letter-spacing:-.055em;padding:17px 0 20px;white-space:nowrap}.w i{font-weight:900}.as{display:flex;justify-content:space-between;align-items:center;font:900 0/1 H;margin-top:15px;height:52px}'''
P=[("03:00","Já <b>acabou</b>, mas eu ainda <i>tô lá</i>...","Pensar demais","A conversa terminou faz horas e ninguém mais lembra. Só a cabeça continua <em>repassando cena por cena</em>, procurando o erro.","A CABEÇA<br><i>NÃO CALA</i>"),
("03:17","A conversa <b>inteira</b>, com <i>todas</i> as respostas...","Ensaiei tudo","Cada frase pronta, cada reação possível, até o jeito de dar oi. Aí chegou a hora e <em>saiu outra coisa</em>.","E NA HORA<br><i>TRAVEI</i>"),
("03:42","<b>Trinta</b> finais ruins, <i>um</i> atrás do outro...","E se der errado","A mente inventa o pior antes de qualquer coisa acontecer. E o corpo <em>acredita em cada versão</em>.","NADA DISSO<br><i>ACONTECEU</i>"),
("04:05","E sendo <b>honesto</b>, pensar <i>também</i> protege...","Às vezes salva","Pensar antes já te livrou de muita besteira, e isso conta. O problema é quando <em>o freio vira a viagem inteira</em>.","SÓ QUE<br><i>COBRA CARO</i>"),
("04:30","<b>Só você</b> ainda tá <i>nessa</i> cena...","Ninguém reparou","Aquela frase estranha que você repete faz três dias, os outros <em>esqueceram em três minutos</em>.","TODO MUNDO<br><i>JÁ SEGUIU</i>"),
("06:00","Pode <b>soltar</b>, já <i>amanheceu</i>...","Já passou","Você não precisa resolver a vida toda hoje. A conversa acabou, o dia acabou, e <em>tá tudo bem deixar assim</em>.","SIGA<br><i>@darkgoodvibes</i>")]
h=''
for i,(a,q,t,p,w) in enumerate(P):
    e=i%2
    bars='<div class=bars style="'+('right:46px' if not e else 'left:46px;flex-direction:row-reverse')+'">'+''.join(f'<i style="height:{58-5*k}px"></i>' for k in range(10))+'</div>'
    l=('<div class=ln style="left:46px;width:380px;top:57px"></div><div class=ln style="left:654px;width:204px;top:57px"></div>' if not e else '<div class=ln style="left:222px;width:204px;top:57px"></div><div class=ln style="left:654px;width:380px;top:57px"></div>')
    im=f'<img class=im src=c10/a{i+1}.png style="'+('left:60px;border-radius:206px 0 0 206px' if not e else 'left:0;border-radius:0 206px 206px 0')+'">'
    ast='<div class=as>'+''.join(f'<svg width={s} height={s} viewBox="-10 -10 20 20">'+''.join(f'<rect x=-1.7 y=-10 width=3.4 height=20 transform="rotate({r})"/>' for r in(0,45,90,135))+'</svg>' for s in(52,44,37,30,24,19))+'</div>'
    h+=f'<section id=s{i+1}>{l}<div class=pill>{a}</div>{bars}{im}<div class=q><u></u><span>“{q}”</span><u></u></div><div class=t><span>{t}</span></div><p class=pp>{p}</p><img class=th src=c10/b{i+1}.png style="{"left:46px" if not e else "right:46px"}"><div class=g style="{"right:46px" if not e else "left:46px"}"><div class=bar></div><div class=w>{w}</div><div class=bar style="height:4px;border:0;background:#000"></div>{ast}</div></section>'
js="document.fonts.ready.then(()=>{document.querySelectorAll('.t span').forEach(e=>{const f=Math.min(192,180*985/e.offsetWidth);e.parentNode.style.fontSize=f+'px';e.parentNode.style.top=(690-f*.58)+'px'});document.querySelectorAll('.w').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const k=Math.min(1,525/r.getBoundingClientRect().width);e.style.fontSize=78*k+'px'});document.body.dataset.ready=1})"
open('dez.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}<script>{js}</script>')
