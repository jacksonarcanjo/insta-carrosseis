# nº 2: frase andando em cima do contorno do cenário (cenas oficiais do Ghibli)
import json,numpy as np
from PIL import Image,ImageFilter
W,H=1080,1350
rng=np.random.default_rng(7)
def monta(k,x0,esc,base,topo='espelho',fundo=None,esc_topo=1.0,cor=None,n=70,lim=None,nuvem=None):
    """x0: 1a coluna da cena; esc: escala; base: y do slide onde a cena termina"""
    m=Image.open(f'gh/{k}.jpg').convert('RGB');w=round(W/esc);m=m.crop((x0,3,x0+w,m.height-3)).resize((W,round((m.height-6)*esc)),3)
    a=np.asarray(m,float);h=a.shape[0];t=base-h;o=np.zeros((H,W,3))
    o[t:base]=a[:min(h,H-t)] if base<=H else a[:H-t]
    if t>0:
        if topo=='liso':      # céu liso: cor da 1a linha borrada + degradê
            l=np.asarray(m.crop((0,0,W,26)).resize((W,1),2).filter(ImageFilter.GaussianBlur(60)),float)[0]
            g=np.linspace(1,0,t)[:,None,None];o[:t]=l[None]*(1-g*.16)
            n=min(n,h);v=np.linspace(0,1,n)[:,None,None];o[t:t+n]=l[None]*(1-v)+o[t:t+n]*v if cor is None else o[t:t+n]
        else:
            c=m.crop((0,0,W,lim or min(t,h)))
            e=np.asarray(c,float);q=[];k2=0
            while sum(len(v) for v in q)<t: q.insert(0,e[::-1] if k2%2==0 else e);k2+=1
            o[:t]=np.concatenate(q)[-t:]
            g=np.linspace(1,0,t)[:,None,None];o[:t]*=(1-g*(1-esc_topo))
    if nuvem:
        from scipy.ndimage import gaussian_filter as gf
        k2,(l,u,r,d),z,cx,cy=nuvem
        c=Image.open(f'gh/{k2}.jpg').convert('RGB').crop((l,u,r,d));c=c.resize((round(c.width*z),round(c.height*z)),3)
        v=np.asarray(c,float);al=np.clip((v[...,0]-62)/70,0,1)                       # céu tem pouco vermelho
        azul=o[t+4:t+30,30:140].reshape(-1,3).mean(0);cinza=o[t+4:t+30,430:700].reshape(-1,3).mean(0)
        o[:t]=azul*np.linspace(.93,1,t)[:,None,None]
        lu=v.mean(-1,keepdims=True)/255;v2=cinza*(.62+.62*lu)+np.array([26,22,14])*np.clip(lu-.72,0,1)*3
        yy=np.arange(v.shape[0])[:,None]+cy;al=al*np.clip((t+16-yy)/70,0,1) if False else al
        L=np.zeros((H,W,3));A=np.zeros((H,W));x1,y1=max(cx,0),max(cy,0);x2,y2=min(W,cx+v.shape[1]),min(H,cy+v.shape[0])
        L[y1:y2,x1:x2]=v2[y1-cy:y2-cy,x1-cx:x2-cx];A[y1:y2,x1:x2]=al[y1-cy:y2-cy,x1-cx:x2-cx]
        X_=np.arange(W)[None];Y_=np.arange(H)[:,None];A=A*(1-1/(1+np.exp(-(262-X_)/9))*np.clip((Y_-(t-64+(262-X_)*-.25))/46,0,1))
        q=np.clip((t-np.arange(H))/46,0,1)[:,None,None]                               # vira o cinza da nuvem da cena perto da emenda
        o[t:t+3]=o[t+3:t+4]
        base_=np.asarray(Image.fromarray(o[t+3:t+6].mean(0,keepdims=True).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)),float)
        o[:t]=o[:t]*(1-A[:t,:,None])+L[:t]*A[:t,:,None]
        o[:t]=o[:t]*q[:t]+base_*(1-q[:t])
    if base<H:
        l=np.asarray(m.crop((0,m.height-26,W,m.height)).resize((W,1),2).filter(ImageFilter.GaussianBlur(60)),float)[0]
        o[base:]=l[None]*np.linspace(1,.8,H-base)[:,None,None]
        n=90;v=np.linspace(0,1,n)[:,None,None];o[base-n:base]=o[base-n:base]*(1-v)+l[None]*v
    # tom de foto antiga da ref: sombra esverdeada, luz quente, grão
    x=o/255;x=x*np.array([1.03,1.0,.95])+np.array([0,.012,.01])*(1-x);x=np.clip(x,0,1);x=x+.07*(x-.5)
    gr=rng.normal(0,1,(H,W));gr=np.asarray(Image.fromarray(((gr*30+128).clip(0,255)).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)),float)/255-.5
    x+=gr[...,None]*.19
    return Image.fromarray((x.clip(0,1)*255).astype('uint8')),(x0,esc,t)
