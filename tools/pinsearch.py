"""Busca pins no Pinterest e gera uma folha de contato numerada.

uso: python tools/pinsearch.py "consulta" <pasta_saida>
saida: <pasta>/items.json e <pasta>/sheet.jpg (miniaturas numeradas com resolucao)
"""
import json, os, subprocess, sys, tempfile, urllib.parse
from PIL import Image, ImageDraw

# Desde 12/2026 o Pinterest exige login pra buscar. O cookie de sessão de uma conta
# secundária fica na variável de ambiente PINTEREST_SESS (definida nas configurações
# do ambiente, nunca no repositório). Nunca imprimir esse valor.
SESS = os.environ.get('PINTEREST_SESS', '').strip()
if SESS.startswith('_pinterest_sess='):
    SESS = SESS.split('=', 1)[1]
if not SESS:
    sys.exit('PINTEREST_SESS ausente: a busca do Pinterest exige login (ver PLAYBOOK).')

q, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
tmp = tempfile.mkdtemp(); jar = os.path.join(tmp, 'jar')
fd = os.open(jar, os.O_WRONLY | os.O_CREAT, 0o600)
os.write(fd, ('# Netscape HTTP Cookie File\n.pinterest.com\tTRUE\t/\tTRUE\t0\t_pinterest_sess\t%s\n' % SESS).encode())
os.close(fd)
def curl(*a):
    return subprocess.run(['curl', '-s', '--compressed', '-m', '30', '-A', UA, '-b', jar, '-c', jar, *a],
                          capture_output=True, text=True).stdout
try:
    curl('-o', os.devnull, 'https://br.pinterest.com/')
    csrf = ''
    for line in open(jar):
        f = line.rstrip('\n').split('\t')
        if len(f) == 7 and f[5] == 'csrftoken':
            csrf = f[6]
    src = '/search/pins/?q=' + urllib.parse.quote(q)
    data = json.dumps({"options": {"query": q, "scope": "pins", "page_size": 25}, "context": {}})
    url = ('https://br.pinterest.com/resource/BaseSearchResource/get/?source_url=' + urllib.parse.quote(src, safe='')
           + '&data=' + urllib.parse.quote(data))
    raw = curl('-H', 'Accept: application/json, text/javascript, */*, q=0.01', '-H', 'X-Requested-With: XMLHttpRequest',
               '-H', 'X-CSRFToken: ' + csrf, '-H', 'X-Pinterest-AppState: active',
               '-H', 'X-Pinterest-PWS-Handler: www/search/[scope].js', '-H', 'X-Pinterest-Source-Url: ' + src,
               '-H', 'Referer: https://br.pinterest.com' + src, url)
finally:
    os.remove(jar); os.rmdir(tmp)
rr = json.loads(raw)['resource_response']
if rr.get('error'):
    e = rr['error']
    sys.exit(f"Pinterest recusou a busca: {e.get('http_status')} código {e.get('code')} ({e.get('message')}). "
             "Se for 403/6427, o cookie expirou ou a conta foi deslogada: gere um novo PINTEREST_SESS.")
res = rr['data']['results']
items = []
for p in res:
    im = p.get('images', {}); o = im.get('orig'); t = im.get('236x')
    if not o or not t:
        continue
    items.append({'id': p['id'], 'w': o['width'], 'h': o['height'], 'orig': o['url'], 'thumb': t['url'],
                  'title': (p.get('grid_title') or p.get('description') or '')[:80]})
items = items[:16]
thumbs = []
for i, it in enumerate(items):
    f = f'{out}/t{i}.jpg'
    subprocess.run(['curl', '-s', '-m', '20', '-o', f, it['thumb']])
    try:
        thumbs.append(Image.open(f).convert('RGB'))
    except Exception:
        thumbs.append(Image.new('RGB', (236, 300), 'gray'))
json.dump({'query': q, 'items': items}, open(f'{out}/items.json', 'w'), indent=1, ensure_ascii=False)
C, W, H = 8, 236, 330
rows = max(1, (len(thumbs) + C - 1) // C)
sheet = Image.new('RGB', (C * W, rows * H), 'white'); d = ImageDraw.Draw(sheet)
for i, t in enumerate(thumbs):
    t.thumbnail((W, H - 24)); x, y = (i % C) * W, (i // C) * H
    sheet.paste(t, (x, y + 24)); d.rectangle([x, y, x + W, y + 22], fill='black')
    d.text((x + 4, y + 4), f"{i}  {items[i]['w']}x{items[i]['h']}", fill='yellow')
sheet.save(f'{out}/sheet.jpg', quality=85)
print(f'{len(items)} resultados -> {out}/sheet.jpg')
