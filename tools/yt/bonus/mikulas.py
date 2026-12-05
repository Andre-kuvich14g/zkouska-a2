# Sváteční zkouška A2 · Mikuláš (5.12.2026) — дані у форматі data-variants.json (listening / writing / speaking).
# Голоси: кандидат — Daniel (чоловічий рід), екзаменаторка — Michaela. У Poslech числа пишемо словами (озвучка без перетворення).
import json, os
L = {
 "t1": {"items": [
  {"n": 1, "q": "Kdy přijde Mikuláš do školky?", "options": {"A": "V pátek ráno.", "B": "V pátek odpoledne.", "C": "V sobotu ráno.", "D": "V neděli večer."}, "answer": "B",
   "script": "[Žena]: Pavle, víš, kdy přijde Mikuláš do školky? Myslela jsem, že v sobotu.\n[Muž]: Ne, v sobotu je školka zavřená. Paní učitelka psala, že Mikuláš přijde v pátek.\n[Žena]: Ráno?\n[Muž]: Ráno mají děti cvičení, takže Mikuláš přijde až odpoledne, ve tři hodiny."},
  {"n": 2, "q": "Co dá žena synovi do balíčku?", "options": {"A": "Čokoládu.", "B": "Mandarinky a ořechy.", "C": "Bonbony.", "D": "Malé auto."}, "answer": "B",
   "script": "[Muž]: Co dáš Tomášovi do balíčku? Čokoládu?\n[Žena]: Čokolády má od babičky dost. A bonbony mu nechci dávat, má špatné zuby.\n[Muž]: A co nějakou hračku, třeba malé auto?\n[Žena]: Hračku dostane až na Vánoce. Do balíčku mu dám mandarinky a ořechy."},
  {"n": 3, "q": "Kolik stojí kostým čerta?", "options": {"A": "250 Kč.", "B": "350 Kč.", "C": "450 Kč.", "D": "500 Kč."}, "answer": "B",
   "script": "[Žena]: Dobrý den, kolik stojí ten kostým čerta?\n[Muž]: Normálně stojí čtyři sta padesát korun, ale dnes je ve slevě za tři sta padesát.\n[Žena]: A kostým anděla?\n[Muž]: Kostým anděla stojí dvě stě padesát korun."},
  {"n": 4, "q": "Kde se sejdou?", "options": {"A": "U kostela.", "B": "U vánočního stromu na náměstí.", "C": "Před školou.", "D": "V kavárně."}, "answer": "B",
   "script": "[Muž]: Ahoj, jdeme večer s dětmi na Mikuláše na náměstí. Půjdete s námi?\n[Žena]: Jo, rádi. Kde se sejdeme? U kostela?\n[Muž]: U kostela bude moc lidí. Sejdeme se u vánočního stromu na náměstí.\n[Žena]: Dobře, v pět hodin u stromu."},
  {"n": 5, "q": "Kdo bude letos čert?", "options": {"A": "Tatínek.", "B": "Strýc Karel.", "C": "Soused.", "D": "Dědeček."}, "answer": "C",
   "script": "[Žena]: Kdo u nás letos bude dělat čerta? Zase tatínek?\n[Muž]: Ne, tatínek bude Mikuláš. Čerta chtěl hrát strýc Karel, ale je nemocný.\n[Žena]: Tak kdo?\n[Muž]: Zeptal jsem se souseda, pana Dvořáka. On bude čert."}]},
 "t2": {"items": [
  {"n": 6, "q": "V kolik hodin začíná program na náměstí?", "options": {"A": "V 15:00.", "B": "V 16:00.", "C": "V 16:30.", "D": "V 17:00."}, "answer": "D",
   "script": "[Žena]: Milí rodiče a děti, město Mělník vás zve na Mikulášskou nadílku na náměstí. Program začíná v pět hodin odpoledne. Už od čtyř hodin můžete nakupovat na vánočním trhu. Mikuláš, anděl a čerti přijdou v půl šesté."},
  {"n": 7, "q": "Co dostanou děti zdarma?", "options": {"A": "Čaj.", "B": "Perníkového čerta.", "C": "Balíček.", "D": "Lízátko."}, "answer": "B",
   "script": "[Muž]: Pozor, pozor! Dnes v obchodním centru chodí Mikuláš s andělem. Každé dítě, které řekne básničku, dostane zdarma perníkového čerta. Rodiče si mohou koupit horký čaj nebo punč v kavárně v prvním patře."},
  {"n": 8, "q": "Do kolika hodin je obchod v sobotu otevřený?", "options": {"A": "Do 18:00.", "B": "Do 19:00.", "C": "Do 20:00.", "D": "Do 21:00."}, "answer": "A",
   "script": "[Žena]: Vážení zákazníci, v sobotu pátého prosince je náš obchod otevřený jen do šesti hodin večer. Normálně máme otevřeno do osmi. V neděli je obchod otevřený od devíti do šesti. Děkujeme."},
  {"n": 9, "q": "Co je tento týden ve slevě?", "options": {"A": "Ovoce.", "B": "Čokoládové figurky.", "C": "Ořechy.", "D": "Vánoční cukroví."}, "answer": "B",
   "script": "[Muž]: Jen tento týden v supermarketu Bobr: všechny čokoládové figurky Mikuláše a čerta jsou o třicet procent levnější. Mandarinky a ořechy najdete v oddělení ovoce a zeleniny. Vánoční cukroví bude ve slevě až příští týden."},
  {"n": 10, "q": "Co mají děti přinést na besídku?", "options": {"A": "Kostým.", "B": "Básničku na papíře.", "C": "Bačkory.", "D": "Svačinu."}, "answer": "C",
   "script": "[Žena]: Milí rodiče, v pátek bude ve škole Mikulášská besídka. Děti nemusí mít kostým, ale mohou. Prosíme, dejte dětem s sebou bačkory, protože budeme v tělocvičně. Svačinu dostanou děti ve škole."}]},
 "t3": {"q": "Co dělali ti lidé na Mikuláše?", "options": {"A": "pekli cukroví", "B": "byli na vánočním trhu", "C": "hráli čerta", "D": "byli v práci", "E": "dívali se na pohádku", "F": "psali dopis Ježíškovi", "G": "byli v kostele"},
  "items": [
   {"n": 11, "name": "Jana", "answer": "D", "script": "[Žena]: Jsem Jana. Na Mikuláše jsem chtěla jít s dětmi na náměstí, ale musela jsem pracovat. Jsem prodavačka a v prosinci máme v obchodě moc práce. Domů jsem přišla až v osm."},
   {"n": 12, "name": "Petr", "answer": "C", "script": "[Muž]: Jmenuju se Petr. Každý rok chodím po vesnici jako čert. Mám černý kostým, rohy a řetěz. Děti se mě trochu bojí, ale nakonec se smějí."},
   {"n": 13, "name": "Olena", "answer": "B", "script": "[Žena]: Jsem Olena z Ukrajiny. Na Mikuláše jsme byli s rodinou poprvé na vánočním trhu v Praze. Pili jsme punč a koupili jsme dětem perníky."},
   {"n": 14, "name": "Marek", "answer": "E", "script": "[Muž]: Jsem Marek. Večer jsme byli doma. Děti chtěly péct cukroví, ale nebyl čas. Tak jsme se všichni dívali v televizi na českou pohádku o čertech."},
   {"n": 15, "name": "Lucie", "answer": "A", "script": "[Žena]: Jsem Lucie. S babičkou jsme celé odpoledne pekly vanilkové rohlíčky a linecké cukroví. Celý byt krásně voněl."}]},
 "t4": {"q": "Kam jdou ti lidé?", "options": {"A": {"label": "náměstí", "om": ["1F384"]}, "B": {"label": "cukrárna", "om": ["1F370"]}, "C": {"label": "pošta", "om": ["1F4EE"]},
                                          "D": {"label": "kostel", "om": ["26EA"]}, "E": {"label": "hračkářství", "om": ["1F9F8"]}, "F": {"label": "škola", "om": ["1F3EB"]}},
  "items": [
   {"n": 16, "answer": "C", "script": "[Žena]: Kam jdeš?\n[Muž]: Musím poslat balík s čokoládou dětem na Ukrajinu, aby to stihl do Mikuláše."},
   {"n": 17, "answer": "B", "script": "[Muž]: Ahoj, kam spěcháš?\n[Žena]: Jdu koupit dort, protože večer k nám přijde Mikuláš a potom budeme slavit."},
   {"n": 18, "answer": "A", "script": "[Žena]: Kam jdete s dětmi?\n[Muž]: Na náměstí. Rozsvěcují tam vánoční strom a přijde i Mikuláš."},
   {"n": 19, "answer": "F", "script": "[Muž]: Kam jdeš tak brzy?\n[Žena]: Syn má dnes ve třídě besídku a já pomáhám paní učitelce."},
   {"n": 20, "answer": "E", "script": "[Žena]: Kam jdeš?\n[Muž]: Jdu koupit synovi malé auto do balíčku. Bonbony už má."}]},
 "t5": {"intro": "Poslechněte si hlasovou zprávu ze školy.",
  "script": "[Žena]: Dobrý den, pane Kovale, tady Marta Nováková, třídní učitelka vašeho syna. Volám kvůli Mikulášské besídce. Besídka nebude ve čtvrtek, ale v pátek čtvrtého prosince. Začínáme v deset hodin třicet minut v tělocvičně. Prosím, dejte synovi s sebou malý balíček, maximálně za sto korun. Mikuláš ho dá dětem. Na besídku můžete přijít i vy, sejdeme se u šaten. Kdybyste měl otázky, napište mi na e-mail: marta tečka novakova, zavináč, skola tečka cz. Na shledanou.",
  "items": [
   {"n": 21, "q": "KDY je besídka (den)?", "prefix": "", "answers": ["v pátek", "pátek 4. prosince"]},
   {"n": 22, "q": "V KOLIK hodin začíná?", "prefix": "", "answers": ["10:30", "v půl jedenácté"]},
   {"n": 23, "q": "KDE bude besídka?", "prefix": "", "answers": ["v tělocvičně"]},
   {"n": 24, "q": "KOLIK může stát balíček?", "prefix": "max.", "answers": ["100 Kč"]},
   {"n": 25, "q": "E-mail paní učitelky:", "prefix": "marta.novakova@", "answers": ["skola.cz"]}]}}

