"""Sváteční zkouška A2 — бонус-відео до свята (рубрика з 5.12.2026, рішення Андре).

python3 tools/yt/bonus.py mikulas "Mikulášská zkouška A2"   -> $YT_OUT/bx_mikulas/plan.json
Дані: tools/yt/bonus/<key>.json (формат data-variants.json: listening / writing / speaking).
Склад: святкове інтро → увесь Poslech (5 úloh) → місток → Psaní 1–2 → Mluvení 1–4 → бали → CTA → аутро.
Далі: python3 tools/yt/build.py --slides --copy bx_<key>
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from voice import EL_M, EL_F

KEY, LABEL = sys.argv[1], sys.argv[2]
EX = len(sys.argv) > 3 and sys.argv[3] == 'kurz'  # 7.12: ексклюзивні іспити лише для покупців курсу
OUT = gen.OUT; ID = f'bx_{KEY}'
SRC = os.path.join(HERE, 'bonus', f'{KEY}.json')
env = dict(os.environ, BONUS=SRC)
for scr in ('gen_poslech.py', 'zk.py'):
    subprocess.run([sys.executable, os.path.join(HERE, scr), '40'], check=True, env=env)
L = json.load(open(f'{OUT}/l40/plan.json')); Z = json.load(open(f'{OUT}/zk40/plan.json'))

P = gen.Plan('z40')
SAY = LABEL.replace('č. 1', 'číslo jedna').replace('č. 2', 'číslo dvě')
INTRO = (f'{SAY}. Celý test jako na zkoušce na trvalý pobyt: poslech, psaní a celá ústní zkouška. Tuto zkoušku najdete jen v kurzu Zkouška A2 do sluchátek. Připravte si papír a tužku.' if EX else
         f'{LABEL}. Celý test jako na zkoušce na trvalý pobyt: poslech, psaní a celá ústní zkouška. Všechno o Mikulášovi. Připravte si papír a tužku.')
P.add(dict(kind='bx-intro', label=LABEL, ex=int(EX)), INTRO, v=EL_M, pad=1.0, side='')
intro = P.segs[:]; P.segs = []
P.add(dict(kind='bx-bridge'), 'Konec poslechu. Spočítejte si body: za každou správnou odpověď máte jeden bod. Teď přijde psaní a ústní zkouška.', v=EL_M, pad=1.2, side='')
bridge = P.segs[:]

ls = [s for s in L['segs'] if s['slide']['kind'] not in ('l-intro', 'l-outro')]
zs = [s for s in Z['segs'] if s['slide']['kind'] != 'zk-intro']
segs = intro + ls + bridge + zs
for s in segs:
    s['slide']['bonus'] = LABEL
    if EX: s['slide']['ex'] = 1
    s['slide'].pop('side', None)

def dur(x): return sum(s['dur'] for s in x)
ch = [(0.0, 'Úvod')]
t0 = dur(intro) - dur([s for s in L['segs'] if s['slide']['kind'] == 'l-intro'])
ch += [(round(t + t0, 2), 'Poslech · ' + c) for t, c in L['chapters'] if c not in ('Úvod', 'Kolik máte bodů?')]
t1 = dur(intro) + dur(ls) + dur(bridge) - dur([s for s in Z['segs'] if s['slide']['kind'] == 'zk-intro'])
ch += [(round(t + t1, 2), c) for t, c in Z['chapters'] if c != 'Úvod']
d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=0, segs=segs, chapters=ch, bonus=LABEL, duration=round(dur(segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
mf = os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'); gen.voice.save_missing(mf)
M = json.load(open(mf))
for x in ('miss_l40.json', 'miss_zk40.json'):
    M += [m for m in json.load(open(os.path.join(gen.ROOT, 'tools', 'el', x))) if 'Cvičný test číslo' not in m['t'] and 'Varianta čtyřicet' not in m['t']]
    os.remove(os.path.join(gen.ROOT, 'tools', 'el', x))
json.dump(M, open(mf, 'w'), ensure_ascii=False, indent=0); n, c = len(M), sum(len(m['t']) for m in M)
T = p['duration']; print(ID, f'{int(T // 60)}:{int(T % 60):02d}', len(segs), 'segs; відсутні голоси:', n, c)
for t, c_ in ch: print(f'{int(t // 60)}:{int(t % 60):02d} {c_}')
