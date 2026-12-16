# estilo "retícula rosa e roxo" (ref 7 do Pinterest): papel lilás dobrado, personagens em
# retícula de uma cor só sobre branco; o da frente com contorno azul-marinho anguloso.
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage import measure, draw

cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
W, H = 1080, 1350
rng = np.random.default_rng(3)

def hx(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)

def paper(k):
    base = hx('#ebdff7')
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    low = ndimage.gaussian_filter(rng.normal(0, 1, (H // 8, W // 8)), 6)
    low = np.array(Image.fromarray(((low - low.min()) / (np.ptp(low) + 1e-6) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)) / 255 - .5
    img = base[None, None, :] * (1 + low[..., None] * .045)
    # dobras do papel: uma vertical e uma horizontal (luz de um lado, sombra do outro)
    fx = 560 + (k * 37) % 120; fy = 250 + (k * 53) % 90
    for d, sgn in ((xx - fx, 1), (yy - fy, 1)):
        img *= (1 + (.035 * np.exp(-((d - 3) / 3.5) ** 2) - .045 * np.exp(-((d + 4) / 6) ** 2))[..., None])
    wr = ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), 18); wr = wr / (np.abs(wr).max() + 1e-6)
    img *= (1 + .025 * wr[..., None])
    img += rng.normal(0, 3.2, (H, W, 1))
    return np.clip(img, 0, 255).astype('uint8')

def halftone(rgb, alpha, ink, cell=6.0, ang=45, ss=3, lo=None, hi=None, gam=.8, floor=.10, lk=5.0, lt=.06):
    h, w = alpha.shape
    L = (rgb[..., 0] * .3 + rgb[..., 1] * .59 + rgb[..., 2] * .11) / 255
    m = alpha > .5
    if lo is None: lo = np.percentile(L[m], 3)
    if hi is None: hi = np.percentile(L[m], 98.5)
    Ln = np.clip((L - lo) / max(hi - lo, .05), 0, 1)
    # traço (line art): pixel bem mais escuro que a vizinhança vira tinta sólida
    loc = ndimage.gaussian_filter(Ln, 3.0)
    line = np.clip((loc - Ln - lt) * lk, 0, 1)
    line = np.maximum(line, np.clip((.16 - Ln) * 8, 0, 1))
    D = 1 - Ln ** gam
    D = floor + (1 - floor) * ndimage.gaussian_filter(D, cell * .22)
    Hs, Ws = h * ss, w * ss
    yy, xx = np.mgrid[0:Hs, 0:Ws].astype(np.float32) / ss
    t = np.deg2rad(ang); c = cell
    u = xx * np.cos(t) + yy * np.sin(t); v = -xx * np.sin(t) + yy * np.cos(t)
    uc = np.round(u / c) * c; vc = np.round(v / c) * c
    cx = uc * np.cos(t) - vc * np.sin(t); cy = uc * np.sin(t) + vc * np.cos(t)
    dist = np.hypot(u - uc, v - vc)
    Dc = D[np.clip(cy.round().astype(int), 0, h - 1), np.clip(cx.round().astype(int), 0, w - 1)]
    r = c * .72 * np.sqrt(Dc)
    cov = np.clip((r - dist) * ss / 1.1 + .5, 0, 1)
    cov = np.array(Image.fromarray((cov * 255).astype('uint8')).resize((w, h), Image.LANCZOS)) / 255
    cov = np.maximum(cov, line)
    white = np.array([255, 253, 255], float)
    col = white[None, None] * (1 - cov[..., None]) + hx(ink)[None, None] * cov[..., None]
    return np.dstack([col, alpha * 255]).clip(0, 255).astype('uint8')

def place(d):
    im = Image.open(d['cut']).convert('RGBA')
    if d.get('crop'): im = im.crop(tuple(d['crop']))
    im = im.crop(im.getchannel('A').getbbox())
    if d.get('flip'): im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w = d['w']
    if d.get('fit'): w = max(w, (H - d['y'] + 6) * im.width / im.height)
    s = w / im.width
    if d.get('fit') and w > d['w']: d = dict(d, x=d['x'] - int((w - d['w']) * d.get('fx', .35)))
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    need = H - d['y'] - im.height
    if need > 0:
        a0 = np.asarray(im).astype(float)
        row = a0[-6:].mean(0)
        rs = ndimage.gaussian_filter1d(row[:, :3], 30, axis=0)
        ra = (ndimage.gaussian_filter1d(row[:, 3], 6) > 128) * 255.
        ext = np.concatenate([rs, ra[:, None]], 1)[None].repeat(need + 4, 0)
        a0 = np.concatenate([a0, ext], 0); im = Image.fromarray(a0.clip(0, 255).astype('uint8'), 'RGBA')
    lay = Image.new('RGBA', (W, H)); lay.paste(im, (d['x'], d['y']))
    a = np.asarray(lay).astype(float)
    return a[..., :3], a[..., 3] / 255

for k, sl in enumerate(cfg, 1):
    Image.fromarray(paper(k)).save(f'{out}/p{k}.png')
    for tag, d in (('a', sl['a']), ('b', sl['b'])):
        rgb, al = place(d)
        al = ndimage.grey_erosion(al, size=3)
        al = (al > .5).astype(float)
        al = ndimage.binary_closing(al > .5, iterations=4).astype(float)
        al = ndimage.binary_fill_holes(al > .5).astype(float)
        ht = halftone(rgb, ndimage.gaussian_filter(al, .7), d['ink'], lo=d.get('lo'), hi=d.get('hi'), gam=d.get('gam', .8), floor=d.get('floor', .10), lt=d.get('lt', .06))
        res = Image.fromarray(ht, 'RGBA')
        if d.get('outline'):
            o = d['outline']
            big = ndimage.binary_dilation(al > .5, iterations=o)
            pad = np.pad(big, 2)
            poly = np.zeros_like(pad, dtype=bool)
            for cnt in measure.find_contours(pad.astype(float), .5):
                ap = measure.approximate_polygon(cnt, tolerance=d.get('tol', 16))
                rr, cc = draw.polygon(ap[:, 0], ap[:, 1], pad.shape)
                poly[rr, cc] ^= True
            poly = poly[2:-2, 2:-2] | (al > .5)
            ol = np.zeros((H, W, 4), 'uint8'); ol[..., :3] = hx('#1e0b4f'); ol[..., 3] = poly * 255
            base = Image.fromarray(ol, 'RGBA'); base.alpha_composite(res); res = base
        res.save(f'{out}/{tag}{k}.png')
    print(k)
