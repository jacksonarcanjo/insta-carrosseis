import sys;sys.path.insert(0,'.')
from cena import pagina
T=lambda *l:[(t,z,'A','') for t,z in l]
n=dict(ch='#0b2a8f',ch2='#050e3d',fa='#25aaff',fa2='#1277f0',tx='#d6f4ff')
g=dict(ch='#4a1fa0',ch2='#1c0a4a',fa='#ff8fe0',fa2='#e35fd0',tx='#ffe6fb')
l=dict(ch='#a3121c',ch2='#4a0510',fa='#ff5f38',fa2='#f0341f',tx='#ffeeda')
h=dict(ch='#0b6b4e',ch2='#04352a',fa='#4be39a',fa2='#22c47f',tx='#eafff0')
t=dict(ch='#a01762',ch2='#4d0830',fa='#ff9cc2',fa2='#ff74a8',tx='#fff0f6')
f=dict(ch='#c77a0a',ch2='#7a4200',fa='#ffd94f',fa2='#ffc21f',tx='#fff8df')
D=[dict(n,p='p1',s='s1',ph=690,sh=1300,ox=265,oy=790,rz=36,sx=-48,sy=0,bw=620,txt=T(('CANSADO DE',142),('PARECER BEM',142))),
 dict(g,p='p2',s='s2',ph=690,sh=640,ox=810,oy=790,rz=-36,esp=1,sx=20,bw=640,txt=T(('DIGO QUE',142),('É SÓ SONO',142))),
 dict(l,p='p3',s='s3',ph=690,sh=690,ox=270,oy=780,rz=36,sx=-10,sy=-10,bw=640,txt=T(('FAÇO TODO',142),('MUNDO RIR',142))),
 dict(h,p='p4',s='s4',ph=690,sh=560,est=1.02,ox=830,oy=790,rz=-36,esp=1,sx=30,sy=20,bw=640,txt=T(('E SENDO HONESTO,',96),('TEM DIA QUE É',96),('DE VERDADE',96))),
 dict(t,gap=-95,p='p5',s='s5',ph=640,sh=610,sy=-10,ox=285,oy=790,rz=36,bw=660,txt=T(('QUEM TE AMA',142),('ABRAÇA A SOMBRA',142))),
 dict(f,gap=60,p='p6',s='s6',ph=560,sh=600,ox=830,oy=740,rz=-36,esp=1,sx=-20,bw=660,txt=T(('HOJE NÃO PRECISA',142),('PARECER NADA',142)),ex='<div class=siga style="left:60px;bottom:54px;color:#4a2500">siga <b>@darkgoodvibes</b></div>')]
pagina(D,'final.html')