W = {
 "t1": {"form": "ZŠ Mělník – přihláška na Mikulášskou besídku", "situation": "Chcete přihlásit syna na Mikulášskou besídku ve škole. Vyplňte přihlášku.",
  "questions": ["Co bude vaše dítě dělat na besídce?", "Co vaše dítě nesmí jíst?", "Kdo přijde s dítětem na besídku?"],
  "models": ["Můj syn řekne Mikulášovi básničku a zazpívá s kamarády českou písničku.",
             "Můj syn nesmí jíst ořechy, protože má alergii, ale čokoládu jíst může.",
             "Na besídku přijdu já a možná také babička, pokud bude mít volno."]},
 "t2": {"situation": "V sobotu chcete udělat Mikuláše pro děti z domu. Napište e-mail sousedům.", "to": "sousede@dum-nadrazni.cz", "subject": "Mikuláš v našem domě",
  "prompts": [{"q": "PROČ PÍŠETE?", "om": ["MIKULAS"]}, {"q": "KDY TO BUDE?", "om": ["1F552"]}, {"q": "KDE SE SEJDETE?", "om": ["1F4CD"]},
              {"q": "CO MAJÍ RODIČE PŘINÉST?", "om": ["1F381"]}, {"q": "KDO BUDE ČERT?", "om": ["1F479"]}],
  "model": "Milí sousedé,\nv sobotu chceme pro děti z našeho domu udělat Mikuláše. Mikuláš, anděl a čert přijdou v sobotu v pět hodin odpoledne. Sejdeme se na dvoře za domem, a když bude pršet, tak ve sklepě. Prosím, přineste pro své děti malý balíček se jménem. Čerta bude hrát pan Dvořák ze třetího patra. Děkuju a těším se.\nS pozdravem\nTaras Koval"}}

