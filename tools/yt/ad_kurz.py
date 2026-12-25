"""Рекламний Short курсу «Zkouška A2 do sluchátek» + бонус Reálná zkouška 2026 (25.12.2026).
python3 tools/yt/ad_kurz.py -> $YT_OUT/ad01/plan.json (+ tools/el/miss_ad01.json); далі build.py --slides --copy ad01"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
P = gen.Plan('c01'); P.id = 'ad01'; P.side = None
TAG = '🎧 Zkouška A2 do sluchátek'
S = [
 (EL_F, dict(chip='TRVALÝ POBYT · ZKOUŠKA A2', title='Nemáte čas sedět u počítače?', sub='Učte se i bez obrazovky'),
  'Zkouška A2 na trvalý pobyt a nemáte čas sedět u počítače?'),
 (EL_M, dict(chip='🚗 V AUTĚ · 🧰 V PRÁCI · 🚶 NA PROCHÁZCE', title='Celá zkouška do sluchátek', sub='MP3 bez internetu + PDF + video'),
  'Pusťte si celou zkoušku do sluchátek. V autě, v práci nebo na procházce.'),
 (EL_M, dict(chip='6 ČÁSTÍ · 40 TÉMAT KE KAŽDÉ', title='Otázka → vaše odpověď → vzor', sub='Mluvení 1–4 · Psaní 1–2 · vzory na plný počet bodů'),
  'Šest částí zkoušky, ke každé čtyřicet témat. Uslyšíte otázku, máte pauzu na svou odpověď a potom vzor na plný počet bodů.'),
 (EL_F, dict(chip='🔥 PLUS DALŠÍ BONUS', title='Reálná zkouška 2026', sub='Úlohy, které lidé opravdu dostali · MP3 96 min + MP4 + PDF'),
  'A k tomu další bonus: Reálná zkouška dva tisíce dvacet šest. Úlohy, které lidé opravdu dostali u zkoušky.'),
 (EL_M, dict(chip='🎄 VÁNOČNÍ CENA', title='449 Kč do 6. 1.', sub='Odkaz v popisu · kuvich.gumroad.com'),
  'Vánoční cena čtyři sta čtyřicet devět korun platí jen do šestého ledna. Odkaz najdete v popisu.'),
]
chapters = [[0, 'Kurz do sluchátek']]
for v, sl, t in S:
    P.add(dict(kind='x-intro', tag=TAG, cz='Kurz', **sl), t, v=v, pad=0.5, side='')
p = P.dump(dict(cz='Kurz', uk='Курс', en='Course', ru='Курс', vi='Khóa học', chapters=chapters))
n, ch = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{P.id}.json'))
print(P.id, round(p['duration'], 1), 's; відсутні голоси:', n, ch)
