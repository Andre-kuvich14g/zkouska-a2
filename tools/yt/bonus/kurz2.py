# Exkluzivní zkouška A2 č. 2 — лише для покупців аудіокурсу (7.12.2026). Формат data-variants.json.
# Кандидат — Daniel (чоловічий рід), екзаменаторка — Michaela. У Poslech числа словами. Місто — Mělník.
import json, os
L = {
 "t1": {"items": [
  {"n": 1, "q": "Co bude žena vařit?", "options": {"A": "Guláš.", "B": "Rybu.", "C": "Kuře s rýží.", "D": "Polévku."}, "answer": "C",
   "script": "[Muž]: Co dnes uvaříš? Zase guláš?\n[Žena]: Guláš jsme měli včera. Chtěla jsem rybu, ale v obchodě žádná nebyla.\n[Muž]: Tak polévku?\n[Žena]: Polévka je málo. Udělám kuře s rýží, to mají děti rády."},
  {"n": 2, "q": "Kdy začíná muž pracovat?", "options": {"A": "V šest hodin.", "B": "V sedm hodin.", "C": "V osm hodin.", "D": "V devět hodin."}, "answer": "A",
   "script": "[Žena]: V kolik hodin začínáš v nové práci?\n[Muž]: Kolegové začínají v sedm, ale já mám ranní směnu.\n[Žena]: Takže v šest?\n[Muž]: Ano, v šest hodin. Ale končím už ve dvě odpoledne."},
  {"n": 3, "q": "Kolik stojí byt měsíčně?", "options": {"A": "12 000 Kč.", "B": "14 000 Kč.", "C": "15 000 Kč.", "D": "17 000 Kč."}, "answer": "D",
   "script": "[Muž]: Kolik stojí ten byt na náměstí?\n[Žena]: Nájem je čtrnáct tisíc korun měsíčně.\n[Muž]: A je to i s energiemi?\n[Žena]: Ne, energie jsou ještě tři tisíce. Takže celkem sedmnáct tisíc."},
  {"n": 4, "q": "Co si dcera vezme na výlet?", "options": {"A": "Bundu.", "B": "Deštník.", "C": "Plavky.", "D": "Fotoaparát."}, "answer": "A",
   "script": "[Muž]: Máš všechno na školní výlet? Vezmi si deštník.\n[Žena]: Deštník nepotřebuju, tati, nebude pršet.\n[Muž]: Ale na horách bude zima. Vezmi si bundu.\n[Žena]: Dobře, tati, bundu si vezmu."},
  {"n": 5, "q": "Proč muž nepřišel?", "options": {"A": "Byl nemocný.", "B": "Měl práci.", "C": "Ujel mu autobus.", "D": "Zapomněl."}, "answer": "C",
   "script": "[Žena]: Ahoj, proč jsi včera nepřišel na schůzku? Zapomněl jsi?\n[Muž]: Nezapomněl, ani jsem nebyl nemocný.\n[Žena]: Tak co se stalo?\n[Muž]: Ujel mi autobus a další jel až za hodinu. Promiň."}]},
 "t2": {"items": [
  {"n": 6, "q": "Do kdy musí lidé zaplatit poplatek za odpad?", "options": {"A": "Do konce ledna.", "B": "Do konce února.", "C": "Do konce března.", "D": "Do konce dubna."}, "answer": "C",
   "script": "[Žena]: Vážení občané, poplatek za odpad na příští rok můžete platit od ledna. Zaplatit ho musíte do konce března. Platit můžete na úřadě nebo převodem na účet města."},
  {"n": 7, "q": "Kde je dnes otevřená lékárna?", "options": {"A": "Na náměstí.", "B": "U nemocnice.", "C": "Na nádraží.", "D": "V obchodním centru."}, "answer": "B",
   "script": "[Muž]: Dobrý den, dodáváme informaci pro pacienty. Lékárna na náměstí je dnes zavřená. Pohotovostní lékárna je otevřená u nemocnice, a to až do osmi hodin večer."},
  {"n": 8, "q": "Co dostanou zákazníci zdarma?", "options": {"A": "Tašku.", "B": "Kávu.", "C": "Kalendář.", "D": "Druhou pizzu."}, "answer": "C",
   "script": "[Žena]: Supermarket Bobr přeje krásné svátky! Každý zákazník, který nakoupí za víc než pět set korun, dostane zdarma kalendář na příští rok. Tašky jsou u pokladny za dvě koruny."},
  {"n": 9, "q": "Co se v sobotu ve škole děje?", "options": {"A": "Divadlo.", "B": "Den otevřených dveří.", "C": "Sportovní den.", "D": "Vánoční trh."}, "answer": "B",
   "script": "[Muž]: Základní škola Mělník zve rodiče budoucích prvňáčků na den otevřených dveří. V sobotu od devíti do dvanácti si můžete prohlédnout třídy a promluvit s učiteli. Vánoční trh bude ve škole až příští týden."},
  {"n": 10, "q": "Kolik stojí vstup pro děti?", "options": {"A": "Je zdarma.", "B": "50 Kč.", "C": "80 Kč.", "D": "100 Kč."}, "answer": "B",
   "script": "[Žena]: Zimní stadion Mělník je otevřený pro veřejnost každou neděli od dvou do čtyř. Vstup pro dospělé stojí osmdesát korun, pro děti padesát korun. Děti do tří let mají vstup zdarma. Brusle si můžete půjčit za sto korun."}]},
 "t3": {"q": "Co dělají ti lidé o víkendu?", "options": {"A": "pracují", "B": "chodí na hory", "C": "pomáhají rodičům", "D": "vaří pro celou rodinu", "E": "jezdí na kole", "F": "učí se češtinu", "G": "spí dlouho"},
  "items": [
   {"n": 11, "name": "Marie", "answer": "F", "script": "[Žena]: Jsem Marie. V sobotu dopoledne chodím do kurzu. Za dva měsíce mám zkoušku na trvalý pobyt, tak se učím každý víkend."},
   {"n": 12, "name": "Pavel", "answer": "C", "script": "[Muž]: Jmenuju se Pavel. Moji rodiče jsou už staří a bydlí na vesnici. Každou sobotu za nimi jezdím a pomáhám jim na zahradě a s nákupem."},
   {"n": 13, "name": "Natalia", "answer": "A", "script": "[Žena]: Já jsem Natalia. Pracuju v hotelu a o víkendu máme nejvíc hostů. Volno mám v pondělí a v úterý."},
   {"n": 14, "name": "David", "answer": "E", "script": "[Muž]: Jsem David. Když je hezky, jedu s kamarády na kole podél Labe. Někdy ujedeme i padesát kilometrů."},
   {"n": 15, "name": "Eva", "answer": "D", "script": "[Žena]: Jmenuju se Eva. V neděli k nám přijdou děti s vnoučaty. Celé dopoledne vařím, většinou svíčkovou nebo řízky."}]},
 "t4": {"q": "Kam jdou ti lidé?", "options": {"A": {"label": "pekárna", "om": ["1F956"]}, "B": {"label": "zubař", "om": ["1F9B7"]}, "C": {"label": "posilovna", "om": ["1F3CB"]},
                                          "D": {"label": "kino", "om": ["1F3AC"]}, "E": {"label": "školka", "om": ["1F9F8"]}, "F": {"label": "trh", "om": ["1F34E"]}},
  "items": [
   {"n": 16, "answer": "B", "script": "[Žena]: Kam jdeš?\n[Muž]: Už týden mě bolí zub. Mám objednáno na desátou."},
   {"n": 17, "answer": "E", "script": "[Muž]: Kam jdeš tak rychle?\n[Žena]: Musím vyzvednout dceru, paní učitelka tam je jen do pěti."},
   {"n": 18, "answer": "A", "script": "[Žena]: Kam jdeš?\n[Muž]: Koupit čerstvý chleba a rohlíky na snídani."},
   {"n": 19, "answer": "C", "script": "[Muž]: Kam jdeš s tou sportovní taškou?\n[Žena]: Jdu cvičit, chci být do léta ve formě."},
   {"n": 20, "answer": "F", "script": "[Žena]: Kam jdeš s tou velkou taškou?\n[Muž]: Na náměstí, v sobotu tam prodávají zeleninu a ovoce přímo od farmářů."}]},
 "t5": {"intro": "Poslechněte si hlasovou zprávu z úřadu práce.",
  "script": "[Žena]: Dobrý den, pane Melnyku, tady Hana Svobodová z úřadu práce v Mělníku. Máme pro vás nabídku práce. Jde o místo skladníka ve firmě Logistika Labe. Pohovor bude v pondělí patnáctého prosince v devět hodin. Firma je v ulici Pražská číslo dvacet. Vezměte si s sebou životopis a pas. Plat je třicet dva tisíc korun měsíčně. Kdybyste měl otázky, volejte mi na číslo šest set dva, sto jedenáct, dvě stě dvacet dva. Na shledanou.",
  "items": [
   {"n": 21, "q": "Jaká je to PRÁCE?", "prefix": "místo", "answers": ["skladníka"]},
   {"n": 22, "q": "KDY je pohovor (den)?", "prefix": "", "answers": ["v pondělí", "pondělí 15. prosince"]},
   {"n": 23, "q": "ADRESA firmy:", "prefix": "Pražská", "answers": ["20"]},
   {"n": 24, "q": "CO si vzít s sebou?", "prefix": "", "answers": ["životopis a pas"]},
   {"n": 25, "q": "PLAT měsíčně:", "prefix": "", "answers": ["32 000 Kč"]}]}}

