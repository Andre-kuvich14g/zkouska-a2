"""Повна святкова zkouška A2 (Čtení+Psaní+Poslech+Mluvení), 26.12.2026: python3 tools/yt/svatky.py vanoce -> bx_vanoce.
Дані: tools/yt/bonus/<key>.json. Похідне від cela.py: розминка слів, пояснення «чому», 10 речень, реклама курсу, підписка, сайт."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from gen import cznum
from voice import EL_M, EL_F

KEY = sys.argv[1]; N = 40; OUT = gen.OUT; ID = f'bx_{KEY}'
LABEL = 'Vánoční zkouška A2'
SRC = os.path.join(HERE, 'bonus', f'{KEY}.json'); V = json.load(open(SRC)); env = dict(os.environ, BONUS=SRC)
V = json.loads(gen.priv(json.dumps(V, ensure_ascii=False)))
R = V['reading']
for scr in ('gen_poslech.py', 'zk.py'):
    subprocess.run([sys.executable, os.path.join(HERE, scr), str(N)], check=True, stdout=subprocess.DEVNULL, env=env)
L = json.load(open(f'{OUT}/l{N:02d}/plan.json')); Z = json.load(open(f'{OUT}/zk{N:02d}/plan.json'))

P = gen.Plan('c01'); P.id = ID; P.k = 'c'; P.n = N; P.side = None
chapters = []
def T(): return round(sum(s['dur'] for s in P.segs), 2)
def chap(t): chapters.append((T(), t))
import re as _re
from tts_cs import say_cs as _say
_FIX = [('třicet %', 'třicet procent'), ('dvacet šest. až', 'od dvacátého šestého do'), ('deset. až', 'od desátého do'), ('ve dva. patře', 've druhém patře'), ('patnáct. den', 'patnáctý den'), ('do sedm oznámit', 'do sedmi hodin oznámit'),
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
    P.add(dict(slide, cela=1, xmas=1, bonus=LABEL), text, v=v, pad=pad, side='')
    P.segs[-1]['slide']['sec'] = sec
def wait(slide, n=5, msg='Vyberte odpověď'):
    for c in range(min(n, 5), 0, -1):
        add(dict(slide, kind='c-q-wait', c=c, msg=msg, tick=1, ding=int(c == 1)))

PARTS = [('Čtení', '5 úloh · 25 bodů · 40 min'), ('Psaní', '2 úlohy · 20 bodů · 25 min'), ('Poslech', '5 úloh · 25 bodů · 40 min'), ('Mluvení', '4 úlohy · 40 bodů · 15 min')]
def ad(text, sec='z'): add(dict(kind='bx-ad'), text, v=EL_F, pad=1.0, sec=sec)
chap('Úvod')
add(dict(kind='bx-title', label=LABEL, parts=PARTS), 'Veselé Vánoce! Vítejte u vánoční zkoušky A2. Je to celá zkouška na trvalý pobyt od začátku do konce: čtení, psaní, poslech a mluvení. A všechno je o Vánocích.', pad=1.0, sec='z')
add(dict(kind='sb-sec', ic='🌿', t='Klid. Zvládnete to.', uk='Хвилюватися перед іспитом — нормально. Хто тренується, той складає.'),
    'Máte ze zkoušky strach? To je normální. Zkouška A2 se ptá na obyčejné věci ze života. A Vánoce jsou téma, o kterém se dobře mluví. Udělejte si čaj, vezměte si papír a tužku a pojďme na to.', pad=1.0, sec='z')
add(dict(kind='zk-how', items=['⏱ Když běží čas – odpovídejte', '⏸ Potřebujete víc času? Zastavte video', '✅ Potom správná odpověď a proč'], uk='Коли йде таймер — відповідайте · потрібно більше часу — зупиніть відео · потім відповідь і пояснення'),
    'Když běží čas, odpovídejte. Potřebujete víc času? Zastavte video. Potom uslyšíte správnou odpověď a krátké vysvětlení proč.', pad=0.8, sec='z')
ad('Než začneme, malý tip. Chcete trénovat i v autě nebo v práci? Audiokurz Zkouška A2 do sluchátek má čtyřicet témat ke každé části psaní a mluvení. Koupit si ho můžete na našem webu, odkaz je v popisu videa.')
chap('Rozcvička: 12 vánočních slov')
add(dict(kind='cz-part', chip='ROZCVIČKA', t='Vánoční slova', facts=[('12 slov', 'poslouchejte'), ('2 sekundy', 'opakujte nahlas')], uk='Розминка: 12 різдвяних слів. Слухайте й повторюйте вголос.'),
    'Nejdřív malá rozcvička. Dvanáct vánočních slov, která budete potřebovat. Poslouchejte a opakujte nahlas.', pad=0.8, sec='z')
for i, (w, uk, ru, en, vi, om, ex) in enumerate(V['words'], 1):
    add(dict(kind='bx-word', i=i, tot=len(V['words']), w=w, uk=uk, ru=ru, en=en, vi=vi, om=om, exm=ex), f'{w[0].upper() + w[1:]}. {ex}', v=EL_F, pad=2.2, sec='z')
chap('Vánoce v Česku')
add(dict(kind='bx-word', i=0, tot=0, chip='VÁNOCE V ČESKU', w='Jak slaví Češi?', uk='Коротко про чеські різдвяні традиції', om='1F384', exm='Šest českých tradic'), 'Víte, jak slaví Vánoce Češi? Tady je šest českých tradic. Můžou se vám hodit i u zkoušky.', pad=0.8, sec='z')
for om, w, cs, uk in V['trad']:
    add(dict(kind='bx-word', i=0, tot=0, chip='VÁNOCE V ČESKU', w=w, uk=uk, om=om, exm=cs), cs, v=EL_F, pad=1.2, sec='z')
chap('Jak se zkouška skládá')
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
    'Úloha jedna. Uvidíte pět obrázků a osm krátkých textů. Ke každému obrázku vyberte jeden text, A až H. Tři texty jsou navíc. Tip: nemusíte rozumět všemu. Hledejte jedno důležité slovo.')
base = dict(u=1, ctxlist=texts, ctx=1, ch='TEXTY A–H', cfs=34)
add(dict(base, kind='c-q', num='1–5', q='Nejdřív si přečtěte texty.'), 'Texty: ' + ' '.join(f'{k}. {v}' for k, v in texts), v=EL_F, pad=0.8)
for it in t['items']:
    b = dict(base, num=it['n'], q=f"Obrázek {it['n']}: {it['caption']}", pic=it['om'], ans=it['answer'], atext=f"{it['answer']} – {t['texts'][it['answer']]}")
    add(dict(b, kind='c-q'), f"Obrázek číslo {cznum(it['n'])}. {it['caption']}.", pad=0.3)
    wait(b, msg='Který text?')
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}. {it['cz']}", pad=1.4)

# Ú2
t = R['t2']
chap('Čtení 2 – Text a otázky A–D')
add(dict(kind='c-task', u=2, pts='5 bodů', lab='Jeden delší text', ins='Přečtěte si text. Ke každé otázce vyberte jednu odpověď A–D.', uk='Один текст і 5 питань. Виберіть A–D.'),
    'Úloha dvě. Přečtěte si jeden delší text, například dopis nebo oznámení. Potom ke každé otázce vyberte jednu odpověď, A, B, C nebo D. Tip: na zkoušce si nejdřív přečtěte otázky a až potom text.')
base = dict(u=2, ctx=t['text'], cfs=33)
add(dict(base, kind='c-q', num='6–10', q='Přečtěte si text.'), t['text'].replace('\n', ' '), v=EL_F, pad=0.8)
for it in t['items']:
    opts = list(it['options'].items())
    b = dict(base, num=it['n'], q=it['q'], opts=opts, ans=it['answer'], atext=f"{it['answer']} – {it['options'][it['answer']]}", why=it.get('why', ''))
    add(dict(b, kind='c-q'), f"Otázka {cznum(it['n'])}. {it['q']}", pad=0.3)
    wait(b)
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}. {it['cz']}", pad=1.8)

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
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}, {nm}. {it['cz']}", pad=1.4)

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
    add(dict(b, kind='c-ans'), f"Správně je {it['answer']}, {w}. {it['cz']}", pad=1.6)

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
    add(dict(b, kind='c-ans'), f"Správně: {full} {it['cz']}", pad=1.4)
add(dict(kind='cz-part', chip='KONEC ČTENÍ', t='Kolik bodů?', facts=[('Čtení', '___ / 25')], uk='Порахуйте бали за читання: 1 правильна відповідь = 1 бал.'),
    'Konec čtení. Spočítejte si body: jedna správná odpověď je jeden bod. Kolik máte z dvaceti pěti?', pad=1.2, sec='z')
ad('Mluvení a psaní můžete trénovat i ve sluchátkách: otázka, pauza na vaši odpověď a potom vzor. To je audiokurz Zkouška A2 do sluchátek. Můžete si ho koupit na našem webu, odkaz je v popisu.')
cten = P.segs[:]; P.segs = []

def blk(kind_chip, t_, facts, uk, text, sec='z'):
    add(dict(kind='cz-part', chip=kind_chip, t=t_, facts=facts, uk=uk), text, pad=1.0, sec=sec); s = P.segs[:]; P.segs.clear(); return s
p_psani = blk('ČÁST 2 / 4', 'Psaní', [('2 úlohy', 'formulář + e-mail'), ('20 bodů', '8 + 12'), ('25 minut', 'na zkoušce')], 'Письмо: формуляр (8 балів) і e-mail від 35 слів (12 балів), 25 хвилин.',
              'Část druhá: psaní. Dvě úlohy: formulář za osm bodů a e-mail za dvanáct bodů. Na zkoušce máte dvacet pět minut. E-mail musí mít aspoň třicet pět slov. Tip: pište jednoduché, krátké věty. Malá chyba nevadí, důležité je odpovědět na všechno.', sec='f')
p_posl = blk('ČÁST 3 / 4', 'Poslech', [('5 úloh', '25 otázek'), ('25 bodů', '1 bod za otázku'), ('2×', 'každá nahrávka')], 'Аудіювання: 5 завдань, 25 балів, кожен запис звучить двічі.',
             'Část třetí: poslech. Pět úloh, dvacet pět otázek. Každou nahrávku uslyšíte dvakrát. Nejdřív si vždycky přečtěte možnosti. A nebojte se, když nerozumíte každému slovu. Stačí zachytit hlavní informaci. ', sec='l')
add(dict(kind='bx-sub'), 'Pomáhá vám toto video? Odebírejte náš kanál a dejte like. Každý den je tu nové video ke zkoušce A2.', v=EL_F, pad=1.0, sec='z'); p_sub = P.segs[:]; P.segs.clear()
p_mluv = blk('ČÁST 4 / 4', 'Mluvení', [('4 úlohy', 'otázky, dialogy, příběh, domluva'), ('40 bodů', 'min. 24'), ('15 minut', 'se zkoušející')], 'Усна частина: 4 завдання, 40 балів (мінімум 24), близько 15 хвилин з екзаменаторкою.',
             'Část čtvrtá: ústní zkouška. Čtyři úlohy: otázky, dialogy, příběh podle obrázků a domluva. Celkem čtyřicet bodů, potřebujete aspoň dvacet čtyři. Trvá asi patnáct minut. Zkoušející jsou milí a chtějí vám pomoct. Když nerozumíte, klidně řekněte: Můžete to prosím zopakovat? To je úplně v pořádku a body za to neztratíte. Mluvte celými větami a v klidu.', sec='m')
add(dict(kind='cz-total', rows=[('Čtení', 25, 0), ('Psaní', 20, 0), ('Poslech', 25, 0), ('Písemná část celkem', '___ / 70', 1), ('Mluvení', 40, 0)]),
    'Spočítejte si body. Písemná část: čtení, psaní a poslech, dohromady sedmdesát bodů, potřebujete aspoň čtyřicet dva. Ústní část: čtyřicet bodů, potřebujete aspoň dvacet čtyři.', pad=2.0, sec='z')
chapE = []
def chapx(t): chapE.append((T(), t))
add(dict(kind='bx-cta'), 'Kolik bodů máte? Napište svůj výsledek do komentáře. A napište také, jak slavíte Vánoce vy. Stačí jedna věta česky.', pad=1.8, sec='z')
chapx('Pozor: 5 častých chyb')
add(dict(kind='cz-part', chip='POZOR', t='5 častých chyb', facts=[('Špatně', '✗'), ('Správně', '✓')], uk='П’ять частих помилок, коли говорять про Різдво.'), 'Teď pět chyb, které slyšíme velmi často. Jak je to správně?', pad=0.8, sec='z')
for i, (bad, good, say_, uk) in enumerate(V['err'], 1):
    for c in range(4, 0, -1): add(dict(kind='bx-err-wait', i=i, bad=bad, good='', uk='', c=c, tick=1, ding=int(c == 1)))
    add(dict(kind='bx-err', i=i, bad=bad, good=good, uk=uk), 'Správně: ' + say_, pad=1.4, sec='z')
chapx('Trénink navíc: 12 otázek')
BN = 'Trénink navíc'
add(dict(kind='cz-part', chip='TRÉNINK NAVÍC', t='Chcete víc?', facts=[('12 otázek', 'odpovídejte nahlas'), ('1 karta', '4 otázky'), ('1 příběh', 'minulý čas'), ('1 e-mail', '35 slov')], uk='Додаткове тренування: 12 запитань, картка, історія та e-mail зі зразками.'),
    'Zkouška skončila, ale můžete trénovat dál. Máme pro vás dvanáct otázek, jednu kartu, jeden příběh a jeden e-mail navíc. Nejdřív otázky. Odpovídejte nahlas a celou větou.', pad=0.8, sec='z')
def w5(sl, msg, sec):
    for c in range(5, 0, -1): add(dict(sl, kind=sl['kind'] + '-wait', c=c, msg=msg, tick=1, ding=int(c == 1)), sec=sec)
for i, (q, a) in enumerate(V['qx'], 1):
    b = dict(kind='m-q', k=i, tot=12, q=q, cz='Vánoce', zpart=BN)
    add(b, q, v=EL_F, pad=0.4, sec='m'); w5(dict(b, kind='m'), 'Teď vy! Odpovězte nahlas.', 'm'); add(dict(b, kind='m-a', a=a), a, pad=0.8, sec='m')
chapx('Trénink navíc: karta')
cd = V['cx']; cb = dict(sit=cd['situation'], goal=cd['goal'], cues=cd['points'], name='Karta navíc', zpart=BN); dl = cd['dialog']
add(dict(cb, kind='d-card'), f"Karta navíc. {cd['situation']} {cd['goal']} Položte čtyři otázky.", pad=0.6, sec='d')
lines = [dl[0]]; kk = 0
add(dict(cb, kind='d-chat', k=0, lines=list(lines)), dl[0][1], v=EL_F, pad=0.4, sec='d')
for r, t in dl[1:]:
    if r == 'U' and kk < 4:
        kk += 1; w5(dict(cb, kind='d-cue', k=kk, lines=[]), 'Teď vy! Zeptejte se.', 'd'); lines = [[r, t]]
    else: lines = (lines + [[r, t]])[-3:]
    add(dict(cb, kind='d-chat', k=kk, lines=list(lines)), t, v=EL_F if r == 'T' else EL_M, pad=0.4, sec='d')
chapx('Trénink navíc: příběh')
vx = V['vx']; pc = [dict(t=a, om=b) for a, b in zip(vx['pictures'], vx['om'])]; vb = dict(q=vx['q'], pics=pc, scn=None, name=vx['title'], zpart=BN)
add(dict(vb, kind='v-pics'), 'Příběh navíc. ' + vx['q'] + ' Vyprávějte v minulém čase.', v=EL_F, pad=0.5, sec='v'); w5(dict(vb, kind='v-pics'), 'Teď vy! Vyprávějte v minulém čase.', 'v')
for i, x in enumerate(vx['model']): add(dict(vb, kind='v-model', sents=vx['model'], hi=i, map=vx['map']), x, pad=0.1, sec='v')
chapx('Trénink navíc: e-mail')
px = V['px']; pb = dict(subj=px['subject'], sit=px['situation'], to=px['to'], pr=px['prompts'], zpart=BN)
add(dict(pb, kind='p-task'), 'E-mail navíc. ' + px['situation'] + ' Napište minimálně třicet pět slov.', pad=0.8, sec='p'); w5(dict(pb, kind='p-task'), 'Zastavte video a napište e-mail.', 'p')
mb = dict(kind='p-model', subj=px['subject'], to=px['to'], greet=px['greet'], sents=px['sents'], close=px['close'], pr=px['prompts'], zpart=BN)
add(dict(mb, hi=-1), px['greet'], pad=0.1, sec='p')
for i, x in enumerate(px['sents']): add(dict(mb, hi=i), x, pad=0.2, sec='p')
chapx('Poslouchejte a opakujte: slova, odpovědi, příběhy')
RP = 'Poslouchejte a opakujte'
add(dict(kind='cz-part', chip='OPAKOVÁNÍ', t='Poslouchejte a opakujte', facts=[('12 slov', 'vánoční slovník'), ('20 odpovědí', 'Mluvení 1'), ('2 příběhy', 'minulý čas')], uk='Велике повторення: слухайте речення й повторюйте його вголос. Можна вже без екрана — у навушниках.'), 'Poslouchejte a opakujte nahlas.', pad=1.6, sec='z')
for i, (w, uk, ru, en, vi, om, ex) in enumerate(V['words'], 1):
    add(dict(kind='bx-word', i=i, tot=len(V['words']), w=w, uk=uk, ru=ru, en=en, vi=vi, om=om, exm=ex, zpart=RP), f'{w[0].upper() + w[1:]}. {ex}', v=EL_F, pad=3.0, sec='z')
qa = [(q, a, tp['topic']) for tp in V['speaking']['t1'] for q, a in zip(tp['questions'], tp['answers'])] + [(q, a, 'Vánoce') for q, a in V['qx']]
for i, (q, a, tp) in enumerate(qa, 1):
    b = dict(k=i, tot=len(qa), q=q, cz=tp, zpart=RP)
    add(dict(b, kind='m-q'), q, v=EL_F, pad=0.5, sec='m')
    add(dict(b, kind='m-a', a=a), a, pad=5.0, sec='m')
t3 = V['speaking']['t3']; ss = [x.strip() for x in _re.split(r'(?<=[.!?])\s+', t3['model']) if x.strip()]
b3 = dict(q=t3['q'], pics=[dict(t=x, om=o[0]) for x, o in zip(t3['pictures'], t3['om'])], scn=[gen.scene(x) for x in t3['scn']], name=t3['title'], zpart=RP)
for i, x in enumerate(ss): add(dict(b3, kind='v-model', sents=ss, hi=i, map=t3['map']), x, pad=4.0, sec='v')
for i, x in enumerate(V['vx']['model']): add(dict(vb, kind='v-model', sents=V['vx']['model'], hi=i, map=V['vx']['map'], zpart=RP), x, pad=3.6, sec='v')
chapx('10 vánočních vět – opakujte')
add(dict(kind='cz-part', chip='NA ZÁVĚR', t='10 vánočních vět', facts=[('Poslouchejte', 'větu česky'), ('Opakujte', 'nahlas')], uk='Наостанок 10 корисних речень про Різдво. Слухайте й повторюйте вголос.'),
    'Na závěr deset vět, které se vám budou hodit u zkoušky i v životě. Poslouchejte a opakujte nahlas.', pad=0.8, sec='z')
for i, (cs, uk) in enumerate(V['phrases'], 1):
    add(dict(kind='bx-phr', i=i, tot=len(V['phrases']), cs=cs, uk=uk), cs, v=EL_F if i % 2 else EL_M, pad=3.4, sec='z')
chapx('Co dál')
ad('Chcete pokračovat bez obrazovky? Audiokurz Zkouška A2 do sluchátek: šest částí zkoušky, čtyřicet témat ke každé, a k tomu další bonus, Reálná zkouška dva tisíce dvacet šest. Koupit si ho můžete na našem webu, odkaz je v popisu.')
add(dict(kind='bx-outro'), 'Dvacet dalších zkoušek si můžete zdarma vyzkoušet na webu Zkouška A2 nanečisto. Odebírejte kanál, ať vám neuteče další video. Přejeme vám veselé Vánoce, šťastný nový rok a hodně štěstí u zkoušky!', pad=3.0, sec='z')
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
    s['slide']['bonus'] = LABEL; s['slide']['cela'] = 1; s['slide']['xmas'] = 1; s['slide'].pop('side', None)

def dur(x): return round(sum(s['dur'] for s in x), 2)
segs = []; ch = list(chapters)
segs += cten
def put(block, chs, base_t, prefix=''):
    t0 = dur(segs)
    for t, c in chs: ch.append((round(t0 + t - base_t, 2), prefix + c))
    segs.extend(block)
put(p_psani, [(0, 'Psaní – úvod')], 0)
put(z_ps, [(t, c) for t, c in Z['chapters'] if c.startswith('Psaní')], zch['Psaní 1 – Formulář'])
segs.extend(p_sub)
put(p_posl, [(0, 'Poslech – úvod')], 0)
l0 = dur([s for s in L['segs'] if s['slide']['kind'] == 'l-intro'])
put(ls, [(t, c) for t, c in L['chapters'] if c.startswith('Úloha')], l0, 'Poslech · ')
put(p_mluv, [(0, 'Mluvení – úvod')], 0)
put(z_ml, [(t, c) for t, c in Z['chapters'] if c.startswith('Mluvení')], zch['Mluvení 1 – Otázky'])
put(end, [(0, 'Výsledek: kolik máte bodů?')] + chapE, 0)
d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=N, segs=segs, chapters=ch, bonus=LABEL, duration=dur(segs))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
mf = os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'); gen.voice.save_missing(mf)
M = json.load(open(mf))
for x in ('miss_l40.json', 'miss_zk40.json'):
    fx = os.path.join(gen.ROOT, 'tools', 'el', x); M += [m for m in json.load(open(fx)) if m['k'] not in {a['k'] for a in M}]; os.remove(fx)
used = {gen.voice.key(EL_M, ''),}
M = [m for m in M if any(s.get('sub') and (gen.voice.key(m['v'], s['sub']) == m['k'] or gen.voice.key(m['v'], _say(s['sub'])) == m['k']) for s in segs)]
json.dump(M, open(mf, 'w'), ensure_ascii=False, indent=0); n, c = len(M), sum(len(m['t']) for m in M)
TT = p['duration']; print(ID, f'{int(TT // 60)}:{int(TT % 60):02d}', len(segs), 'segs; відсутні голоси:', n, c)
for t, c_ in ch: print(f'{int(t // 60)}:{int(t % 60):02d} {c_}')
