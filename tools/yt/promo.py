"""Promo «Zkouška A2 nanečisto + Reálná zkouška 2026» (13.12.2026): мікс із 40 тем курсу + ukázka reálné varianty 1 + реклама курсу + анонс 18.12.
python3 tools/yt/promo.py -> $YT_OUT/pr01/plan.json (+ tools/el/miss_pr01.json); далі build.py --slides --copy pr01"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
OUT = gen.OUT; ID = 'pr01'; LABEL = 'Zkouška A2 nanečisto · Reálná zkouška 2026'
env = dict(os.environ, BONUS=os.path.join(HERE, 'bonus', 'real01.json'))
subprocess.run([sys.executable, os.path.join(HERE, 'zk.py'), '41'], check=True, env=env, stdout=subprocess.DEVNULL)
Z = json.load(open(f'{OUT}/zk41/plan.json'))
P = gen.Plan('c01'); P.id = ID; P.side = None
def add(slide, text, pad=1.0, v=EL_M):
    P.add(dict(slide, bonus=LABEL), text, v=v, pad=pad, side=''); s = P.segs[:]; P.segs.clear()
    for x in s:
        if 'sec' in slide: x['slide']['sec'] = slide['sec']
    return s
def plan(k): return json.load(open(f'{OUT}/{k}/plan.json'))['segs']
def strip(segs, keep):
    out = [s for s in segs if keep(s['slide']['kind'])]
    for s in out: s['slide']['bonus'] = LABEL; s['slide'].pop('side', None)
    return out
def qa(k, i, waits=3):  # Mluvení 1: i-та пара (otázka + 3 s pauza + odpověď)
    segs = plan(k); res = []; n = -1
    for s in segs:
        kd = s['slide']['kind']
        if kd == 'm-q': n += 1
        if n == i and kd in ('m-q', 'm-a'): res.append(s)
        if n == i and kd == 'm-wait' and sum(1 for x in res if x['slide']['kind'] == 'm-wait') < waits: res.append(s)
    for s in res: s['slide']['bonus'] = LABEL; s['slide'].pop('side', None)
    return res
def zcut(a, b):
    ch = dict((c, t) for t, c in Z['chapters']); out = []; t = 0.0
    for s in Z['segs']:
        if ch[a] <= t + 0.05 and (b is None or t < ch[b] - 0.05): out.append(s)
        t += s['dur']
    for s in out: s['slide']['bonus'] = LABEL; s['slide'].pop('side', None)
    return out

blocks = []; chapters = []
def put(name, segs):
    chapters.append((round(sum(s['dur'] for b in blocks for s in b), 2), name)); blocks.append(segs)

put('Úvod', add(dict(kind='sb-sec', sec='o', ic='🎧', t='Všechno pro zkoušku A2', uk='Усе для іспиту A2 на ПМЖ в одному місці: 40 тем, пробні іспити, аудіокурс і з 18.12 — реальні теми іспиту.'),
    'Vítejte u Zkoušky A2 nanečisto. Připravujete se na zkoušku z češtiny na trvalý pobyt? Dnes vám ukážeme, co všechno u nás najdete: čtyřicet témat ke každé úloze, celé zkoušky nanečisto, audiokurz do sluchátek a novinku. Od osmnáctého prosince začínáme novou řadu: Reálná zkouška dva tisíce dvacet šest. To jsou témata, která lidé skutečně dostali u zkoušky. Ale nejdřív si to zkusíme. Odpovídejte nahlas.', pad=1.2))
put('Mluvení 1 – otázky z 40 témat', add(dict(kind='cz-part', sec='m', chip='Z NAŠICH 40 TÉMAT', t='Mluvení 1', facts=[('8 otázek', '2 témata'), ('8 bodů', 'celé věty')], uk='Мовлення 1: екзаменатор ставить 8 питань на 2 теми. Відповідайте повним реченням.'),
    'Mluvení, úloha jedna. Zkoušející vám položí osm otázek ke dvěma tématům. Tady je šest otázek z našich čtyřiceti témat. Odpovězte celou větou, potom uslyšíte vzor.') +
    qa('m05', 0) + qa('m12', 1) + qa('m20', 2) + qa('m28', 0) + qa('m33', 3) + qa('m36', 7))
put('Audiokurz Zkouška A2 do sluchátek', add(dict(kind='pr-ad', sec='o'),
    'Chcete takhle trénovat každý den, i bez obrazovky? V práci, v autě nebo na procházce? Audiokurz Zkouška A2 do sluchátek má všech čtyřicet témat ke každé úloze, otázky, pauzu na vaši odpověď a vzor na plný počet bodů. K tomu text v PDF. A nově v něm najdete i deset variant Reálné zkoušky dva tisíce dvacet šest. Do osmnáctého prosince stojí jen tři sta devadesát devět korun. Odkaz je v popisu.', pad=1.5))
put('Mluvení 2 – karta', strip(plan('d20'), lambda k: k not in ('x-intro', 'x-outro')))
put('Mluvení 3 – příběh', strip(plan('v28'), lambda k: k not in ('x-intro', 'x-outro')))
put('Mluvení 4 – domluva', strip(plan('r12'), lambda k: k not in ('x-intro', 'x-outro')))
put('Psaní 1 – formulář', strip(plan('f33'), lambda k: k not in ('x-intro', 'x-outro')))
put('Psaní 2 – e-mail', strip(plan('p25'), lambda k: k not in ('x-intro', 'x-outro')))
put('Mluvení 3 – příběh: Zkouška z češtiny', strip(plan('v14'), lambda k: k not in ('x-intro', 'x-outro')))
put('Novinka: Reálná zkouška 2026', add(dict(kind='pr-real', sec='o'),
    'A teď novinka. Prošli jsme stovky zpráv od lidí, kteří zkoušku v roce dva tisíce dvacet šest opravdu skládali, a sepsali jsme témata, která se opakují. Z nich jsme připravili deset variant: Reálná zkouška dva tisíce dvacet šest. Upozorňujeme: nemůžeme zaručit, že u zkoušky dostanete přesně tyto úlohy. Ale když budete trénovat na skutečných tématech, zvládnete jakékoli zadání. Tady je ukázka z první varianty.', pad=1.2))
put('Ukázka · Psaní 1 – Formulář', zcut('Psaní 1 – Formulář', 'Psaní 2 – E-mail'))
put('Ukázka · Mluvení 3 – Vyprávění', zcut('Mluvení 3 – Vyprávění', 'Mluvení 4 – Domluva'))
put('Ukázka · Mluvení 4 – Domluva', zcut('Mluvení 4 – Domluva', 'Výsledek: kolik máte bodů?'))
put('Co dál', add(dict(kind='pr-ad', sec='o', chip='AUDIOKURZ + REÁLNÁ ZKOUŠKA'),
    'Celou Reálnou zkoušku spouštíme osmnáctého prosince. Každý den nové video tady na YouTube, všech deset variant na webu Zkouška A2 nanečisto a v audiokurzu. Kdo si koupí audiokurz do osmnáctého prosince, má všech čtyřicet témat a k tomu Reálnou zkoušku za tři sta devadesát devět korun. Odkaz je v popisu.', pad=1.2) +
    add(dict(kind='cz-outro', sec='o'), 'Odebírejte kanál, ať vám neuteče Reálná zkouška. Každý den najdete nový kvíz na našem Telegramu. A pamatujte: kdo pravidelně trénuje, ten zkoušku udělá. Hodně štěstí!', pad=2.5))

segs = [s for b in blocks for s in b]
d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=1, segs=segs, chapters=chapters, duration=round(sum(s['dur'] for s in segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
n, chs = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'))
print(ID, round(p['duration'] / 60, 1), 'min'); print(chapters); print('missing', n, chs)