W = {
 "t1": {"form": "Knihovna Mělník – přihláška čtenáře", "situation": "Chcete se zapsat do městské knihovny. Vyplňte přihlášku.",
  "questions": ["Jaké knihy rád čtete?", "Kdy budete do knihovny chodit?", "Proč chcete chodit do knihovny?"],
  "models": ["Rád čtu detektivky a knihy o historii, ale čtu také české pohádky dětem.",
             "Do knihovny budu chodit v sobotu dopoledne, protože v týdnu pracuju.",
             "Chci chodit do knihovny, protože se učím česky a knihy jsou tady zdarma."]},
 "t2": {"situation": "Váš syn je nemocný a nemůže jít do školy. Napište e-mail paní učitelce.", "to": "ucitelka.horakova@zs-melnik.cz", "subject": "Omluva – nemoc syna",
  "prompts": [{"q": "PROČ PÍŠETE?", "om": ["1F912"]}, {"q": "JAK DLOUHO?", "om": ["1F4C5"]}, {"q": "CO ŘEKL LÉKAŘ?", "om": ["1F468-200D-2695-FE0F"]},
              {"q": "ÚKOLY?", "om": ["1F4DD"]}, {"q": "KDY PŘIJDE DO ŠKOLY?", "om": ["1F3EB"]}],
  "model": "Dobrý den, paní učitelko,\nmůj syn Denys je nemocný a nemůže přijít do školy. Bude doma celý tento týden. Lékař řekl, že má chřipku a musí ležet. Prosím, napište mi, jaké úkoly má udělat. Do školy přijde zase v pondělí, když bude zdravý.\nS pozdravem\nVasyl Melnyk"}}