P=[
 dict(k='totoro040',x0=830,esc=1.0,base=H,topo='liso',cor='#0b0b0b',
  pts=[(926,500),(934,404),(976,318),(1050,270),(1140,256),(1230,250),(1310,236),(1380,236),(1460,268),(1550,312),(1650,340),(1770,352),(1888,346)],
  f=[('se',1.35),('perder',1.1),('também',.95),('é',1.0),('caminho',1.6)]),
 dict(k='chihiro020',x0=400,esc=1.0,base=H,topo='liso',n=34,cor='#0b0b0b',
  pts=[(424,300),(540,296),(640,256),(730,176),(800,64),(870,-26),(950,-32),(1030,50),(1100,164),(1190,240),(1310,280),(1456,300)],
  f=[('a gente',1.0),('sai',1.0),('com um',.92),('plano',1.4),('e ele',1.0),('acaba',1.25),('no meio',.95),('da',.92),('ponte',1.45)]),
 dict(k='howl049',x0=560,esc=.98,base=H,topo='liso',cor='#0b0b0b',
  pts=[(628,440),(664,330),(730,180),(806,50),(890,-26),(980,-14),(1070,40),(1170,62),(1270,36),(1360,20),(1446,80),(1520,200),(1570,320),(1606,430)],
  f=[('aí',1.25),('você',1.0),('vai',.95),('andando',1.35),('sem',.95),('saber',1.05),('direito',.95),('pra',.95),('onde',1.5)]),
 dict(k='majo011',x0=40,esc=.585,base=1090,topo='liso',cor='#f6ead0',
  pts=[(110,790),(270,746),(420,640),(530,490),(610,310),(690,120),(780,-20),(880,-64),(980,-6),(1064,150),(1160,276),(1290,326),(1460,322),(1640,318),(1780,340)],
  f=[('e',1.0),('sendo',1.05),('honesto',1.35),('dá',1.0),('medo',1.35),('não',1.0),('enxergar',1.05),('o',1.0),('fim',1.7)]),
 dict(k='totoro024',x0=440,esc=.86,base=H,topo='espelho',lim=205,esc_topo=.3,cor='#fff3d6',
  pts=[(466,556),(600,548),(720,512),(820,430),(900,320),(1000,250),(1110,226),(1220,232),(1330,206),(1430,186),(1540,206),(1650,262)],
  f=[('mas foi',1.0),('num',.95),('desvio',1.5),('que eu',.95),('achei',1.25),('o que',.95),('nem',1.0),('procurava',1.25)]),
 dict(k='kazetachinu024',x0=690,esc=1.0,base=H,topo='liso',n=2,cor='#0b0b0b',nuvem=('kazetachinu022',(170,0,1060,470),1.0,256,-50),
  pts=[(736,440),(784,330),(856,232),(944,144),(1034,44),(1134,-32),(1260,-58),(1390,-40),(1500,22),(1584,130),(1650,256),(1706,370)],
  f=[('uma',.95),('hora',1.05),('você',.95),('olha',1.05),('pra',.95),('trás',1.4),('e',.95),('vê',1.05),('que',.95),('andou',1.65)]),
]
if __name__=='__main__':
    S=[]
    for i,p in enumerate(P,1):
        m,(x0,e,t)=monta(p['k'],p['x0'],p['esc'],p['base'],p['topo'],esc_topo=p.get('esc_topo',1.0),**{z:p[z] for z in('n','lim','nuvem') if z in p});m.save(f'k2/{i}.png')
        S.append(dict(cor=p['cor'],f=p['f'],pts=[(round((x-x0)*e,1),round((y-3)*e+t,1)) for x,y in p['pts']]))
    F='/tmp/claude-0/s/348437301764/scratchpad/fonts/'
    js=r'''
const NS='http://www.w3.org/2000/svg';
function caminho(p){let d=`M${p[0]}`;for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c,t=.17;d+=` C${b[0]+(c[0]-a[0])*t},${b[1]+(c[1]-a[1])*t} ${c[0]-(e[0]-b[0])*t},${c[1]-(e[1]-b[1])*t} ${c[0]},${c[1]}`}return d}
document.fonts.ready.then(()=>{S.forEach((s,i)=>{const v=document.querySelector('#s'+(i+1)+' svg');
 const pa=document.createElementNS(NS,'path');pa.id='p'+i;pa.setAttribute('d',caminho(s.pts));pa.setAttribute('fill','none');if(GUIA)pa.setAttribute('stroke','red');v.append(pa);const L=pa.getTotalLength();
 const T=s.f.map(([w,k])=>{const t=document.createElementNS(NS,'text');t.setAttribute('fill',s.cor);const q=document.createElementNS(NS,'textPath');q.setAttribute('href','#p'+i);q.textContent=w;t.append(q);v.append(t);return{t,q,k}});
 const por=(z)=>{let x=0;T.forEach((o,j)=>{const f=z*o.k;o.t.setAttribute('font-size',f);o.w=f*o.b;o.x=x;x+=o.w+(j<T.length-1?z*.2*Math.max(1,(o.k+T[j+1].k)/2):0)});return x};
 T.forEach(o=>{const u=document.createElementNS(NS,'text');u.setAttribute('font-size',100);u.textContent=o.q.textContent;v.append(u);o.b=u.getComputedTextLength()/100;u.remove()});
 let a=20,b=200;for(let n=0;n<30;n++){const m=(a+b)/2;por(m)<L-6?a=m:b=m}a=Math.min(a,s.max||999);const X=por(a);T.forEach(o=>o.q.setAttribute('startOffset',o.x+(L-X)/2));s.z=a});
document.body.dataset.ready=1;console.log(S.map(s=>s.z.toFixed(0)).join(' '))})'''
    import sys
    G='true' if 'guia' in sys.argv else 'false'
    h=f'''<meta charset=utf8><style>@font-face{{font-family:G;font-weight:900;src:url(file://{F}schibsted-grotesk/package/files/schibsted-grotesk-latin-900-normal.woff2)}}@font-face{{font-family:G;font-weight:700;src:url(file://{F}schibsted-grotesk/package/files/schibsted-grotesk-latin-700-normal.woff2)}}
*{{margin:0}}section{{position:relative;width:1080px;height:1350px;overflow:hidden}}section>img{{position:absolute;inset:0;width:100%}}svg{{position:absolute;inset:0;overflow:visible}}svg text{{font-family:G;font-weight:900;letter-spacing:-.005em}}.s{{position:absolute;left:0;right:0;bottom:62px;text-align:center;font:900 40px G;letter-spacing:-.02em;color:#fff}}</style>'''
    for i in range(1,7):
        h+=f'<section id=s{i}><img src=k2/{i}.png><svg width=1080 height=1350></svg>'+('<div class=s>siga @darkgoodvibes</div>' if i==6 else '')+'</section>'
    open('contorno.html','w').write(h+f'<script>const GUIA={G};const S={json.dumps(S)};{js}</script>')
