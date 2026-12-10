"""Велике повторення Mluvení 1 (témata): python3 tools/yt/sum_m1.py 4 -> $YT_OUT/om1_4/plan.json
Відновлено 29.11.2026 за структурою om1_3. 12 фраз — блок з аудіокурсу (prod_phrases.PH['m1'][C-1], уже озвучені).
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
KEY = f'om1_{C}'
OUT = f"{gen.OUT}/{KEY}"; os.makedirs(OUT, exist_ok=True)
SC = gen.SCN + '/'
TR = json.load(open(gen.ROOT + '/yt-upload/tr.json'))
_D = gen.data(); LP = [gen.m_lesson(_D, T0 + i + 1) for i in range(5)]
NAMES = [_D['m'][T0 + i][0] for i in range(5)]
UKN = [TR[f'm{T0 + i + 1:02d}']['uk']['title'].split(': ', 1)[1] for i in range(5)]
FR = dict(sb=C, sbu='Mluvení 1', sbr='témata')
def sc(n):
    p = f'{SC}m{n:02d}.png'
    return p if os.path.exists(p) else None
SIDE = next((sc(T0 + x) for x in (5, 4, 3, 2, 1) if sc(T0 + x)), None)

segs = []; chapters = []
def dur_of(p): return voice.dur(p)
def add(slide, text=None, voice=EL_M, name=None, pad=0.8, audio=None, dur=None, side=None):
    if audio: d, path = dur_of(audio), audio
    elif text: path, d = el_say(voice, spoken(text))
    else: d, path = 0, None
    sl = dict(slide, sec='m', **FR)
    if side: sl['side'] = side
    segs.append(dict(slide=sl, dur=dur or fr(d + pad + 0.2), audio=path, adur=d, sub=spoken(text) if text else None))
def wait(slide, n, msg, side=None):
    for c in range(min(n, 5), 0, -1):  # пауза ≤ 5 с (Андре 7–8.12)
        sl = dict(slide, kind=slide['kind'] + ('-w' if slide['kind'] == 'sb-ph' else '-wait'), c=c, msg=msg, sec='m', **FR)
        if side: sl['side'] = side
        segs.append(dict(slide=sl, dur=1.0, audio=None, sub=None))
def chap(t): chapters.append((sum(s['dur'] for s in segs), t))

chap('Úvod')
add(dict(kind='sb-intro2', chip=f'VELKÉ OPAKOVÁNÍ {C} · TÉMATA {A}–{B}', title='Mluvení 1:<br>všech 50 otázek', topics=NAMES,
         agenda=['Jak to funguje', '50 otázek se vzory', '12 frází', '5 chyb', 'Shrnutí'], hook='⏱ 50 otázek na plný počet bodů'),
    f'Všech padesát otázek z témat {gen.cznum(A)} až {gen.cznum(B)}, se vzorovými odpověďmi – přesně tak, jak se ptá zkoušející. A navíc dvanáct nejdůležitějších frází a pět chyb, kvůli kterým lidé ztrácejí body. Připravte se a odpovídejte nahlas!',
    pad=1.2, side=SIDE)
chap('Jak úloha funguje')
add(dict(kind='sb-stats', t='Jak úloha 1 funguje', stats=[['2', 'témata'], ['8', 'otázek'], ['8', 'bodů']],
         uk='Екзаменатор вибирає 2 теми й ставить по 4 питання. 8 питань — 8 балів.'),
    'Jak úloha funguje? Zkoušející vybere dvě témata. Z každého tématu se zeptá na čtyři otázky. Celkem je to osm otázek a za každou dobrou odpověď dostanete jeden bod.', pad=1.2, side=SIDE)
add(dict(kind='sb-list', t='Jak odpovídat', items=['1️⃣ <b>Celá věta</b> – nejlépe dvě', '2️⃣ <b>Stejný čas</b> jako v otázce', '3️⃣ <b>Konkrétně:</b> čísla, místa, jména'],
         uk='Повне речення · той самий час · конкретика'),
    'Témata znáte předem, ale otázky ne. Proto si teď projdeme všech deset otázek z každého tématu. Odpovídejte celou větou, nejlépe dvěma větami, a dobře poslouchejte čas.', pad=1.2, side=SIDE)

for i in range(5):
    n = T0 + i + 1
    chap(f'Téma {n}: {NAMES[i]}')
    add(dict(kind='sb-topic', chip='TÉMA', i=i + 1, top=NAMES[i], uk=UKN[i], subt='10 otázek · odpovídejte nahlas · pak vzor'),
        f'Téma {gen.cznum(n)}: {NAMES[i]}. Deset otázek.', pad=0.6, side=sc(n))
    for s in LP[i]['segs']:
        k = s['slide']['kind']
        if k in ('x-intro', 'x-outro'): continue
        sl = {kk: v for kk, v in s['slide'].items() if kk != 'sec'}
        if s['audio']: add(sl, s['sub'], audio=s['audio'], dur=s['dur'])
        elif s['sub']: add(sl, s['sub'], pad=0.3)
        else: segs.append(dict(s, slide=dict(sl, sec='m', **FR)))

chap('12 nejdůležitějších frází')
add(dict(kind='sb-sec', t='12 nejdůležitějších frází', uk='12 фраз до цих 5 тем — слухайте й повторюйте вголос', ic='🗣️'),
    'Teď dvanáct nejdůležitějších frází. Poslouchejte a opakujte nahlas.', pad=1.0, side=SIDE)
for j, (tp, ex, uk) in enumerate(PPH['m1'][C - 1]):
    base = dict(kind='sb-ph', i=j + 1, n=12, tp=tp, ex=ex, uk=uk)
    add(base, ex, pad=0.5, side=SIDE)
    wait(base, 3, 'Opakujte!', side=SIDE)

ER = [('Odpověď jedním slovem', 'V Kralupech.', 'Bydlím v Kralupech nad Vltavou.', 'Odpovídejte celou větou, ne jedním slovem.', 'Відповідайте цілим реченням, не одним словом.'),
      ('z + 2. pád', 'Jsem z Ukrajina.', 'Jsem z Ukrajiny.', 'Po předložce z je druhý pád: z Ukrajiny, z Kyjeva.', 'Після z — родовий відмінок: z Ukrajiny.'),
      ('v + 6. pád', 'Bydlím v Praha.', 'Bydlím v Praze.', 'Po předložce v je šestý pád: v Praze, v Brně.', 'Після v — місцевий відмінок: v Praze.'),
      ('Věk', 'Mám čtyřicet let.', 'Je mi čtyřicet let.', 'Věk říkáme takhle: je mi čtyřicet let.', 'Вік: «Je mi čtyřicet let».'),
      ('Čas v otázce', 'Rodiče vidím loni.', 'Rodiče jsem naposledy viděl loni v létě.', 'Otázka je v minulém čase, odpověď musí být taky v minulém čase.', 'Питання в минулому часі — відповідь теж у минулому.')]
chap('5 typických chyb')
add(dict(kind='sb-sec', t='5 typických chyb', uk='5 типових помилок, через які втрачають бали', ic='⚠️'),
    'Pět typických chyb, kvůli kterým lidé ztrácejí body.', pad=1.0, side=SIDE)
for j, (q, bad, good, rule, uk) in enumerate(ER):
    base = dict(kind='sb-er', i=j + 1, q=q, bad=bad, good=good, rule=rule, uk=uk, ok=False)
    add(base, None, dur=2.5, side=SIDE)
    add(dict(base, ok=True), f'Správně: {good} {rule}', pad=1.5, side=SIDE)

chap('Shrnutí: 4 pravidla na plný počet bodů')
add(dict(kind='sb-list', fs=70, t='Shrnutí: 4 pravidla na plný počet bodů',
         items=['1️⃣ <b>Celá věta</b> – nejlépe dvě', '2️⃣ <b>Stejný čas</b> jako v otázce', '3️⃣ <b>Pády:</b> z Ukrajiny · v Praze', '4️⃣ <b>Konkrétně:</b> čísla, místa, jména'],
         uk='Повне речення · той самий час · відмінки · конкретика'),
    'Shrnutí. Za prvé: odpovídejte celou větou, nejlépe dvěma větami. Za druhé: poslouchejte čas v otázce a odpovězte ve stejném čase. Za třetí: pozor na pády – z Ukrajiny, v Praze. A za čtvrté: mluvte konkrétně – čísla, místa, jména.', pad=1.5, side=SIDE)
add(dict(kind='sb-cta', t='Které téma je pro vás nejtěžší?', uk='Напишіть у коментарях відповідь цілим реченням — і підпишіться на канал 🔔', sub='Napište do komentáře · odebírejte kanál – každý den nové video'),
    'Které téma je pro vás nejtěžší? Napište do komentáře odpověď celou větou. Celý audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu videa. A jestli vám video pomáhá, odebírejte kanál – každý den je tu nové video.', pad=1.5, side=SIDE)
chap('Co dál')
add(dict(kind='sb-outro', t='Všech 40 témat na webu', next='Zítra: Mluvení 2 – velké opakování'),
    'Na webu Zkouška A2 nanečisto si můžete všechny otázky procvičit zdarma – web vás poslouchá a kontroluje odpověď. Odkaz je v popisu. Zítra: velké opakování Mluvení, úloha dvě.', pad=2.5, side=SC + 'outro.png')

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
