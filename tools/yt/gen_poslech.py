"""Poslech A2 nanečisto – celý test N/20 (відновлено 2.12.2026; оригінал загубився 26.11).

python3 tools/yt/gen_poslech.py 5   -> $YT_OUT/l05/plan.json (+ tools/el/miss_l05.json)
далі: python3 tools/yt/build.py --slides --copy l05

Записи беруться з озвучки сайту learn/audio (ті самі кліпи, що грають на zkouska-a2.cz),
вступи «Úloha…», «Číslo N.», «Ještě jednou.», кінець — з уже опублікованих l0x (YT_REUSE=1), нове — Michaela.
Голос для запису = як на сайті: [Žena] → Michaela, [Muž] → Daniel або Petr (altVoice).
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from gen import Plan, fr, cznum
from voice import EL_M, EL_F

EL_P = 'eqq8WgtBRP5bj6X669PV'
ROOT = gen.ROOT
N = int(sys.argv[1])
READ, WAIT, ANS, GAP = 6, 4, 6.0, 1.6
V = (json.load(open(os.environ['BONUS'])) if os.environ.get('BONUS') else json.load(open(os.path.join(ROOT, 'data-variants.json')))['variants'][N - 1])['listening']  # BONUS=<json>: sváteční zkouška

P = Plan(f'l{N:02d}')
chapters = []


def chap(t): chapters.append((round(sum(s['dur'] for s in P.segs), 2), t))


def say(slide, text, v=EL_F, pad=0.5):
    """Голос без перетворення чисел (тексти збігаються з озвучкою сайту / попередніх тестів)."""
    sl = dict(slide, sec='l', n=N)
    t = re.sub(r'\s+', ' ', text).strip(); path, d = voice.say(v, t)
    P.segs.append(dict(slide=sl, dur=fr(d + pad + 0.2), audio=path, adur=d, sub=t))


def still(slide, dur, sub=None):
    P.segs.append(dict(slide=dict(slide, sec='l', n=N), dur=dur, audio=None, sub=None))


def count(slide, kind, n):
    for c in range(min(n, 5), 0, -1):  # пауза ≤ 5 с (Андре 7–8.12)
        still(dict(slide, kind=kind, c=c, tick=1, ding=int(c == 1)), 1.0)


def gender(t):  # як genderize() на сайті (за замовчуванням чоловічий рід)
    return re.sub(r'(\w+)/(\w+)', lambda m: m.group(1), t)


PRIV = [('v Kralupech nad Vltavou', 'v Mělníku'), ('v Kralupech', 'v Mělníku'), ('Kralupy', 'Mělník'), ('Kralup', 'Mělníka'), ('Lobečská', 'Nádražní')]  # без реального міста родини


def priv(t):
    for a, b in PRIV: t = t.replace(a, b)
    return t


V = json.loads(priv(json.dumps(V, ensure_ascii=False)))


def clean(t): return priv(re.sub(r'[\U0001F300-\U0001FAF6☀-➿]', '', gender(t).replace(' – ', '. ').replace(' - ', '. ')))


def alt(script): return sum(ord(c) for c in script) % 2 == 1


def play(slide, script, kind):
    v3 = alt(script)
    lines = []
    for ln in script.split('\n'):
        m = re.match(r'^\[(.+?)\]:\s*(.*)$', ln)
        if m: lines.append(('f' if 'žena' in m.group(1).lower() else 'm', m.group(2)))
        elif ln.strip(): lines.append(('f', ln))
    for i, (g, t) in enumerate(lines):
        t = clean(t).strip()
        if not t: continue
        v = EL_F if g == 'f' else (EL_P if v3 else EL_M)
        say(dict(slide, kind=kind), t, v=v, pad=0.45 if i < len(lines) - 1 else 0.6)


TASKS = {
    1: ('Dialogy', 'Úloha jedna. Uslyšíte pět krátkých dialogů. Ke každému dialogu vyberte jednu správnou odpověď A, B, C nebo D.', 'Uslyšíte 5 krátkých dialogů. Vyberte jednu správnou odpověď A–D.'),
    2: ('Oznámení a reklamy', 'Úloha dvě. Uslyšíte pět krátkých oznámení. Ke každému vyberte jednu správnou odpověď A, B, C nebo D.', 'Uslyšíte 5 krátkých oznámení. Vyberte jednu správnou odpověď A–D.'),
    3: ('Monology', 'Úloha tři. Uslyšíte pět krátkých textů. Ke každému textu vyberte správnou možnost A až G. Dvě možnosti jsou navíc.', 'Uslyšíte 5 krátkých textů. Vyberte A–G. Dvě možnosti jsou navíc.'),
    4: ('Kam jdou?', 'Úloha čtyři. Uslyšíte pět krátkých dialogů. Ke každému dialogu vyberte správný obrázek A až F. Jeden obrázek je navíc.', 'Uslyšíte 5 krátkých dialogů. Vyberte obrázek A–F. Jeden je navíc.'),
    5: ('Hlasová zpráva', 'Úloha pět. Uslyšíte hlasovou zprávu. Doplňte pět informací.', 'Uslyšíte hlasovou zprávu. Doplňte 5 informací.'),
}
CHAP = {1: 'Úloha 1 – Dialogy · vyberte A–D', 2: 'Úloha 2 – Oznámení a reklamy · vyberte A–D', 3: 'Úloha 3 – Monology · vyberte A–G (2 navíc)',
        4: 'Úloha 4 – Kam jdou? · obrázky A–F (1 navíc)', 5: 'Úloha 5 – Hlasová zpráva · doplňte 5 informací'}

chap('Úvod')
say(dict(kind='l-intro'), f'Poslech. Cvičný test číslo {cznum(N)}. Uslyšíte pět úloh. Každou nahrávku uslyšíte dvakrát. Připravte si papír a tužku.', pad=0.8)

for u in (1, 2, 3, 4):
    lab, txt, ins = TASKS[u]; T = V[f't{u}']
    chap(CHAP[u])
    say(dict(kind='l-task', u=u, lab=lab, ins=ins), txt, pad=0.8)
    for it in T['items']:
        n = it['n']
        if u in (1, 2):
            q, opts = it['q'], [[k, v, None] for k, v in it['options'].items()]
        elif u == 3:
            q, opts = T['q'], [[k, v, None] for k, v in T['options'].items()]
        else:
            q, opts = T['q'], [[k, o['label'], o['om'][0]] for k, o in T['options'].items()]
        base = dict(u=u, num=n, q=q, opts=opts, ans=it['answer'], script=it['script'], who=it.get('name', ''))
        say(dict(base, kind='l-q'), f'Číslo {n}.', pad=0.3)
        count(base, 'l-read', READ)
        for rep in (1, 2):
            play(dict(base, rep=rep), it['script'], 'l-play')
            if rep == 1: still(dict(base, kind='l-gap'), GAP)
        count(base, 'l-wait', WAIT)
        if it.get('cz'): say(dict(base, kind='l-ans'), it['cz'], v=EL_M, pad=2.0)  # 26.12: пояснення відповіді вголос
        else: still(dict(base, kind='l-ans'), ANS + min(6, len(it['script']) / 45))

# úloha 5
lab, txt, ins = TASKS[5]; T = V['t5']
chap(CHAP[5])
say(dict(kind='l-task', u=5, lab=lab, ins=ins), txt, pad=0.8)
fields = [it['q'] for it in T['items']]
pre = [it.get('prefix', '') for it in T['items']]
ans = [it['answers'][0] for it in T['items']]
b5 = dict(u=5, intro=T['intro'], fields=fields, pre=pre, ans=ans)
count(b5, 'l5-read', 12)
play(dict(b5, rep=1), T['script'], 'l5-play')
say(dict(b5, kind='l5-gap'), 'Ještě jednou.', pad=0.6)
play(dict(b5, rep=2), T['script'], 'l5-play')
count(b5, 'l5-wait', 8)
if T.get('cz'): say(dict(b5, kind='l5-ans'), T['cz'], v=EL_M, pad=2.0)
else: still(dict(b5, kind='l5-ans'), 10.0)

chap('Kolik máte bodů?')
say(dict(kind='l-outro'), 'To je konec testu. Spočítejte si body. Za každou správnou odpověď máte jeden bod. Celou zkoušku si můžete zdarma vyzkoušet na webu Zkouška A2 nanečisto. Odkaz najdete v popisu videa. Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu. Každý den nový kvíz najdete na našem Telegramu. A odebírejte kanál, každý den je tu nové video.', pad=2.5)

p = P.dump(dict(chapters=chapters))
n, ch = voice.save_missing(os.path.join(ROOT, 'tools', 'el', f'miss_l{N:02d}.json'))
T_ = p['duration']
print(P.id, f'{int(T_ // 60)}:{int(T_ % 60):02d}', len(P.segs), 'segs'); print('відсутні голоси:', n, 'фраз,', ch, 'символів')
for t, c in chapters: print(f'{int(t // 60)}:{int(t % 60):02d} {c}')
