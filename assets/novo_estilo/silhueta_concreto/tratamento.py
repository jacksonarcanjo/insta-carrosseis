# Estilo "silhueta no concreto" (ref 8): fundo carvão com textura de concreto riscado,
# personagem como silhueta creme (sombras do cel-shading viram escuro), grão e riscos por cima.
import sys, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

W, H = 1080, 1350
CREAM = np.array([.925, .912, .862], np.float32)

def fbm(rng, sigmas, weights):
    out = np.zeros((H, W), np.float32)
    for s, w in zip(sigmas, weights):
        n = ndimage.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), s)
        n /= n.std() + 1e-6
        out += n * w
    return out

def texture(seed):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = .162 + fbm(rng, [1.0, 4, 18, 90], [.014, .014, .012, .012])
    d = np.sqrt(((xx - W * .55) / (W * .8)) ** 2 + ((yy - H * .45) / (H * .8)) ** 2)
    base += .035 * np.exp(-d ** 2 * 2.2) - .05 * np.clip(d - .55, 0, 1)
    # riscos finos (desenhados em 2x e reduzidos)
    sc = Image.new('L', (W * 2, H * 2), 0); dr = ImageDraw.Draw(sc)
    for _ in range(1600):
        x, y = rng.uniform(0, W * 2), rng.uniform(0, H * 2)
        ang = rng.normal(.75, .9); ln = rng.uniform(30, 380)
        x2, y2 = x + np.cos(ang) * ln, y + np.sin(ang) * ln
        # leve curvatura
        mx, my = (x + x2) / 2 + rng.normal(0, ln * .06), (y + y2) / 2 + rng.normal(0, ln * .06)
        dr.line([(x, y), (mx, my), (x2, y2)], fill=int(rng.uniform(40, 170)), width=1)
    scratch = np.asarray(sc.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    # pintas claras e escuras
    sp = rng.random((H, W)).astype(np.float32)
    light = (sp > .9965).astype(np.float32) * rng.uniform(.3, 1, (H, W)).astype(np.float32)
    light = np.maximum(light, ndimage.gaussian_filter((sp > .9993).astype(np.float32), .9) * 3)
    sp2 = rng.random((H, W)).astype(np.float32)
    dark = np.maximum((sp2 > .992).astype(np.float32), ndimage.gaussian_filter((sp2 > .9985).astype(np.float32), 1.1) * 2.5)
    dark = np.clip(dark, 0, 1)
    mottled = fbm(rng, [3, 14], [.5, .5])
    return base, scratch, np.clip(light, 0, 1), dark, mottled

def place(src, cfg):
    im = np.asarray(src).astype(np.float32) / 255
    s = cfg['scale']
    h, w = im.shape[:2]
    nw, nh = int(w * s), int(h * s)
    r = np.asarray(src.resize((nw, nh), Image.LANCZOS)).astype(np.float32) / 255
    a0 = np.asarray(Image.open(cfg['src']).getchannel('A'))
    ys, xs = np.where(a0 > 128)
    x = int(cfg['x'] - xs.min() * s); y = int(cfg['y'] - ys.min() * s)
    out = np.zeros((H, W, 4), np.float32)
    sx0, sy0 = max(0, -x), max(0, -y); dx0, dy0 = max(0, x), max(0, y)
    ww = min(nw - sx0, W - dx0); hh = min(nh - sy0, H - dy0)
    if ww > 0 and hh > 0:
        out[dy0:dy0 + hh, dx0:dx0 + ww] = r[sy0:sy0 + hh, sx0:sx0 + ww]
    return out

def compose(cfg, out, seed):
    src = Image.open(cfg['src']).convert('RGBA')
    p = place(src, cfg)
    a = p[..., 3]
    if 'topfade' in cfg:
        y0, y1 = cfg['topfade']
        yy = np.arange(H, dtype=np.float32)[:, None]
        a = a * np.clip((yy - y0) / (y1 - y0), 0, 1)
    rgb = p[..., :3]
    L = (rgb[..., 0] * .3 + rgb[..., 1] * .59 + rgb[..., 2] * .11) * .6 + rgb.max(-1) * .4
    Lb = ndimage.gaussian_filter(L * a, cfg.get('blur', 4.5)) / (ndimage.gaussian_filter(a, cfg.get('blur', 4.5)) + 1e-4)
    # sombra relativa: mais escuro que a cor-base ao redor => vira escuro
    lm = ndimage.gaussian_filter(Lb * a, 22) / (ndimage.gaussian_filter(a, 22) + 1e-4)
    ratio = (Lb + .04) / (lm + .04)
    r0 = cfg.get('ratio', .72)
    lit = np.clip((ratio - (r0 - .05)) / .1, 0, 1)
    lit = ndimage.grey_closing(lit, size=cfg.get('close', 7))
    # escuro absoluto (cabelo preto, etc.)
    if 'abs' in cfg:
        lit *= np.clip((Lb - cfg['abs'] + .03) / .06, 0, 1)
    m = ndimage.gaussian_filter(np.clip(a * 1.15 - .1, 0, 1), .7) * lit
    m = ndimage.gaussian_filter(m, 1.1)
    base, scratch, light, dark, mott = texture(seed)
    bg = base + scratch * .12 + light * .2 - dark * .06
    glow = ndimage.gaussian_filter(m, 9) * .1 + ndimage.gaussian_filter(m, 30) * .05
    bg = bg + glow
    img = bg[..., None] * (1 - m[..., None]) + CREAM[None, None] * m[..., None]
    # textura também por cima do creme
    cre = m * (scratch * .16 + dark * .55 + np.clip(-mott, 0, 2) * .035)
    img -= cre[..., None]
    rng = np.random.default_rng(seed + 7)
    img += rng.normal(0, .014, (H, W, 1)).astype(np.float32)
    img = np.clip(img * np.array([1.012, 1.0, .975], np.float32), 0, 1)
    Image.fromarray((img * 255).astype(np.uint8)).save(out)
    fg = np.dstack([img, np.clip(m * 1.05, 0, 1)])
    Image.fromarray((fg * 255).astype(np.uint8), 'RGBA').save(out.replace('.png', '_fg.png'))

if __name__ == '__main__':
    cfgs = json.load(open(sys.argv[1]))
    for i, (k, c) in enumerate(cfgs.items()):
        compose(c, f"{sys.argv[2]}/{k}.png", 15 + i); print(k)
