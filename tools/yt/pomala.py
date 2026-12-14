"""Рубрика «Pomalá čeština» (понеділок, по черзі з «Pasti», з 14.12.2026). python3 tools/yt/pomala.py N -> $YT_OUT/pc0N/plan.json
Формат: діалог з життя 3 проходи — 🐢 повільно (0,75×) → крок за кроком (повільно → нормально → повторіть) → 5 фраз → 3 питання → 🐇 нормальна швидкість."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, voice
from voice import EL_M, EL_F
SLOW = 0.75

# (хто: 'f' лікарка / 'm' пацієнт, CZ, UA)
PARTS = {1: dict(
    title='U lékaře', ic='🩺', place='V ordinaci praktického lékaře',
    next='Příští pondělí: Pasti češtiny pro Ukrajince 2',
    lines=[
        ('f', 'Dobrý den. Posaďte se, prosím. Co vás trápí?', 'Добрий день. Сідайте, будь ласка. Що вас турбує?'),
        ('m', 'Dobrý den. Od včerejška mě bolí v krku a mám teplotu.', 'Добрий день. З учорашнього дня в мене болить горло і температура.'),
        ('f', 'Jak vysokou teplotu máte?', 'Яка у вас температура?'),
        ('m', 'Ráno jsem měl třicet osm a půl.', 'Зранку було тридцять вісім з половиною.'),
        ('f', 'Kašlete?', 'Ви кашляєте?'),
        ('m', 'Ano, hlavně v noci. Špatně spím.', 'Так, особливо вночі. Погано сплю.'),
        ('f', 'Otevřete pusu, prosím. Krk je hodně červený.', 'Відкрийте рот, будь ласка. Горло дуже червоне.'),
        ('m', 'Je to něco vážného?', 'Це щось серйозне?'),
        ('f', 'Ne, je to angína. Napíšu vám antibiotika.', 'Ні, це ангіна. Я випишу вам антибіотики.'),
        ('m', 'Kolikrát denně je mám brát?', 'Скільки разів на день їх приймати?'),
        ('f', 'Dvakrát denně po jídle, sedm dní. A hodně pijte.', 'Двічі на день після їжі, сім днів. І багато пийте.'),
        ('m', 'Můžu zítra jít do práce?', 'Можна мені завтра йти на роботу?'),
        ('f', 'Ne. Dám vám neschopenku na pět dní.', 'Ні. Я дам вам лікарняний на п’ять днів.'),
        ('m', 'Děkuju. Na shledanou.', 'Дякую. До побачення.'),
        ('f', 'Na shledanou a brzy se uzdravte.', 'До побачення, швидко одужуйте.'),
    ],
    phr=[('Co vás trápí?', 'Що вас турбує? — лікар питає про проблему'),
         ('Bolí mě v krku.', 'У мене болить горло.'),
         ('Mám teplotu.', 'У мене температура.'),
         ('Kolikrát denně?', 'Скільки разів на день?'),
         ('neschopenka', 'лікарняний (для роботодавця)')],
    quiz=[('Co pacienta bolí?', ['hlava', 'v krku', 'záda'], 1, 'Pacienta bolí v krku.'),
          ('Jak dlouho má brát antibiotika?', ['tři dny', 'pět dní', 'sedm dní'], 2, 'Antibiotika má brát sedm dní.'),
          ('Na kolik dní dostane neschopenku?', ['na pět dní', 'na týden', 'na dva dny'], 0, 'Neschopenku dostane na pět dní.')],
)}


def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip() or 0)


def slow(seg):  # 🐢 0,75× — ffmpeg atempo (výška hlasu stejná), žádná nová syntéza
    a = seg.get('audio')
    if not a or not os.path.exists(a): return seg
    out = a[:-4] + f'.slow{int(SLOW*100)}.mp3'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', a, '-filter:a', f'atempo={SLOW}', out], check=True)
    d = dur(out); pad = seg['dur'] - seg['adur']
    seg.update(audio=out, adur=d, dur=gen.fr(d + pad)); return seg


def build(n):
    D = PARTS[n]; L = D['lines']; tot = len(L)
    P = gen.Plan(f'y{n:02d}'); P.id = f'pc{n:02d}'; P.side = None
    base = dict(pc=1, n=n, title=D['title'], ic=D['ic'], tot=tot)
    ch = []
    def mark(name): ch.append([round(sum(s['dur'] for s in P.segs), 2), name])
    def line(i, mode, pad=0.6, sl=False, extra=None):
        who, cz, ua = L[i]
        P.add(dict(base, kind='pc-line', i=i + 1, who=who, cz=cz, ua=ua, mode=mode, prev=L[i - 1][1] if i else '', **(extra or {})), cz, v=EL_F if who == 'f' else EL_M, pad=pad)
        if sl: slow(P.segs[-1])

    mark('Úvod')
    P.add(dict(base, kind='pc-intro', place=D['place'], uk='Повільна чеська: діалог із життя. Спершу повільно, потім крок за кроком, у кінці — нормальна швидкість. Повторюйте вголос!'),
          f'Pomalá čeština. Díl {gen.cznum(n)}: {D["title"]}. Uslyšíte krátký rozhovor ze života. Nejdřív pomalu, potom krok za krokem a nakonec normální rychlostí. Poslouchejte a opakujte nahlas.', pad=1.0)
    mark('🐢 Poslouchejte pomalu')
    P.add(dict(base, kind='pc-pass', mode='slow', t='Poslouchejte pomalu', uk='Слухайте повільно. Переклад — під кожним реченням.'), 'Nejdřív celý rozhovor pomalu.', pad=0.6)
    for i in range(tot): line(i, 'slow', pad=0.5, sl=True)
    mark('Krok za krokem – opakujte')
    P.add(dict(base, kind='pc-pass', mode='step', t='Krok za krokem', uk='Кожне речення: повільно → нормально → повторіть уголос.'), 'Teď krok za krokem. Každá věta pomalu, potom normálně. Potom ji zopakujte nahlas.', pad=0.6)
    for i in range(tot):
        line(i, 'slow', pad=0.4, sl=True); line(i, 'norm', pad=0.3)
        P.wait(dict(base, kind='pc-line', i=i + 1, who=L[i][0], cz=L[i][1], ua=L[i][2], mode='rep', prev=''), 3, 'Zopakujte nahlas')
    mark('5 frází pro život')
    for j, (cz, ua) in enumerate(D['phr'], 1):
        P.add(dict(base, kind='pc-phr', j=j, cz=cz, ua=ua, items=D['phr']), cz, pad=0.4); slow(P.segs[-1])
        P.add(dict(base, kind='pc-phr', j=j, cz=cz, ua=ua, items=D['phr']), cz, pad=0.4)
        P.wait(dict(base, kind='pc-phr', j=j, cz=cz, ua=ua, items=D['phr']), 3, 'Zopakujte')
    mark('3 otázky – rozuměli jste?')
    for q, (qq, opts, ok, ans) in enumerate(D['quiz'], 1):
        b = dict(base, kind='pc-q', q=q, qq=qq, opts=opts, ok=-1)
        P.add(b, qq, v=EL_F, pad=0.4)
        P.wait(b, 4, 'Odpovězte')
        P.add(dict(b, ok=ok), ans, pad=0.8)
    mark('🐇 Normální rychlostí')
    P.add(dict(base, kind='pc-pass', mode='norm', t='Normální rychlostí', uk='Тепер нормальна швидкість. Розумієте все?'), 'A teď celý rozhovor normální rychlostí. Rozumíte všemu?', pad=0.6)
    for i in range(tot): line(i, 'norm', pad=0.4)
    mark('Co dál')
    P.add(dict(base, kind='pc-score'), 'Rozuměli jste všemu? Napište do komentáře, kolik procent jste rozuměli. A napište, jaký rozhovor chcete příště.', pad=1.2)
    P.add(dict(base, kind='pt-outro', next=D['next']), 'Celou cvičnou zkoušku A2 k trvalému pobytu najdete zdarma na webu Zkouška A2 nanečisto, odkaz je v popisu videa. Audiokurz Zkouška A2 do sluchátek si můžete koupit, odkaz je v popisu. A odebírejte kanál!', pad=2.0)
    p = P.dump(dict(chapters=ch, name=D['title']))
    print(p['id'], round(p['duration'] / 60, 1), 'min'); print(ch)
    return p


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1; build(n)
    k, c = voice.save_missing(os.path.join(gen.ROOT, 'tools', 'el', f'miss_pc{n:02d}.json')); print('відсутні голоси:', k, 'фраз,', c, 'символів')
