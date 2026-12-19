"""Перевірка застарілої реклами (правило Андре 19.12.2026): щодня перед публікацією.
python3 tools/promo_check.py  → список місць, де ще згадано акцію, що вже минула.
Минулі акції: OLD (вручну) + PROMOS із tools/yt/kurzline.py, у яких кінцева дата < сьогодні.
Знайдене замінити на поточну акцію (kurzline.price_note()) або, якщо акції немає, на стандартну ціну."""
import datetime as dt, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools', 'yt')); import kurzline
today = dt.date.today().isoformat()
OLD = [r'399 ?(Kč|CZK)', r'START399', r'до 18\.12', r'do 18\. ?12', r'until 18 Dec', r'đến 18/12', r'до 18 (грудня|декабря)', r'Until 18 December',
       r'Ще \d+ (дні|днів) курс', r'last day of the course', r'останній день курсу']
for a, b, pr, cs, (uk, ru), en in kurzline.PROMOS:
    if b < today: OLD += [re.escape(cs), re.escape(uk), re.escape(ru), re.escape(en), rf'{pr} ?(Kč|CZK)']
pat = re.compile('|'.join(OLD))
SKIP = ('8–18 грудня', '8–18 декабря', '8–18 Dec', '8–18/12')  # історія цін на /kurz — це не реклама
hits = []
for dp, ds, fs in os.walk(R):
    ds[:] = [d for d in ds if d not in ('.git', 'yt-upload', 'data', '__pycache__', 'el')]
    for f in fs:
        if not f.endswith(('.html', '.js')) : continue
        p = os.path.join(dp, f)
        for i, line in enumerate(open(p, encoding='utf-8', errors='ignore'), 1):
            for m in pat.finditer(line):
                ctx = line[max(0, m.start() - 60):m.end() + 40]
                if not any(s in ctx for s in SKIP) and not (f == 'index.html' and 'kurz' in dp and '399 Kč</b>' in ctx):
                    hits.append(f'{os.path.relpath(p, R)}:{i}: …{ctx.strip()}…')
ids = json.load(open(f'{R}/yt-upload/ids.json')); M = json.load(open(f'{R}/yt-upload/meta.json')); T = json.load(open(f'{R}/yt-upload/tr.json'))
for k in ids:
    s = json.dumps([M.get(k), T.get(k)], ensure_ascii=False)
    if pat.search(s): hits.append(f'YouTube опис {k} ({ids[k]}): {sorted(set(m.group(0) for m in pat.finditer(s)))}')
print('Поточна ціна в описах:', kurzline.price_note() or '—')
print('\n'.join(hits) if hits else 'OK: застарілої реклами не знайдено')
