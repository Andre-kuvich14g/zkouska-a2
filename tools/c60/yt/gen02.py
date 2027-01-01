import json

U="https://zkouska-a2.cz/%s60dni/%s?utm_source=youtube&utm_medium=video&utm_campaign=60dni&utm_content=%s"
T={
"t":{"cs":("Čeština A2 za 60 dní · Lekce 2: Já je hlad?! Jsem, jsi, je – sloveso být (Teorie)","Nina chce říct „Mám hlad“, ale řekne „Já je hlad!“ Co je špatně? V druhé lekci se naučíte těžké hlásky (ř, h, ch, ď, ť, ň), sloveso být (jsem, jsi, je…), zápor a otázku a rozdíl mezi ty a vy."),
"uk":("Чеська A2 за 60 днів · Урок 2: Já je hlad?! Jsem, jsi, je: дієслово být (теорія)","Ніна хоче сказати «Mám hlad», а каже «Já je hlad!» Що не так? У другому уроці: складні звуки (ř, h, ch, ď, ť, ň), дієслово být (jsem, jsi, je…), заперечення й питання, різниця між ty і vy. Увімкніть українські субтитри."),
"ru":("Чешский A2 за 60 дней · Урок 2: Já je hlad?! Jsem, jsi, je: глагол být (теория)","Нина хочет сказать «Mám hlad», а говорит «Já je hlad!» Что не так? Во втором уроке: трудные звуки (ř, h, ch, ď, ť, ň), глагол být (jsem, jsi, je…), отрицание и вопрос, разница между ty и vy. Включите русские субтитры."),
"en":("Czech A2 in 60 Days · Lesson 2: Já je hlad?! Jsem, jsi, je: the verb být (Theory)","Nina wants to say “Mám hlad”, but she says “Já je hlad!” What went wrong? Lesson 2 covers the hard sounds (ř, h, ch, ď, ť, ň), the verb být (jsem, jsi, je…), negatives and questions, and when to use ty or vy. Turn on English subtitles."),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 2: Já je hlad?! Jsem, jsi, je: động từ být","Nina muốn nói “Mám hlad” nhưng lại nói “Já je hlad!” Sai ở đâu? Bài 2 gồm: các âm khó (ř, h, ch, ď, ť, ň), động từ být (jsem, jsi, je…), câu phủ định và câu hỏi, khi nào dùng ty và vy. Hãy bật phụ đề tiếng Việt.")},
"p":{"cs":("Čeština A2 za 60 dní · Lekce 2: Kdo je kdo? Procvičování (Praxe)","Párty v kavárně a jména nejsou v pořádku. Kdo je kdo? Pět stolů je pět levelů: rychlé odpovědi, slova a věty, uši, oči a hlas. Za každou správnou odpověď máte jeden bod. Připravte si papír a tužku a mluvte nahlas!"),
"uk":("Чеська A2 за 60 днів · Урок 2: Kdo je kdo? Вправи (практика)","Вечірка в кав'ярні, а імена переплуталися. Хто є хто? П'ять столів це п'ять рівнів: швидкі відповіді, слова й речення, слухання, читання й говоріння. Одна правильна відповідь дає один бал. Підготуйте папір і олівець та говоріть уголос!"),
"ru":("Чешский A2 за 60 дней · Урок 2: Kdo je kdo? Упражнения (практика)","Вечеринка в кофейне, а имена перепутались. Кто есть кто? Пять столов это пять уровней: быстрые ответы, слова и предложения, аудирование, чтение и говорение. Один правильный ответ даёт один балл. Приготовьте бумагу и карандаш и говорите вслух!"),
"en":("Czech A2 in 60 Days · Lesson 2: Kdo je kdo? Exercises (Practice)","There is a party in the café and the names are all mixed up. Who is who? Five tables are five levels: quick answers, words and sentences, listening, reading and speaking. Each correct answer gives you one point. Get paper and a pencil, and speak out loud!"),
"vi":("Tiếng Séc A2 trong 60 ngày · Bài 2: Kdo je kdo? Luyện tập (Thực hành)","Tiệc ở quán cà phê và tên của mọi người bị lẫn lộn. Ai là ai? Năm bàn là năm cấp độ: trả lời nhanh, từ và câu, nghe, đọc và nói. Mỗi câu đúng được một điểm. Hãy chuẩn bị giấy bút và nói thành tiếng!")}}
L={"cs":("📖 Kurz na webu zdarma: ","🔔 Každý den dvě videa: v 9:00 teorie, v 18:00 praxe. Odebírejte: "),
"uk":("📖 Курс на сайті безкоштовно: ","🔔 Щодня два відео: о 9:00 теорія, о 18:00 практика. Підпишіться: "),
"ru":("📖 Курс на сайте бесплатно: ","🔔 Каждый день два видео: в 9:00 теория, в 18:00 практика. Подпишитесь: "),
"en":("📖 The course on our website, free: ","🔔 Two videos every day: theory at 9:00, practice at 18:00. Subscribe: "),
"vi":("📖 Khóa học trên trang web, miễn phí: ","🔔 Mỗi ngày hai video: 9:00 lý thuyết, 18:00 thực hành. Đăng ký: ")}
SUB="https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1"; TAG="#čeština #zkouškaA2 #trvalýpobyt"
meta={};tr={}
for k,n,tm in(("t","Teorie","09:00"),("p","Praxe","18:00")):
  i="c60_02"+k; kap=open("kap_"+k+".txt").read().strip().replace("\r","")
  def d(l,ch=True):
    p={"cs":"","uk":""}.get(l,l+"/"); u=U%(p,"",i)
    return T[k][l][1]+"\n\n"+L[l][0]+u+"\n"+L[l][1]+SUB+("\n\n"+kap if ch else "")+"\n\n"
  c=d("cs")+"\n".join("· "+T[k][l][1] for l in("uk","ru","en","vi"))+"\n\n"+TAG
  meta[i]={"id":i,"title":T[k]["cs"][0],"desc":c,"tags":"čeština A2, čeština pro cizince, zkouška A2, trvalý pobyt, чеська мова, чешский язык, learn Czech, tiếng Séc","date":"2027-01-02","time":tm}
  tr[i]={l:{"title":T[k][l][0],"desc":d(l)+TAG} for l in("uk","ru","en","vi")}
  for l in tr[i]: assert len(tr[i][l]["title"])<=100 and len(tr[i][l]["desc"])<5000,(l,len(tr[i][l]["title"]))
  assert len(meta[i]["title"])<=100 and len(c)<5000; print(i,len(meta[i]["title"]),len(c))
json.dump(meta,open("meta2.json","w"),ensure_ascii=False,indent=1);json.dump(tr,open("tr2.json","w"),ensure_ascii=False,indent=1)
print(meta["c60_02t"]["desc"])