S = {
 "t1": [
  {"topic": "Práce", "questions": ["Kde pracujete?", "Co děláte v práci?", "Jakou práci jste dělal předtím?", "Jakou práci byste chtěl dělat v budoucnosti?"],
   "answers": ["Pracuju ve skladu v Mělníku, je to velká firma.", "V práci připravuju zboží a nakládám ho do aut.",
               "Předtím jsem pracoval jako řidič na Ukrajině.", "V budoucnosti bych chtěl mít vlastní malou firmu."]},
  {"topic": "Zdraví", "questions": ["Jak se staráte o své zdraví?", "Kdy jste byl naposledy u lékaře?", "Co děláte, když jste nemocný?", "Sportujete?"],
   "answers": ["Snažím se jíst zdravě a chodím každý den pěšky do práce.", "U lékaře jsem byl minulý měsíc, protože jsem měl chřipku.",
               "Když jsem nemocný, ležím doma, piju čaj a beru léky.", "Ano, dvakrát týdně chodím plavat a v létě jezdím na kole."]}],
 "t2": [
  {"situation": "Jste na poště.", "goal": "Chcete poslat balík na Ukrajinu.", "points": ["Cena?", "Jak dlouho?", "Formulář?", "…? (vaše otázka)"],
   "dialog": [["T", "Dobrý den, co si přejete?"], ["U", "Dobrý den, kolik stojí poslat balík na Ukrajinu?"], ["T", "Balík do pěti kilo stojí šest set korun."],
              ["U", "Jak dlouho to bude trvat?"], ["T", "Balík tam bude asi za deset dní."], ["U", "Musím vyplnit nějaký formulář?"],
              ["T", "Ano, celní prohlášení, tady je máte."], ["U", "Můžu zaplatit kartou?"], ["T", "Ano, kartou můžete platit."],
              ["U", "Děkuju, tak ho pošlu."], ["T", "Na shledanou."]]},
  {"situation": "Voláte do fitness centra.", "goal": "Chcete začít cvičit.", "points": ["Otevírací doba?", "Permanentka?", "Trenér?", "…? (vaše otázka)"],
   "dialog": [["T", "Fitness Mělník, dobrý den."], ["U", "Dobrý den, kdy máte otevřeno?"], ["T", "Máme otevřeno každý den od šesti ráno do desíti večer."],
              ["U", "Kolik stojí měsíční permanentka?"], ["T", "Měsíční permanentka stojí devět set korun."], ["U", "Můžu cvičit s trenérem?"],
              ["T", "Ano, hodina s trenérem stojí tři sta korun."], ["U", "Máte také sprchy a šatny?"], ["T", "Ano, sprchy i šatny jsou v ceně."],
              ["U", "Děkuju, přijdu zítra. Na shledanou."], ["T", "Na shledanou."]]}],
 "t3": {"title": "Nemocný den", "q": "Co se stalo minulé pondělí u Jany?",
  "pictures": ["🤒 Ráno měla Jana horečku a bolela ji hlava.", "📞 Zavolala do práce a potom k lékaři.",
               "👨‍⚕️ Lékař ji vyšetřil a dal jí recept.", "💊 V lékárně koupila léky a doma ležela v posteli."],
  "om": [["1F912"], ["1F4DE"], ["1F468-200D-2695-FE0F"], ["1F48A"]],
  "model": "Minulé pondělí se Jana ráno probudila a necítila se dobře. Měla horečku a bolela ji hlava. Zavolala šéfovi, že nepřijde do práce. Potom zavolala k lékaři a objednala se na desátou. Lékař ji vyšetřil a řekl, že má chřipku. Dal jí recept a neschopenku na týden. Jana šla do lékárny a koupila léky a čaj. Doma si lehla do postele a celý den spala. Večer jí manžel uvařil polévku. Za týden byla zase zdravá."},
 "t4": {"situation": "Chceme v sobotu jít s dětmi ven. Kam půjdeme?",
  "options": [{"label": "do zoo", "om": ["1F992"]}, {"label": "do bazénu", "om": ["1F3CA"]}, {"label": "do muzea", "om": ["1F3DB"]}],
  "dialog": [["T", "Chceme v sobotu jít s dětmi ven. Kam půjdeme? Máš nějaký nápad? Můžeš vybírat z těchto možností."],
             ["U", "Můžeme jít do muzea."], ["T", "V muzeu se děti nudí."], ["U", "Tak půjdeme do bazénu."],
             ["T", "Malý je nachlazený, do bazénu nemůže."], ["U", "Dobře, tak půjdeme do zoo."], ["T", "A proč myslíš, že je to nejlepší?"],
             ["U", "Protože děti mají rády zvířata a budeme venku na čerstvém vzduchu."], ["T", "Dobře, půjdeme do zoo."]]}}

json.dump(dict(id='kurz2', listening=L, writing=W, speaking=S), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kurz2.json'), 'w'), ensure_ascii=False, indent=1)
print('ok')
