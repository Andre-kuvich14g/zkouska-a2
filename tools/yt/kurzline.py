"""Рядок про аудіокурс у КОЖНОМУ описі відео (рішення Андре 9.12.2026, ПОСТІЙНЕ).

python3 tools/yt/kurzline.py KEY [KEY …]   — додає рядок у meta.json і tr.json, якщо його ще немає.
Викликається автоматично з meta.py; для zk/l/pt/sb/rad/s_v — запускати після створення метаданих.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
U = 'https://zkouska-a2.cz/kurz/?utm_source=youtube&utm_medium=video&utm_campaign=kurz&utm_content={k}'
import datetime as _dt
# Розклад цін (правило Андре 19.12.2026): діє акція → її ціна й дата; акції немає → стандартна ціна без дати.
PROMOS = [  # (від, до включно, ціна, cs, uk/ru, en)
    ('2026-12-19', '2027-01-06', 449, 'vánoční cena 449 Kč do 6. 1.', ('різдвяна ціна 449 Kč до 6.01', 'рождественская цена 449 Kč до 6.01'), 'Christmas price 449 CZK until 6 Jan'),
]
STANDARD = [('2027-01-07', 499), ('2027-01-15', 699)]  # стандартна ціна з дати


def price_note(day=None):
    d = (day or _dt.date.today()).isoformat()
    for a, b, _, cs, (uk, ru), en in PROMOS:
        if a <= d <= b: return {'cs': cs, 'uk': uk, 'ru': ru, 'en': en}
    pr = None
    for a, v in STANDARD:
        if d >= a: pr = v
    if pr is None: return None
    return {'cs': f'{pr} Kč', 'uk': f'{pr} Kč', 'ru': f'{pr} Kč', 'en': f'{pr} CZK'}


_N = price_note()
_t = lambda l: (' – ' + _N[l]) if _N else ''
CS = '🎧 Audiokurz Zkouška A2 do sluchátek si můžete koupit (MP3 + PDF + 2 exkluzivní zkoušky + 🔥 SUPERBONUS: Reálná zkouška 2026 – skutečná zkouška, 2,5 h audio)' + _t('cs') + ': ' + U
TR = {'uk': '🎧 Аудіокурс «Zkouška A2 do sluchátek» можна купити (MP3 + PDF + 🔥 СУПЕРБОНУС: Reálná zkouška 2026 – реальний іспит, 2,5 год аудіо)' + _t('uk') + ': ' + U,
      'ru': '🎧 Аудиокурс «Zkouška A2 do sluchátek» можно купить (MP3 + PDF + 🔥 СУПЕРБОНУС: Reálná zkouška 2026 – реальный экзамен, 2,5 ч аудио)' + _t('ru') + ': ' + U,
      'en': '🎧 Buy the audio course “Zkouška A2 do sluchátek” (MP3 + PDF + 🔥 SUPER BONUS: Reálná zkouška 2026 – the real exam, 2.5 h audio)' + _t('en') + ': ' + U,
      'vi': '🎧 Mua khóa học audio “Zkouška A2 do sluchátek” (MP3 + PDF + Reálná zkouška 2026): ' + U}


def add(desc, line):
    if 'zkouska-a2.cz/kurz/' in desc:  # оновлюємо старий рядок курсу на новий текст
        return re.sub(r'(?m)^🎧[^\n]*zkouska-a2\.cz/kurz/[^\n]*$', lambda m: line, desc, count=1)
    m = re.search(r'(?m)^📲[^\n]*t\.me/[^\n]*$', desc)
    if m: return desc[:m.end()] + '\n' + line + desc[m.end():]
    return line + '\n' + desc


def ensure(keys, meta=None, tr=None):
    mp = os.path.join(ROOT, 'yt-upload', 'meta.json'); tp = os.path.join(ROOT, 'yt-upload', 'tr.json')
    own = meta is None
    if own: meta = json.load(open(mp, encoding='utf-8')); tr = json.load(open(tp, encoding='utf-8'))
    for k in keys:
        if k in meta: meta[k]['desc'] = add(meta[k]['desc'], CS.format(k=k))
        for l, v in (tr.get(k) or {}).items():
            if l in TR and 'desc' in v: v['desc'] = add(v['desc'], TR[l].format(k=k))
    if own:
        json.dump(meta, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return meta, tr


if __name__ == '__main__':
    ensure(sys.argv[1:]); print('kurz line OK:', ' '.join(sys.argv[1:]))
