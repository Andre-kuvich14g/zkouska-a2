"""Reálná zkouška v3 · díl 2 (A1) «Příběhy, které u zkoušky opravdu padly 1–4» — Mluvení 3.
python3 tools/yt/ra1.py -> $YT_OUT/ra01/plan.json (+ tools/el/miss_ra01.json); далі build.py --slides --copy ra01"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
OUT = gen.OUT; ID = 'ra01'; SCN = os.path.join(HERE, 'scenes')
PROD = '🔥 Reálná zkouška 2026 · <b>díl 2</b> · Příběhy 1–4'
P = gen.Plan('g02'); P.id = ID; P.side = None
chapters = []
def sc(k): return os.path.join(SCN, k + '.png')
def add(slide, text=None, side='', v=EL_M, pad=0.9, dur=None):
    P.add(dict(slide, prod=PROD), text, v=v, pad=pad, dur=dur, side=side)
def put(name): chapters.append((round(sum(s['dur'] for s in P.segs), 2), name))

W = {'a1b': [('bolí mě břicho', 'у мене болить живіт'), ('ordinace', 'кабінет лікаря'), ('lékárna · lékárnice', 'аптека · аптекарка'), ('prášky', 'таблетки')], 'a1z': [('zmrzlina', 'морозиво'), ('horečka', 'температура'), ('bolí mě v krku', 'у мене болить горло'), ('lék · ležet v posteli', 'ліки · лежати в ліжку')], 'a1l': [('lampa svítí / nesvítí', 'лампа світить / не світить'), ('zapojit', 'під’єднати, увімкнути в розетку'), ('reklamovat', 'повернути (рекламувати) товар'), ('prodavač', 'продавець')], 'a1a': [('výlet · zámek', 'поїздка · замок'), ('porouchat se', 'зламатися'), ('kouř z motoru', 'дим із двигуна'), ('fotit', 'фотографувати')]}
ST = [
 dict(k='a1b', nm='Bolí ho břicho', n=3, uk='Болить живіт', q='Vyprávějte, co se stalo panu Novákovi.',
      pics=['Bolí ho břicho', 'Ordinace je zavřená', 'V lékárně', 'Doma je mu lépe'],
      model=['Včera pana Nováka bolelo břicho.', 'Šel k lékaři, ale ordinace byla zavřená.', 'Na dveřích bylo napsáno: Dnes zavřeno.', 'Tak šel do lékárny a lékárnice mu dala prášky.', 'Večer mu už bylo lépe.', 'Seděl doma na gauči, jedl banán a jeho žena se usmívala.'], mp=[0, 1, 1, 2, 3, 3],
      err=[('Pana Nováka <s>bolí</s> břicho.', 'Pana Nováka <b>bolelo</b> břicho.'), ('Šel do <s>lékárna</s>.', 'Šel do <b>lékárny</b>.'), ('Ordinace <s>byl zavřený</s>.', 'Ordinace <b>byla zavřená</b>.')],
      errt='Pozor na tři chyby. Ne: pana Nováka bolí břicho. Mluvíme o minulosti, takže: bolelo. Ne: šel do lékárna, ale: do lékárny. A ordinace je ona, takže: ordinace byla zavřená.',
      ukerr='болить → боліло (минулий час) · do + 2 відмінок: do lékárny · ordinace — жін. рід: byla zavřená'),
 dict(k='a1z', nm='Zmrzlina a nemocný chlapec', n=2, uk='Морозиво і хворий хлопчик', q='Vyprávějte, co se stalo chlapci.',
      pics=['Kupuje si zmrzlinu', 'Má horečku', 'U lékaře', 'Leží v posteli'],
      model=['Bylo horko a chlapec si koupil velkou zmrzlinu.', 'Snědl ji velmi rychle.', 'Druhý den ho bolelo v krku a měl horečku.', 'Maminka s ním šla k lékaři.', 'Lékař mu prohlédl krk a dal mu lék.', 'Potom chlapec ležel tři dny doma v posteli.'], mp=[0, 0, 1, 2, 2, 3],
      err=[('Chlapec <s>koupil si</s> zmrzlinu.', 'Chlapec <b>si koupil</b> zmrzlinu.'), ('Měl <s>horečka</s>.', 'Měl <b>horečku</b>.'), ('Šli k <s>lékař</s>.', 'Šli k <b>lékaři</b>.')],
      errt='Tři chyby, které lidé dělají nejčastěji. Slovo si stojí na druhém místě: chlapec si koupil, ne chlapec koupil si. Měl co? Horečku, ne horečka. A k lékaři, ne k lékař.',
      ukerr='«si» — на другому місці · mít + 4 відмінок: horečku · k + 3 відмінок: k lékaři'),
 dict(k='a1l', nm='Lampa nesvítí', n=2, uk='Лампа не світить', q='Vyprávějte, co se stalo panu a paní.',
      pics=['Kupují lampu', 'Lampa nesvítí', 'Reklamace v obchodě', 'Nová lampa svítí'],
      model=['Pan a paní si koupili v obchodě novou lampu.', 'Doma ji zapojili, ale lampa nesvítila.', 'Byli naštvaní.', 'Druhý den šli zpátky do obchodu a lampu reklamovali.', 'Prodavač jim dal novou lampu.', 'Doma ji zapojili a lampa konečně svítila.'], mp=[0, 1, 1, 2, 2, 3],
      err=[('Koupili lampu v <s>obchod</s>.', 'Koupili lampu v <b>obchodě</b>.'), ('Lampa <s>nefungovat</s>.', 'Lampa <b>nesvítila</b>.'), ('Lampu <s>vrátili zpátky reklamace</s>.', 'Lampu <b>reklamovali</b>.')],
      errt='Pozor: v obchodě, ne v obchod. Lampa nesvítila, ne nefungovat: sloveso musí být v minulém čase. A naučte se jedno slovo, které vám ušetří celou větu: reklamovat. Lampu reklamovali.',
      ukerr='v + 6 відмінок: v obchodě · дієслово в минулому часі: nesvítila · reklamovat = повернути бракований товар'),
 dict(k='a1a', nm='Auto se porouchalo', n=2, uk='Машина зламалася', q='Vyprávějte, jak rodina jela na výlet.',
      pics=['Jedou autem na zámek', 'Auto se porouchalo', 'Jedou autobusem', 'Na zámku'],
      model=['V sobotu jela rodina autem na výlet na zámek.', 'Na cestě se auto porouchalo a z motoru šel kouř.', 'Tak šli na zastávku a jeli dál autobusem.', 'U zámku se procházeli a syn všechno fotil.', 'Nakonec to byl hezký den.'], mp=[0, 1, 2, 3, 3],
      err=[('Jeli <s>s autem</s>.', 'Jeli <b>autem</b>.'), ('Auto se <s>rozbil</s>.', 'Auto se <b>porouchalo</b>.'), ('Jeli <s>s autobusem</s>.', 'Jeli <b>autobusem</b>.')],
      errt='A tady pozor. Česky jedeme autem a autobusem, bez slova s. Ne: jeli s autem, ale: jeli autem. A auto je ono, takže: auto se porouchalo nebo auto se rozbilo, ne rozbil.',
      ukerr='їхати чим? — без «s»: autem, autobusem · auto — середній рід: porouchalo / rozbilo'),
]

put('Úvod')
add(dict(kind='sb-sec', ic='🖼️', t='Příběhy, které u zkoušky opravdu padly', uk='Mluvení 3: 4 історії за малюнками, які реально були на іспиті. Розповідаємо в минулому часі.'),
    'Mluvení, úloha tři. Dostanete čtyři obrázky a vyprávíte příběh v minulém čase. Dnes máte čtyři příběhy, které lidé u zkoušky na trvalý pobyt opravdu dostali. První z nich padl dokonce třikrát. U každého příběhu: obrázky, pět sekund na přípravu, vzor na plný počet bodů a tři chyby, kterým se vyhnete.', side=sc('a1s0'), pad=1.0)
add(dict(kind='sb-list', t='3 pravidla vyprávění', fs=64, items=['1️⃣ <b>Minulý čas</b>: šel, byla, koupili', '2️⃣ <b>Ke každému obrázku</b> 1–2 věty', '3️⃣ <b>Spojky</b>: potom · tak · ale · nakonec'],
         uk='Минулий час · до кожного малюнка 1–2 речення · сполучники: potom, tak, ale, nakonec'),
    'Tři pravidla. Jedna: mluvte v minulém čase. Dvě: ke každému obrázku řekněte jednu nebo dvě věty. Tři: spojujte věty slovy potom, tak, ale a nakonec. Zkoušející nechce dlouhý román. Chce jasný příběh.', side=sc('a1s0'))

for i, e in enumerate(ST, 1):
    put(f'Příběh {i} – {e["nm"]}')
    scn = [sc(f'{e["k"]}_{j}') for j in range(1, 5)]
    pics = [dict(t=t, om=None) for t in e['pics']]
    add(dict(kind='pr-item', chip=f'PŘÍBĚH {i} / 4 · U ZKOUŠKY PADLO {e["n"]}×', t=e['nm'], uk=e['uk']),
        f'Příběh {i}: {e["nm"]}. U zkoušky padl {"třikrát" if e["n"] == 3 else "dvakrát"}.', side=scn[0], pad=0.6)
    add(dict(kind='sb-list', t=f'Příběh {i}: 4 slova', fs=60, items=[f'🔑 <b>{a}</b> – {b}' for a, b in W[e['k']]], uk='Ключові слова до цієї історії'),
        'Nejdřív čtyři slova. ' + '. '.join(a.replace(' · ', ', ').replace(' / ', ', ') for a, b in W[e['k']]) + '.', side=scn[0], pad=0.8)
    base = dict(kind='v-pics', q=e['q'], pics=pics, scn=scn, name=e['nm'])
    add(base, e['q'] + ' Mluvte v minulém čase.', v=EL_F, pad=0.4)
    P.wait(dict(base, prod=PROD), 5, 'Teď vy! Vyprávějte v minulém čase.', side='')
    for k, s in enumerate(e['model']):
        add(dict(kind='v-model', q=e['q'], pics=pics, scn=scn, sents=e['model'], hi=k, map=e['mp'], name=e['nm']), s, pad=0.25)
    add(dict(kind='sb-list', t=f'Příběh {i}: 3 chyby', fs=64, items=[f'❌ {a}<br>✅ {b}' for a, b in e['err']], uk=e['ukerr']), e['errt'], side=sc('a1s1'), pad=1.0)
    if i == 2:
        add(dict(kind='sb-cta', t='Který příběh jste dostali vy?', sub='💬 Napište do komentáře · 🔔 Odebírejte kanál', uk='Яку історію отримали ви? Напишіть у коментарях — це допоможе іншим. І підпишіться 🔔'),
            'Než budeme pokračovat: dostali jste u zkoušky jiný příběh? Napište ho do komentáře, pomůžete tím ostatním. A jestli vám tahle řada pomáhá, odebírejte kanál.', side=sc('g12'))

put('Shrnutí – 12 slov do příběhu')
add(dict(kind='sb-list', t='12 slov, která se hodí do každého příběhu', fs=56, items=['šel / šla · jel / jela · koupil / koupila', 'bolelo ho · měl horečku · bylo mu lépe', 'bylo zavřeno · porouchalo se · nesvítilo', 'potom · tak · nakonec'],
         uk='Ці слова підходять майже до кожної історії: пішов, поїхав, купив · боліло, температура, стало краще · зачинено, зламалося, не світило · потім, тож, нарешті'),
    'Shrnutí. Tahle slova se hodí skoro do každého příběhu. Šel, jel, koupil. Bolelo ho, měl horečku, bylo mu lépe. Bylo zavřeno, porouchalo se, nesvítilo. A spojky: potom, tak, nakonec.', side=sc('g02'), pad=1.0)
add(dict(kind='sb-outro', t='Reálná zkouška 2026 · Příběhy', next='▶ Další díl: Zkoušející nesouhlasí – Mluvení 4'),
    'V příštím díle: Mluvení čtyři. Situace, kdy zkoušející s vámi nesouhlasí, a co přesně říct. Negarantujeme, že dostanete přesně tyto úlohy, ale pravidelný trénink vám pomůže u každého zadání. Další příběhy si můžete vyprávět na webu Zkouška A2 nanečisto, odkaz je v popisu. Hodně štěstí!', side=sc('g12'), pad=2.5)

d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=2, segs=P.segs, chapters=chapters, duration=round(sum(s['dur'] for s in P.segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
n, chs = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'))
print(ID, round(p['duration'] / 60, 1), 'min'); print(chapters); print('missing', n, chs)
