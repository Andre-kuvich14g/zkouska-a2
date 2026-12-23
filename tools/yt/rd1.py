"""Reálná zkouška v3 · díl 4 (D1) «Otázky, které padly: Zdraví + Jídlo» — Mluvení 1.
python3 tools/yt/rd1.py -> $YT_OUT/rd01/plan.json (+ tools/el/miss_rd01.json)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
OUT = gen.OUT; ID = 'rd01'; SCN = os.path.join(HERE, 'scenes')
PROD = '🔥 Reálná zkouška 2026 · <b>díl 4</b> · Zdraví a jídlo'
P = gen.Plan('g04'); P.id = ID; P.side = None
chapters = []
def sc(k): return os.path.join(SCN, k + '.png')
def add(slide, text=None, side='', v=EL_M, pad=0.9, dur=None):
    P.add(dict(slide, prod=PROD), text, v=v, pad=pad, dur=dur, side=side)
def put(name): chapters.append((round(sum(s['dur'] for s in P.segs), 2), name))

Z = [  # (otázka, kolikrát padla, odpověď — muž)
 ('Jak často chodíte k lékaři?', 3, 'K lékaři chodím jen jednou za rok na preventivní prohlídku. Když jsem nemocný, jdu samozřejmě dřív.'),
 ('Kdy jste byl naposledy u zubaře?', 3, 'U zubaře jsem byl naposledy v říjnu na kontrole. Všechno bylo v pořádku.'),
 ('Co budete dělat, když vás bolí záda?', 3, 'Když mě bolí záda, budu odpočívat a vezmu si prášek. Když to nepřejde, půjdu k lékaři.'),
 ('Kde kupujete léky?', 2, 'Léky kupuju v lékárně blízko domu. Vitamíny si někdy koupím i v supermarketu.'),
 ('Kdy jste byl naposledy u lékaře?', 1, 'U lékaře jsem byl naposledy v létě, protože jsem měl chřipku. Dostal jsem léky a za týden mi bylo lépe.'),
 ('Víte, jak se jmenuje vaše zdravotní pojišťovna?', 1, 'Ano, moje zdravotní pojišťovna je VZP. Kartičku pojišťovny mám vždycky v peněžence.'),
 ('Co uděláte, když vás bolí zub?', 1, 'Když mě bolí zub, zavolám zubaři a objednám se. Do té doby si vezmu prášek proti bolesti.'),
 ('Proč lidé chodí na pohotovost?', 1, 'Lidé chodí na pohotovost, když mají vážný problém v noci nebo o víkendu. Třeba když mají vysokou horečku nebo úraz.'),
]
J = [
 ('Jak často chodíte do restaurace?', 3, 'Do restaurace chodím asi jednou za měsíc s rodinou. Většinou vaříme doma, protože je to levnější.'),
 ('Jaké je vaše oblíbené české jídlo?', 2, 'Moje oblíbené české jídlo je svíčková s knedlíkem. Nejvíc mi chutná v restauraci u nás ve městě.'),
 ('Co jste dnes snídal?', 2, 'Dnes jsem snídal chleba s máslem a sýrem a k tomu kávu. O víkendu snídám déle, třeba vajíčka.'),
 ('Co budete dnes večeřet?', 2, 'Dnes budu večeřet těstoviny s kuřetem. Uvaříme je doma, až přijdu z práce.'),
 ('Co si obvykle objednáváte v restauraci?', 1, 'Obvykle si objednávám polévku a řízek s bramborem. K pití si dám limonádu nebo pivo.'),
 ('Jaké je vaše oblíbené jídlo a proč?', 1, 'Moje oblíbené jídlo je pizza, protože je rychlá a chutná. Nejradši mám pizzu se šunkou a sýrem.'),
 ('Kde budete večeřet?', 1, 'Dnes budu večeřet doma s rodinou. V sobotu možná půjdeme do restaurace.'),
]
TOT = len(Z) + len(J)
UKQ = {'Jak často chodíte k lékaři?': 'Як часто ви ходите до лікаря?'}

put('Úvod')
add(dict(kind='sb-sec', ic='🩺', t='Otázky, které padly: Zdraví a jídlo', uk=f'Mluvení 1: {TOT} реальних питань з іспиту про здоров’я та їжу — з відповідями.'),
    f'Mluvení, úloha jedna. Zkoušející se vás ptá na krátké otázky o vašem životě. Dnes máte {TOT} otázek o zdraví a jídle, které lidé u zkoušky opravdu dostali. U každé uvidíte, kolikrát padla. Poslouchejte otázku, odpovězte nahlas a pak si poslechněte vzor.', side=sc('d1z'), pad=1.0)
add(dict(kind='sb-list', t='Pozor na čas v otázce', fs=56, items=['⏪ Kdy jste <b>byl</b>…? → <b>Byl jsem</b>…', '⏺ Jak často <b>chodíte</b>…? → <b>Chodím</b>…', '⏩ Co <b>budete</b> dělat…? → <b>Budu</b>…', '➕ Odpověď = věta z otázky + 1 detail'],
         uk='Слухайте час у питанні: минулий → минулий, теперішній → теперішній, майбутній → майбутній. Відповідь = речення з питання + 1 деталь.'),
    'Jeden trik, který vám ušetří body. Poslouchejte čas v otázce. Kdy jste byl? Odpovězte v minulém čase: byl jsem. Jak často chodíte? V přítomném čase: chodím. Co budete dělat? V budoucím čase: budu. A ke každé odpovědi přidejte jeden detail.', side=sc('d1z'))

k = 0
for blk, items, scn in (('Zdraví', Z, 'd1z'), ('Jídlo', J, 'd1j')):
    put(f'{blk} – {len(items)} otázek')
    add(dict(kind='pr-item', chip=f'TÉMA · {len(items)} OTÁZEK', t=blk, uk='Здоров’я' if blk == 'Zdraví' else 'Їжа'), f'Téma: {blk}.', side=sc(scn), pad=0.5)
    for q, fr, a in items:
        k += 1
        base = dict(kind='m-q', k=k, tot=TOT, fr=fr, q=q, cz=blk)
        add(base, q, v=EL_F, pad=0.4, side=sc(scn))
        P.wait(dict(base, kind='m', prod=PROD), 5, 'Teď vy! Odpovězte nahlas.', side=sc(scn))
        add(dict(base, kind='m-a', a=a), a, pad=0.8, side=sc(scn))
        if k == 8:
            add(dict(kind='sb-cta', t='Jakou otázku jste dostali vy?', sub='💬 Napište do komentáře · 🔔 Odebírejte kanál', uk='Яке питання отримали ви? Напишіть у коментарях і підпишіться 🔔'),
                'Než budeme pokračovat: jakou otázku jste dostali u zkoušky vy? Napište ji do komentáře. A jestli vám tahle řada pomáhá, odebírejte kanál.', side=sc('g12'))

put('Shrnutí')
add(dict(kind='sb-list', t='10 slov, která se hodí', fs=56, items=['lékař · zubař · lékárna · pojišťovna · pohotovost', 'snídaně · oběd · večeře · restaurace · oblíbené jídlo', 'jednou za rok · jednou za měsíc · naposledy'],
         uk='лікар, стоматолог, аптека, страхова, швидка/невідкладна · сніданок, обід, вечеря, ресторан, улюблена страва · раз на рік, раз на місяць, востаннє'),
    'Shrnutí. Slova, která se vám u těchto otázek budou hodit: lékař, zubař, lékárna, pojišťovna, pohotovost. Snídaně, oběd, večeře, restaurace, oblíbené jídlo. A výrazy času: jednou za rok, jednou za měsíc, naposledy.', side=sc('d1j'), pad=1.2)
add(dict(kind='sb-outro', t='Reálná zkouška 2026 · Mluvení 1', next='▶ Další díl: Karty, které padly – Mluvení 2'),
    'V příštím díle: Mluvení dva, karty, které u zkoušky opravdu padly. Negarantujeme, že dostanete přesně tyto otázky, ale pravidelný trénink vám pomůže u každého zadání. Na webu Zkouška A2 nanečisto vás web poslouchá a kontroluje odpověď. Odkaz je v popisu. Hodně štěstí!', side=sc('g12'), pad=2.5)

d = f'{OUT}/{ID}'; os.makedirs(d, exist_ok=True)
p = dict(id=ID, n=4, segs=P.segs, chapters=chapters, duration=round(sum(s['dur'] for s in P.segs), 2))
json.dump(p, open(f'{d}/plan.json', 'w'), ensure_ascii=False)
n, chs = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_{ID}.json'))
print(ID, round(p['duration'] / 60, 1), 'min'); print(chapters); print('missing', n, chs)
