# Exkluzivní zkouška A2 č. 1 — лише для покупців аудіокурсу (7.12.2026). Формат data-variants.json.
# Кандидат — Daniel (чоловічий рід), екзаменаторка — Michaela. У Poslech числа словами. Місто — Mělník.
import json, os
L = {
 "t1": {"items": [
  {"n": 1, "q": "Kdy jde muž k lékaři?", "options": {"A": "V pondělí ráno.", "B": "V úterý ráno.", "C": "V úterý odpoledne.", "D": "Ve středu odpoledne."}, "answer": "C",
   "script": "[Žena]: Ordinace doktora Malého, dobrý den.\n[Muž]: Dobrý den, potřeboval bych se objednat. Mám pořád kašel. Můžu přijít v pondělí ráno?\n[Žena]: V pondělí je pan doktor na školení. V úterý ráno je plno, ale můžete přijít v úterý odpoledne ve tři.\n[Muž]: Dobře, v úterý ve tři hodiny. Děkuju."},
  {"n": 2, "q": "Co si žena koupí?", "options": {"A": "Zimní bundu.", "B": "Boty.", "C": "Svetr.", "D": "Čepici a rukavice."}, "answer": "C",
   "script": "[Muž]: Tak co, koupíš si tu zimní bundu?\n[Žena]: Je moc drahá, stojí tři tisíce. A boty mám nové z minulého měsíce.\n[Muž]: A co čepice a rukavice?\n[Žena]: Ty mám od mámy. Koupím si jen tenhle teplý svetr, je ve slevě."},
  {"n": 3, "q": "Kolik zaplatí za lístky?", "options": {"A": "120 Kč.", "B": "180 Kč.", "C": "240 Kč.", "D": "300 Kč."}, "answer": "C",
   "script": "[Muž]: Dobrý den, dva lístky do Prahy a zpátky, prosím.\n[Žena]: Jeden lístek tam a zpátky stojí sto dvacet korun. Jedete oba dospělí?\n[Muž]: Ano, já a manželka.\n[Žena]: Tak to je dvě stě čtyřicet korun."},
  {"n": 4, "q": "Kde bude oslava?", "options": {"A": "Doma.", "B": "V restauraci.", "C": "Na zahradě u babičky.", "D": "V parku."}, "answer": "B",
   "script": "[Žena]: Kde uděláme oslavu Pavlových narozenin? Doma?\n[Muž]: Doma je málo místa, přijde dvacet lidí.\n[Žena]: A co zahrada u babičky?\n[Muž]: V prosinci je venku zima. Zamluvím stůl v restauraci U Lípy."},
  {"n": 5, "q": "Jak pojede žena do práce?", "options": {"A": "Autem.", "B": "Autobusem.", "C": "Vlakem.", "D": "Na kole."}, "answer": "C",
   "script": "[Muž]: Pojedeš zítra do práce autem?\n[Žena]: Ne, auto je v servisu. Autobus jezdí moc pomalu a na kolo je zima.\n[Muž]: Tak pojedeš vlakem?\n[Žena]: Ano, vlak jede v sedm a jsem v práci za dvacet minut."}]},
 "t2": {"items": [
  {"n": 6, "q": "Kdy bude zavřená pošta?", "options": {"A": "V pondělí.", "B": "Ve středu.", "C": "V pátek.", "D": "V sobotu."}, "answer": "B",
   "script": "[Žena]: Vážení zákazníci, ve středu desátého prosince bude naše pošta zavřená kvůli opravě. Balíky si můžete vyzvednout v pondělí, v úterý a v pátek. V sobotu máme otevřeno od osmi do dvanácti."},
  {"n": 7, "q": "Kam mají jít cestující do Prahy?", "options": {"A": "Na první nástupiště.", "B": "Na druhé nástupiště.", "C": "Na třetí nástupiště.", "D": "Před nádraží k autobusu."}, "answer": "D",
   "script": "[Muž]: Pozor, hlášení pro cestující. Vlak do Prahy dnes z prvního nástupiště nepojede. Na trati se opravuje most. Cestující do Prahy, jděte prosím před nádraží, kde čeká náhradní autobus. Vlak do Ústí jede normálně ze třetího nástupiště."},
  {"n": 8, "q": "Co je dnes zdarma?", "options": {"A": "Káva.", "B": "Dort.", "C": "Polévka.", "D": "Limonáda pro děti."}, "answer": "D",
   "script": "[Žena]: Vítejte v kavárně Slunce! Dnes slavíme pět let. Ke každé kávě dostanete kousek dortu za polovinu ceny a všechny děti dostanou limonádu zdarma. Polévka dne je česnečka."},
  {"n": 9, "q": "Co si mají návštěvníci vzít s sebou?", "options": {"A": "Pas.", "B": "Pohodlné boty.", "C": "Deštník.", "D": "Svačinu."}, "answer": "B",
   "script": "[Muž]: Milí návštěvníci, v sobotu pořádáme procházku po starém Mělníku. Sraz je v deset hodin u kostela. Procházka trvá dvě hodiny, proto si vezměte pohodlné boty. Na konci bude malé občerstvení zdarma."},
  {"n": 10, "q": "Jak dlouho trvá kurz?", "options": {"A": "Dva týdny.", "B": "Měsíc.", "C": "Tři měsíce.", "D": "Půl roku."}, "answer": "C",
   "script": "[Žena]: Jazyková škola Most nabízí nový kurz češtiny pro cizince. Kurz začíná v lednu a trvá tři měsíce. Lekce jsou každé úterý a čtvrtek večer. První lekce je zdarma. Přihlásit se můžete na našem webu."}]},
 "t3": {"q": "Proč ti lidé změnili práci?", "options": {"A": "chtěl víc peněz", "B": "práce byla daleko", "C": "měl malé děti", "D": "chtěl pracovat venku", "E": "firma skončila", "F": "chtěl se učit nové věci", "G": "neměl rád šéfa"},
  "items": [
   {"n": 11, "name": "Ivan", "answer": "B", "script": "[Muž]: Jmenuju se Ivan. Pracoval jsem ve skladu v Praze. Každý den jsem jezdil hodinu tam a hodinu zpátky. Teď pracuju v Mělníku a do práce chodím pěšky."},
   {"n": 12, "name": "Jana", "answer": "E", "script": "[Žena]: Jsem Jana. Pracovala jsem šest let v malé pekárně. Bylo to tam moc příjemné, ale letos pekárna zavřela. Tak teď prodávám v supermarketu."},
   {"n": 13, "name": "Oleh", "answer": "D", "script": "[Muž]: Já jsem Oleh. Celý den jsem seděl v kanceláři u počítače a bolela mě záda. Teď pracuju jako zahradník a jsem pořád na čerstvém vzduchu."},
   {"n": 14, "name": "Petra", "answer": "A", "script": "[Žena]: Jmenuju se Petra. Práce v obchodě mě bavila, ale plat byl malý. V nemocnici teď dostávám o pět tisíc víc."},
   {"n": 15, "name": "Tomáš", "answer": "F", "script": "[Muž]: Jsem Tomáš. Deset let jsem dělal pořád to samé. Chtěl jsem zkusit něco nového, tak jsem šel do firmy, kde opravujeme elektrická auta."}]},
 "t4": {"q": "Kam jdou ti lidé?", "options": {"A": {"label": "lékárna", "om": ["1F48A"]}, "B": {"label": "banka", "om": ["1F3E6"]}, "C": {"label": "knihovna", "om": ["1F4DA"]},
                                          "D": {"label": "kadeřnictví", "om": ["1F487"]}, "E": {"label": "nádraží", "om": ["1F689"]}, "F": {"label": "úřad", "om": ["1F3DB"]}},
  "items": [
   {"n": 16, "answer": "A", "script": "[Žena]: Kam jdeš?\n[Muž]: Syn má horečku. Jdu koupit něco na snížení teploty a sirup na kašel."},
   {"n": 17, "answer": "F", "script": "[Muž]: Kam spěcháš?\n[Žena]: Musím si prodloužit povolení k pobytu. Mám tam schůzku v devět."},
   {"n": 18, "answer": "C", "script": "[Žena]: Kam jdeš s těmi knihami?\n[Muž]: Musím je vrátit, mám je už měsíc. A půjčím si nové."},
   {"n": 19, "answer": "D", "script": "[Muž]: Kam jdeš tak hezky oblečená?\n[Žena]: Jdu se nechat ostříhat. V sobotu mám svatbu kamarádky."},
   {"n": 20, "answer": "B", "script": "[Žena]: Kam jdeš?\n[Muž]: Potřebuju si založit nový účet a dostat platební kartu."}]},
 "t5": {"intro": "Poslechněte si hlasovou zprávu od majitele bytu.",
  "script": "[Muž]: Dobrý den, pane Bondarenko, tady Jiří Novotný, majitel bytu. Volám kvůli opravě topení. Opravář nepřijde v pondělí, ale ve čtvrtek jedenáctého prosince. Přijde mezi osmou a desátou hodinou ráno. Oprava bude trvat asi dvě hodiny. Prosím, nechte mu klíč u sousedky, paní Kopecké, ve druhém patře. Kdybyste měl otázky, zavolejte mi na číslo sedm sedm sedm, sto dvacet tři, čtyři sta padesát šest. Děkuju, na shledanou.",
  "items": [
   {"n": 21, "q": "KDY přijde opravář (den)?", "prefix": "", "answers": ["ve čtvrtek", "čtvrtek 11. prosince"]},
   {"n": 22, "q": "V KOLIK hodin přijde?", "prefix": "mezi", "answers": ["8 a 10", "8:00 a 10:00"]},
   {"n": 23, "q": "JAK DLOUHO bude oprava trvat?", "prefix": "asi", "answers": ["2 hodiny"]},
   {"n": 24, "q": "KDE nechat klíč?", "prefix": "u", "answers": ["sousedky", "paní Kopecké"]},
   {"n": 25, "q": "Telefon majitele:", "prefix": "777", "answers": ["123 456"]}]}}

