from comum import *
R='#de2624';B='#1e48b0'
css=ff('Stint','stint-ultra-condensed/package/files/stint-ultra-condensed-latin-400-normal.woff2')+dm()+f'''
.h{{font-family:Stint;color:{R};line-height:.86;letter-spacing:-.005em;-webkit-text-stroke:2.5px currentColor}}.b{{color:{B}}}.r{{color:{R}}}
.s{{font:500 27px/1.3 DM;letter-spacing:-.02em;color:{B}}}section{{background:#f6f4ef}}img{{mix-blend-mode:normal}}'''
G=grao(.09,'multiply')
def im(k,w,x,y): return f'<img class=a src=cut/{k}.png style="width:{w}px;left:{x}px;top:{y}px">'
s=[]
s.append(f'''<div class="t h" style="left:52px;top:44px;font-size:350px">Saudade</div><div class="t h b" style="left:58px;top:348px;font-size:118px">de quem ainda tá vivo.</div>{im('b1',1240,-60,150)}''')
s.append(f'''<div class="t h" style="left:52px;top:52px;font-size:236px">Não teve briga.</div><div class="t h b" style="left:56px;top:270px;font-size:124px">Só foi ficando pra depois.</div>{im('b2',1300,-112,-420)}''')
s.append(f'''{im('b3',1454,-170,0)}<div class="t h" style="left:60px;top:128px;font-size:148px;color:#f6f4ef">Sei que você<br>tá bem</div><div class="t h" style="left:62px;top:384px;font-size:88px;color:#f6f4ef">pelos stories.</div>''')
s.append(f'''{im('b4',1190,-60,-40)}<div class="t h b" style="left:470px;top:70px;font-size:128px">E sendo honesto,</div><div class="t h" style="left:470px;top:990px;font-size:172px">eu também<br>parei de ligar.</div>''')
s.append(f'''<div class="t h" style="left:52px;top:48px;font-size:196px">Mas ainda guardo</div><div class="t h b" style="left:56px;top:226px;font-size:112px">a piada que só a gente entende.</div>{im('b5',1500,-262,170)}''')
s.append(f'''<div class="t h" style="left:52px;top:48px;font-size:330px">Manda</div><div class="t h b" style="left:56px;top:350px;font-size:330px">um oi.</div><div class="t s" style="left:62px;top:664px;font-size:32px">siga<br><b>@darkgoodvibes</b></div>{im('b6',1330,-30,150)}''')
salva('b',css,''.join(f'<section>{x}{G}</section>' for x in s))
