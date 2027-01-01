import json
D="/mnt/user-data/uploads/Čeština A2 za 60 dní/Lekce 01 - %s/kapitoly.txt"
U="https://zkouska-a2.cz/%s60dni/1/%s?utm_source=youtube&utm_medium=video&utm_campaign=60dni&utm_content=%s"
T={
"t":{"cs":("Čeština A2 za 60 dní · Lekce 1: Dobrou noc?! Abeceda, pozdravy a výslovnost (Teorie)","Nina zdraví paní Novákovou v osm hodin ráno: „Dobrou noc!“ Co je špatně? V první lekci se naučíte pozdravy, českou abecedu (42 písmen), přízvuk a krátké a dlouhé hlásky. Mluvíme jenom česky, pomalu a jednoduše."),
"uk":("Чеська A2 за 60 днів · Урок 1: Dobrou noc?! Абетка, вітання, вимова (теорія)","О восьмій ранку Ніна каже пані Новаковій: «Dobrou noc!» Що не так? У першому уроці: вітання, чеська абетка (42 літери), наголос, короткі й довгі звуки. Говоримо лише чеською, повільно й просто. Увімкніть українські субтитри."),
"ru":("Чешский A2 за 60 дней · Урок 1: Dobrou noc?! Алфавит, приветствия, произношение (теория)","В восемь утра Нина говорит пани Новаковой: «Dobrou noc!» Что не так? В первом уроке: приветствия, чешский алфавит (42 буквы), ударение, краткие и долгие звуки. Говорим только по-чешски, медленно и просто. Включите русские субтитры."),
"en":("Czech A2 in 60 Days · Lesson 1: Dobrou noc?! Alphabet, greetings, pronunciation (Theory)","At eight in the morning Nina tells Mrs Nováková: “Dobrou noc!” What went wrong? Lesson 1 covers greetings, the Czech alphabet (42 letters), word stress, and short and long sounds. We speak only Czech, slowly and simply. Turn on English subtitles."),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 1: Dobrou noc?! Bảng chữ cái, chào hỏi, phát âm","Tám giờ sáng, Nina chào bà Nováková: “Dobrou noc!” Sai ở đâu? Bài 1 gồm: lời chào, bảng chữ cái tiếng Séc (42 chữ), trọng âm, âm ngắn và âm dài. Chỉ nói tiếng Séc, chậm và đơn giản. Hãy bật phụ đề tiếng Việt.")},
"p":{"cs":("Čeština A2 za 60 dní · Lekce 1: Kdo ukradl písmena? Procvičování (Praxe)","V domě číslo 60 je tma a písmena zmizela. Pět pater je pět levelů: rozcvička, slova, uši, oči a hlas. Za každou správnou odpověď máte jeden bod. Připravte si papír a tužku a mluvte nahlas!"),
"uk":("Чеська A2 за 60 днів · Урок 1: Kdo ukradl písmena? Вправи (практика)","У будинку номер 60 темно, а літери зникли. П'ять поверхів це п'ять рівнів: розминка, слова, слухання, читання й говоріння. Одна правильна відповідь дає один бал. Підготуйте папір і олівець та говоріть уголос!"),
"ru":("Чешский A2 за 60 дней · Урок 1: Kdo ukradl písmena? Упражнения (практика)","В доме номер 60 темно, а буквы пропали. Пять этажей это пять уровней: разминка, слова, аудирование, чтение и говорение. Один правильный ответ даёт один балл. Приготовьте бумагу и карандаш и говорите вслух!"),
"en":("Czech A2 in 60 Days · Lesson 1: Kdo ukradl písmena? Exercises (Practice)","It is dark in house number 60 and the letters are gone. Five floors are five levels: warm-up, words, listening, reading and speaking. Each correct answer gives you one point. Get paper and a pencil, and speak out loud!"),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 1: Kdo ukradl písmena? Luyện tập (Thực hành)","Nhà số 60 tối om và các chữ cái đã biến mất. Năm tầng là năm cấp độ: khởi động, từ vựng, nghe, đọc và nói. Mỗi câu đúng được một điểm. Hãy chuẩn bị giấy bút và nói thành tiếng!")}}
L={"cs":("📖 Text a cvičení k lekci zdarma: ","🔔 Každý den dvě videa: v 9:00 teorie, v 18:00 praxe. Odebírejte: "),
"uk":("📖 Текст і вправи до уроку безкоштовно: ","🔔 Щодня два відео: о 9:00 теорія, о 18:00 практика. Підпишіться: "),
"ru":("📖 Текст и упражнения к уроку бесплатно: ","🔔 Каждый день два видео: в 9:00 теория, в 18:00 практика. Подпишитесь: "),
"en":("📖 Free lesson text and exercises: ","🔔 Two videos every day: theory at 9:00, practice at 18:00. Subscribe: "),
"vi":("📖 Bài đọc và bài tập miễn phí: ","🔔 Mỗi ngày hai video: 9:00 lý thuyết, 18:00 thực hành. Đăng ký: ")}
SUB="https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1"; TAG="#čeština #zkouškaA2 #trvalýpobyt"
meta={};tr={}
for k,n,tm in(("t","Teorie","09:00"),("p","Praxe","18:00")):
  i="c60_01"+k; kap=open(D%n).read().strip().replace("\r","")
  def d(l,ch=True):
    p={"cs":"","uk":""}.get(l,l+"/"); u=U%(p,"praxe/" if k=="p" else "",i)
    return T[k][l][1]+"\n\n"+L[l][0]+u+"\n"+L[l][1]+SUB+("\n\n"+kap if ch else "")+"\n\n"
  c=d("cs")+"\n".join("· "+T[k][l][1] for l in("uk","ru","en","vi"))+"\n\n"+TAG
  meta[i]={"id":i,"title":T[k]["cs"][0],"desc":c,"tags":"čeština A2, čeština pro cizince, zkouška A2, trvalý pobyt, чеська мова, чешский язык, learn Czech, tiếng Séc","date":"2027-01-01","time":tm}
  tr[i]={l:{"title":T[k][l][0],"desc":d(l)+TAG} for l in("uk","ru","en","vi")}
  for l in tr[i]: assert len(tr[i][l]["title"])<=100 and len(tr[i][l]["desc"])<5000,(l,len(tr[i][l]["title"]))
  assert len(meta[i]["title"])<=100 and len(c)<5000; print(i,len(meta[i]["title"]),len(c))
json.dump(meta,open("meta.json","w"),ensure_ascii=False,indent=1);json.dump(tr,open("tr.json","w"),ensure_ascii=False,indent=1)
print(meta["c60_01t"]["desc"])
