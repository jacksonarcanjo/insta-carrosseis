"""Confere se o token da Meta funciona, SEM publicar nada.

uso: python3 tools/checktoken.py
Le a conta do Instagram (nome e seguidores) e a validade do token.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from publish import call, ROOT  # noqa: E402

cfg = json.load(open(os.path.join(ROOT, 'config.json')))
ig = cfg.get('ig_user_id', '17841467782877912')
info = call('GET', ig, {'fields': 'username,followers_count,media_count'})
print(f"Token OK: @{info.get('username')} | {info.get('followers_count')} seguidores | {info.get('media_count')} posts")
try:
    perms = call('GET', 'me/permissions').get('data', [])
    ok = sorted(p['permission'] for p in perms if p.get('status') == 'granted')
    if ok:
        print('Permissões:', ', '.join(ok))
except SystemExit:
    pass  # token de página não lista permissões; tudo bem
