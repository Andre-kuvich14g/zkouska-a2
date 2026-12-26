"""Рекламний Short №2 «Takhle zní kurz» (26.12.2026): курс «Zkouška A2 do sluchátek» + бонус Reálná zkouška 2026 (25.12.2026).
python3 tools/yt/ad_kurz.py -> $YT_OUT/ad02/plan.json (+ tools/el/miss_ad02.json); далі build.py --slides --copy ad02"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
P = gen.Plan('c01'); P.id = 'ad02'; P.side = None
TAG = '🎧 Zkouška A2 do sluchátek'
S1 = [(EL_F, dict(chip='🔊 UKÁZKA Z KURZU', title='Takhle zní náš audiokurz', sub='Odpovídejte nahlas'),
  'Takhle zní náš audiokurz. Slyšíte otázku a odpovídáte nahlas. Zkuste to!')]
QA = [('Jak dlouho jste v Česku?', 'V Česku jsem už pět let. Přijel jsem v roce 2021.'),
      ('Proč jste přijel do Česka?', 'Přijel jsem kvůli práci a protože tady žijí moji příbuzní.')]
S2 = [(EL_M, dict(chip='6 ČÁSTÍ ZKOUŠKY · 40 TÉMAT KE KAŽDÉ', title='Otázka → pauza → vzor', sub='Mluvení 1–4 · Psaní 1–2 · MP3 bez internetu'),
  'Otázka, pauza na vaši odpověď a potom vzor. Takhle si procvičíte čtyřicet témat ke každé části zkoušky.'),
 (EL_F, dict(chip='🔥 PLUS DALŠÍ BONUS: REÁLNÁ ZKOUŠKA 2026', title='449 Kč do 6. 1.', sub='zkouska-a2.cz/kurz'),
  'K tomu dostanete další bonus, Reálnou zkoušku. Cena čtyři sta čtyřicet devět korun platí jen do šestého ledna. Odkaz najdete v popisu.')]
def intro(L):
    for v, sl, t in L: P.add(dict(kind='x-intro', tag=TAG, cz='Kurz', **sl), t, v=v, pad=0.4, side='')
intro(S1)
SRC = {}
for r in ('rad_m1', 'rad_p'):   # фрази вже озвучені в безкоштовному радіо
    f = os.path.join(os.environ['YT_OUT'], r, 'plan.json')
    if os.path.exists(f):
        import json
        for g in json.load(open(f))['segs']:
            if g.get('sub') and g.get('audio'): SRC.setdefault(g['sub'], g['audio'])
import copy
for k, (q, a) in enumerate(QA, 1):
    qs = dict(kind='m-q', k=k, q=q, cz='O mně', sec='m', n=1)
    P.add(qs, q, v=EL_F, pad=0.3, side=''); P.add(copy.deepcopy(qs), dur=3, side="")
    P.add(dict(kind='m-a', k=k, q=q, a=a, cz='O mně', sec='m', n=1), a, v=EL_M, pad=0.6, side='')
intro(S2)
chapters = [[0, 'Ukázka z kurzu']]
p = P.dump(dict(cz='Kurz', uk='Курс', en='Course', ru='Курс', vi='Khóa học', chapters=chapters))
n, ch = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{P.id}.json'))
print(P.id, round(p['duration'], 1), 's; відсутні голоси:', n, ch)
