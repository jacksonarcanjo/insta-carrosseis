# estilo "pôster tinta chapada" (ref PLUS ULTRA): fundo de cor sólida, mangá em tinta preta pura,
# meios-tons viram linhas horizontais, falhas de impressão e deslocamentos de glitch; branco = transparente.
# uso: python p20.py cfg.json outdir -> i{k}.png (canvas 1080x1350 RGBA, tinta preta)
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi

W, H = 1080, 1350
import json as _j; _c=_j.load(open(sys.argv[1])); W=_c.get("W",W)
SS = 2
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]

def gauss(a, s): return ndi.gaussian_filter(a, s)

def clean_alpha(a):
    m = a > 0.5
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if n > 1:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        keep = sizes >= sizes.max() * 0.03
        m = keep[lab - 1] & (lab > 0)
    m = ndi.binary_fill_holes(m)
    return m

def ink(k, d):
    rng = np.random.default_rng(int(k) * 11 + 3)
    im = Image.open(d['src']).convert('RGBA')
    if d.get('crop'): im = im.crop(tuple(d['crop']))
    if d.get('flip'): im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if not d.get('nobbox'):
        bb = im.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox(); im = im.crop(bb)
    w = d['w'] * SS; h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    L = a[..., :3] @ np.array([.299, .587, .114], np.float32)
    M = clean_alpha(a[..., 3])
    lo, hi = np.percentile(L[M], [d.get('plo', 1), d.get('phi', 96)])
    Ln = np.clip((L - lo) / (hi - lo + 1e-6), 0, 1)
    tl, tm = d.get('tl', 0.42), d.get('tm', 0.82)
    solid = Ln < tl
    # traço fino: contraste local
    edge = (gauss(Ln, 1.5 * SS) - Ln) > d.get('et', 0.07)
    # meio-tom em linhas horizontais
    per = 6 * SS
    yy = np.arange(h)[:, None] % per / per
    c = np.clip((tm - Ln) / (tm - tl), 0, 1)
    lines = (yy < c * 0.85) & (Ln < tm)
    I = (solid | edge | lines) & M
    # falhas de tinta: estrias horizontais claras dentro das áreas escuras
    st = gauss(rng.standard_normal((h, w)), (0.6 * SS, 40 * SS)); st /= st.std() + 1e-6
    big = ndi.binary_erosion(solid, iterations=3 * SS)
    I &= ~((st > d.get('streak', 1.9)) & big)
    sp = gauss(rng.standard_normal((h, w)), 0.8 * SS); sp2 = gauss(rng.standard_normal((h, w)), 10 * SS)
    I &= ~((sp > 1.6) & (sp2 > 0.3))
    I = I.astype(np.float32)
    # glitch: faixas deslocadas
    for _ in range(d.get('glitch', 7)):
        y0 = rng.integers(int(h * .1), int(h * .9)); bh = int(rng.integers(3, 18) * SS)
        I[y0:y0 + bh] = np.roll(I[y0:y0 + bh], int(rng.choice([-1, 1]) * rng.integers(6, 26) * SS), axis=1)
    A = Image.fromarray((I * 255).astype(np.uint8), 'L').resize((w // SS, h // SS), Image.LANCZOS)
    can = Image.new('L', (W, H)); can.paste(A, (d['x'], d['y']))
    rgba = Image.new('RGBA', (W, H), tuple(cfg.get('ink', [18, 18, 20])) + (0,)); rgba.putalpha(can)
    rgba.save(f'{out}/i{k}.png')
    print(k, 'bbox', can.getbbox())

for k, d in cfg['slides'].items():
    ink(k, d)
