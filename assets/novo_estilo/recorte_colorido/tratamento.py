# colorful cutout: gradient+grain bg, positioned cutout fg with bottom fade
import sys, json
from PIL import Image
import numpy as np
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
W, H = 1080, 1350
rng = np.random.default_rng(7)
def hx(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
for k, d in enumerate(cfg, 1):
    c1, c2, gl = hx(d['c1']), hx(d['c2']), hx(d.get('glow', d['c2']))
    y = np.linspace(0, 1, H)[:, None, None]
    bg = c1 * (1 - y) + c2 * y
    bg = np.broadcast_to(bg, (H, W, 3)).copy()
    yy, xx = np.mgrid[0:H, 0:W]
    gx, gy = d.get('gx', 540), d.get('gy', 520)
    r = np.sqrt((xx - gx) ** 2 + ((yy - gy) * .9) ** 2) / 620
    g = np.clip(1 - r, 0, 1) ** 1.6 * d.get('gs', .55)
    bg = bg * (1 - g[..., None]) + gl * g[..., None]
    v = np.sqrt(((xx - 540) / 540) ** 2 + ((yy - 675) / 675) ** 2)
    bg *= (1 - .18 * np.clip(v - .55, 0, 1)[..., None])
    n = rng.normal(0, 9, (H, W))[..., None]
    bg = np.clip(bg + n, 0, 255).astype('uint8')
    Image.fromarray(bg).save(f'{out}/b{k}.png')
    im = Image.open(d['cut']).convert('RGBA')
    if 'crop' in d: im = im.crop(tuple(d['crop']))
    im = im.crop(im.getchannel('A').getbbox())
    if d.get('ft'):
        a0=np.asarray(im).astype(float); ft=d['ft']
        a0[:ft,:,3]*=(np.linspace(0,1,ft)**1.3)[:,None]
        im=Image.fromarray(a0.astype('uint8'),'RGBA')
    if d.get('er'):
        from scipy import ndimage
        a0=np.asarray(im).astype(float); al=ndimage.grey_erosion(a0[...,3],size=d['er']); a0[...,3]=ndimage.gaussian_filter(al,1)
        im=Image.fromarray(a0.astype('uint8'),'RGBA')
    if d.get('fr'):
        a0=np.asarray(im).astype(float); w0=a0.shape[1]; fr=d['fr']
        a0[...,3]*=np.clip((w0-1-np.arange(w0))/fr,0,1)[None,:]
        im=Image.fromarray(a0.astype('uint8'),'RGBA')
    if d.get('flip'): im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = d['w'] / im.width
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    fg = Image.new('RGBA', (W, H))
    fg.paste(im, (round(d['cx'] - im.width / 2), d['top']))
    a = np.asarray(fg).astype(float)
    f0, f1 = d.get('f0', 1000), d.get('f1', 1180)
    ramp = np.clip((f1 - np.arange(H)) / (f1 - f0), 0, 1)
    a[..., 3] *= ramp[:, None]
    Image.fromarray(a.astype('uint8'), 'RGBA').save(f'{out}/f{k}.png')
    print(k, im.size)
