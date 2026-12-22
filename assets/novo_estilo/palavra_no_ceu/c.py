from comum import *
import os
def P(k): return f'up/{k}.png' if os.path.exists(f'up/{k}.png') else f'src/{k}.png'
PA='#e4e4e2'
css=fig()+ff('Mon','fontsource-montserrat-5.3.1/package/files/montserrat-latin-700-normal.woff2',700)+f'''section{{background:{PA}}}
.im{{position:absolute;left:36px;width:1008px;bottom:36px;background-repeat:no-repeat;overflow:hidden}}
.w{{position:absolute;white-space:nowrap;font:700 200px/1 Mon;letter-spacing:-.05em;color:{PA};-webkit-mask-image:linear-gradient(180deg,#000 45%,rgba(0,0,0,.62) 78%,rgba(0,0,0,.42))}}
.m{{position:absolute;display:flex;font:400 42px/1.1 Fig;letter-spacing:-.03em;color:#161616}}.m b{{font-weight:700;display:block}}'''
# w: largura-alvo da palavra ajustada via JS; meta: pares rótulo/valor
def sl(k,H,size,pos,word,meta,cut=None,ex='',sky=None):
    m=''.join(f'<div style="margin-right:64px"><b>{a}</b>{b}</div>' for a,b in meta)
    c=f'<div class=im style="height:{H}px;background-image:url(cut/{k}.png);background-size:{size};background-position:{pos}"></div>' if cut else ''
    top=1350-36-H
    return f'<section><div class=im style="height:{H}px;background-image:url({P(k)});background-size:{size};background-position:{pos}"></div>{('<div class=im style="height:'+str(H)+'px;background:linear-gradient(180deg,'+sky+' 0,'+sky+' 16%,transparent 44%);mix-blend-mode:multiply"></div>') if sky else ''}<div class=w data-w=1000 style="left:36px;top:{top}px">{word}</div>{c}<div class=m style="left:40px;top:{top-124}px">{m}</div>{ex}{grao(.30)}</section>'
s=[sl('c1',800,'auto 800px','-190px 0','LEVEZA',[('Pra quando:','2027.'),('Quantidade:','a que couber na mala.')],1),
 sl('c2',800,'auto 860px','-190px 0','CALMA',[('Horário:','antes das 8h.'),('Local:','dentro da cabeça.')],sky='#8fc4ea'),
 sl('c3',800,'auto 860px','-250px -60px','TEMPO',[('Pra gastar com:','quem eu gosto.'),('Hora de ir embora:','nenhuma.')]),
 sl('c4',800,'auto 860px','-255px -60px','CORAGEM',[('Pra falar:','não.'),('Sem falar:','desculpa.')],1,sky='#5f9bea'),
 sl('c5',800,'auto 860px','-140px -40px','SORTE',[('E sendo honesto:','um pouco de sorte também.')],sky='#7fb9ae'),
 sl('c6',800,'auto 860px','-250px -60px','DE NOVO',[('Meta:','tentar.'),('Siga:','@darkgoodvibes')],1,sky='#6f86c4')]
salva('c',css,''.join(s)+'''<script>document.fonts.ready.then(()=>{document.querySelectorAll('.w').forEach(e=>{const f=200*(+e.dataset.w)/e.getBoundingClientRect().width;e.style.fontSize=f+'px';e.style.marginTop=(-f*.152)+'px';e.style.marginLeft=(-f*.02)+'px'})})</script>''')
