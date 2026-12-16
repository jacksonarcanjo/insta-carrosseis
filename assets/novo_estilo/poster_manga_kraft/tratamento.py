# estilo "pôster mangá kraft": papel kraft + figura de mangá impressa em tinta + pincel vermelho seco
# uso: python p19.py cfg.json outdir  -> paper.png, f{k}.png (figura no canvas todo), r{k}.png (pincel)
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi

W, H = 1080, 1350
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
rng = np.random.default_rng(7)

def gauss(a, s): return ndi.gaussian_filter(a, s)

# ---------- papel ----------
def paper():
    im = Image.open(cfg['paper']).convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2
    p = np.asarray(im.crop((x, y, x + W, y + H))).astype(np.float32) / 255
    # puxa pra um kraft claro rosado como a ref, mantendo a textura
    base = np.array([0.905, 0.835, 0.735], np.float32)
    tex = p - p.reshape(-1, 3).mean(0)
    p = base + tex * 0.55
    # mosqueado de baixa frequência + grão fino
    m = gauss(rng.standard_normal((H, W)), 60); m = m / (np.abs(m).max() + 1e-6)
    p = p * (1 + 0.025 * m[..., None])
    g = rng.standard_normal((H, W)) * 0.012
    p = p + g[..., None]
    # bordas levemente mais escuras (envelhecido)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.minimum.reduce([xx, W - xx, yy, H - yy]).astype(np.float32)
    p = p * (1 - 0.06 * np.exp(-d / 70))[..., None]
    return np.clip(p, 0, 1)

P = paper()
Image.fromarray((P * 255).astype(np.uint8)).save(f'{out}/paper.png')

from PIL import Image as _I
_d = np.asarray(_I.open(cfg['distress'])).astype(np.float32) / 255
sp = np.zeros((H, W, 4), np.float32); sp[..., :3] = P; sp[..., 3] = 1 - _d
Image.fromarray((sp * 255).astype(np.uint8), 'RGBA').save(f'{out}/speckle.png')

INK = np.array([0.11, 0.09, 0.085], np.float32)
RED = np.array([0.66, 0.13, 0.11], np.float32)

# textura de desgaste da tinta (pintas onde a tinta falhou)
def wear(shape, amt):
    n = gauss(rng.standard_normal(shape), 1.2)
    n2 = gauss(rng.standard_normal(shape), 6)
    w = np.clip((n - 1.3) * 1.5, 0, 1) * np.clip(n2 * 2 + .6, 0, 1)
    return 1 - amt * w

def clean_alpha(a):
    m = a > 0.5
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if n > 1:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        keep = sizes >= sizes.max() * 0.04
        m = keep[lab - 1] & (lab > 0)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_erosion(m, iterations=2)
    return gauss(m.astype(np.float32), 0.8)

def figure(k, d):
    im = Image.open(d['src']).convert('RGBA')
    if d.get('crop'): im = im.crop(tuple(d['crop']))
    if d.get('flip'): im = im.transpose(Image.FLIP_LEFT_RIGHT)
    bb = im.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox(); im = im.crop(bb)
    w = d['w']; h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    L = a[..., :3] @ np.array([.299, .587, .114], np.float32)
    A = clean_alpha(a[..., 3])
    lo, hi = np.percentile(L[A > .5], [d.get('plo', 2), d.get('phi', 97)])
    Ln = np.clip((L - lo) / (hi - lo + 1e-6), 0, 1) ** d.get('gam', 1.0)
    cov = 1 - Ln                                 # cobertura de tinta
    cov = cov * wear(cov.shape, 0.35)
    # canvas
    x0, y0 = d['x'], d['y']
    F = np.zeros((H, W, 4), np.float32)
    sx0, sy0 = max(0, -x0), max(0, -y0)
    cx0, cy0 = max(0, x0), max(0, y0)
    cw = min(W - cx0, w - sx0); ch = min(H - cy0, h - sy0)
    sub = (slice(sy0, sy0 + ch), slice(sx0, sx0 + cw))
    can = (slice(cy0, cy0 + ch), slice(cx0, cx0 + cw))
    pap = P[can]
    c = cov[sub][..., None]
    rgb = pap * (1 - c) + (INK * (0.85 + 0.15 * pap)) * c
    F[can][..., :3] = rgb
    F[can + (slice(3, 4),)] = A[sub][..., None]
    # se a figura sai pela base, estende a máscara até o fim
    Image.fromarray((np.clip(F, 0, 1) * 255).astype(np.uint8), 'RGBA').save(f'{out}/f{k}.png')

def brush(k, b):
    # pincelada seca vermelha: faixa com bordas irregulares e estrias no sentido do traço
    L_, T = b['len'], b['th']
    u = np.linspace(0, 1, L_)[None, :]; v = np.linspace(-1, 1, T)[:, None]
    edge = 1 + 0.10 * gauss(rng.standard_normal(L_), 8)[None, :] + 0.25 * (np.sin(u * np.pi) - 1)
    body = np.clip((edge - np.abs(v)) * 18, 0, 1)
    # estrias (ruído esticado horizontalmente)
    st = gauss(rng.standard_normal((T, L_)), (0.8, 40)); st = st / (st.std() + 1e-6)
    dry = np.clip(st * 0.6 + 0.9 - 0.9 * np.clip((u - 0.75) / 0.25, 0, 1) * (0.5 + 0.5 * np.abs(v)), 0, 1)
    tail = np.clip(u / 0.04, 0, 1)
    a = body * dry * tail
    a = a * wear(a.shape, 0.4)
    img = np.zeros((T, L_, 4), np.float32); img[..., :3] = RED; img[..., 3] = a
    pim = Image.fromarray((img * 255).astype(np.uint8), 'RGBA').rotate(b.get('ang', 0), expand=True, resample=Image.BICUBIC)
    can = Image.new('RGBA', (W, H)); can.paste(pim, (b['x'] - pim.width // 2, b['y'] - pim.height // 2), pim)
    can.save(f'{out}/r{k}.png')

for k, d in cfg['slides'].items():
    figure(k, d)
    if d.get('brush'): brush(k, d['brush'])
    print('ok', k)