S = {
 "t1": [
  {"topic": "Mikuláš", "questions": ["Slavíte v rodině Mikuláše?", "Co dostávají děti od Mikuláše?", "Jak jste slavil Mikuláše loni?", "Co budete dělat letos na Mikuláše?"],
   "answers": ["Ano, slavíme. Pátého prosince večer k nám přijde Mikuláš s andělem a čertem.", "Děti dostávají balíček s ovocem, ořechy a čokoládou.",
               "Loni jsme byli s dětmi na náměstí a syn řekl Mikulášovi básničku.", "Letos půjdeme na vánoční trh a večer budeme doma péct cukroví."]},
  {"topic": "Zima a Vánoce", "questions": ["Máte rád zimu?", "Co děláte o Vánocích?", "Kde jste byl loni na Vánoce?", "Co byste chtěl dostat k Vánocům?"],
   "answers": ["Zimu mám rád, hlavně když sněží a můžeme jít s dětmi bobovat.", "O Vánocích zdobíme stromeček, vaříme dobré jídlo a dáváme si dárky.",
               "Loni na Vánoce jsme byli doma v Česku a přijeli k nám rodiče.", "K Vánocům bych chtěl dostat nové teplé boty a dobrou knihu."]}],
 "t2": [
  {"situation": "Jste v cukrárně.", "goal": "Chcete koupit sladkosti do mikulášského balíčku.", "points": ["Čokoládové figurky?", "Cena?", "Zabalit?", "…? (vaše otázka)"],
   "dialog": [["T", "Dobrý den, co si přejete?"], ["U", "Dobrý den, máte čokoládové figurky Mikuláše a čerta?"], ["T", "Ano, máme velké i malé figurky."],
              ["U", "Kolik stojí jedna velká figurka?"], ["T", "Velká figurka stojí 59 Kč."], ["U", "Můžete mi to zabalit jako dárek?"],
              ["T", "Ano, zabalíme to do červeného papíru."], ["U", "Máte také perníčky?"], ["T", "Ano, perníčky máme tady vpravo, jeden stojí 25 Kč."],
              ["U", "Děkuju, vezmu si tři figurky a pět perníčků."], ["T", "Dobře. Na shledanou."]]},
  {"situation": "Voláte do agentury Veselý Mikuláš.", "goal": "Chcete objednat Mikuláše, anděla a čerta k vám domů.", "points": ["Kdy?", "Cena?", "Jak dlouho?", "…? (vaše otázka)"],
   "dialog": [["T", "Agentura Veselý Mikuláš, dobrý den."], ["U", "Dobrý den, můžete k nám přijít pátého prosince večer?"], ["T", "Ano, pátého prosince máme volno od šesti do osmi hodin."],
              ["U", "Kolik to stojí?"], ["T", "Mikuláš, anděl a čert stojí 800 Kč."], ["U", "Jak dlouho u nás budete?"], ["T", "Budeme u vás asi patnáct minut."],
              ["U", "Můžu vám dát balíčky pro děti předem?"], ["T", "Ano, balíčky nám dejte za dveřmi před návštěvou."], ["U", "Děkuju, tak v šest hodin. Na shledanou."], ["T", "Na shledanou."]]}],
 "t3": {"title": "Mikuláš u Tomáše", "q": "Co se stalo včera večer u Tomáše?",
  "pictures": ["🔔 Večer někdo zazvonil a přišel Mikuláš, anděl a čert.", "📖 Mikuláš četl z velké knihy, co Tomáš dělal.",
               "🎵 Tomáš se bál čerta, ale zazpíval písničku.", "🎁 Tomáš dostal balíček a všichni se smáli."],
  "om": [["MIKULAS"], ["1F4D6"], ["1F479"], ["1F381"]],
  "model": "Včera večer byl Tomáš doma s rodiči. Najednou někdo zazvonil a do bytu přišel Mikuláš, anděl a čert. Mikuláš měl velkou knihu a četl z ní, co Tomáš celý rok dělal. Řekl, že Tomáš je hodný, ale někdy neuklízí pokoj. Čert řinčel řetězem a Tomáš se trochu bál. Potom Tomáš zazpíval písničku a řekl básničku. Anděl mu dal velký balíček s ovocem a čokoládou. Tomáš slíbil, že bude uklízet. Nakonec se všichni smáli a Tomáš snědl čokoládového čerta."},
 "t4": {"situation": "Chceme dát dětem do mikulášského balíčku jednu věc navíc. Co jim dáme?",
  "options": [{"label": "ovoce", "om": ["1F34E"]}, {"label": "čokoláda", "om": ["1F36B"]}, {"label": "malá hračka", "om": ["1F9F8"]}],
  "dialog": [["T", "Chceme dát dětem do mikulášského balíčku jednu věc navíc. Co jim dáme? Máš nějaký nápad? Můžeš vybírat z těchto možností."],
             ["U", "Můžeme jim dát čokoládu."], ["T", "Čokolády mají od babičky hodně, to není zdravé."], ["U", "Tak jim dáme malou hračku."],
             ["T", "Hračky dostanou za tři týdny na Vánoce."], ["U", "Dobře, tak jim dáme ovoce, třeba mandarinky a jablka."], ["T", "A proč myslíš, že je to nejlepší?"],
             ["U", "Protože ovoce je zdravé, děti ho mají rády a k Mikuláši patří."], ["T", "Máš pravdu, dáme jim ovoce."]]}}

json.dump(dict(id='mikulas', listening=L, writing=W, speaking=S), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mikulas.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