W = {
 "t1": {"form": "Sportovní centrum Mělník – registrace", "situation": "Chcete chodit do sportovního centra. Vyplňte registraci.",
  "questions": ["Jaký sport chcete dělat a proč?", "Kdy máte čas na cvičení?", "Máte nějaké zdravotní problémy?"],
  "models": ["Chci chodit plavat, protože mě často bolí záda a plavání je zdravé.",
             "Na cvičení mám čas v úterý a ve čtvrtek večer po práci, asi od šesti.",
             "Nemám žádné velké zdravotní problémy, jen mě někdy bolí koleno."]},
 "t2": {"situation": "Váš kolega slaví narozeniny. Chcete mu koupit dárek. Napište e-mail kolegům.", "to": "kolegove@firma-melnik.cz", "subject": "Dárek pro Martina",
  "prompts": [{"q": "PROČ PÍŠETE?", "om": ["1F382"]}, {"q": "CO KOUPÍME?", "om": ["1F381"]}, {"q": "KOLIK TO STOJÍ?", "om": ["1F4B0"]},
              {"q": "KDY MU TO DÁME?", "om": ["1F552"]}, {"q": "KDO TO KOUPÍ?", "om": ["1F6D2"]}],
  "model": "Ahoj všichni,\nv pátek má Martin narozeniny a chtěl bych mu koupit dárek od nás všech. Myslím, že mu koupíme dobré víno a knihu o fotbale. Dárek bude stát asi osm set korun, takže každý dá sto korun. Dáme mu to v pátek v deset hodin v kuchyňce. Dárek koupím já ve čtvrtek po práci. Díky.\nVáš Andrij"}}

