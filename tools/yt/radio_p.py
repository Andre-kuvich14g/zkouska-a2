"""«Čeština A2 do sluchátek» — радіо Psaní 1 + 2 (10.12.2026, графік: четвер 19:00).

python3 tools/yt/radio_p.py [від] [до]  -> $YT_OUT/rad_p/plan.json
Правило Андре 3.12: лише 10 тем з 40 у кожній частині. Радіо — безкоштовна «проба» формату й реклама курсу:
формуляри 1–10 (питання → 3 с → зразок) і e-maily 1–10 (завдання → зразок речення за реченням).
Голоси уроків f01–f10 / p01–p10 використовуються повторно (YT_REUSE).
"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('YT_REUSE', '1')
import gen, voice
from gen import Plan, cznum, masc, FIX

A = int(sys.argv[1]) if len(sys.argv) > 1 else 1
B = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D = gen.data()
PRIV = [('V Kralupech', 'V Mělníku'), ('V Kralupech nad Vltavou', 'V Mělníku'), ('v Kralupech nad Vltavou', 'v Mělníku'), ('z Kralup nad Vltavou', 'z Mělníka'), ('v Kralupech', 'v Mělníku'), ('Kralupy', 'Mělník'), ('Kralup', 'Mělníka'), ('Lobečská', 'Nádražní'), ('Hálkova', 'Nádražní'), ('V Kralupech', 'V Mělníku'),
        ('chtěla bych', 'chtěl bych'), ('Chtěla bych', 'Chtěl bych'), ('já, manžel a syn', 'já, manželka a syn'), ('ztratila', 'ztratil'), ('Jela jsem', 'Jel jsem'), ('chtěl/a', 'chtěl'), ('Tetjana', 'Taras')]
def priv(t):
    for x, y in PRIV: t = t.replace(x, y)
    return t

P = Plan('f01'); P.id = 'rad_p' if (A, B) == (1, 10) else f'rad_p_{A}_{B}'
P.side = gen.scene('radio') or P.side
chapters = []
def chap(t): chapters.append((round(sum(s['dur'] for s in P.segs), 2), gen.priv(t)))
def still(slide, dur, sec): P.segs.append(dict(slide=dict(json.loads(gen.priv(json.dumps(slide, ensure_ascii=False))), sec=sec, n=1), dur=dur, audio=None, sub=None))
N = B - A + 1

chap('Úvod – jak poslouchat')
P.add(dict(kind='x-intro', chip='ČEŠTINA A2 DO SLUCHÁTEK', title=f'Psaní 1 + 2 · {N} formulářů a {N} e-mailů', sub='otázka · odpovězte v duchu nebo nahlas · potom vzor', tag='🎧 Rádio pro zkoušku A2', cz='Rádio'),
      f'Čeština A2 do sluchátek. Psaní, úloha jedna a dvě: {cznum(N)} formulářů a {cznum(N)} e-mailů se vzorovými odpověďmi. Poslouchejte otázku, odpovězte nahlas a potom uslyšíte vzor. Tak si zapamatujete celé věty, které pak na zkoušce napíšete.', pad=1.0)

for i, n in enumerate(range(A, B + 1), 1):
    e = D['f'][n - 1]; nm = e['cz']
    chap(f'Formulář {n}: {nm}')
    P.add(dict(kind='x-intro', chip=f'Formulář {n} / 40', title=nm, sub='Psaní · úloha 1', tag='🎧 Čeština A2 do sluchátek', name=nm),
          f"Formulář {cznum(n)}. {priv(masc(e['situation']))}", pad=0.5)
    for k, (q, a) in enumerate(e['qa'], 1):
        a = masc(a)
        for x, y in FIX.get(f'f{n:02d}', []): a = a.replace(x, y)
        q, a = priv(q), priv(a)
        base = dict(kind='f-q', sit=e['situation'], k=k, q=q, name=nm)
        P.add(base, q, pad=0.4)
        still(base, 3.0, 'f')
        P.add(dict(base, kind='f-a', a=a, wc=len(a.split())), a, pad=0.8)

chap('Celý kurz do sluchátek')
P.add(dict(kind='x-outro', line='Všech 40 formulářů a e-mailů do sluchátek', sub='MP3 bez internetu + texty v PDF · odkaz v popisu', nxt='', nxtlab='', cz='Kurz'),
      'Malá pauza. Tady slyšíte prvních deset formulářů. Všech čtyřicet formulářů a čtyřicet e-mailů, k tomu texty v PDF, najdete v audiokurzu Zkouška A2 do sluchátek, který si můžete koupit. Odkaz je v popisu videa. A teď e-maily.', pad=1.0)

for i, n in enumerate(range(A, B + 1), 1):
    e = D['p'][n - 1]; subj = e['subject']
    chap(f'E-mail {n}: {subj}')
    sit = priv(masc(e['situation']))
    P.add(dict(kind='x-intro', chip=f'E-mail {n} / 40', title=subj, sub='Psaní · úloha 2 · minimálně 35 slov', tag='🎧 Čeština A2 do sluchátek', subj=subj),
          f'E-mail {cznum(n)}: {subj}. {sit}', pad=0.5)
    mod = e['model']
    for a, b in FIX.get(f'p{n:02d}', []): mod = mod.replace(a, b)
    mod = priv(masc(mod))
    lines = mod.split('\n'); greet, close = lines[0], '\n'.join(lines[-2:]); body = ' '.join(lines[1:-2])
    sents = [s.strip() for s in re.split(r'(?<=[.!?])(?<![0-9]\.)\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])', body) if s.strip()]
    to = e['to'].replace('lobecska', 'nadrazni').replace('kralupy', 'melnik')
    pr = [dict(q=masc(x['q']), om=x['om']) for x in e['prompts']]
    mb = dict(kind='p-model', subj=subj, to=to, greet=greet, sents=sents, close=close, pr=pr)
    still(dict(mb, hi=-2), 3.0, 'p')
    P.add(dict(mb, hi=-1), greet, pad=0.1)
    for k, s in enumerate(sents):
        P.add(dict(mb, hi=k), s, pad=0.3)

chap('Konec')
P.add(dict(kind='x-outro', line='Celou zkoušku zdarma na webu', sub='Zkouška A2 nanečisto · kurz do sluchátek – odkaz v popisu', nxt='', nxtlab='', cz='Konec'),
      'To je konec dnešního rádia. Formuláře a e-maily si zdarma napíšete na webu Zkouška A2 nanečisto, web vám spočítá slova. Celý audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu videa. Odebírejte kanál, další rádio příští čtvrtek.', pad=2.5)

p = P.dump(dict(cz='Rádio', uk='Радіо', en='Radio', ru='Радио', vi='Radio', chapters=chapters))
n, ch = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{P.id}.json'))
T = p['duration']; print(P.id, f'{int(T // 60)}:{int(T % 60):02d}', 'відсутні голоси:', n, ch)
