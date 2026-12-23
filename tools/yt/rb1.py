"""Reálná zkouška v3 · díl 3 (B1) «Zkoušející nesouhlasí 1–4» — Mluvení 4.
python3 tools/yt/rb1.py -> $YT_OUT/rb01/plan.json (+ tools/el/miss_rb01.json)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
OUT = gen.OUT; ID = 'rb01'; SCN = os.path.join(HERE, 'scenes')
PROD = '🔥 Reálná zkouška 2026 · <b>díl 3</b> · Zkoušející nesouhlasí'
P = gen.Plan('g03'); P.id = ID; P.side = None
chapters = []
def sc(k): return os.path.join(SCN, k + '.png')
def add(slide, text=None, side='', v=EL_M, pad=0.9, dur=None):
    P.add(dict(slide, prod=PROD), text, v=v, pad=pad, dur=dur, side=side)
def put(name): chapters.append((round(sum(s['dur'] for s in P.segs), 2), name))

ST = [
 dict(k='b1a', nm='Vlak, autobus, nebo auto?', n=5, uk='Потяг, автобус чи машина?', opts=['vlak', 'autobus', 'auto'],
      dl=[('T', 'Jedu v sobotu do Bratislavy. Mám jet vlakem, autobusem, nebo autem? Poraď mi.'),
          ('U', 'Jeď vlakem. Je to rychlé a pohodlné a ve vlaku si můžeš číst.'),
          ('T', 'Ale vlak je drahý.'),
          ('U', 'To je pravda, ale jízdenku si můžeš koupit přes internet, je to levnější. A autem je to taky drahé: benzín a parkování.'),
          ('T', 'A co autobus?'),
          ('U', 'Autobus je levný, ale je pomalý a není tam moc místa. Myslím, že vlak je nejlepší.'),
          ('T', 'Dobře, pojedu vlakem.')],
      tip=('To je pravda, ale…', 'Це правда, але…', 'Když zkoušející nesouhlasí, nevzdávejte se hned. Řekněte: To je pravda, ale… a přidejte nový argument.')),
 dict(k='b1o', nm='Něco nového do obýváku', n=2, uk='Щось нове у вітальню', opts=['stojací lampa', 'květina v květináči', 'televize'],
      dl=[('T', 'Chci koupit něco nového do obýváku. Lampu, květinu, nebo televizi? Co myslíš?'),
          ('U', 'Kup si květinu v květináči. Je levná a v obýváku bude víc zeleně.'),
          ('T', 'Ale já nemám čas zalévat květiny.'),
          ('U', 'Rozumím. Tak co třeba kaktus? Ten skoro nepotřebuje vodu. Televizi už máš a lampa je drahá.'),
          ('T', 'Kaktus? To je dobrý nápad.')],
      tip=('Rozumím. Tak co třeba…?', 'Розумію. То може…?', 'Když má zkoušející problém, navrhněte jiné řešení: Rozumím. Tak co třeba…?')),
 dict(k='b1k', nm='Kroužek pro dceru', n=2, uk='Гурток для доньки', opts=['tenis', 'plavání', 'vaření'],
      dl=[('T', 'Moje dcera chce chodit na kroužek. Tenis, plavání, nebo vaření? Co jí mám vybrat?'),
          ('U', 'Myslím, že plavání je nejlepší. Je to zdravé a každé dítě by mělo umět plavat.'),
          ('T', 'Ale bazén je od nás daleko.'),
          ('U', 'Máš pravdu, to je problém. Ale můžeš ji tam vozit autem jednou týdně. Tenis je drahý a vařit se může naučit doma s tebou.'),
          ('T', 'Dobře, zkusíme plavání.')],
      tip=('Máš pravdu, to je problém. Ale…', 'Маєш рацію, це проблема. Але…', 'Souhlaste s problémem a hned nabídněte řešení. Tak ukážete, že rozumíte a umíte reagovat.')),
 dict(k='b1s', nm='Spolu sportovat', n=1, uk='Займатися спортом разом', opts=['posilovna', 'bazén', 'stadion'],
      dl=[('T', 'Chceš spolu sportovat? Můžeme jít do posilovny, do bazénu, nebo na stadion.'),
          ('U', 'Pojďme do bazénu. Plavání je zdravé pro záda a v zimě je tam teplo.'),
          ('T', 'Já ale moc dobře neumím plavat.'),
          ('U', 'To nevadí, můžeš plavat pomalu u kraje. Nebo pojďme do posilovny, tam můžeš cvičit, jak chceš. Na stadion půjdeme v létě.'),
          ('T', 'Dobře, tak v sobotu do posilovny.'),
          ('U', 'Super, v sobotu v deset.')],
      tip=('To nevadí. Nebo pojďme…', 'Нічого страшного. Або ходімо…', 'Nemusíte trvat na první volbě. Klidně změňte názor, ale vždycky řekněte proč, a na konci se domluvte na čase.')),
]

put('Úvod')
add(dict(kind='sb-sec', ic='🙅‍♀️', t='Zkoušející nesouhlasí', uk='Mluvení 4: 4 реальні ситуації з іспиту. Екзаменатор не погоджується — що сказати?'),
    'Mluvení, úloha čtyři. Zkoušející vám řekne situaci a ukáže tři obrázky. Vy vyberete jednu možnost a řeknete proč. A pak přijde to těžší: zkoušející s vámi nesouhlasí. Dnes máte čtyři situace, které lidé u zkoušky opravdu dostali. První z nich padla dokonce pětkrát.', side=sc('b1s0'), pad=1.0)
add(dict(kind='sb-list', t='Jak na to: 3 kroky', fs=62, items=['1️⃣ <b>Vyberte</b> jednu možnost', '2️⃣ <b>Řekněte proč</b>: protože…', '3️⃣ <b>Reagujte</b> na námitku: To je pravda, ale…'],
         uk='Виберіть один варіант · поясніть чому · відреагуйте на заперечення'),
    'Jak na to? Tři kroky. Jedna: vyberte jednu možnost. Dvě: řekněte proč, třeba slovem protože. Tři: když zkoušející nesouhlasí, nemlčte a reagujte. Mluvíte s kamarádem, takže si tykáte.', side=sc('b1s1'))

for i, e in enumerate(ST, 1):
    put(f'Situace {i} – {e["nm"]}')
    opts = [dict(t=t, om=None, scn=sc(f'{e["k"]}_o{j}')) for j, t in enumerate(e['opts'], 1)]
    times = {5: 'pětkrát', 2: 'dvakrát', 1: 'jednou'}[e['n']]
    add(dict(kind='pr-item', chip=f'SITUACE {i} / 4 · U ZKOUŠKY PADLO {e["n"]}×', t=e['nm'], uk=e['uk']),
        f'Situace {i}: {e["nm"]}. U zkoušky padla {times}.', side=sc('b1s0'), pad=0.6)
    t0 = e['dl'][0][1]
    base = dict(kind='r-task', sit=t0, opts=opts, name=e['nm'])
    add(base, t0, v=EL_F, pad=0.4)
    P.wait(dict(base, prod=PROD), 5, 'Teď vy! Co poradíte?', side='')
    lines = [['T', t0]]
    for r, t in e['dl'][1:]:
        lines.append([r, t])
        add(dict(kind='r-dialog', lines=list(lines[-5:]), name=e['nm']), t, v=EL_F if r == 'T' else EL_M, pad=0.35)
    cz, uk, why = e['tip']
    add(dict(kind='pr-item', chip=f'SITUACE {i} · VĚTA, KTERÁ ZACHRÁNÍ BODY', t=cz, uk=uk), why, side=sc('b1s1'), pad=1.0)
    if i == 2:
        add(dict(kind='sb-cta', t='Jakou situaci jste dostali vy?', sub='💬 Napište do komentáře · 🔔 Odebírejte kanál', uk='Яку ситуацію отримали ви? Напишіть у коментарях і підпишіться 🔔'),
            'Než budeme pokračovat: dostali jste u zkoušky jinou situaci? Napište ji do komentáře, pomůžete tím ostatním. A jestli vám tahle řada pomáhá, odebírejte kanál.', side=sc('g12'))

put('Shrnutí – 5 vět na námitky')
PH = [('To je pravda, ale…', 'Це правда, але…'), ('Rozumím. Tak co třeba…?', 'Розумію. То може…?'), ('Máš pravdu, to je problém. Ale…', 'Маєш рацію, це проблема. Але…'),
      ('To nevadí.', 'Нічого страшного.'), ('Dobře, tak se domluvíme na…', 'Добре, тоді домовимося на…')]
add(dict(kind='sb-list', t='5 vět, když zkoušející nesouhlasí', fs=56, items=[f'💬 <b>{a}</b> – {b}' for a, b in PH],
         uk='Запам’ятайте ці 5 фраз — вони підходять до будь-якої ситуації в Mluvení 4'),
    'Shrnutí. Pět vět, které se hodí do každé situace. To je pravda, ale. Rozumím, tak co třeba. Máš pravdu, to je problém, ale. To nevadí. A nakonec: dobře, tak se domluvíme na.', side=sc('b1s1'), pad=1.2)
add(dict(kind='sb-outro', t='Reálná zkouška 2026 · Mluvení 4', next='▶ Další díl: Otázky, které padly – Zdraví a jídlo'),
    'V příštím díle: Mluvení jedna. Otázky o zdraví a jídle, které u zkoušky opravdu padly. Negarantujeme, že dostanete přesně tyto úlohy, ale pravidelný trénink vám pomůže u každého zadání. Na webu Zkouška A2 nanečisto si můžete situace procvičit, web hraje roli zkoušející. Odkaz je v popisu. Hodně štěstí!', side=sc('g12'), pad=2.5)

d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=3, segs=P.segs, chapters=chapters, duration=round(sum(s['dur'] for s in P.segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
n, chs = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'))
print(ID, round(p['duration'] / 60, 1), 'min'); print(chapters); print('missing', n, chs)
