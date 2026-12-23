exec(open('ass.py').read().split("simples('ka-5'")[0])
from rembg import new_session,remove
s=new_session('isnet-anime')
m=Image.open('o/na-7.img').convert('RGB').crop((330,0,950,669));n=gam(m,.7);a=(np.asarray(n)/255.-.5)*1.3+.5;n=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
w=Image.new('RGB',(m.width+80,m.height+40),n.getpixel((3,3)));w.paste(n,(40,40));a=np.asarray(remove(w,session=s,only_mask=True).crop((80,40,620,40+m.height)).convert('L'))
u=Image.open('up/na-7.png').convert('RGB');print(a.shape,u.size);sai('na-7',u,Image.fromarray(big(a)).resize(u.size,Image.LANCZOS))
f=Image.open('cut/fa-4.png');W,H=f.size;k=W/375
ex=Image.new('L',f.size,0);d=ImageDraw.Draw(ex)
d.polygon([(x*k,y*k) for x,y in[(327,10),(376,10),(376,168),(352,168),(346,130),(338,90),(330,58)]],fill=255);d.polygon([(x*k,y*k) for x,y in[(350,190),(376,184),(376,276),(357,276),(352,232),(347,212)]],fill=255)
al=np.asarray(f.getchannel('A')).copy();al[np.asarray(ex)>0]=0;f.putalpha(Image.fromarray(big(al)));f.save('cut/fa-4.png')
# Itadori ferido: pontas do cabelo
f=Image.open('cut/ib-7.png');W,H=f.size;C=Image.new('RGBA',(W,H+70),(0,0,0,0));C.paste(f,(0,70));al=np.asarray(f.getchannel('A'));xs=np.flatnonzero(al[2]>128);print('topo',xs.min(),xs.max());hc=tuple(int(v) for v in np.asarray(f)[8:30,(xs.min()+xs.max())//2-60:(xs.min()+xs.max())//2+60,:3].reshape(-1,3).mean(0))+(255,)
x0,x1=xs.min(),xs.max();n=5;pts=[(x0,73)];st=(x1-x0)/n;hs=[34,58,66,52,30]
for i in range(n):pts+=[(x0+st*(i+.42),70-hs[i]),(x0+st*(i+1),73-(10 if i<n-1 else 0))]
Z=Image.new('RGBA',(C.width*3,C.height*3),(0,0,0,0));d=ImageDraw.Draw(Z);q=[(x*3,y*3) for x,y in pts];d.polygon(q+[(x1*3,78*3),(x0*3,78*3)],fill=hc);d.line(q,fill=(70,30,34,255),width=7,joint='curve');Z=Z.resize(C.size,Image.LANCZOS);Z.alpha_composite(C);Z.save('cut/ib-7.png')
# Naruto chorando: cabelo mais amarelo
f=Image.open('cut/nb-14.png');q=np.asarray(f).astype(float);r,g,b=q[...,0],q[...,1],q[...,2];hm=gaussian_filter(((r-b>45)&(r>120)&(r-g<70)&(np.arange(q.shape[0])[:,None]<560)).astype(float),1.2)[...,None];q[...,:3]=np.clip(q[...,:3]*(1-hm)+q[...,:3]*np.array([1.22,1.24,.78])*hm,0,255);Image.fromarray(q.astype('uint8')).save('cut/nb-14.png')
