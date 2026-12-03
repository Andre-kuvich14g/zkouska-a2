"""«Čeština A2 do sluchátek» — радіо-випуски з уже опублікованих уроків (3.12.2026).

python3 tools/yt/radio.py m1 [від] [до]   -> $YT_OUT/rad_m1/plan.json (Mluvení 1, теми 1–10 за замовчуванням (Андре 3.12: у радіо лише 10 з 40))

Правило (план монетизації 2.12): радіо = безкоштовний шматок і реклама аудіокурсу, не його копія:
лише опубліковані уроки тем 1–25, без 12 фраз курсу, без блоків курсу; заклик до курсу — в середині й наприкінці.
Формат для слухання: питання → 3 с тиші (без тікання) → зразкова відповідь. Після кожних 5 тем — коротка пауза-рубрика.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('YT_REUSE', '1')
import gen, voice
from gen import Plan, cznum, masc, FIX, fr
from voice import EL_M, EL_F

PART = sys.argv[1] if len(sys.argv) > 1 else 'm1'
A = int(sys.argv[2]) if len(sys.argv) > 2 else 1
B = int(sys.argv[3]) if len(sys.argv) > 3 else 10  # Андре 3.12: лише 10 тем з 40 у кожній частині — більше ні
D = gen.data()
assert PART == 'm1', 'поки що лише Mluvení 1'

P = Plan('m01'); P.id = f'rad_{PART}' if (A, B) == (1, 10) else f'rad_{PART}_{A}_{B}'
P.side = gen.scene('radio') or P.side
chapters = []
def chap(t): chapters.append((round(sum(s['dur'] for s in P.segs), 2), t))
def still(slide, dur): P.segs.append(dict(slide=dict(slide, sec='m', n=1), dur=dur, audio=None, sub=None))

N = B - A + 1
# як в опублікованих уроках (мовець — чоловік, Daniel)
RADFIX = [('Jmenuju se Olena Kovalenko. Přátelé mi říkají Lena.', 'Jmenuju se Oleh Kovalenko. Přátelé mi říkají Olek.'), ('manžela, dva syny', 'manželku, dva syny'), ('o víkendu vaří manžel.', 'o víkendu vaří manželka.'), ('spolu s manželem, on nosí tašky', 'spolu s manželkou, já nosím tašky')]
PRIV = [('v Kralupech nad Vltavou', 'v Mělníku'), ('v Kralupech', 'v Mělníku'), ('Kralupy', 'Mělník'), ('Kralup', 'Mělníka'), ('Lobečská', 'Nádražní')]  # без реального міста родини
chap('Úvod – jak poslouchat')
P.add(dict(kind='x-intro', chip='ČEŠTINA A2 DO SLUCHÁTEK', title=f'Mluvení 1 · {N} témat', sub='poslouchejte otázku · odpovězte nahlas · potom vzorová odpověď', tag='🎧 Rádio pro zkoušku A2 · trvalý pobyt', cz='Rádio'),
      f'Čeština A2 do sluchátek. Mluvení, úloha jedna: {cznum(N)} témat se vzorovými odpověďmi. Poslouchejte otázku, odpovězte nahlas a potom uslyšíte vzorovou odpověď. Můžete poslouchat v práci, v autě nebo na procházce.', pad=1.0)

for i, n in enumerate(range(A, B + 1), 1):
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
      'To je konec dnešního rádia. Celou zkoušku si zdarma vyzkoušíte na webu Zkouška A2 nanečisto a všech čtyřicet témat do sluchátek najdete v popisu videa. Odebírejte kanál, další rádio už brzy.', pad=2.5)

p = P.dump(dict(cz='Rádio', uk='Радіо', en='Radio', ru='Радио', vi='Radio', chapters=chapters))
n, ch = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{P.id}.json'))
T = p['duration']; print(P.id, f'{int(T // 60)}:{int(T % 60):02d}', 'відсутні голоси:', n, ch)
