"""Reálná zkouška v3 · díl G «Jak zkouška opravdu probíhá» (22.12.2026, на перегляд Андре).
python3 tools/yt/rzg.py -> $YT_OUT/g01/plan.json (+ tools/el/miss_rg01.json); далі build.py --slides --copy g01"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
OUT = gen.OUT; ID = 'rg01'
SCN = os.path.join(HERE, 'scenes')
PROD = '🔥 Reálná zkouška 2026 · <b>díl 1</b> · Jak zkouška probíhá'
P = gen.Plan('g01'); P.id = ID; P.side = None
blocks, chapters = [], []
def sc(k): return os.path.join(SCN, k + '.png')
def add(slide, text=None, g='g01', v=EL_M, pad=0.9, dur=None):
    P.add(dict(slide, prod=PROD), text, v=v, pad=pad, dur=dur, side=sc(g))
def put(name):
    chapters.append((round(sum(s['dur'] for s in P.segs), 2), name))

# 0 · Гачок
put('Úvod')
add(dict(kind='sb-sec', ic='😰', t='Jak zkouška A2 opravdu probíhá', uk='Як насправді проходить іспит A2 на ПМЖ — крок за кроком, за розповідями людей, які його складали у 2026 році.'),
    'Zkouška z češtiny na trvalý pobyt. Večer předtím se skoro každý ptá na totéž. Co mě tam čeká? Kolik mám času? A co když zapomenu slovo? Dnes vám to řekneme přesně. Ne z učebnice, ale ze zpráv lidí, kteří zkoušku v roce 2026 opravdu skládali. Krok za krokem, od rána až po výsledky.', g='g00', pad=1.0)
add(dict(kind='sb-list', t='Dnes: 6 kroků', fs=64, items=['1️⃣ Co si vzít s sebou', '2️⃣ Registrace a číslo', '3️⃣ Písemná část', '4️⃣ Ústní část', '5️⃣ Když nevíte slovo', '6️⃣ Kolik bodů potřebujete'],
         uk='6 кроків: що взяти · реєстрація · письмова частина · усна частина · коли забули слово · скільки балів треба'),
    'Tohle je první díl nové řady Reálná zkouška. Projdeme spolu šest kroků: co si vzít s sebou, registraci, písemnou část, ústní část, co dělat, když nevíte slovo, a kolik bodů potřebujete. Na konci máte krátký kontrolní seznam.', g='g01')

# 1 · Що взяти
put('Krok 1 – Co si vzít s sebou')
add(dict(kind='sb-list', t='Krok 1: Co si vzít s sebou', fs=66, items=['🪪 <b>Doklad totožnosti</b> – většinou pas', '✍️ <b>Propiska</b> – raději dvě', '💧 <b>Voda</b>', '📵 <b>Mobil</b> – vypnout a dát pryč'],
         uk='Документ (зазвичай паспорт, з яким реєструвалися) · дві ручки · вода · телефон вимкнути. Прийдіть на 15–20 хвилин раніше.'),
    'Krok první: co si vzít s sebou. Nejdůležitější je doklad totožnosti. Většinou je to pas, se kterým jste se na zkoušku přihlásili. Bez něj vás na zkoušku nepustí. Dál propisku, raději dvě. Malou láhev vody. A mobil musíte vypnout a dát pryč. Přijďte o patnáct až dvacet minut dřív, budete klidnější. Přesné pokyny najdete v pozvánce od zkouškového centra.', g='g02')

# 2 · Реєстрація
put('Krok 2 – Registrace')
add(dict(kind='pr-txt', chip='KROK 2 · REGISTRACE', t='Kontrola dokladu → vaše číslo → čas ústní zkoušky'),
    'Krok druhý: registrace. Zkoušející zkontroluje váš doklad a najde vás na seznamu. Lidé píšou, že dostali náramek nebo kartičku s číslem. Pod tímto číslem pak píšete písemnou část. Často se hned dozvíte i čas, kdy máte ústní zkoušku. Ten si dobře zapamatujte. Mezi písemnou a ústní částí se někdy čeká, tak si vezměte něco malého k jídlu.', g='g03')

# 3 · Письмова частина
put('Krok 3 – Písemná část')
add(dict(kind='sb-stats', t='Krok 3: Písemná část · 70 bodů', stats=[('40 min', 'Čtení · 25 b.'), ('≈ 40 min', 'Poslech · 25 b.'), ('25 min', 'Psaní · 20 b.')],
         uk='Письмова частина: читання 40 хв, аудіювання ≈40 хв, письмо 25 хв. Разом 70 балів.'),
    'Krok třetí: písemná část. Má tři části a dohromady sedmdesát bodů. Čtení trvá čtyřicet minut, poslech asi čtyřicet minut a psaní dvacet pět minut.', g='g04')
add(dict(kind='pr-txt', chip='ČTENÍ · 40 MINUT', t='Čtěte každé zadání dvakrát. Hledejte smysl, ne stejná slova.'),
    'Čtení. Krátké texty, inzeráty, e-maily a oznámení. Lidé píšou, že času na čtení je dost. Proto nespěchejte a čtěte každé zadání dvakrát. Nejčastější past: v textu je stejné slovo jako v odpovědi, ale význam je jiný. Hledejte smysl, ne stejná slova.', g='g04')
add(dict(kind='pr-txt', chip='POSLECH · KAŽDÁ NAHRÁVKA 2×', t='1. poslech: označte odpověď. 2. poslech: zkontrolujte.'),
    'Poslech. Každou nahrávku uslyšíte dvakrát. To je dobrá zpráva. Při prvním poslechu si jen označte odpověď. Při druhém ji zkontrolujte. A než nahrávka začne, rychle si přečtěte otázky. Pak víte, na co se soustředit: na čas, cenu, místo nebo jméno.', g='g05')
add(dict(kind='pr-txt', chip='PSANÍ · 25 MINUT · ČASU JE MÁLO', t='Pište rovnou načisto. Chybu přeškrtněte – to je povoleno.'),
    'Psaní. Tady lidé píšou nejčastěji: času je málo. Dvacet pět minut na dvě úlohy. Nejdřív formulář: tři odpovědi, každá aspoň deset slov. Potom e-mail podle zadání. Rada: nepište dlouho nanečisto. Pište rovnou načisto. Když se spletete, chybu jednoduše přeškrtněte. To je povoleno. A pište ve svém rodě: muž napíše byl jsem, žena napíše byla jsem.', g='g06', pad=1.0)

# Реальний приклад (рішення 22.12: у кожному відео — приклад із реального іспиту)
put('Ukázka – skutečné zadání Psaní 1')
add(dict(kind='pr-txt', chip='SKUTEČNÉ ZADÁNÍ · PSANÍ 1 · PADLO 3×', t='Dotazník jazykového kurzu: 1. Proč se učíte česky? 2. Co se vám líbilo na kurzu? 3. Co bylo těžké?'),
    'A takhle vypadalo skutečné zadání. Psaní, úloha jedna. Dotazník jazykového kurzu. Tři otázky: Proč se učíte česky? Co se vám líbilo na kurzu? A co bylo těžké? Každá odpověď musí mít aspoň deset slov. Tady je vzor.', g='g06')
for i, (cz, uk, w) in enumerate([
        ('Učím se česky, protože žiju v Česku a potřebuju mluvit v práci i v obchodě.', 'Я вчу чеську, бо живу в Чехії й мушу говорити на роботі та в магазині.', 15),
        ('Na kurzu se mi nejvíc líbilo, že jsme hodně mluvili a hráli zajímavé hry.', 'На курсі мені найбільше сподобалося, що ми багато говорили й грали в цікаві ігри.', 14),
        ('Nejtěžší pro mě byla česká gramatika, hlavně pády a správná výslovnost slov.', 'Найважчою для мене була чеська граматика, особливо відмінки й правильна вимова.', 12)], 1):
    add(dict(kind='pr-item', chip=f'ODPOVĚĎ {i} / 3 · {w} SLOV ✅', t=cz, uk=uk), cz, g='g06', pad=1.0)
add(dict(kind='pr-txt', chip='TRIK · ODPOVĚĎ NA 10+ SLOV', t='Otázka + protože / hlavně / a + konkrétní detail'),
    'Trik je jednoduchý: zopakujte slova z otázky a přidejte protože, hlavně nebo a, a jeden konkrétní detail. Tak máte deset slov skoro vždycky.', g='g06')

# Заклик посередині
add(dict(kind='sb-cta', t='25 dílů · jen skutečná témata', sub='🔔 Odebírejte kanál, ať vám nic neuteče', uk='Серія з 25 випусків — тільки реальні теми з іспиту. Підпишіться, щоб нічого не пропустити 🔔'),
    'Než budeme pokračovat: tahle řada má dvacet pět dílů a každý díl je skutečné téma ze zkoušky. Jestli nechcete nic zmeškat, odebírejte kanál. Pomůžete tím i ostatním, kteří se připravují.', g='g12')

# 4 · Усна частина
put('Krok 4 – Ústní část')
add(dict(kind='sb-stats', t='Krok 4: Ústní část · 40 bodů', stats=[('4', 'úlohy'), ('≈ 15 min', 'celkem'), ('24', 'bodů minimum')],
         uk='Усна частина: 4 завдання, близько 15 хвилин, 40 балів. Питання про вас → картка → історія за малюнками → домовленість.'),
    'Krok čtvrtý: ústní část. Sedíte se zkoušejícím, trvá to asi patnáct minut a má čtyři úlohy. Začíná to jednoduše, otázkami o vás. Potom karta s otázkami, příběh podle obrázků a nakonec domluva, kdy s vámi zkoušející nesouhlasí. U příběhu máte zhruba minutu.', g='g07')
add(dict(kind='pr-item', chip='ZKOUŠEJÍCÍ SE PTÁ', t='Odkud jste? · Kde bydlíte? · Co děláte?', uk='Звідки ви? · Де живете? · Чим займаєтеся?'),
    'Odkud jste? Kde bydlíte? Co děláte?', g='g07', v=EL_F, pad=1.2)
add(dict(kind='pr-txt', chip='POZOR · TO PÍŠOU LIDÉ NEJČASTĚJI', t='Zkoušející vám nepomáhá. Často jen mlčí a čeká. To je normální.'),
    'A teď to, co lidé po zkoušce píšou nejčastěji. Zkoušející vám nepomáhá. Mluví normálním tempem, neopravuje vás a často jen mlčí a čeká. Nebojte se, to není špatné znamení. On jen poslouchá a hodnotí. Vaším úkolem je mluvit. Za ticho body nedostanete nikdy.', g='g08')
# Міні-сценка
add(dict(kind='pr-item', chip='UKÁZKA · ZKOUŠEJÍCÍ', t='Co děláte ve volném čase?', uk='Що ви робите у вільний час?'), 'Co děláte ve volném čase?', g='g08', v=EL_F, pad=2.2)
add(dict(kind='pr-item', chip='UKÁZKA · VY', t='Promiňte, můžete to zopakovat?', uk='Вибачте, можете повторити?'), 'Promiňte, můžete to zopakovat?', g='g09', pad=0.6)
add(dict(kind='pr-item', chip='UKÁZKA · ZKOUŠEJÍCÍ', t='Co děláte ve volném čase?', uk='Що ви робите у вільний час?'), 'Co děláte ve volném čase?', g='g09', v=EL_F, pad=0.6)
add(dict(kind='pr-item', chip='UKÁZKA · VY · 1 BOD', t='Ve volném čase rád čtu a o víkendu chodím s rodinou na procházky.', uk='У вільний час я люблю читати, а на вихідних гуляю з родиною.'),
    'Ve volném čase rád čtu a o víkendu chodím s rodinou na procházky.', g='g09', pad=1.2)

# 5 · Рятівні фрази
put('Krok 5 – Když nevíte slovo')
add(dict(kind='sb-sec', ic='🛟', t='Krok 5: 5 záchranných vět', uk='Коли не зрозуміли або забули слово — не мовчіть. Повторюйте за мною вголос.'),
    'Krok pátý: co dělat, když nerozumíte nebo nevíte slovo. Hlavně nemlčte. Použijte jednu z těchto pěti vět. Opakujte nahlas po mně.', g='g09')
PH = [('Promiňte, můžete to zopakovat?', 'Вибачте, можете повторити?'),
      ('Můžete mluvit pomaleji, prosím?', 'Можете говорити повільніше, будь ласка?'),
      ('Co znamená slovo pojištění?', 'Що означає слово «pojištění» (страхування)?'),
      ('Nevím, jak se to řekne česky, ale…', 'Не знаю, як це сказати чеською, але…'),
      ('Moment, musím chvilku přemýšlet.', 'Хвилинку, мушу трохи подумати.')]
for i, (cz, uk) in enumerate(PH, 1):
    sl = dict(kind='pr-item', chip=f'ZÁCHRANNÁ VĚTA {i} / 5', t=cz, uk=uk)
    add(sl, cz.replace('…', '.'), g='g09', pad=0.5)
    add(dict(sl, chip=f'ZÁCHRANNÁ VĚTA {i} / 5 · OPAKUJTE NAHLAS 🗣'), None, g='g09', dur=3.0)
add(dict(kind='pr-txt', chip='TRIK · ŘEKNĚTE TO JINAK', t='Nevíte „lékárna“? → „Obchod, kde se kupují léky.“'),
    'A když nevíte slovo, řekněte to jinak. Nevíte slovo lékárna? Řekněte: obchod, kde se kupují léky. Zkoušející vám rozumí a body dostanete.', g='g09')

# 6 · Бали
put('Krok 6 – Kolik bodů potřebujete')
add(dict(kind='sb-stats', t='Krok 6: Kolik bodů potřebujete', stats=[('42 / 70', 'písemná část'), ('24 / 40', 'ústní část')],
         uk='Потрібно мінімум 42 із 70 за письмову і 24 із 40 за усну частину. Скласти треба обидві.'),
    'Krok šestý: body. Z písemné části potřebujete aspoň čtyřicet dva bodů ze sedmdesáti. Z ústní části aspoň dvacet čtyři ze čtyřiceti. Musíte splnit obě části. Když jednu nesplníte, druhá vás nezachrání. Výsledky lidé dostávají obvykle do dvou týdnů.', g='g10')

# 5 помилок
put('5 chyb, které stojí body')
add(dict(kind='sb-list', t='5 chyb, které stojí body', fs=68, items=['❌ Mlčet', '❌ Odpovídat jedním slovem', '❌ Nečíst zadání do konce', '❌ Nechat prázdné místo', '❌ Psát dlouho nanečisto'],
         uk='Мовчати · відповідати одним словом · не дочитати завдання · залишити порожнє місце · довго писати чернетку'),
    'Pět chyb, které lidé u zkoušky dělají nejčastěji. Jedna: mlčí. Dvě: odpovídají jedním slovem místo celé věty. Tři: nečtou zadání do konce, a pak píšou o něčem jiném. Čtyři: nechají prázdné místo. I když nevíte, vždycky něco zaškrtněte nebo napište. A pět: píšou dlouho nanečisto, a pak nestihnou e-mail.', g='g11', pad=1.0)

# Підсумок
put('Shrnutí')
add(dict(kind='sb-list', t='Kontrolní seznam', fs=60, items=['✅ Pas · 2 propisky · voda · mobil vypnutý', '✅ Zadání čtěte dvakrát', '✅ Poslech uslyšíte dvakrát', '✅ Psaní rovnou načisto', '✅ Mluvte, i když zkoušející mlčí', '✅ Nevíte slovo? Řekněte to jinak'],
         uk='Паспорт, 2 ручки, вода, телефон вимкнено · читати завдання двічі · аудіо звучить двічі · писати одразу начисто · говорити, навіть коли екзаменатор мовчить'),
    'Shrnutí. Pas, dvě propisky, voda a vypnutý mobil. Zadání čtěte dvakrát. Poslech uslyšíte dvakrát. Psaní pište rovnou načisto. U ústní části mluvte, i když zkoušející mlčí. A když nevíte slovo, řekněte to jinak.', g='g02', pad=1.2)
add(dict(kind='sb-outro', t='Reálná zkouška 2026 · 25 dílů', next='▶ Další díl: Příběhy, které u zkoušky opravdu padly'),
    'V dalších dílech projdeme všechna skutečná témata: příběhy, karty, otázky, e-maily i formuláře. Další díl: příběhy, které u zkoušky opravdu padly. Upozorňujeme: negarantujeme, že dostanete přesně tyto úlohy. Ale pravidelný trénink vám pomůže u každého zadání. Trénovat můžete zdarma na webu Zkouška A2 nanečisto, odkaz je v popisu. Hodně štěstí!', g='g12', pad=2.5)

d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=1, segs=P.segs, chapters=chapters, duration=round(sum(s['dur'] for s in P.segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
n, chs = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'))
print(ID, round(p['duration'] / 60, 1), 'min'); print(chapters); print('missing', n, chs)
