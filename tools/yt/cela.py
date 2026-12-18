"""«Celá zkouška A2 nanečisto – varianta N»: увесь іспит від А до Я (рішення Андре 11.12.2026, щоп'ятниці).

python3 tools/yt/cela.py 1   -> $YT_OUT/cz01/plan.json (+ tools/el/miss_cz01.json)
Склад: інтро → ČTENÍ (5 úloh, нове) → PSANÍ (з zk.py) → POSLECH (з gen_poslech.py) → MLUVENÍ (з zk.py) → бали → CTA → аутро.
Перед кожною частиною — коротке пояснення (скільки úloh, балів, часу на іспиті). Пауза ≤ 5 с.
Далі: python3 tools/yt/build.py --slides --copy cz01
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from gen import cznum
from voice import EL_M, EL_F

N = int(sys.argv[1]); OUT = gen.OUT; ID = f'cz{N:02d}'
LABEL = f'Celá zkouška A2 · varianta {N}'
V = json.load(open(os.path.join(gen.ROOT, 'data-variants.json')))['variants'][N - 1]
V = json.loads(gen.priv(json.dumps(V, ensure_ascii=False)))
R = V['reading']
for scr in ('gen_poslech.py', 'zk.py'):
    subprocess.run([sys.executable, os.path.join(HERE, scr), str(N)], check=True, stdout=subprocess.DEVNULL)
L = json.load(open(f'{OUT}/l{N:02d}/plan.json')); Z = json.load(open(f'{OUT}/zk{N:02d}/plan.json'))

P = gen.Plan('c01'); P.id = ID; P.k = 'c'; P.n = N; P.side = None
chapters = []
def T(): return round(sum(s['dur'] for s in P.segs), 2)
def chap(t): chapters.append((T(), t))
import re as _re
from tts_cs import say_cs as _say
_FIX = [('ve dva. patře', 've druhém patře'), ('patnáct. den', 'patnáctý den'), ('do sedm oznámit', 'do sedmi hodin oznámit'),
        ('od sedm do patnáct třicet', 'od sedmi do patnácti třiceti'), ('deset %', 'deset procent'), ('Pozor!.', 'Pozor!'),
        ('Po + St sedmnáct:', 'pondělí a středa v sedmnáct hodin:'), ('Út + Čt osmnáct:', 'úterý a čtvrtek v osmnáct hodin:'),
        (' / lekce', ' za lekci'), ('… něco … Kč.', '… něco … korun.')]
def _fix(t):
    if not t: return t
    t = _say(t)
    for a, b in _FIX: t = t.replace(a, b)
    return _re.sub(r'(ledna|února|března|dubna|května|června|července|srpna|září|října|listopadu|prosince) ([A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])', r'\1. \2', t)
def add(slide, text=None, v=EL_M, pad=0.8, sec='c'):
    text = _fix(text)
    P.add(dict(slide, cela=1, bonus=LABEL), text, v=v, pad=pad, side='')
    P.segs[-1]['slide']['sec'] = sec
def wait(slide, n=5, msg='Vyberte odpověď'):
    for c in range(min(n, 5), 0, -1):
        add(dict(slide, kind='c-q-wait', c=c, msg=msg, tick=1, ding=int(c == 1)))

PARTS = [('Čtení', '5 úloh · 25 bodů · 40 min'), ('Psaní', '2 úlohy · 20 bodů · 25 min'), ('Poslech', '5 úloh · 25 bodů · 40 min'), ('Mluvení', '4 úlohy · 40 bodů · 15 min')]
VN = cznum(N)
chap('Úvod')
add(dict(kind='sb-sec', ic='🌿', t='Klid. Zvládnete to.', uk='Хвилюватися перед іспитом — нормально. Хто тренується, той складає.'),
    'Máte ze zkoušky trochu strach? To je úplně normální. Skoro každý se před zkouškou bojí. Ale zkouška A2 není past. Ptá se na obyčejné věci ze života: obchod, lékař, práce, rodina. Kdo pravidelně trénuje, ten ji udělá. A právě to dnes uděláme spolu.', pad=1.0, sec='z')
add(dict(kind='cz-intro', vn=N, parts=PARTS), f'Celá zkouška A2 nanečisto, varianta {VN}. Projdeme celou zkoušku k trvalému pobytu od začátku do konce: čtení, psaní, poslech a ústní zkoušku. Před každou částí vám řekneme, jak funguje a kolik bodů můžete získat. Připravte si papír a tužku. Když potřebujete víc času, zastavte video. A pokud chcete trénovat i bez obrazovky, v práci nebo v autě, máme pro vás audiokurz Zkouška A2 do sluchátek, odkaz je v popisu.', pad=1.0, sec='z')
add(dict(kind='cz-part', chip='JAK SE ZKOUŠKA SKLÁDÁ', t='Dvě části', facts=[('Písemná', 'čtení, psaní, poslech'), ('70 bodů', 'minimum 42'), ('Ústní', 'mluvení'), ('40 bodů', 'minimum 24')], uk='Письмова частина — 70 балів (мінімум 42), усна — 40 балів (мінімум 24). Треба скласти обидві.'),
    'Zkouška má dvě části. Písemná část má sedmdesát bodů a potřebujete aspoň čtyřicet dva. Ústní část má čtyřicet bodů a potřebujete aspoň dvacet čtyři. Musíte udělat obě části.', pad=1.0, sec='z')

# ---------------- ČTENÍ ----------------
chap('Čtení – úvod')
add(dict(kind='cz-part', chip='ČÁST 1 / 4', t='Čtení', facts=[('5 úloh', '25 otázek'), ('25 bodů', '1 bod za otázku'), ('40 minut', 'na zkoušce')], uk='Читання: 5 завдань, 25 балів, 40 хвилин. На іспиті читаєте мовчки — тут ми читаємо вголос.'),
    'Část první: čtení. Pět úloh, dvacet pět otázek, za každou správnou odpověď jeden bod. Na zkoušce máte čtyřicet minut a čtete potichu. V tomto videu vám texty přečteme nahlas.', pad=1.0)

# Ú1
t = R['t1']; texts = list(t['texts'].items())
chap('Čtení 1 – Obrázky a texty A–H')
add(dict(kind='c-task', u=1, pts='5 bodů', lab='Obrázky a texty', ins='Ke každému obrázku vyberte jeden text A–H. Tři texty jsou navíc.', uk='До кожної картинки виберіть один текст A–H. Три тексти зайві.'),
    'Úloha jedna. Uvidíte pět obrázků a osm krátkých textů. Ke každému obrázku vyberte jeden text, A až H. Tři texty jsou navíc.')
base = dict(u=1, ctxlist=texts, ctx=1, ch='TEXTY A–H', cfs=34)
add(dict(base, kind='c-q', num='1–5', q='Nejdřív si přečtěte texty.'), 'Texty: ' + ' '.join(f'{k}. {v}' for k, v in texts), v=EL_F, pad=0.8)
for it in t['items']:
    b = dict(base, num=it['n'], q=f"Obrázek {it['n']}: {it['caption']}", pic=it['om'], ans=it['answer'], atext=f"{it['answer']} – {t['texts'][it['answer']]}")
    add(dict(b, kind='c-q'), f"Obrázek číslo {cznum(it['n'])}. {it['caption']}.", pad=0.3)
    wait(b, msg='Který text?')
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}.", pad=1.2)

# Ú2
t = R['t2']
chap('Čtení 2 – Text a otázky A–D')
add(dict(kind='c-task', u=2, pts='5 bodů', lab='Jeden delší text', ins='Přečtěte si text. Ke každé otázce vyberte jednu odpověď A–D.', uk='Один текст і 5 питань. Виберіть A–D.'),
    'Úloha dvě. Přečtěte si jeden delší text, například dopis nebo oznámení. Potom ke každé otázce vyberte jednu odpověď, A, B, C nebo D.')
base = dict(u=2, ctx=t['text'], cfs=33)
add(dict(base, kind='c-q', num='6–10', q='Přečtěte si text.'), t['text'].replace('\n', ' '), v=EL_F, pad=0.8)
for it in t['items']:
    opts = list(it['options'].items())
    b = dict(base, num=it['n'], q=it['q'], opts=opts, ans=it['answer'], atext=f"{it['answer']} – {it['options'][it['answer']]}", why=it.get('why', ''))
    add(dict(b, kind='c-q'), f"Otázka {cznum(it['n'])}. {it['q']}", pad=0.3)
    wait(b)
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}. {it['options'][it['answer']]}", pad=1.5)

# Ú3
t = R['t3']; pers = list(t['persons'].items())
chap('Čtení 3 – Kdo co hledá? A–E')
add(dict(kind='c-task', u=3, pts='4 body', lab='Kdo co hledá?', ins='Čtyři inzeráty a pět lidí. Ke každému inzerátu vyberte osobu A–E. Jedna osoba je navíc.', uk='4 оголошення і 5 людей. До кожного оголошення — людина A–E, одна зайва.'),
    'Úloha tři. Máte pět lidí, A až E, a čtyři inzeráty. Ke každému inzerátu vyberte jednu osobu. Jedna osoba je navíc.')
base = dict(u=3, ctxlist=pers, ctx=1, ch='OSOBY A–E', cfs=34)
add(dict(base, kind='c-q', num='11–14', q='Nejdřív si přečtěte, co lidé hledají.'), 'Osoby: ' + ' '.join(f'{k}. {v}' for k, v in pers), v=EL_F, pad=0.8)
for it in t['items']:
    nm = t['persons'][it['answer']].split(' ')[0]
    b = dict(base, num=it['n'], q=it['text'], ans=it['answer'], atext=f"{it['answer']} – {nm}")
    add(dict(b, kind='c-q'), f"Inzerát číslo {cznum(it['n'])}. {it['text']}", v=EL_F, pad=0.3)
    wait(b, msg='Kdo?')
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}, {nm}.", pad=1.2)

# Ú4
t = R['t4']
chap('Čtení 4 – Doplňte slovo A–D')
add(dict(kind='c-task', u=4, pts='6 bodů', lab='Doplňte slovo', ins='Šest krátkých textů. Do mezery doplňte správné slovo A–D.', uk='6 коротких текстів з пропуском. Виберіть слово A–D.'),
    'Úloha čtyři. Šest krátkých textů. V každém chybí jedno slovo. Vyberte správné slovo, A, B, C nebo D.')
for it in t['items']:
    opts = list(it['options'].items()); w = it['options'][it['answer']]
    full = it['text'].replace('__________', w)
    b = dict(u=4, num=it['n'], q=it['title'], ctx=it['text'], cfs=44, ch='TEXT', opts=opts, ans=it['answer'], atext=full)
    add(dict(b, kind='c-q'), f"Číslo {cznum(it['n'])}. {it['title']}. " + it['text'].replace('__________', '… něco …'), v=EL_F, pad=0.3)
    wait(b)
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}, {w}. {full}", pad=1.2)

# Ú5
t = R['t5']
chap('Čtení 5 – Text a tabulka: doplňte')
add(dict(kind='c-task', u=5, pts='5 bodů', lab='Text a tabulka', ins='Přečtěte si text a tabulku. Doplňte do vět jedno slovo nebo číslo.', uk='Текст і таблиця. Допишіть у речення одне слово або число.'),
    'Úloha pět. Přečtěte si text a tabulku. Potom doplňte do pěti vět jedno slovo nebo číslo.')
base = dict(u=5, ctx=t['text'], ch=t['title'].upper(), table=t['table'], cfs=33)
add(dict(base, kind='c-q', num='21–25', q='Přečtěte si text a tabulku.'), t['title'] + '. ' + t['text'] + ' Ceník: ' + ', '.join(f'{a}: {b}' for a, b in t['table']) + '.', v=EL_F, pad=0.8)
for it in t['items']:
    a = it['answers'][0]; full = it['sentence'].replace('__________', a)
    b = dict(base, num=it['n'], q=it['sentence'], ans='', atext=full, why=it.get('why', ''))
    add(dict(b, kind='c-q'), f"Věta {cznum(it['n'])}. " + it['sentence'].replace('__________', '… něco …'), pad=0.3)
    wait(b, msg='Doplňte')
    add(dict(b, kind='c-ans'), f"Správně: {full}", pad=1.2)
add(dict(kind='cz-part', chip='KONEC ČTENÍ', t='Kolik bodů?', facts=[('Čtení', '___ / 25')], uk='Порахуйте бали за читання: 1 правильна відповідь = 1 бал.'),
    'Konec čtení. Spočítejte si body: jedna správná odpověď je jeden bod. Mluvení a psaní můžete trénovat i ve sluchátkách. Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu.', pad=1.2, sec='z')
cten = P.segs[:]; P.segs = []

def blk(kind_chip, t_, facts, uk, text, sec='z'):
    add(dict(kind='cz-part', chip=kind_chip, t=t_, facts=facts, uk=uk), text, pad=1.0, sec=sec); s = P.segs[:]; P.segs.clear(); return s
p_psani = blk('ČÁST 2 / 4', 'Psaní', [('2 úlohy', 'formulář + e-mail'), ('20 bodů', '8 + 12'), ('25 minut', 'na zkoušce')], 'Письмо: формуляр (8 балів) і e-mail від 35 слів (12 балів), 25 хвилин.',
              'Část druhá: psaní. Dvě úlohy: formulář za osm bodů a e-mail za dvanáct bodů. Na zkoušce máte dvacet pět minut. E-mail musí mít aspoň třicet pět slov. Tip: pište jednoduché, krátké věty. Malá chyba nevadí, důležité je odpovědět na všechno.', sec='f')
p_posl = blk('ČÁST 3 / 4', 'Poslech', [('5 úloh', '25 otázek'), ('25 bodů', '1 bod za otázku'), ('2×', 'každá nahrávka')], 'Аудіювання: 5 завдань, 25 балів, кожен запис звучить двічі.',
             'Část třetí: poslech. Pět úloh, dvacet pět otázek. Každou nahrávku uslyšíte dvakrát. Nejdřív si vždycky přečtěte možnosti. A nebojte se, když nerozumíte každému slovu. Stačí zachytit hlavní informaci. Jestli vám video pomáhá, dejte like a odebírejte kanál, ať vám neuteče další zkouška.', sec='l')
p_mluv = blk('ČÁST 4 / 4', 'Mluvení', [('4 úlohy', 'otázky, dialogy, příběh, domluva'), ('40 bodů', 'min. 24'), ('15 minut', 'se zkoušející')], 'Усна частина: 4 завдання, 40 балів (мінімум 24), близько 15 хвилин з екзаменаторкою.',
             'Část čtvrtá: ústní zkouška. Čtyři úlohy: otázky, dialogy, příběh podle obrázků a domluva. Celkem čtyřicet bodů, potřebujete aspoň dvacet čtyři. Trvá asi patnáct minut. Zkoušející jsou milí a chtějí vám pomoct. Když nerozumíte, klidně řekněte: Můžete to prosím zopakovat? To je úplně v pořádku a body za to neztratíte. Mluvte celými větami a v klidu.', sec='m')
add(dict(kind='cz-total', rows=[('Čtení', 25, 0), ('Psaní', 20, 0), ('Poslech', 25, 0), ('Písemná část celkem', '___ / 70', 1), ('Mluvení', 40, 0)]),
    'Spočítejte si body. Písemná část: čtení, psaní a poslech, dohromady sedmdesát bodů, potřebujete aspoň čtyřicet dva. Ústní část: čtyřicet bodů, potřebujete aspoň dvacet čtyři.', pad=2.0, sec='z')
add(dict(kind='zk-cta'), 'Kolik bodů máte? Napište do komentáře. Mluvení a psaní můžete trénovat každý den ve sluchátkách. Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu videa.', pad=1.8, sec='z')
add(dict(kind='cz-outro'), 'Celou zkoušku si můžete zdarma vyzkoušet na webu Zkouška A2 nanečisto, i s časomírou. A odebírejte kanál, každý pátek je tu celá zkouška. Věříme, že to zvládnete. Hodně štěstí u zkoušky!', pad=2.5, sec='z')
end = P.segs[:]

for s in end + p_psani + p_posl + p_mluv:
    s['slide']['zk'] = N
# Z: розрізаємо на Psaní / Mluvení
zs = Z['segs']; zt = 0.0; zch = dict((c, t) for t, c in Z['chapters'])
def zcut(a, b):
    out = []; t = 0.0
    for s in zs:
        if a <= t + 0.05 and (b is None or t < b - 0.05): out.append(s)
        t += s['dur']
    return out
z_ps = zcut(zch['Psaní 1 – Formulář'], zch['Mluvení 1 – Otázky'])
z_ml = zcut(zch['Mluvení 1 – Otázky'], zch['Výsledek: kolik máte bodů?'])
ls = [s for s in L['segs'] if s['slide']['kind'] not in ('l-intro', 'l-outro')]
for s in ls + z_ps + z_ml:
    s['slide']['bonus'] = LABEL; s['slide']['cela'] = 1; s['slide'].pop('side', None)

def dur(x): return round(sum(s['dur'] for s in x), 2)
segs = []; ch = list(chapters)
segs += cten
def put(block, chs, base_t, prefix=''):
    t0 = dur(segs)
    for t, c in chs: ch.append((round(t0 + t - base_t, 2), prefix + c))
    segs.extend(block)
put(p_psani, [(0, 'Psaní – úvod')], 0)
put(z_ps, [(t, c) for t, c in Z['chapters'] if c.startswith('Psaní')], zch['Psaní 1 – Formulář'])
put(p_posl, [(0, 'Poslech – úvod')], 0)
l0 = dur([s for s in L['segs'] if s['slide']['kind'] == 'l-intro'])
put(ls, [(t, c) for t, c in L['chapters'] if c.startswith('Úloha')], l0, 'Poslech · ')
put(p_mluv, [(0, 'Mluvení – úvod')], 0)
put(z_ml, [(t, c) for t, c in Z['chapters'] if c.startswith('Mluvení')], zch['Mluvení 1 – Otázky'])
put(end, [(0, 'Výsledek: kolik máte bodů?')], 0)
d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=N, segs=segs, chapters=ch, bonus=LABEL, duration=dur(segs))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
mf = os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'); gen.voice.save_missing(mf)
M = json.load(open(mf)); n, c = len(M), sum(len(m['t']) for m in M)
TT = p['duration']; print(ID, f'{int(TT // 60)}:{int(TT % 60):02d}', len(segs), 'segs; відсутні голоси:', n, c)
for t, c_ in ch: print(f'{int(t // 60)}:{int(t % 60):02d} {c_}')
