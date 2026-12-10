"""Велике повторення Mluvení 2 (karty): python3 tools/yt/sum_m2.py 4 -> $YT_OUT/om2_4/plan.json
Відновлено 30.11.2026 за структурою om2_3. 12 питань — блок з аудіокурсу (prod_phrases.PH['m2'][C-1]).
CTA: лише 2 (коментар + підписка)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('YT_REUSE', '1')
import gen, voice
from gen import fr, spoken
from voice import EL_M, EL_F
from prod_phrases import PH as PPH
def el_say(v, t, path=None): return voice.say(v, t)

C = int(sys.argv[1]) if len(sys.argv) > 1 else 1
T0 = (C - 1) * 5; A, B = T0 + 1, T0 + 5
KEY = f'om2_{C}'
OUT = f"{gen.OUT}/{KEY}"; os.makedirs(OUT, exist_ok=True)
SC = gen.SCN + '/'
TR = json.load(open(gen.ROOT + '/yt-upload/tr.json'))
_D = gen.data(); LP = [gen.d_lesson(_D, T0 + i + 1) for i in range(5)]
NAMES = [_D['d'][T0 + i]['cz'] for i in range(5)]
UKN = [_D['d'][T0 + i].get('uk') or TR.get(f'd{T0 + i + 1:02d}', {}).get('uk', {}).get('title', '').split(': ', 1)[-1] for i in range(5)]
FR = dict(sb=C, sbu='Mluvení 2', sbr='karty')
def sc(n):
    p = f'{SC}d{n:02d}.png'
    return p if os.path.exists(p) else None
SIDE = next((sc(T0 + x) for x in (5, 4, 3, 2, 1) if sc(T0 + x)), None)

segs = []; chapters = []
def dur_of(p): return voice.dur(p)
def add(slide, text=None, voice=EL_M, name=None, pad=0.8, audio=None, dur=None, side=None):
    if audio: d, path = dur_of(audio), audio
    elif text: path, d = el_say(voice, spoken(text))
    else: d, path = 0, None
    sl = dict(slide, sec='d', **FR)
    if side: sl['side'] = side
    segs.append(dict(slide=sl, dur=dur or fr(d + pad + 0.2), audio=path, adur=d, sub=spoken(text) if text else None))
def wait(slide, n, msg, side=None):
    for c in range(min(n, 5), 0, -1):  # пауза ≤ 5 с (Андре 7–8.12)
        sl = dict(slide, kind=slide['kind'] + ('-w' if slide['kind'] == 'sb-ph' else '-wait'), c=c, msg=msg, sec='d', **FR)
        if side: sl['side'] = side
        segs.append(dict(slide=sl, dur=1.0, audio=None, sub=None))
def chap(t): chapters.append((sum(s['dur'] for s in segs), t))

chap('Úvod')
add(dict(kind='sb-intro2', chip=f'VELKÉ OPAKOVÁNÍ {C} · KARTY {A}–{B}', title='Mluvení 2:<br>5 karet s dialogy', topics=NAMES,
         agenda=['Jak to funguje', '5 karet s dialogy', '12 otázek', '5 chyb', 'Shrnutí'], hook='⏱ 5 karet na plný počet bodů'),
    f'Všech pět karet z lekcí {gen.cznum(A)} až {gen.cznum(B)} – celé dialogy se zkoušejícím. A navíc dvanáct užitečných otázek a pět chyb, kvůli kterým lidé ztrácejí body. Připravte se a ptejte se nahlas!',
    pad=1.2, side=SIDE)
chap('Jak úloha funguje')
add(dict(kind='sb-stats', t='Jak úloha 2 funguje', stats=[['2', 'karty'], ['4', 'otázky'], ['12', 'bodů']],
         uk='Дві картки, на кожній 4 питання: 3 за підказкою + 1 своє. До 12 балів.'),
    'Jak úloha dvě funguje? Dostanete dvě karty se situací. Na každé kartě položíte čtyři otázky: tři podle nápovědy a jednu vlastní. Zkoušející vám odpovídá. Celkem můžete dostat dvanáct bodů.', pad=1.2, side=SIDE)
add(dict(kind='sb-list', t='Jak se ptát', items=['1️⃣ <b>Celá otázka</b> – ne jen slovo z karty', '2️⃣ <b>Vykejte:</b> máte, můžete', '3️⃣ <b>Tázací slovo</b> na začátek'],
         uk='Повне питання · на «ви» · питальне слово на початку'),
    'Na kartě jsou jen krátké nápovědy. Vy z nich musíte udělat celou zdvořilou otázku. Teď si projdeme všech pět karet. Nejdřív se zeptejte sami, pak uslyšíte vzorovou otázku a odpověď zkoušejícího.', pad=1.2, side=SIDE)

for i in range(5):
    n = T0 + i + 1
    chap(f'Karta {n}: {NAMES[i]}')
    add(dict(kind='sb-topic', chip='KARTA', i=i + 1, top=NAMES[i], uk=UKN[i], subt='4 otázky · ptejte se nahlas · pak vzor'),
        f'Karta {gen.cznum(n)}: {NAMES[i]}.', pad=0.6, side=sc(n))
    for s in LP[i]['segs']:
        k = s['slide']['kind']
        if k in ('x-intro', 'x-outro'): continue
        sl = {kk: v for kk, v in s['slide'].items() if kk != 'sec'}
        if s['audio']: add(sl, s['sub'], audio=s['audio'], dur=s['dur'])
        elif s['sub']: add(sl, s['sub'], pad=0.3)
        else: segs.append(dict(s, slide=dict(sl, sec='d', **FR)))

chap('12 užitečných otázek')
add(dict(kind='sb-sec', t='12 užitečných otázek', uk='12 питань до цих 5 карток — слухайте й повторюйте вголос', ic='🗣️'),
    'Teď dvanáct užitečných otázek. Poslouchejte a opakujte nahlas.', pad=1.0, side=SIDE)
for j, (tp, ex, uk) in enumerate(PPH['m2'][C - 1]):
    base = dict(kind='sb-ph', i=j + 1, n=12, tp=tp, ex=ex, uk=uk)
    add(base, ex, pad=0.5, side=SIDE)
    wait(base, 3, 'Opakujte!', side=SIDE)

ER = [('Jen slovo z karty', 'Cena?', 'Kolik to stojí?', 'Nečtěte jen slovo z karty. Udělejte celou otázku.', 'Не читайте слово з картки — ставте повне питання.'),
      ('Oznámení místo otázky', 'Platím kartou.', 'Můžu platit kartou?', 'Musíte se ptát, ne oznamovat. Otázka končí otazníkem.', 'Треба запитати, а не повідомити.'),
      ('Tykání', 'Máš volný termín?', 'Máte volný termín?', 'Se zkoušejícím mluvíte formálně – vykáte: máte, můžete.', 'До екзаменатора — на «ви»: máte, můžete.'),
      ('Slovosled', 'Vlak do Brna jede kdy?', 'Kdy jede vlak do Brna?', 'Tázací slovo dejte na začátek: kdy, kde, kolik.', 'Питальне слово — на початок.'),
      ('Vlastní otázka', '… (ticho)', 'Je tam parkoviště?', 'Čtvrtou otázku si připravte předem. Hodí se: Je tam parkoviště? Můžu přijít i v sobotu?', 'Четверте питання підготуйте заздалегідь.')]
chap('5 typických chyb')
add(dict(kind='sb-sec', t='5 typických chyb', uk='5 типових помилок, через які втрачають бали', ic='⚠️'),
    'Pět typických chyb, kvůli kterým lidé ztrácejí body.', pad=1.0, side=SIDE)
for j, (q, bad, good, rule, uk) in enumerate(ER):
    base = dict(kind='sb-er', i=j + 1, q=q, bad=bad, good=good, rule=rule, uk=uk, ok=False)
    add(base, None, dur=2.5, side=SIDE)
    add(dict(base, ok=True), f'Správně: {good} {rule}', pad=1.5, side=SIDE)

chap('Shrnutí: 4 pravidla na plný počet bodů')
add(dict(kind='sb-list', fs=70, t='Shrnutí: 4 pravidla na plný počet bodů',
         items=['1️⃣ <b>Celá otázka</b> z nápovědy', '2️⃣ <b>Vykejte:</b> máte, můžete', '3️⃣ <b>Tázací slovo</b> na začátek', '4️⃣ <b>Vlastní otázka</b> připravená předem'],
         uk='Повне питання · на «ви» · питальне слово на початку · своє питання заздалегідь'),
    'Shrnutí. Za prvé: z nápovědy udělejte celou otázku. Za druhé: vykejte – máte, můžete. Za třetí: tázací slovo dejte na začátek. A za čtvrté: vlastní otázku mějte připravenou předem.', pad=1.5, side=SIDE)
add(dict(kind='sb-cta', t='Která karta je pro vás nejtěžší?', uk='Напишіть у коментарях своє четверте питання — і підпишіться на канал 🔔', sub='Napište do komentáře · odebírejte kanál – každý den nové video'),
    'Která karta je pro vás nejtěžší? Napište do komentáře svou vlastní otázku. Celý audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu videa. A jestli vám video pomáhá, odebírejte kanál – každý den je tu nové video.', pad=1.5, side=SIDE)
chap('Co dál')
add(dict(kind='sb-outro', t='Všech 40 karet na webu', next='Zítra: Mluvení 3 – velké opakování'),
    'Na webu Zkouška A2 nanečisto si můžete všechny karty procvičit zdarma – web vás poslouchá a kontroluje otázku. Odkaz je v popisu. Zítra: velké opakování Mluvení, úloha tři.', pad=2.5, side=SC + 'outro.png')

# прогрес-смуга з розділами
T = sum(s['dur'] for s in segs); ch = [c[0] for c in chapters] + [T]; t = 0
bw = [(ch[i + 1] - ch[i]) / T for i in range(len(ch) - 1)]
for s in segs:
    c = max(i for i in range(len(ch) - 1) if ch[i] <= t + 0.01)
    s['slide']['prog'] = dict(b=bw, c=c, f=round(min(1, (t + s['dur'] - ch[c]) / (ch[c + 1] - ch[c])), 3)); t += s['dur']

json.dump(dict(id=KEY, segs=segs, chapters=chapters, n=C), open(f'{OUT}/plan.json', 'w'), ensure_ascii=False)
voice.save_missing(gen.ROOT + f'/tools/el/miss_{KEY}.json')
tot = sum(s['dur'] for s in segs)
print(KEY, 'segs', len(segs), 'dur', round(tot), 'missing', voice.MISSING)
for t, c in chapters: print(f'{int(t // 60)}:{int(t % 60):02d} {c}')
