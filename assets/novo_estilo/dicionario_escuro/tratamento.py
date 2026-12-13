# Estilo "dicionário no escuro" (ref 10): personagem P&B alto contraste, luz lateral, fundo preto.
import sys, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

W, H = 1080, 1350

def bw(rgba, light_from=1, gmin=.2, mid=.5, cfgexp=.85):
    im = np.asarray(rgba).astype(np.float32) / 255
    rgb, a = im[..., :3], im[..., 3]
    L = (rgb[..., 0] * .3 + rgb[..., 1] * .59 + rgb[..., 2] * .11) * .55 + rgb.max(-1) * .45
    # contraste local (unsharp grande)
    bl = ndimage.gaussian_filter(L, 18)
    L = np.clip(L + (L - bl) * .9, 0, 1)
    # curva: sombras viram preto, claros estouram
    s = 1 / (1 + np.exp(-(L - mid) * 11))
    L = s * .85 + L * .15
    L = np.clip((L - .06) / .94, 0, 1) ** 1.15
    # luz direcional na largura do personagem
    ys, xs = np.where(a > .5)
    x0, x1 = xs.min(), xs.max()
    g = (np.arange(a.shape[1]) - x0) / max(1, x1 - x0)
    if light_from < 0: g = 1 - g
    g = np.clip(g, 0, 1)[None, :]
    L = L * (gmin + (1.1 - gmin) * g ** cfgexp)
    # rim light do lado da luz
    sh = int(a.shape[1] * .003) + 2
    shifted = np.roll(a, -sh * light_from, axis=1)
    rim = np.clip(a - shifted, 0, 1)
    rim = ndimage.gaussian_filter(rim, 3.5) * .75 * g ** 1.5
    L = np.clip(L + rim * a, 0, 1)
    return L, a

def place(L, a, scale, cx, top):
    h, w = L.shape
    nw, nh = int(w * scale), int(h * scale)
    Li = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).resize((nw, nh), Image.LANCZOS)).astype(np.float32) / 255
    ai = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((nw, nh), Image.LANCZOS)).astype(np.float32) / 255
    cl = np.zeros((H, W), np.float32); ca = np.zeros((H, W), np.float32)
    x = int(cx - nw / 2); y = int(top)
    sx0, sy0 = max(0, -x), max(0, -y)
    dx0, dy0 = max(0, x), max(0, y)
    ww = min(nw - sx0, W - dx0); hh = min(nh - sy0, H - dy0)
    cl[dy0:dy0 + hh, dx0:dx0 + ww] = Li[sy0:sy0 + hh, sx0:sx0 + ww]
    ca[dy0:dy0 + hh, dx0:dx0 + ww] = ai[sy0:sy0 + hh, sx0:sx0 + ww]
    return cl, ca

def compose(cfg, out):
    src = Image.open(cfg['src']).convert('RGBA')
    lf = cfg.get('light', 1)
    L, a = bw(src, lf, cfg.get("gmin", .2), cfg.get("mid", .5), cfg.get("gexp", .85))
    cl, ca = place(L, a, cfg['scale'], cfg['cx'], cfg['top'])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.full((H, W), .018, np.float32)
    # névoa de luz atrás, do lado da luz
    ys, xs = np.where(ca > .5)
    hx = xs.max() + 40 if lf > 0 else xs.min() - 40
    hy = ys.min() + (ys.max() - ys.min()) * cfg.get('hazey', .28)
    d = np.sqrt(((xx - hx) / 260) ** 2 + ((yy - hy) / 330) ** 2)
    bg += .2 * np.exp(-d ** 2) * cfg.get('haze', 1)
    # feixe suave entrando pela lateral
    beam = np.exp(-((yy - hy) / 120) ** 2) * (np.clip((xx - hx * .6) / (W - hx * .6), 0, 1) if lf > 0 else np.clip(1 - xx / max(hx * 1.4, 1), 0, 1))
    bg += .05 * beam * cfg.get('haze', 1)
    # reflexo no chão
    if cfg.get('floor'):
        fy = ys.max()
        refl = np.zeros_like(cl); refa = np.zeros_like(ca)
        n = min(H - fy - 1, fy)
        refl[fy + 1:fy + 1 + n] = cl[fy - n + 1:fy + 1][::-1]
        refa[fy + 1:fy + 1 + n] = ca[fy - n + 1:fy + 1][::-1]
        fade = np.clip(1 - (yy - fy) / 90, 0, 1)
        refa = ndimage.gaussian_filter(refa, 3) * fade * .13
        bg = bg * (1 - refa) + ndimage.gaussian_filter(refl, 3) * refa
    # sumir na escuridão por baixo
    if 'fade' in cfg:
        f0, f1 = cfg['fade']
        ca = ca * np.clip((f1 - yy) / (f1 - f0), 0, 1) ** 1.4
    img = bg * (1 - ca) + cl * ca
    # vinheta + grão
    vd = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .45) / (H * .75)) ** 2)
    img *= np.clip(1.08 - vd ** 2 * .55, .45, 1)
    rng = np.random.default_rng(14)
    img += rng.normal(0, .018, img.shape).astype(np.float32)
    img = np.clip(img, 0, 1)
    # levíssimo tom frio-neutro
    rgb = np.dstack([img * .985, img * .99, img])
    Image.fromarray((rgb * 255).astype(np.uint8)).save(out)

if __name__ == '__main__':
    cfgs = json.load(open(sys.argv[1]))
    for k, c in cfgs.items():
        compose(c, f"{sys.argv[2]}/{k}.png"); print(k)
