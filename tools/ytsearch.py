"""Busca vídeos no YouTube e baixa as capas em alta (maxresdefault) numa folha numerada.
uso: python ytsearch.py "consulta" <pasta>   -> <pasta>/items.json, <pasta>/sheet.jpg, <pasta>/v<i>.jpg
"""
import json, os, re, subprocess, sys, urllib.parse
from PIL import Image, ImageDraw

q, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
html = subprocess.run(['curl', '-s', '-m', '30', '-A', UA, '-H', 'Accept-Language: en-US',
                       'https://www.youtube.com/results?search_query=' + urllib.parse.quote(q)],
                      capture_output=True, text=True).stdout
ids = []
for v in re.findall(r'"videoId":"([\w-]{11})"', html):
    if v not in ids:
        ids.append(v)
items, thumbs = [], []
for v in ids[:20]:
    f = f'{out}/v{len(items)}.jpg'
    for name in ('maxresdefault', 'hq720', 'sddefault'):
        r = subprocess.run(['curl', '-s', '-m', '20', '-o', f, '-w', '%{http_code}', f'https://i.ytimg.com/vi/{v}/{name}.jpg'],
                           capture_output=True, text=True).stdout
        if r == '200':
            try:
                im = Image.open(f).convert('RGB')
            except Exception:
                continue
            if im.size[0] >= 640:
                items.append({'id': v, 'kind': name, 'w': im.size[0], 'h': im.size[1]})
                thumbs.append(im)
                break
    if len(items) >= 16:
        break
json.dump({'items': items}, open(f'{out}/items.json', 'w'), indent=1)
TW, TH = 320, 180
sheet = Image.new('RGB', (TW * 4, (TH + 18) * ((len(thumbs) + 3) // 4)), 'black')
d = ImageDraw.Draw(sheet)
for i, im in enumerate(thumbs):
    x, y = (i % 4) * TW, (i // 4) * (TH + 18)
    sheet.paste(im.resize((TW, TH)), (x, y + 18))
    d.text((x + 4, y + 3), f'{i} {im.size[0]}x{im.size[1]}', fill=(255, 220, 0))
sheet.save(f'{out}/sheet.jpg', quality=85)
print(len(items), 'capas')
