import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
for i in range(1,7):
    rng=np.random.default_rng(i);b=np.load(f'k3/{i}.npy');t=np.asarray(Image.open(f't3/{i}.png').convert('RGB'),float)/255
    pr=1-t[...,2];az=np.clip(t[...,2]-t[...,0],0,1)                # preto e azul separados
    n=gf(rng.normal(0,1,pr.shape),1.3)*2.6
    pr=np.clip((gf(pr,1.5)-.44+n*.07)*4.2,0,1);pr*=1-np.clip(gf(rng.normal(0,1,pr.shape),1.1)*2.8-.85,0,1)*.75
    pr*=.90-.12*np.clip(gf(rng.normal(0,1,pr.shape),22)*40,0,1)
    az=np.clip((gf(az,.7)-.36+n*.05)*3.4,0,1)*(1-np.clip(gf(rng.normal(0,1,pr.shape),1)*2.6-.9,0,1)*.5)
    o=b*(1-pr[...,None])+np.array([.175,.175,.20])*pr[...,None];o=o*(1-az[...,None])+np.array([.20,.27,.62])*az[...,None]
    Image.fromarray((o.clip(0,1)*255).astype('uint8')).save(f'f3/{i}.png')
