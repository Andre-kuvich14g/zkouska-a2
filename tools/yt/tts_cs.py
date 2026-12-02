"""Текст для озвучки чеською: числа, ціни, дати, час — словами (1.12.2026).

Навіщо: ElevenLabs читає «18 000 Kč», «1. září», «14:20», «3. B» з паузами, інколи з неправильним відмінком
або «по-словацьки». Субтитри й слайди лишаються з цифрами — словами переписується ТІЛЬКИ текст для голосу.

    from tts_cs import say_cs, digits_left
    say_cs('Můžeme platit maximálně 18 000 Kč měsíčně.')  -> '... osmnáct tisíc korun měsíčně.'
    digits_left(text) -> список цифр, що лишилися (перевірка перед озвучкою)
"""
import re

U = ['nula', 'jedna', 'dva', 'tři', 'čtyři', 'pět', 'šest', 'sedm', 'osm', 'devět', 'deset', 'jedenáct', 'dvanáct',
     'třináct', 'čtrnáct', 'patnáct', 'šestnáct', 'sedmnáct', 'osmnáct', 'devatenáct']
T = {2: 'dvacet', 3: 'třicet', 4: 'čtyřicet', 5: 'padesát', 6: 'šedesát', 7: 'sedmdesát', 8: 'osmdesát', 9: 'devadesát'}
H = {1: 'sto', 2: 'dvě stě', 3: 'tři sta', 4: 'čtyři sta', 5: 'pět set', 6: 'šest set', 7: 'sedm set', 8: 'osm set', 9: 'devět set'}
ORD_G = ['', 'prvního', 'druhého', 'třetího', 'čtvrtého', 'pátého', 'šestého', 'sedmého', 'osmého', 'devátého', 'desátého',
         'jedenáctého', 'dvanáctého', 'třináctého', 'čtrnáctého', 'patnáctého', 'šestnáctého', 'sedmnáctého', 'osmnáctého',
         'devatenáctého', 'dvacátého']
ORD_N = ['', 'první', 'druhá', 'třetí', 'čtvrtá', 'pátá', 'šestá', 'sedmá', 'osmá', 'devátá', 'desátá']  # «3. třída», «v 5. patře» — окремо
MONTHS = 'ledna února března dubna května června července srpna září října listopadu prosince'.split()


def num(n, fem=False):
    """Кількісний числівник (називний відмінок). fem=True: 1 → jedna, 2 → dvě (koruny, hodiny)."""
    n = int(n)
    if n < 0: return 'mínus ' + num(-n, fem)
    if n < 20:
        if fem and n == 2: return 'dvě'
        if not fem and n == 1: return 'jeden'
        return U[n]
    if n < 100:
        t, u = divmod(n, 10)
        return T[t] + (' ' + num(u, fem) if u else '')
    if n < 1000:
        h, r = divmod(n, 100)
        return H[h] + (' ' + num(r, fem) if r else '')
    if n < 1_000_000:
        th, r = divmod(n, 1000)
        if th == 1: a = 'tisíc'
        elif th < 5: a = num(th, fem=True if th == 2 else False) + ' tisíce'
        else: a = num(th) + ' tisíc'
        a = a.replace('jeden tisíce', 'tisíc')
        return a + (' ' + num(r, fem) if r else '')
    m, r = divmod(n, 1_000_000)
    return (num(m) + (' milion' if m == 1 else ' miliony' if m < 5 else ' milionů')) + (' ' + num(r, fem) if r else '')


def ord_gen(n):
    n = int(n)
    if n <= 20: return ORD_G[n]
    t, u = divmod(n, 10)
    base = {2: 'dvacátého', 3: 'třicátého'}[t]
    return base + (' ' + ORD_G[u] if u else '')


def koruny(n):
    n = int(n)
    w = 'korun' if n >= 5 or n == 0 else ('koruna' if n == 1 else 'koruny')
    return num(n, fem=True) + ' ' + w


UG = ['', 'jednoho', 'dvou', 'tří', 'čtyř', 'pěti', 'šesti', 'sedmi', 'osmi', 'devíti', 'deseti', 'jedenácti', 'dvanácti',
      'třinácti', 'čtrnácti', 'patnácti', 'šestnácti', 'sedmnácti', 'osmnácti', 'devatenácti']
