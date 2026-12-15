# Estilo "faixa do olhar" (ref 12): fundo preto, faixa de painel de mangá só com os olhos,
# topo e laterais se dissolvendo no preto, base com corte reto; texto curto embaixo.
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage

W, H = 1080, 1350

def strip(cfg):
    im = Image.open(cfg['src']).convert('L')
    w, h = im.size
    x0, y0, x1, y1 = cfg['crop']
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    sw = cfg.get('w', 860)
    sh = int(im.size[1] * sw / im.size[0])
    im = im.resize((sw, sh), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    # níveis: tinta preta e papel levemente cinza (como a ref)
    lo, hi = cfg.get('levels', (.08, .95))
    a = np.clip((a - lo) / (hi - lo), 0, 1) ** cfg.get('gamma', 1.0) * .93
    # máscara: topo some no preto, laterais suaves, base reta
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    top = np.clip(yy / (sh * cfg.get('topfade', .42)), 0, 1) ** 1.6
    side = np.clip(np.minimum(xx, sw - 1 - xx) / (sw * cfg.get('sidefade', .13)), 0, 1) ** 1.3
    m = top * side
    return a * m, sw, sh

def compose(cfg, out, seed):
    s, sw, sh = strip(cfg)
    img = np.zeros((H, W), np.float32) + .008
    bottom = cfg.get('bottom', 690)
    x = (W - sw) // 2; y = bottom - sh
    img[y:y + sh, x:x + sw] = np.maximum(img[y:y + sh, x:x + sw], s)
    rng = np.random.default_rng(seed)
    img += rng.normal(0, .012, img.shape).astype(np.float32)
    img = np.clip(img, 0, 1)
    Image.fromarray((img * 255).astype(np.uint8)).convert('RGB').save(out)
    return y, sh

if __name__ == '__main__':
    cfgs = json.load(open(sys.argv[1]))
    for i, (k, c) in enumerate(cfgs.items()):
        print(k, compose(c, f"{sys.argv[2]}/{k}.png", 16 + i))
