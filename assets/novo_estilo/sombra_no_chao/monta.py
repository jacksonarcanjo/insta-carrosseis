from prep import *
from PIL import ImageDraw
import os;os.makedirs('g',exist_ok=True)
def balanco(out,a,e):
    h,w=a.shape;k=h/1000;up=int(1100*k);O=np.zeros((h+up,w,3));O[:]=e;O[up:]=out;A=np.zeros((h+up,w));A[up:]=a
    m=Image.new('L',(w,h+up),0);d=ImageDraw.Draw(m)
    d.rounded_rectangle([22*k,up+560*k,694*k,up+640*k],8,fill=255)
    for x in(118,604):d.line([(x*k,0),(x*k,up+600*k)],fill=255,width=int(17*k))
    m=np.asarray(m)/255.;return O,np.maximum(A,m)
R={}
C=dict(
 n=dict(amb='#0a1f7a',luz='#a8e0ff',e='#081040',m='#1b2f93',ac='#ff5a24'),
 g=dict(amb='#2a0d66',luz='#ffc9f2',e='#1d0a47',m='#4a1f96',ac='#8ff4ff'),
 l=dict(amb='#6a0a18',luz='#ffd9b8',e='#2a0410',m='#6b1022',ac='#ffb02e'),
 h=dict(amb='#064a38',luz='#d2ffd9',e='#04261f',m='#0d5a45',ac='#ff7a1f'),
 t=dict(amb='#5c0c3c',luz='#ffe0ea',e='#33051f',m='#7a1450',ac='#14b58a'),
 f=dict(amb='#7a4300',luz='#fff2c4',e='#4a2500',m='#a86410',ac='#fff0c2'))
def P(n,k,c,H=1300,mix=.24,fl=False,sat=1.3):print(n,figura(k,n,H,C[c]['amb'],C[c]['luz'],mix,fl,sat))
def Q(n,k,c,regra,H=1200,fl=False,ex=None,niv=(.16,.45)):print(n,sombra(k,n,H,C[c]['e'],C[c]['m'],C[c]['ac'],regra,fl,ex,niv))
P('p1','c3-12','n');Q('s1','nswf','n',[(8,40,.55,.4)],ex=balanco,niv=(.2,.5))
P('p2','c1-9','g',sat=1.2,mix=.2);Q('s2','d5-10','g',[(0,360,-1,.80)],niv=(.10,.20))
P('p3','d2-6','l');Q('s3','d3-1','l',[(340,20,.5,.25)])
P('p4','h4-6','h',mix=.18);Q('s4','h4-7','h',[(8,34,.6,.55)])
P('p5','c5-10','t',mix=.18);Q('s5','d10-10','t',[(130,195,.35,.2)])
P('p6','d6-0','f',mix=.14,sat=1.15);Q('s6','d6-0','f',[(0,360,-1,2)],niv=(.3,.7))
