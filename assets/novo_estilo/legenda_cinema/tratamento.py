import sys,numpy as np
from PIL import Image,ImageFilter,ImageEnhance
D=sys.argv[1]
CY={'c1a':.45,'c1b':.5,'c1c':.5,'c2a':.5,'c2b':.5,'c2c':.5,'c3a':.6,'c3b':.55,'c3c':.55,'c4a':.4,'c4b':.45,'c4c':.6,'c5a':.45,'c5b':.5,'c5c':.5,'c6a':.5,'c6b':.5,'c6c':0.0,'x1':0.0}
rng=np.random.default_rng(3)
for k,cy in CY.items():
    im=Image.open(f'{D}/raw/{k}.png').convert('RGB')
    im=im.resize((1080,round(im.height*1080/im.width)),Image.LANCZOS)
    h=450;y=int(min(max(cy*im.height-h/2,0),im.height-h));im=im.crop((0,y,1080,y+h))
    im=ImageEnhance.Contrast(im).enhance(1.04);im=ImageEnhance.Color(im).enhance(1.05)
    im=im.filter(ImageFilter.UnsharpMask(1.2,40,2))
    a=np.asarray(im).astype(np.float32);a+=rng.normal(0,3.5,a.shape[:2])[...,None]
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'{D}/fr/{k}.jpg',quality=94)
