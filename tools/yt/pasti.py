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
    t = sum(s['dur'] for s in P.segs); ch.append([t, 'Opakování všech slov'])
    items = [[w[0], w[7]] for w in W]
    P.add(dict(base, kind='pt-recap', items=items, hi=-1), 'A teď rychlé opakování. Poslouchejte a opakujte.', pad=0.6)
    for j, w in enumerate(W):
        P.add(dict(base, kind='pt-recap', items=items, hi=j), f"{w[0].capitalize()} {'znamenají' if w[0] == 'jahody' else 'znamená'} {D['syn'][j]}.", pad=1.4)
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