TG = {2: 'dvaceti', 3: 'třiceti', 4: 'čtyřiceti', 5: 'padesáti', 6: 'šedesáti', 7: 'sedmdesáti', 8: 'osmdesáti', 9: 'devadesáti'}


def num_gen(n):
    n = int(n)
    if n < 20: return UG[n]
    if n < 100:
        t, u = divmod(n, 10)
        return TG[t] + (' ' + UG[u] if u else '')
    return num(n)


def say_cs(s):
    s = s.replace(' ', ' ')
    # 18 000 Kč / 650 Kč / 1 500,- Kč
    s = re.sub(r'(\d{1,3}(?: \d{3})+|\d+)(?:,-)?\s*(Kč|korun|koruny)', lambda m: koruny(m.group(1).replace(' ', '')), s)
    # дата: 1. září / 15. 3.
    s = re.sub(r'\b(\d{1,2})\.\s*(' + '|'.join(MONTHS) + r')', lambda m: ord_gen(m.group(1)) + ' ' + m.group(2), s)
    s = re.sub(r'\b(\d{1,2})\.\s?(\d{1,2})\.(?!\d)', lambda m: ord_gen(m.group(1)) + ' ' + MONTHS[int(m.group(2)) - 1], s)
    # «od pátku 20. do neděle 22. září» — порядковий у родовому
    s = re.sub(r'\b(pátku|soboty|neděle|pondělí|úterý|středy|čtvrtka|od|do)\s+(\d{1,2})\.(?!\d)', lambda m: m.group(1) + ' ' + ord_gen(m.group(2)), s)
    # час: 14:20 / 8:00 / 8.30 hodin
    s = re.sub(r'\b(\d{1,2})[:.](\d{2})\b', lambda m: num(m.group(1), fem=True) + (' ' + (num(m.group(2), fem=True) if m.group(2) != '00' else '')).rstrip(), s)
    # клас «3. B», «z 3. B»
    s = re.sub(r'\b(\d)\.\s?([A-D])\b', lambda m: {'1': 'první', '2': 'druhé', '3': 'třetí', '4': 'čtvrté', '5': 'páté'}.get(m.group(1), m.group(1)) + ' ' + {'A': 'á', 'B': 'bé', 'C': 'cé', 'D': 'dé'}[m.group(2)], s)
    # квартира 2+1
    s = re.sub(r'\b(\d)\s?\+\s?(\d|kk)\b', lambda m: num(m.group(1)) + ' plus ' + ('ká ká' if m.group(2) == 'kk' else num(m.group(2), fem=True)), s)
    # телефон 777 123 456 — по групах
    s = re.sub(r'\b(\d{3}) (\d{3}) (\d{3})\b', lambda m: ', '.join(num(g) for g in m.groups()), s)
    # родовий після прийменників: do 5 kilogramů → do pěti kilogramů
    s = re.sub(r'\b(do|od|z|ze|kolem|okolo|asi|u|bez|během|místo|kromě)\s+(\d{1,2})\b(?![.:])', lambda m: m.group(1) + ' ' + num_gen(m.group(2)), s)
    # решта чисел (з пробілом-розділювачем тисяч)
    s = re.sub(r'\b\d{1,3}(?: \d{3})+\b|\b\d+\b', lambda m: num(m.group(0).replace(' ', '')), s)
    return re.sub(r'\s+', ' ', s).strip()


def digits_left(s):
    return re.findall(r'\d+', s)


if __name__ == '__main__':
    for t in ['Můžeme platit maximálně 18 000 Kč měsíčně.', 'Stěhovat se chceme od 1. září.', 'Balík do 5 kilogramů stojí 650 Kč.',
              'Potřebuju byt 2+1.', 'Vlak jede ve 14:20.', 'mluvit o mém synovi z 3. B.', 'Zavolejte na 777 123 456.', 'Stojí 159 Kč, záruka 2 roky.',
              'Tento notebook stojí 15 990 Kč.', 'Je to 21. března.', 'Přijdu v 8:00.']:
        print(t, '→', say_cs(t))
