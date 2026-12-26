"""Рубрика «Zkouška nanečisto · varianta N» — уся усна частина + Psaní з повного варіанта сайту (1.12.2026).

python3 tools/yt/zk.py 1   -> $YT_OUT/zk01/plan.json   (потім: build.py --slides --copy zk01)

Структура (≈15–17 хв): інтро → як це працює → Psaní 1 → Psaní 2 → Mluvení 1 → 2 → 3 → 4 → підсумок балів → CTA → аутро.
Після кожної úlohy — «Kolik bodů?»: офіційні критерії + слабка vs сильна відповідь (самооцінка).
Голоси: Daniel — ведучий і кандидат (чоловічий рід), Michaela — екзаменаторка. Числа/дати озвучуються словами (tts_cs).
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from gen import Plan, masc, fem, words, cznum
from voice import EL_M, EL_F

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ROOT = gen.ROOT
V = json.load(open(os.environ['BONUS'], encoding='utf-8')) if os.environ.get('BONUS') else json.load(open(os.path.join(ROOT, 'data-variants.json'), encoding='utf-8'))['variants'][N - 1]  # BONUS=<json>: sváteční zkouška (5.12)
PRIV = [('V Kralupech', 'V Mělníku'), ('v Kralupech', 'v Mělníku'), ('Kralupy', 'Mělník'), ('Kralup', 'Mělníka'), ('Lobečská', 'Nádražní')]  # без реального міста родини
V = json.loads(__import__('functools').reduce(lambda t, ab: t.replace(*ab), PRIV, json.dumps(V, ensure_ascii=False)))
W, S = V['writing'], V['speaking']


def clean(t):
    for a, b in PRIV: t = t.replace(a, b)
    return t


P = Plan(f'z{N:02d}'); P.id = f'zk{N:02d}'; P.k = 'z'; P.side = None
RN = int(os.environ.get('REAL', 0))  # Reálná zkouška 2026: číslo varianty 1–10
ZK = dict(zk=RN or N, real=1) if RN else dict(zk=N)
# дати термінів не показуємо (рішення Андре 18.12)
chapters = []


def chap(t): chapters.append((round(sum(s['dur'] for s in P.segs), 2), t))


def add(slide, text=None, v=EL_M, pad=0.8, sec='z', part='', **kw):
    P.add(dict(slide, **ZK, sec=sec, zpart=part), text, v=v, pad=pad, side='', **kw)
    P.segs[-1]['slide']['sec'] = sec


def wait(slide, n, msg, sec, part):
    for c in range(min(n, 5), 0, -1):  # пауза ≤ 5 с (Андре 7–8.12)
        add(dict(slide, kind=slide['kind'] + '-wait', c=c, msg=msg, tick=1, ding=int(c == 1)), sec=sec, part=part)


PARTS = [('f', 'Psaní 1', 'Formulář', 8), ('p', 'Psaní 2', 'E-mail', 12), ('m', 'Mluvení 1', 'Otázky', 8),
         ('d', 'Mluvení 2', 'Dialogy', 12), ('v', 'Mluvení 3', 'Vyprávění', 10), ('r', 'Mluvení 4', 'Domluva', 7)]


def sec_slide(i, sub, time, crit, uk, text):
    k, nm, what, pts = PARTS[i]
    chap(f'{nm} – {what}')
    add(dict(kind='zk-sec', i=i + 1, nm=nm, what=what, pts=pts, sub=sub, time=time, crit=crit, uk=uk), text, sec=k, part=f'{nm} · {what}', pad=1.0)


def score(i, items, bad, good, uk, text):
    o = (V.get('score') or {}).get(str(i))  # 26.12: приклади під тему святкової zkoušky
    if o:
        bad = o[0]; good = o[1] or good
        if o[2]: text = re.sub(r'Jedno slovo, například.*', o[2], text)
    k, nm, what, pts = PARTS[i]
    add(dict(kind='zk-score', nm=nm, pts=pts, items=items, bad=bad, good=good, uk=uk), text, sec=k, part=f'{nm} · body', pad=1.6)


# ---------- ІНТРО ----------
chap('Úvod')
add(dict(kind='zk-intro', parts=[(nm, what, pts) for _, nm, what, pts in PARTS]),
    (f'Reálná zkouška dva tisíce dvacet šest. Termín {cznum(RN)}. {("Takhle vypadá zkouška " + V["say"] + ".") if V["say"].startswith("podle") else ("Takhle vypadala zkouška " + V["say"] + " podle lidí, kteří ji dělali.")} Psaní a celá ústní zkouška.' if False else f'Reálná zkouška dva tisíce dvacet šest. Varianta {cznum(RN)}. Témata, která lidé na zkoušce opravdu dostali. Psaní a celá ústní zkouška.' if RN else f'Zkouška A2 nanečisto. Varianta {cznum(N)}. Psaní a celá ústní zkouška – jako na skutečné zkoušce.'), pad=0.6)
add(dict(kind='zk-how', items=['⏱ Když běží čas – odpovídejte nahlas', '⏸ Potřebujete víc času? Zastavte video', '✅ Potom vzorová odpověď a body'],
         uk='Коли йде таймер — відповідайте вголос · потрібно більше часу — зупиніть відео · потім зразок і бали'),
    'Když běží čas, odpovídejte nahlas. Potřebujete víc času? Zastavte video. Potom uslyšíte vzorovou odpověď a dáte si body.', pad=0.6)

# ---------- PSANÍ 1 ----------
t1 = W['t1']
sec_slide(0, f"{t1['form']}", 'Na zkoušce: Psaní 1 + 2 = 25 minut', ['3 otázky', 'celá věta', 'minimálně 10 slov'],
          'Формуляр: 3 питання, на кожне — повне речення, мінімум 10 слів',
          f"Psaní, úloha jedna. Formulář. {masc(t1['situation'])} Na každou otázku odpovězte celou větou, minimálně deset slov.")
for k, (q, a) in enumerate(zip(t1['questions'], t1['models']), 1):
    a = clean(masc(a)); base = dict(kind='f-q', sit=t1['form'], k=k, q=q, name=t1['form'])
    add(base, q, pad=0.5, sec='f', part='Psaní 1 · Formulář')
    wait(base, 5, 'Pište! Celá věta, minimálně 10 slov.', 'f', 'Psaní 1 · Formulář')
    add(dict(base, kind='f-a', a=a, wc=words(a)), a, pad=0.9, sec='f', part='Psaní 1 · Formulář')
q0, a0 = t1['questions'][0], clean(masc(t1['models'][0]))
score(0, ['Celá věta, ne jedno slovo', 'Minimálně 10 slov', 'Odpovídá přesně na otázku', 'Bez velkých chyb'],
      'Běhám.', a0, 'Одне слово = 0 балів. Повне речення з 10+ слів, яке відповідає на питання, — до 8 балів',
      f'Kolik bodů? Celé věty s deseti slovy, které odpovídají na otázku, vám dají až osm bodů. Jedno slovo, například „Běhám“, nestačí.')

# ---------- PSANÍ 2 ----------
t2 = W['t2']
pr = [dict(q=masc(x['q']), om=x['om']) for x in t2['prompts']]
sec_slide(1, t2['subject'], 'Na zkoušce: Psaní 1 + 2 = 25 minut', ['5 obrázků = 5 vět', 'minimálně 35 slov', 'pozdrav a podpis'],
          'E-mail за 5 картинками: по реченню на кожну, мінімум 35 слів, привітання й підпис',
          f"Psaní, úloha dvě. E-mail. {masc(t2['situation'])} Ke každému obrázku napište jednu větu, celkem minimálně třicet pět slov.")
base = dict(kind='p-task', subj=t2['subject'], sit=masc(t2['situation']), to=t2['to'], pr=pr, sec='p')
add(base, None, dur=2.0, sec='p', part='Psaní 2 · E-mail')
wait(base, 5, 'Zastavte video a napište e-mail.', 'p', 'Psaní 2 · E-mail')
mod = clean(masc(t2['model'])).replace('Andrij Kovalenko', 'Andrij Kovalenko').replace('chtěla bych', 'chtěl bych').replace('já, manžel a syn', 'já, manželka a syn').replace('Julija Petrenko', 'Andrij Petrenko')
lines = mod.split('\n'); greet, close = lines[0], '\n'.join(lines[-2:]); body = ' '.join(lines[1:-2])
sents = [x.strip() for x in re.split(r'(?<=[.!?])(?<![0-9]\.)\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])', body) if x.strip()]
mb = dict(kind='p-model', subj=t2['subject'], to=t2['to'], greet=greet, sents=sents, close=close, pr=pr)
add(dict(mb, hi=-1), greet, pad=0.1, sec='p', part='Psaní 2 · vzor')
for k, x in enumerate(sents): add(dict(mb, hi=k), x, pad=0.1, sec='p', part='Psaní 2 · vzor')
wc = words(mod)
score(1, ['Pozdrav na začátku', '1 věta ke každému z 5 obrázků', f'Minimálně 35 slov (vzor má {wc})', 'Pozdrav a podpis na konci'],
      'Hledám byt. Centrum. 18 000 Kč.', sents[0] if sents else '', 'Менше 35 слів = 0 балів! Кожна картинка — окреме повне речення. До 12 балів',
      'Kolik bodů? Za e-mail je až dvanáct bodů. Pozor: když má e-mail méně než třicet pět slov, máte nula bodů. Ke každému obrázku napište celou větu.')

# ---------- MLUVENÍ 1 ----------
sec_slide(2, '2 témata · 4 otázky ke každému', 'Na zkoušce: celé Mluvení asi 15 minut', ['8 otázek', 'odpovídejte celou větou', 'stejný čas jako v otázce'],
          '2 теми по 4 питання. Відповідайте повним реченням, у тому ж часі, що й питання',
          'Mluvení, úloha jedna. Zkoušející vám položí osm otázek ke dvěma tématům. Odpovídejte celou větou.')
qn = 0
if S.get('warm'):
    wq, wa = S['warm']; wa = clean(masc(wa))
    base = dict(kind='m-q', k=0, tot=8, q=wq, cz='Rozcvička', wu=1)
    add(base, 'Na začátku se zkoušející skoro vždycky zeptá: ' + wq, v=EL_F, pad=0.4, sec='m', part='Mluvení 1 · rozcvička')
    wait(dict(base, kind='m'), 5, 'Teď vy! Odpovězte nahlas.', 'm', 'Mluvení 1 · rozcvička')
    add(dict(base, kind='m-a', a=wa), wa, pad=0.6, sec='m', part='Mluvení 1 · rozcvička')
for ti, tp in enumerate(S['t1'], 1):
    add(dict(kind='zk-topic', i=ti, top=tp['topic']), f"Téma {cznum(ti) if ti > 1 else 'jedna'}: {tp['topic']}.", v=EL_F, pad=0.6, sec='m', part='Mluvení 1 · Otázky')
    for q, a in zip(tp['questions'], tp['answers']):
        qn += 1; q2, a2 = masc(q), clean(masc(a))
        base = dict(kind='m-q', k=qn, tot=8, q=q2, cz=tp['topic'])
        add(base, q2, v=EL_F, pad=0.4, sec='m', part='Mluvení 1 · ' + tp['topic'])
        wait(dict(base, kind='m'), 5, 'Teď vy! Odpovězte nahlas.', 'm', 'Mluvení 1 · ' + tp['topic'])
        add(dict(base, kind='m-a', a=a2), a2, pad=0.6, sec='m', part='Mluvení 1 · ' + tp['topic'])
score(2, ['1 bod za každou otázku', 'Celá věta – nejlépe dvě', 'Správný čas: byl jsem / budu', 'Konkrétně: kde, kdy, kolik'],
      'Ve skladu.', clean(masc(S['t1'][0]['answers'][0])), 'За кожне питання 1 бал. Одне слово — мало; два повні речення — надійно',
      'Kolik bodů? Za každou otázku máte jeden bod, celkem osm. Jedno slovo nestačí – odpovězte celou větou, nejlépe dvěma.')

# ---------- MLUVENÍ 2 ----------
sec_slide(3, '2 karty · 4 otázky na každé kartě', 'Na zkoušce: celé Mluvení asi 15 minut', ['3 otázky podle karty', '1 vlastní otázka', 'vykejte: máte, můžete'],
          '2 картки: 3 питання за підказками + 1 своє. Звертайтеся на «ви»',
          'Mluvení, úloha dvě. Dostanete dvě karty. Na každé kartě položíte čtyři otázky: tři podle nápovědy a jednu vlastní.')
for ci, cd in enumerate(S['t2'], 1):
    sit, goal = cd['situation'], cd['goal']; cues = cd['points']; nm = f'Karta {ci}'
    add(dict(kind='d-card', sit=sit, goal=goal, cues=cues, name=nm), f'Karta {cznum(ci) if ci > 1 else "jedna"}. {sit} {goal}', pad=0.6, sec='d', part=f'Mluvení 2 · karta {ci}')
    dl = cd['dialog']; lines = [['T', fem(dl[0][1])]]
    add(dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=0, lines=list(lines), name=nm), fem(dl[0][1]), v=EL_F, pad=0.4, sec='d', part=f'Mluvení 2 · karta {ci}')
    k = 0
    for r, t in dl[1:]:
        if r == 'u':
            wait(dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=k, lines=list(lines), name=nm), 5, 'Odpovězte zkoušející!', 'd', f'Mluvení 2 · karta {ci}')
            lines.append(['U', masc(t)]); lines = lines[-3:]
            add(dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=k, lines=list(lines), name=nm), masc(t), pad=0.3, sec='d', part=f'Mluvení 2 · karta {ci}')
            continue
        if r == 'U' and k < 4:
            k += 1
            wait(dict(kind='d-cue', sit=sit, goal=goal, cues=cues, k=k, lines=[], name=nm), 5, 'Teď vy! Zeptejte se.', 'd', f'Mluvení 2 · karta {ci}')
            lines = [['U', masc(t)]]
            add(dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=k, lines=list(lines), name=nm), masc(t), pad=0.3, sec='d', part=f'Mluvení 2 · karta {ci}')
        else:
            t2_ = fem(t) if r == 'T' else masc(t); lines.append([r, t2_]); lines = lines[-3:]
            add(dict(kind='d-chat', sit=sit, goal=goal, cues=cues, k=k, lines=list(lines), name=nm), t2_, v=EL_F if r == 'T' else EL_M, pad=0.4, sec='d', part=f'Mluvení 2 · karta {ci}')
score(3, ['Celá otázka, ne jen slovo z karty', 'Tázací slovo: kolik, kdy, jak', 'Vykání: máte, můžu…?', 'Vlastní 4. otázka'],
      'Cena?', 'Kolik to stojí?', 'Повне питання на «ви», а не слово з картки. 2 картки × 4 питання = до 12 балів',
      'Kolik bodů? Za obě karty je až dvanáct bodů. Nečtěte jen slovo z karty – udělejte z něj celou zdvořilou otázku.')

# ---------- MLUVENÍ 3 ----------
t3 = S['t3']
pics = [dict(t=re.sub(r'^[^A-Za-zÀ-ž]+', '', x).strip(), om=t3['om'][i][0]) for i, x in enumerate(t3['pictures'])]
sec_slide(4, t3['title'], 'Na zkoušce: celé Mluvení asi 15 minut', ['4 obrázky', 'minulý čas', 'potom, nakonec'],
          'Розповідь за 4 картинками — обов\'язково в минулому часі',
          'Mluvení, úloha tři. Vyprávějte příběh podle čtyř obrázků. Vždycky v minulém čase.')
SCN = [gen.scene(x) for x in t3['scn']] if t3.get('scn') else None
base = dict(kind='v-pics', q=t3['q'], pics=pics, scn=SCN, name=t3['title'])
add(base, t3['q'], v=EL_F, pad=0.5, sec='v', part='Mluvení 3 · Vyprávění')
wait(base, 5, 'Teď vy! Vyprávějte v minulém čase.', 'v', 'Mluvení 3 · vyprávějte')
sents = [x.strip() for x in re.split(r'(?<=[.!?])(?<![0-9]\.)\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])', clean(masc(t3['model']))) if x.strip()]
mp = t3.get('map') or [min(3, i * 4 // len(sents)) for i in range(len(sents))]
for k, x in enumerate(sents):
    add(dict(kind='v-model', q=t3['q'], pics=pics, scn=SCN, sents=sents, hi=k, map=mp, name=t3['title']), x, pad=0.0, sec='v', part='Mluvení 3 · vzor')
score(4, ['Minulý čas: ' + ('zdobili, skočila, spadl' if t3.get('scn') else 'balili, přijelo, jedli'), 'Všechny 4 obrázky', 'Spojky: ráno, potom, večer', 'Aspoň 2 věty k obrázku'],
      'Rodina balí věci.', sents[1] if len(sents) > 1 else '', 'Обов\'язково минулий час і всі 4 картинки — до 10 балів',
      'Kolik bodů? Za příběh je až deset bodů. Nejdůležitější je minulý čas a všechny čtyři obrázky.')

# ---------- MLUVENÍ 4 ----------
t4 = S['t4']
opts = [dict(t=o['label'], om=o['om'][0], scn=None) for o in t4['options']]
sec_slide(5, 'Domluvte se se zkoušející', 'Na zkoušce: celé Mluvení asi 15 minut', ['navrhněte', 'reagujte', 'vyberte a řekněte proč'],
          'Домовтеся з екзаменаторкою на «ти»: запропонуйте, відреагуйте, виберіть і поясніть чому',
          'Mluvení, úloha čtyři. Domluvte se se zkoušející. Tady si tykáte. Vyberte jednu možnost a řekněte proč.')
dl = t4['dialog']; t0 = fem(dl[0][1])
base = dict(kind='r-task', sit=t4['situation'], opts=opts, name='Situace')
add(base, t0, v=EL_F, pad=0.5, sec='r', part='Mluvení 4 · Domluva')
lines = [['T', t0]]
for r, t in dl[1:]:
    t2_ = fem(t) if r == 'T' else masc(t)
    if r == 'U':
        wait(dict(kind='zk-dlg', lines=list(lines[-3:])), 5, 'Teď vy!', 'r', 'Mluvení 4 · Domluva')
    lines.append([r, t2_])
    add(dict(kind='r-dialog', lines=list(lines[-3:]), name='Situace'), t2_, v=EL_F if r == 'T' else EL_M, pad=0.3, sec='r', part='Mluvení 4 · Domluva')
score(5, ['Navrhněte: Můžeme…', 'Reagujte na zkoušející', 'Vyberte jednu možnost', 'Řekněte proč: protože…'],
      'Květiny.', 'Protože má ráda květiny a udělají jí radost.', 'Пропозиція + реакція + вибір + «protože…» — до 7 балів (+3 за вимову за всю усну частину)',
      'Kolik bodů? Za domluvu je až sedm bodů. A za výslovnost v celé ústní části dostanete ještě až tři body.')

# ---------- ПІДСУМОК ----------
chap('Výsledek: kolik máte bodů?')
add(dict(kind='zk-total', parts=[(nm, what, pts) for _, nm, what, pts in PARTS]),
    'Sečtěte si body. Za Mluvení můžete mít čtyřicet bodů a potřebujete aspoň dvacet čtyři. Za Psaní je dvacet bodů – spolu se čtením a poslechem potřebujete z písemné části aspoň čtyřicet dva bodů ze sedmdesáti.', pad=1.6)
add(dict(kind='zk-cta'), 'Kolik bodů máte? Napište do komentáře. Celý audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu videa. A odebírejte kanál – další varianta už brzy.', pad=1.8)
chap('Co dál')
add(dict(kind='zk-outro', nxt=N + 1),
    'Celou zkoušku i se čtením a poslechem si můžete udělat zdarma na webu Zkouška A2 nanečisto. Odkaz je v popisu.', pad=2.5)

p = P.dump(dict(chapters=chapters, variant=N))
n, ch = gen.voice.save_missing(os.path.join(ROOT, 'tools', 'el', f'miss_zk{N:02d}.json'))
T = p['duration']
print(P.id, f'{int(T // 60)}:{int(T % 60):02d}', len(P.segs), 'segs; chapters:', [c[1] for c in chapters]); print('відсутні голоси:', n, 'фраз,', ch, 'символів')
