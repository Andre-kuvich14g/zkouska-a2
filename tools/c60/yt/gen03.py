import json

U="https://zkouska-a2.cz/%s60dni/%s?utm_source=youtube&utm_medium=video&utm_campaign=60dni&utm_content=%s"
T={
"t":{"cs":("Čeština A2 za 60 dní · Lekce 3: Ten pas, nebo ta pas? Ten, ta, to (Teorie)","Nina hledá pas, ale Daniel slyší „pes“. A jedno malé slovo je špatně! Ve třetí lekci se naučíte: ten, ta, to, jeden, jedna, jedno, on, ona, ono, otázky Kdo je to? a Co je to?, země a jazyky (Čech, Češka, česky)."),
"uk":("Чеська A2 за 60 днів · Урок 3: Ten pas чи ta pas? Ten, ta, to (теорія)","Ніна шукає паспорт, а Даніел чує «пес». І одне маленьке слово неправильне! У третьому уроці: ten, ta, to, jeden, jedna, jedno, on, ona, ono, питання Kdo je to? і Co je to?, країни й мови (Čech, Češka, česky). Увімкніть українські субтитри."),
"ru":("Чешский A2 за 60 дней · Урок 3: Ten pas или ta pas? Ten, ta, to (теория)","Нина ищет паспорт, а Даниэл слышит «пёс». И одно маленькое слово неправильное! В третьем уроке: ten, ta, to, jeden, jedna, jedno, on, ona, ono, вопросы Kdo je to? и Co je to?, страны и языки (Čech, Češka, česky). Включите русские субтитры."),
"en":("Czech A2 in 60 Days · Lesson 3: Ten pas or ta pas? Ten, ta, to (Theory)","Nina is looking for her passport (pas), but Daniel hears “pes”, a dog. And one little word is wrong! Lesson 3 covers ten, ta, to, jeden, jedna, jedno, on, ona, ono, the questions Kdo je to? and Co je to?, countries and languages (Čech, Češka, česky). Turn on English subtitles."),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 3: Ten pas hay ta pas? Ten, ta, to","Nina tìm hộ chiếu (pas), nhưng Daniel lại nghe thành “pes” (con chó). Và một từ nhỏ bị sai! Bài 3 gồm: ten, ta, to, jeden, jedna, jedno, on, ona, ono, câu hỏi Kdo je to? và Co je to?, quốc gia và ngôn ngữ (Čech, Češka, česky). Hãy bật phụ đề tiếng Việt.")},
"p":{"cs":("Čeština A2 za 60 dní · Lekce 3: Dražba! Ten, ta, nebo to? Procvičování (Praxe)","Večer je v domě dražba. Kdo řekne špatně ten, ta, to, nekupuje! Pět beden je pět levelů: rychlé odpovědi, slova a věty, uši, oči a hlas. Za každou správnou odpověď máte jeden bod. Připravte si papír a tužku a mluvte nahlas!"),
"uk":("Чеська A2 за 60 днів · Урок 3: Аукціон! Ten, ta чи to? Вправи (практика)","Увечері в будинку аукціон. Хто неправильно скаже ten, ta, to, той не купує! П'ять скринь це п'ять рівнів: швидкі відповіді, слова й речення, слухання, читання й говоріння. Одна правильна відповідь дає один бал. Підготуйте папір і олівець та говоріть уголос!"),
"ru":("Чешский A2 за 60 дней · Урок 3: Аукцион! Ten, ta или to? Упражнения (практика)","Вечером в доме аукцион. Кто неправильно скажет ten, ta, to, тот не покупает! Пять ящиков это пять уровней: быстрые ответы, слова и предложения, аудирование, чтение и говорение. Один правильный ответ даёт один балл. Приготовьте бумагу и карандаш и говорите вслух!"),
"en":("Czech A2 in 60 Days · Lesson 3: The Auction! Ten, ta or to? Exercises (Practice)","There is an auction in the house tonight. Get ten, ta, to wrong and you can't buy! Five crates are five levels: quick answers, words and sentences, listening, reading and speaking. Each correct answer gives you one point. Get paper and a pencil, and speak out loud!"),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 3: Đấu giá! Ten, ta hay to? (Thực hành)","Tối nay trong nhà có buổi đấu giá. Ai nói sai ten, ta, to thì không được mua! Năm thùng là năm cấp độ: trả lời nhanh, từ và câu, nghe, đọc và nói. Mỗi câu đúng được một điểm. Hãy chuẩn bị giấy bút và nói thành tiếng!")}}
L={"cs":("📖 Kurz na webu zdarma: ","🔔 Každý den dvě videa: v 9:00 teorie, v 18:00 praxe. Odebírejte: "),
"uk":("📖 Курс на сайті безкоштовно: ","🔔 Щодня два відео: о 9:00 теорія, о 18:00 практика. Підпишіться: "),
"ru":("📖 Курс на сайте бесплатно: ","🔔 Каждый день два видео: в 9:00 теория, в 18:00 практика. Подпишитесь: "),
"en":("📖 The course on our website, free: ","🔔 Two videos every day: theory at 9:00, practice at 18:00. Subscribe: "),
"vi":("📖 Khóa học trên trang web, miễn phí: ","🔔 Mỗi ngày hai video: 9:00 lý thuyết, 18:00 thực hành. Đăng ký: ")}
SUB="https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1"; TAG="#čeština #zkouškaA2 #trvalýpobyt"
meta={};tr={}
for k,n,tm in(("t","Teorie","09:00"),("p","Praxe","18:00")):
  i="c60_03"+k; kap=open("kap3_"+k+".txt").read().strip().replace("\r","")
  def d(l,ch=True):
    p={"cs":"","uk":""}.get(l,l+"/"); u=U%(p,"",i)
    return T[k][l][1]+"\n\n"+L[l][0]+u+"\n"+L[l][1]+SUB+("\n\n"+kap if ch else "")+"\n\n"
  c=d("cs")+"\n".join("· "+T[k][l][1] for l in("uk","ru","en","vi"))+"\n\n"+TAG
  meta[i]={"id":i,"title":T[k]["cs"][0],"desc":c,"tags":"čeština A2, čeština pro cizince, zkouška A2, trvalý pobyt, чеська мова, чешский язык, learn Czech, tiếng Séc","date":"2027-01-03","time":tm}
  tr[i]={l:{"title":T[k][l][0],"desc":d(l)+TAG} for l in("uk","ru","en","vi")}
  for l in tr[i]: assert len(tr[i][l]["title"])<=100 and len(tr[i][l]["desc"])<5000,(l,len(tr[i][l]["title"]))
  assert len(meta[i]["title"])<=100 and len(c)<5000; print(i,len(meta[i]["title"]),len(c))
json.dump(meta,open("meta3.json","w"),ensure_ascii=False,indent=1);json.dump(tr,open("tr3.json","w"),ensure_ascii=False,indent=1)
print(meta["c60_03t"]["desc"])
