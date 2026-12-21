"""Рубрика «Pasti češtiny pro Ukrajince» (понеділок, з 7.12.2026). python3 tools/yt/pasti.py N -> $YT_OUT/pt0N/plan.json
Формат: слово → пауза «вгадайте» → ❌ хибне значення / ✅ справжнє → приклад (екзаменаторка) → «повторіть уголос» → повторення всіх слів."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F

# слово, звучить як (UA), ❌ (UA), ✅ (UA), чеське пояснення (голос), приклад CZ, приклад UA, коротко для повторення
PARTS = {1: dict(
    title='15 slov, která Ukrajinci chápou špatně',
    next='Příští pondělí: Pomalá čeština – poslouchejte a rozumějte',
    syn=['opatrně', 'nový, dnešní', 'skvělý', 'smrad', 'krásně cítit', 'chtít najít', 'jablka a hrušky', 'místnost pod domem', 'inteligentní', 'problém', 'červené sladké plody', 'místnost v bytě', 'prodejna', 'všechno, co žijeme', 'sportovní utkání'],
    words=[
        ('pozor', 'позор', 'позор = ганьба', 'pozor = увага, обережно!', 'Pozor není ostuda. Pozor znamená: buďte opatrní.', 'Pozor, schod!', 'Обережно, сходинка!', 'обережно'),
        ('čerstvý', 'черствий', 'черствий хліб', 'čerstvý = свіжий', 'Čerstvý není tvrdý a starý. Čerstvý znamená nový, dnešní.', 'Ten chleba je čerstvý, je z dnešního rána.', 'Цей хліб свіжий, сьогоднішній.', 'свіжий'),
        ('úžasný', 'ужасний', 'жахливий', 'úžasný = чудовий, дивовижний', 'Úžasný není hrozný. Úžasný znamená skvělý a krásný.', 'Byl to úžasný film!', 'Це був чудовий фільм!', 'чудовий'),
        ('zápach', 'запах', 'запах (будь-який)', 'zápach = сморід', 'Zápach není příjemná vůně. Zápach znamená, že něco smrdí.', 'V lednici je nějaký zápach.', 'У холодильнику щось смердить.', 'сморід'),
        ('vonět', 'воняти', 'воняти, смердіти', 'vonět = приємно пахнути', 'Vonět neznamená smrdět. Vonět znamená krásně cítit.', 'Ta káva krásně voní.', 'Ця кава чудово пахне.', 'пахнути'),
        ('hledat', 'глядіти', 'дивитися', 'hledat = шукати', 'Hledat neznamená dívat se. Hledat znamená chtít něco najít.', 'Hledám práci v Praze.', 'Я шукаю роботу в Празі.', 'шукати'),
        ('ovoce', 'овочі', 'овочі', 'ovoce = фрукти', 'Ovoce není zelenina. Ovoce jsou jablka, hrušky nebo banány.', 'Ovoce kupuju na trhu.', 'Фрукти я купую на ринку.', 'фрукти'),
        ('sklep', 'склеп', 'склеп, гробниця', 'sklep = підвал, льох', 'Sklep není hrob. Sklep je místnost pod domem.', 'Brambory máme ve sklepě.', 'Картоплю тримаємо в підвалі.', 'підвал'),
        ('chytrý', 'хитрий', 'хитрий', 'chytrý = розумний', 'Chytrý neznamená, že někdo podvádí. Chytrý znamená inteligentní.', 'Váš syn je velmi chytrý.', 'Ваш син дуже розумний.', 'розумний'),
        ('starost', 'старість', 'старість', 'starost = турбота, клопіт', 'Starost není stáří. Starost je problém, na který pořád myslíte.', 'Nemějte starost, všechno bude dobré.', 'Не хвилюйтеся, усе буде добре.', 'турбота'),
        ('jahody', 'ягоди', 'будь-які ягоди', 'jahody = полуниця', 'Jahody nejsou jakékoli bobule. Jahody jsou jen ty červené a sladké.', 'V červnu jíme jahody se šlehačkou.', 'У червні їмо полуницю з вершками.', 'полуниця'),
        ('pokoj', 'покій', 'покій, спокій', 'pokoj = кімната', 'Pokoj znamená hlavně místnost v bytě, třeba obývací pokoj.', 'Máme byt se třemi pokoji.', 'У нас квартира з трьома кімнатами.', 'кімната'),
        ('obchod', 'обхід', 'обхід', 'obchod = магазин', 'Obchod není cesta kolem. Obchod je místo, kde nakupujete.', 'Jdu do obchodu pro mléko.', 'Іду в магазин по молоко.', 'магазин'),
        ('život', 'живіт', 'живіт', 'život = життя', 'Život není břicho. Život je všechno, co žijeme.', 'Život v Česku se mi líbí.', 'Життя в Чехії мені подобається.', 'життя'),
        ('zápas', 'запас', 'запас', 'zápas = матч, змагання', 'Zápas není rezerva. Zápas je sportovní utkání.', 'Večer se díváme na fotbalový zápas.', 'Увечері дивимося футбольний матч.', 'матч'),
    ]),
    2: dict(
    title='Dalších 15 slov, která Ukrajinci chápou špatně',
    next='Příští pondělí: Pomalá čeština 2 – poslouchejte a rozumějte',
    syn=['místo, kde bydlíte', 'účet v bance nebo papír s cenou', 'říct, že se to nesmí', 'místnost, kde se pracuje', 'volno od práce', 'věci, které prodává obchod', 'věci k jídlu, které kupujeme', 'lékař v noci a o víkendu', 'pátý měsíc v roce', 'opak pomalý', 'velký cit mezi lidmi', 'kus papíru nebo část stromu', 'nepamatovat si', 'člověk, který všechno umí', 'malovaný obrázek'],
    words=[
        ('byt', 'бити / бути', 'бути (дієслово)', 'byt = квартира', 'Byt není sloveso být. Byt je místo, kde bydlíte.', 'Hledám byt v Mělníku.', 'Я шукаю квартиру в Мельнику.', 'квартира'),
        ('účet', 'учот', 'облік', 'účet = рахунок (у банку, у ресторані)', 'Účet je účet v bance nebo papír, kde je cena jídla.', 'Pane vrchní, přineste mi prosím účet.', 'Пане офіціанте, принесіть, будь ласка, рахунок.', 'рахунок'),
        ('zakázat', 'заказати', 'замовити', 'zakázat = заборонити', 'Zakázat neznamená objednat. Zakázat znamená říct, že se to nesmí.', 'Kouření je tady zakázané.', 'Палити тут заборонено.', 'заборонити'),
        ('kancelář', 'канцелярія', 'канцтовари', 'kancelář = офіс', 'Kancelář je místnost, kde lidé pracují u počítače.', 'Můj kamarád pracuje v kanceláři.', 'Мій друг працює в офісі.', 'офіс'),
        ('dovolená', 'довольна', 'задоволена', 'dovolená = відпустка', 'Dovolená není spokojená. Dovolená je volno od práce.', 'V létě jedeme na dovolenou k moři.', 'Влітку їдемо у відпустку на море.', 'відпустка'),
        ('zboží', 'збіжжя', 'зерно', 'zboží = товар', 'Zboží není obilí. Zboží jsou věci, které prodává obchod.', 'Zboží můžete vrátit do čtrnácti dnů.', 'Товар можна повернути протягом 14 днів.', 'товар'),
        ('potraviny', 'потрава', 'страва', 'potraviny = продукти харчування', 'Potraviny nejsou jedno jídlo. Potraviny jsou chleba, mléko, maso a další věci k jídlu.', 'Potraviny kupuju v supermarketu.', 'Продукти я купую в супермаркеті.', 'продукти'),
        ('pohotovost', 'готовність', 'готовність', 'pohotovost = невідкладна допомога', 'Pohotovost je lékař, který pracuje v noci a o víkendu.', 'V noci jsme jeli se synem na pohotovost.', 'Уночі ми з сином поїхали в невідкладну.', 'невідкладна'),
        ('květen', 'квітень', 'квітень (April)', 'květen = травень', 'Květen není duben. Květen je pátý měsíc v roce.', 'Zkoušku mám v květnu.', 'Іспит у мене в травні.', 'травень'),
        ('rychlý', 'рихлий', 'пухкий', 'rychlý = швидкий', 'Rychlý neznamená měkký. Rychlý je opak pomalý.', 'Do Prahy jedu rychlým vlakem.', 'До Праги їду швидким поїздом.', 'швидкий'),
        ('láska', 'ласка', 'ласка, ніжність', 'láska = кохання, любов', 'Láska je velký cit mezi lidmi.', 'Moje největší láska je moje rodina.', 'Моя найбільша любов — моя родина.', 'кохання'),
        ('list', 'лист', 'лист (пошта)', 'list = аркуш, листок', 'List není dopis. List je kus papíru nebo zelený list na stromě.', 'Dejte mi prosím list papíru.', 'Дайте, будь ласка, аркуш паперу.', 'аркуш'),
        ('zapomenout', 'запам’ятати', 'запам’ятати', 'zapomenout = забути', 'Zapomenout je opak pamatovat si.', 'Zapomněl jsem klíče doma.', 'Я забув ключі вдома.', 'забути'),
        ('šikovný', 'шикарний', 'шикарний', 'šikovný = вправний, умілий', 'Šikovný neznamená drahý a luxusní. Šikovný člověk umí dobře pracovat rukama.', 'Můj soused je šikovný, opraví všechno.', 'Мій сусід вправний, полагодить усе.', 'вправний'),
        ('obraz', 'образ', 'образ, ікона', 'obraz = картина', 'Obraz je hlavně malovaný obrázek na zdi.', 'Na zdi v obýváku visí velký obraz.', 'На стіні у вітальні висить велика картина.', 'картина'),
    ])}


def build(n):
    D = PARTS[n]; W = D['words']; tot = len(W)
    P = gen.Plan(f'x{n:02d}'); P.id = f'pt{n:02d}'; P.side = None
    base = dict(pt=1, n=n, tot=tot)
    ch = [[0, 'Úvod']]
    P.add(dict(base, kind='pt-intro', title=D['title'], sub='Znějí jako ukrajinská slova, ale znamenají něco jiného',
               words=[w[0] for w in W], uk='Чеські слова, які звучать як українські, але означають зовсім інше. Спершу вгадайте — потім правильна відповідь і речення з життя.'),
          f'Pasti češtiny pro Ukrajince. {gen.cznum(tot).capitalize()} českých slov, která znějí jako ukrajinská, ale znamenají něco úplně jiného. U každého slova se zastavíme: zkuste hádat, co znamená. Pak uslyšíte správný význam a větu ze života. Kolik jich uhodnete?', pad=1.0)
    for i, (w, ua, bad, good, expl, ex, exu, short) in enumerate(W, 1):
        t = sum(s['dur'] for s in P.segs); ch.append([t, f'{i}. {w}'])
        b = dict(base, i=i, w=w, ua=ua, bad=bad, good=good, ex=ex, exu=exu)
        P.add(dict(b, kind='pt-q'), f'Slovo číslo {gen.cznum(i)}: {w}.', pad=0.4)
        P.wait(dict(b, kind='pt-q'), 4, 'Co to znamená?')
        P.add(dict(b, kind='pt-a'), expl, pad=0.5)
        P.add(dict(b, kind='pt-ex'), ex, v=EL_F, pad=0.5)
        P.wait(dict(b, kind='pt-ex'), 3, 'Zopakujte nahlas')
        if i == 3 and n >= 2:
            P.add(dict(base, kind='sb-cta', t='Každé pondělí nové pasti češtiny', uk='Підпишіться на канал 🔔 — щодня нове відео до іспиту A2, щопонеділка нові «пастки»', sub='Odebírejte kanál – každý den nové video ke zkoušce'),
                  'Než budeme pokračovat: jestli vám tato slova pomáhají, odebírejte kanál. Každý den tu je nové video ke zkoušce a každé pondělí nové pasti češtiny.', pad=0.8)
    t = sum(s['dur'] for s in P.segs); ch.append([t, 'Opakování všech slov'])
    items = [[w[0], w[7]] for w in W]
    P.add(dict(base, kind='pt-recap', items=items, hi=-1), 'A teď rychlé opakování. Poslouchejte a opakujte.', pad=0.6)
    for j, w in enumerate(W):
        P.add(dict(base, kind='pt-recap', items=items, hi=j), f"{w[0].capitalize()} {'znamenají' if w[0] in ('jahody', 'potraviny') else 'znamená'} {D['syn'][j]}.", pad=1.4)
    t = sum(s['dur'] for s in P.segs); ch.append([t, 'Kolik jste uhodli?'])
    P.add(dict(base, kind='pt-score'), 'Kolik slov jste uhodli z patnácti? Napište číslo do komentáře. A napište, jaké české slovo vás někdy překvapilo.', pad=1.2)
    P.add(dict(base, kind='pt-outro', next=D['next']), 'Celou cvičnou zkoušku A2 k trvalému pobytu najdete zdarma na webu Zkouška A2 nanečisto, odkaz je v popisu videa. Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu. A odebírejte kanál!', pad=2.0)
    p = P.dump(dict(chapters=ch, name=D['title']))
    return p


if __name__ == '__main__':
    n = int(sys.argv[1]); p = build(n)
    k, c = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_pt{n:02d}.json'))
    print(p['id'], len(p['segs']), 'segs', p['duration'], 's'); print('відсутні голоси:', k, 'фраз,', c, 'символів')
    for t, nm in p['chapters']: print(f'{int(t // 60)}:{int(t % 60):02d} {nm}')