S = {
 "t1": [
  {"topic": "Bydlení", "questions": ["Kde bydlíte?", "Jaký je váš byt?", "Co se vám na vašem bydlení líbí?", "Kde jste bydlel předtím?"],
   "answers": ["Bydlím v Mělníku v paneláku blízko nádraží.", "Máme byt dva plus jedna, je malý, ale světlý a teplý.",
               "Líbí se mi, že máme blízko obchod, školu a park.", "Předtím jsem bydlel na Ukrajině v Kyjevě, v bytě u rodičů."]},
  {"topic": "Volný čas", "questions": ["Co děláte ve volném čase?", "Jaký sport máte rád?", "Co jste dělal minulý víkend?", "Kam pojedete v létě?"],
   "answers": ["Ve volném čase chodím s rodinou na procházky a čtu knihy.", "Mám rád fotbal, každou sobotu hraju s kamarády.",
               "Minulý víkend jsme byli na výletě na hradě Karlštejn.", "V létě pojedeme k moři do Chorvatska, pokud budeme mít peníze."]}],
 "t2": [
  {"situation": "Jste v bance.", "goal": "Chcete si založit účet.", "points": ["Poplatek?", "Karta?", "Internetové bankovnictví?", "…? (vaše otázka)"],
   "dialog": [["T", "Dobrý den, co pro vás můžu udělat?"], ["U", "Dobrý den, kolik stojí vedení účtu měsíčně?"], ["T", "Vedení účtu je zdarma, když máte příjem nad deset tisíc."],
              ["U", "Dostanu také platební kartu?"], ["T", "Ano, kartu vám pošleme poštou do týdne."], ["U", "Mám také internetové bankovnictví?"],
              ["T", "Ano, internetové bankovnictví i aplikace jsou v ceně."], ["U", "Jaké dokumenty potřebujete?"], ["T", "Potřebuju váš pas a povolení k pobytu."],
              ["U", "Děkuju, tady je mám."], ["T", "Výborně, začneme."]]},
  {"situation": "Voláte do autoservisu.", "goal": "Potřebujete přezout pneumatiky na zimní.", "points": ["Kdy?", "Cena?", "Jak dlouho?", "…? (vaše otázka)"],
   "dialog": [["T", "Autoservis Mělník, dobrý den."], ["U", "Dobrý den, kdy můžu přijet přezout pneumatiky na zimní?"], ["T", "Můžete přijet zítra v osm hodin ráno."],
              ["U", "Kolik to stojí?"], ["T", "Přezutí stojí šest set korun."], ["U", "Jak dlouho to bude trvat?"], ["T", "Asi čtyřicet minut, můžete počkat u nás."],
              ["U", "Můžu u vás nechat letní pneumatiky?"], ["T", "Ano, uskladnění stojí čtyři sta korun na sezónu."], ["U", "Dobře, tak zítra v osm. Na shledanou."], ["T", "Na shledanou."]]}],
 "t3": {"title": "Stěhování", "q": "Co se stalo minulou sobotu u Petra?",
  "pictures": ["📦 Ráno Petr a jeho kamarádi nosili krabice do auta.", "🚚 Potom jeli s autem do nového bytu.",
               "🛋️ V novém bytě dávali nábytek na místo.", "🍕 Večer byli unavení a jedli pizzu."],
  "om": [["1F4E6"], ["1F69A"], ["1F6CB"], ["1F355"]],
  "model": "Minulou sobotu se Petr stěhoval do nového bytu. Ráno přišli dva kamarádi a pomáhali mu. Nosili krabice a tašky do velkého auta. Potom jeli přes celé město do nového bytu. Byt je ve třetím patře a výtah nejel, takže všechno nosili po schodech. V novém bytě dávali nábytek na místo: postel, stůl a velkou pohovku. Večer byli všichni moc unavení. Petr objednal pizzu a všichni jedli a smáli se. Kamarádi řekli, že byt je krásný."},
 "t4": {"situation": "V sobotu má kamarád narozeniny. Co mu koupíme?",
  "options": [{"label": "knihu", "om": ["1F4D6"]}, {"label": "lístky na koncert", "om": ["1F3B5"]}, {"label": "tričko", "om": ["1F455"]}],
  "dialog": [["T", "V sobotu má kamarád narozeniny. Co mu koupíme? Máš nějaký nápad? Můžeš vybírat z těchto možností."],
             ["U", "Můžeme mu koupit knihu."], ["T", "On moc nečte, knihu by nechtěl."], ["U", "Tak mu koupíme tričko."],
             ["T", "Nevím, jakou má velikost."], ["U", "Dobře, tak mu koupíme lístky na koncert."], ["T", "A proč myslíš, že je to nejlepší?"],
             ["U", "Protože má rád hudbu a můžeme jít na koncert spolu."], ["T", "To je dobrý nápad, koupíme lístky."]]}}

json.dump(dict(id='kurz1', listening=L, writing=W, speaking=S), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kurz1.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
