"""«Čeština A2 do sluchátek» — радіо-випуски з уже опублікованих уроків (3.12.2026).

python3 tools/yt/radio.py m1 [від] [до]   -> $YT_OUT/rad_m1/plan.json (Mluvení 1, теми 1–10 за замовчуванням (Андре 3.12: у радіо лише 10 з 40))

Правило (план монетизації 2.12): радіо = безкоштовний шматок і реклама аудіокурсу, не його копія:
лише опубліковані уроки тем 1–25, без 12 фраз курсу, без блоків курсу; заклик до курсу — в середині й наприкінці.
Формат для слухання: питання → 3 с тиші (без тікання) → зразкова відповідь. Після кожних 5 тем — коротка пауза-рубрика.
"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('YT_REUSE', '1')
import gen, voice
from gen import Plan, cznum, masc, FIX, fr
from voice import EL_M, EL_F

PART = sys.argv[1] if len(sys.argv) > 1 else 'm1'
A = int(sys.argv[2]) if len(sys.argv) > 2 else 1
B = int(sys.argv[3]) if len(sys.argv) > 3 else 10  # Андре 3.12: лише 10 тем з 40 у кожній частині — більше ні
D = gen.data()
assert PART in ('m1', 'm2'), 'поки що лише Mluvení 1 і 2'

P = Plan('m01' if PART == 'm1' else 'd01'); P.id = f'rad_{PART}' if (A, B) == (1, 10) else f'rad_{PART}_{A}_{B}'
P.side = gen.scene('radio') or P.side
chapters = []
def chap(t): chapters.append((round(sum(s['dur'] for s in P.segs), 2), t))
def still(slide, dur): P.segs.append(dict(slide=dict(slide, sec=('m' if PART == 'm1' else 'd'), n=1), dur=dur, audio=None, sub=None))

N = B - A + 1
# як в опублікованих уроках (мовець — чоловік, Daniel)
RADFIX = [('Jmenuju se Olena Kovalenko. Přátelé mi říkají Lena.', 'Jmenuju se Oleh Kovalenko. Přátelé mi říkají Olek.'), ('manžela, dva syny', 'manželku, dva syny'), ('o víkendu vaří manžel.', 'o víkendu vaří manželka.'), ('spolu s manželem, on nosí tašky', 'spolu s manželkou, já nosím tašky')]
PRIV = [('v Kralupech nad Vltavou', 'v Mělníku'), ('v Kralupech', 'v Mělníku'), ('Kralupy', 'Mělník'), ('Kralup', 'Mělníka'), ('Lobečská', 'Nádražní')]  # без реального міста родини
chap('Úvod – jak poslouchat')
P.add(dict(kind='x-intro', chip='ČEŠTINA A2 DO SLUCHÁTEK', title=(f'Mluvení 1 · {N} témat' if PART == 'm1' else f'Mluvení 2 · {N} karet'), sub='poslouchejte otázku · odpovězte nahlas · potom vzorová odpověď', tag='🎧 Rádio pro zkoušku A2 · trvalý pobyt', cz='Rádio'),
      (f'Čeština A2 do sluchátek. Mluvení, úloha jedna: {cznum(N)} témat se vzorovými odpověďmi. Poslouchejte otázku, odpovězte nahlas a potom uslyšíte vzorovou odpověď. Můžete poslouchat v práci, v autě nebo na procházce.' if PART == 'm1' else f'Čeština A2 do sluchátek. Mluvení, úloha dvě: {cznum(N)} karet s dialogy. Uslyšíte, na co se máte zeptat. Zeptejte se nahlas a potom uslyšíte vzorovou otázku a odpověď zkoušející. Můžete poslouchat v práci, v autě nebo na procházce.'), pad=1.0)

for i, n in enumerate(range(A, B + 1), 1):
    if PART == 'm2':
        e = D['d'][n - 1]; cz = e['cz']; sit, goal = e['situation'], e['goal']
        for x, y in PRIV: sit, goal = sit.replace(x, y), goal.replace(x, y)
        cues = [p[0] for p in e['pairs']]
        chap(f'Karta {n}: {cz}')
        P.add(dict(kind='x-intro', chip=f'Karta {n} / 40', title=cz, sub=goal, tag='🎧 Čeština A2 do sluchátek', cz=cz), f'Karta {cznum(n)}. {sit} {goal}', pad=0.6)
        lines = []; k = 0; dl = e['dialog']
        for j, (r, t) in enumerate(dl):
            t = masc(t)
            for x, y in PRIV: t = t.replace(x, y)
            base = dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=k, name=cz)
            if r == 'U' and k < len(cues):
                k += 1; cue = cues[k - 1]
                cue_t = 'Zeptejte se na vlastní otázku.' if cue.startswith('…') else 'Zeptejte se: ' + (re.sub(r'\bKč\b', 'cena', cue.rstrip('?')).strip() or 'cena') + '.'
                P.add(dict(base, k=k, lines=list(lines)), cue_t, pad=0.3)
                still(dict(base, k=k, lines=list(lines)), 3.0)
            lines.append([r, t]); lines = lines[-3:]
            P.add(dict(base, k=k, lines=list(lines)), t, v=(EL_F if r == 'T' else EL_M), pad=0.4)
        if i == N // 2:
            chap('Celý kurz do sluchátek')
            P.add(dict(kind='x-outro', line='Všech 40 karet do sluchátek', sub='MP3 bez internetu · odkaz v popisu', nxt='', nxtlab='', cz='Kurz'),
                  'Malá pauza. Tady slyšíte první karty. Všech čtyřicet karet každé části zkoušky si můžete pustit do sluchátek i bez internetu. Odkaz najdete v popisu videa. A teď pokračujeme.', pad=1.2)
        continue
    cz, tr, qa = D['m'][n - 1]
    chap(f'Téma {n}: {cz}')
    P.add(dict(kind='x-intro', chip=f'Téma {n} / 40', title=cz, sub='poslouchejte a odpovězte nahlas', tr=' · '.join(tr), tag='🎧 Čeština A2 do sluchátek', cz=cz),
          f'Téma {cznum(n)}: {cz}.', pad=0.6)
    for k, (q, a) in enumerate(qa, 1):
        q, a = masc(q), masc(a)
        for x, y in FIX.get(f'm{n:02d}', []): a = a.replace(x, y)
        for x, y in PRIV + RADFIX: q, a = q.replace(x, y), a.replace(x, y)
        base = dict(kind='m-q', k=k, q=q, cz=cz)
        P.add(base, q, pad=0.4)
        still(base, 3.0)
        P.add(dict(base, kind='m-a', a=a), a, pad=0.8)
    if i == N // 2:  # один заклик до курсу посередині
        chap('Celý kurz do sluchátek')
        P.add(dict(kind='x-outro', line='Všech 40 témat do sluchátek', sub='MP3 bez internetu · 12 frází po každých 5 tématech · odkaz v popisu', nxt='', nxtlab='', cz='Kurz'),
              'Malá pauza. Tady slyšíte první témata. Všech čtyřicet témat každé části zkoušky, s frázemi po každých pěti tématech, si můžete pustit do sluchátek i bez internetu. Odkaz najdete v popisu videa. A teď pokračujeme.', pad=1.2)

chap('Konec')
P.add(dict(kind='x-outro', line='Celou zkoušku zdarma na webu', sub='Zkouška A2 nanečisto · kurz do sluchátek – odkaz v popisu', nxt='', nxtlab='', cz='Konec'),
      'To je konec dnešního rádia. Celou zkoušku si zdarma vyzkoušíte na webu Zkouška A2 nanečisto a všech čtyřicet ' + ('témat' if PART == 'm1' else 'karet') + ' do sluchátek najdete v popisu videa. Odebírejte kanál, další rádio už brzy.', pad=2.5)

p = P.dump(dict(cz='Rádio', uk='Радіо', en='Radio', ru='Радио', vi='Radio', chapters=chapters))
n, ch = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{P.id}.json'))
T = p['duration']; print(P.id, f'{int(T // 60)}:{int(T % 60):02d}', 'відсутні голоси:', n, ch)
