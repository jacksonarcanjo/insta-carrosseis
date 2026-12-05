"""Publicacao diaria automatica (roda no GitHub Actions as 18:40 de Brasilia).

uso: python3 tools/daily.py [AAAA-MM-DD]

- Publica posts/<data de hoje>/ se existir, tiver slides e legenda, nao tiver
  "segurar": true no spec.json e ainda nao tiver published.json.
- Atualiza history.json e runs.json. O painel e o commit ficam por conta do workflow.
- Sai com codigo 1 se der erro na API (o workflow marca a execucao como falha).
"""
import datetime as dt, glob, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRT = dt.timezone(dt.timedelta(hours=-3))


def load(p, default):
    try:
        return json.load(open(os.path.join(ROOT, p)))
    except Exception:
        return default


def save(p, obj):
    json.dump(obj, open(os.path.join(ROOT, p), 'w'), ensure_ascii=False, indent=1)


def log_run(day, status, msg, link=None):
    runs = load('runs.json', [])
    now = dt.datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    entry = {'data': day, 'quando': now, 'status': status, 'mensagem': msg}
    if link:
        entry['link'] = link
    for r in runs:  # substitui o rascunho do dia, se houver
        if r.get('data') == day and r.get('status') == 'rascunho':
            r.clear(); r.update(entry); break
    else:
        runs.append(entry)
    save('runs.json', runs)


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else dt.datetime.now(BRT).strftime('%Y-%m-%d')
    d = os.path.join(ROOT, 'posts', day)
    now = dt.datetime.now(BRT)
    if os.environ.get('GITHUB_EVENT_NAME') == 'schedule' and not (18 <= now.hour <= 22):
        # O GitHub as vezes atrasa o agendamento em horas; nunca publicar fora do horario
        # (em 04/12 a execucao das 18:40 so rodou 00:02 e tentou postar o rascunho do dia seguinte).
        print('fora do horario, nada feito:', now.strftime('%H:%M')); return 0
    spec = load(f'posts/{day}/spec.json', {})
    theme = spec.get('theme', day)
    if not glob.glob(f'{d}/slide_*.jpg') or not os.path.exists(f'{d}/caption.txt'):
        log_run(day, 'pulado', 'Robô do GitHub: não havia rascunho pronto para hoje. Nenhum post foi feito.')
        print('sem rascunho'); return 0
    if os.path.exists(f'{d}/published.json'):
        print('ja publicado'); return 0
    if spec.get('segurar'):
        log_run(day, 'pulado', f'Robô do GitHub: "{theme}" está marcado para segurar. Nenhum post foi feito.')
        print('segurado'); return 0
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools/publish.py'), d], capture_output=True, text=True)
    print(r.stdout, r.stderr)
    if r.returncode != 0 or not os.path.exists(f'{d}/published.json'):
        err = (r.stderr or r.stdout).strip()[-400:]
        log_run(day, 'erro', f'Robô do GitHub: falha ao publicar "{theme}": {err}')
        return 1
    link = load(f'posts/{day}/published.json', {}).get('permalink')
    hist = load('history.json', [])
    hist.append({'date': day, 'theme': theme, 'formato': spec.get('formato', ''), 'tema': spec.get('tema', ''),
                 'characters': spec.get('personagens', []), 'permalink': link})
    save('history.json', hist)
    log_run(day, 'ok', f'{theme} (publicado pelo robô do GitHub)', link)
    print('publicado', link)
    return 0


if __name__ == '__main__':
    sys.exit(main())
