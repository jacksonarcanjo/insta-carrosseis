exec(open('ass.py').read().split("simples('ka-5'")[0])
# --- Itadori de olhos fechados
m=gam(Image.open('o/ib-13.img').convert('RGB'),.62,1.25,(1.05,1,.95));W,H=m.size;T,E=70,150
q=np.asarray(m).astype(float);C=np.zeros((H+T+E,W,3));C[T:T+H]=q;row=gaussian_filter(q[-14:-4].mean(0),(9,0));C[T+H:]=row
yy=np.arange(H)[:,None];C=Image.fromarray(C.astype('uint8'))
A=np.asarray(Image.open('cut/ib-13_m.png').convert('L')).astype(float).copy()
hd=np.asarray(poly((W,H),[(330,0),(880,0),(1010,60),(990,150),(990,260),(930,330),(905,480),(860,620),(780,690),(620,725),(460,690),(400,620),(350,480),(320,330),(245,270),(240,150),(270,60)]))/255.
A=np.clip((A-90)*255/90,0,255)*hd
body=np.asarray(poly((W,H+E),[(320,300),(285,312),(258,328),(236,352),(214,398),(198,440),(160,470),(104,560),(48,690),(8,801),(-30,960),(1240,960),(1196,801),(1150,690),(1098,560),(1064,470),(1050,430),(1026,385),(1000,350),(968,322),(930,300),(905,286),(880,300)]))
M=np.zeros((H+T+E,W));M[T:T+H]=A;M[T:]=np.maximum(M[T:],body)
hc=tuple(int(v) for v in np.median(q[8:30,500:700].reshape(-1,3),0));cr=(247,214,196)
Z=C.resize((W*3,C.height*3),Image.LANCZOS);MZ=Image.fromarray(M.astype('uint8')).resize(Z.size,Image.LANCZOS);d=ImageDraw.Draw(Z);dm=ImageDraw.Draw(MZ)
s3=lambda P:[(x*3,y*3) for x,y in P]
def qb(p,c,r,n=10): return [((1-t)**2*p[0]+2*t*(1-t)*c[0]+t*t*r[0],(1-t)**2*p[1]+2*t*(1-t)*c[1]+t*t*r[1]) for t in np.linspace(0,1,n)]
# laminas curvas: base esquerda, ponta, base direita
B=[(338,402,322,-20),(392,470,372,-50),(372,430,352,-34),(700,775,800,-50),(785,846,850,-38),(815,872,884,-16),(640,716,716,-62),(448,528,444,-60),(500,590,524,-46),(560,662,612,-68)]
ink=(96,58,74)
def lam(l,r,tx,ty,f,dy=0):
    lean=tx-(l+r)/2;tip=(tx,T+ty+dy);return qb((l,T+16),(l+lean*.15+4,T+ty*.35),tip)+qb(tip,(r+lean*.25-6,T+ty*.30),(r,T+16))
for l,r,tx,ty in B:
    P=lam(l,r,tx,ty,1);d.polygon(s3(P),fill=cr);d.line(s3(P),fill=ink,width=6,joint='curve');dm.polygon(s3(P),fill=255);dm.line(s3(P),fill=255,width=6)
for l,r,tx,ty in B:
    if l<350 or r>840: continue
    c=(l+r)/2;P=lam(l+7,r-7,c+(tx-c)*.55,ty*.50,1);d.polygon(s3(P),fill=hc)
d.polygon(s3([(384,T+2),(826,T+2),(812,T+16),(398,T+16)]),fill=hc);dm.rectangle([(366)*3,(T+2)*3,(842)*3,(T+15)*3],fill=255)
sai('ib-13',Z.resize(C.size,Image.LANCZOS),MZ.resize(C.size,Image.LANCZOS))
# --- Naruto: tira o fundo atras da gola
f=Image.open('cut/na-7.png');q=np.asarray(f).copy();h,w=q.shape[:2];k=1/.4447
P=[(240,700),(150,912),(274,908),(281,828),(302,828),(296,780),(246,716)];pm=np.asarray(poly((w,h),[(x*k,(y-640)*k+.38*h) for x,y in P]))>128
P2=[(505,770),(505,832),(552,832),(560,790)];p2=np.asarray(poly((w,h),[(x*k,(y-640)*k+.38*h) for x,y in P2]))>128
r,g,b=[q[...,i].astype(int) for i in range(3)];kill=(pm&(r-b<62))|(p2&(r-b<40));kill=gaussian_filter(kill.astype(float),2.2)
hm=gaussian_filter(((r-b>70)&(g>r*.86)&(np.arange(h)[:,None]<h*.55)).astype(float),1.5)[...,None];rgb=q[...,:3].astype(float);q[...,:3]=np.clip(rgb*(1-hm)+(rgb*np.array([1.06,.90,.80])+np.array([10,0,0]))*hm,0,255);al=q[...,3]*np.clip(1-kill*1.4,0,1);q[...,3]=big(al.astype('uint8'));Image.fromarray(q).save('cut/na-7b.png')
# --- Frieren: contorno direito à mão
a=np.asarray(Image.open('cut/fa-4_m.png').convert('L')).copy();h,w=a.shape
R=[(0,0),(700,0),(712,95),(722,150),(740,200),(751,235),(757,270),(762,300),(768,346),(800,357),(824,363),(834,371),(834,378),(826,384),(800,391),(772,398),(775,430),(780,465),(786,496),(799,508),(810,532),(816,556),(812,584),(0,584)]
lim=np.asarray(poly((w,h),[(x-40 if x else 0,y) for x,y in R]))
sol=np.asarray(poly((w,h),[(700,300),(768,346),(800,357),(824,363),(834,371),(834,378),(826,384),(800,391),(772,398),(775,430),(780,465),(786,496),(799,508),(810,532),(816,556),(812,584),(700,584)] and [(x-40,y) for x,y in [(700,300),(768,346),(800,357),(824,363),(834,371),(834,378),(826,384),(800,391),(772,398),(775,430),(780,465),(786,496),(799,508),(810,532),(816,556),(812,584),(700,584)]]))
a=np.maximum(np.minimum(a,lim),sol);u=Image.open('up/fa-4.png').convert('RGB');a=np.asarray(Image.fromarray(big(a)).resize(u.size,Image.LANCZOS)).astype(float)
q=np.asarray(u).astype(int);YY,XX=np.mgrid[0:q.shape[0],0:q.shape[1]]/4.;XX=XX*w/(q.shape[1]/4)+40;z=(XX>764)&(YY>325)&(YY<405)
ku=z&(q[...,0]-q[...,1]<9)&(q.sum(-1)>330);ku=gaussian_filter(binary_dilation(ku,iterations=3).astype(float),1.5);sai('fa-4b',u,Image.fromarray((a*np.clip(1-ku*1.3,0,1)).astype('uint8')))

# Luffy: tira a bolha de agua da testa
f=Image.open('cut/lb-5.png').convert('RGBA');q=np.asarray(f).copy();print('lb',f.size)
import skimage.restoration as R,skimage.draw
a=q[...,3]>200;rgb=q[...,:3]
cx,cy=[int(v) for v in open('bolha.txt').read().split()]
x0,y0=cx-40,cy-40;sub=rgb[y0:y0+80,x0:x0+80];mk=np.zeros((80,80),bool);rr,cc=skimage.draw.disk((40,40),17);mk[rr,cc]=1
q[y0:y0+80,x0:x0+80,:3]=(R.inpaint_biharmonic(sub/255.,mk,channel_axis=-1).clip(0,1)*255).astype('uint8');Image.fromarray(q).save('cut/lb-5b.png')
