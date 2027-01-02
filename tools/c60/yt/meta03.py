import json
K="https://zkouska-a2.cz/kurz/?utm_source=youtube&utm_medium=shorts&utm_campaign=kurz&utm_content=%s"; TG='https://t.me/zkouska_A2_cz'; SUB='https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1'
n=3; vid={'t':'https://youtu.be/WhyskcNPWIE','p':'https://youtu.be/hR50MRrZT14'}; web={'t':f'60dni/{n}/','p':f'60dni/{n}/praxe/'}
T={'t':dict(cs=("„Kde je ta pas?“ 😳 Co říká Nina špatně? #shorts","Nina hledá pas, Daniel přinese psa. Jedno malé slovo je špatně. Které? Napište do komentáře."),uk=("«Kde je ta pas?» 😳 Що не так сказала Ніна? #shorts","Ніна шукає паспорт, а Даніел приводить пса. Одне маленьке слово неправильне. Яке? Напишіть у коментарі."),ru=("«Kde je ta pas?» 😳 Что не так сказала Нина? #shorts","Нина ищет паспорт, а Даниэл приводит пса. Одно маленькое слово неправильное. Какое? Напишите в комментарии."),en=("“Kde je ta pas?” 😳 What did Nina get wrong? #shorts","Nina is looking for her passport, but Daniel brings a dog. One little word is wrong. Which one? Write it in the comments."),vi=("“Kde je ta pas?” 😳 Nina nói sai gì? #shorts","Nina tìm hộ chiếu, Daniel lại dắt con chó đến. Một từ nhỏ bị sai. Từ nào? Hãy viết ở bình luận.")),
'p':dict(cs=("Ten, ta, nebo to? Máte 4 sekundy ⏱️ #shorts","Kdo řekne špatně, nekupuje! Kolik máte bodů? Napište do komentáře."),uk=("Ten, ta чи to? У вас 4 секунди ⏱️ #shorts","Хто скаже неправильно, той не купує! Скільки у вас балів? Напишіть у коментарі."),ru=("Ten, ta или to? У вас 4 секунды ⏱️ #shorts","Кто скажет неправильно, тот не покупает! Сколько у вас баллов? Напишите в комментарии."),en=("Ten, ta or to? You have 4 seconds ⏱️ #shorts","Say it wrong and you can't buy! How many points did you get? Write it in the comments."),vi=("Ten, ta hay to? Bạn có 4 giây ⏱️ #shorts","Ai nói sai thì không được mua! Bạn được mấy điểm? Hãy viết ở bình luận."))}
L=dict(cs=("▶ Celá lekce zdarma: ","📖 Text a cvičení na webu: ","🔔 Odebírejte kanál: ","🎧 Zkouška už brzy? Audiokurz «Zkouška A2 do sluchátek», 449 Kč do 6. 1.: ","✈️ Telegram: "),
uk=("▶ Увесь урок безкоштовно: ","📖 Текст і вправи на сайті: ","🔔 Підпишіться на канал: ","🎧 Іспит уже скоро? Аудіокурс «Zkouška A2 do sluchátek», 449 Kč до 6.01: ","✈️ Telegram: "),
ru=("▶ Весь урок бесплатно: ","📖 Текст и упражнения на сайте: ","🔔 Подпишитесь на канал: ","🎧 Экзамен уже скоро? Аудиокурс «Zkouška A2 do sluchátek», 449 Kč до 6.01: ","✈️ Telegram: "),
en=("▶ Full lesson, free: ","📖 Text and exercises: ","🔔 Subscribe: ","🎧 Exam coming up? Audio course “Zkouška A2 do sluchátek”, 449 CZK until 6 January: ","✈️ Telegram: "),
vi=("▶ Cả bài học miễn phí: ","📖 Bài đọc và bài tập: ","🔔 Đăng ký kênh: ","🎧 Sắp thi? Khóa học audio “Zkouška A2 do sluchátek”, 449 Kč đến 6/1: ","✈️ Telegram: "))
U='/home/claude/c60up/yt-upload/'; m=json.load(open(U+'meta.json')); tr=json.load(open(U+'tr.json'))
for k in 'tp':
  i=f's_c60_{n:02d}'+k
  def d(l):
    x=L[l]; w=x[1]+'https://zkouska-a2.cz/'+('' if l in('cs','uk') else l+'/')+web[k]+'?utm_source=youtube&utm_medium=shorts&utm_campaign=60dni&utm_content='+i
    return '\n'.join([T[k][l][1],'',x[0]+vid[k],w]+([x[2]+SUB] if k=='t' else [x[3]+K%i,x[4]+TG])+['','#shorts #čeština #zkouškaA2'])
  m[i]=dict(id=i,title=T[k]['cs'][0],desc=d('cs'),tags='čeština pro cizince, čeština A2, zkouška A2, learn Czech, чеська мова, чешский язык'); tr[i]={l:dict(title=T[k][l][0],desc=d(l)) for l in('uk','ru','en','vi')}
  assert all(len(v[0])<=100 for v in T[k].values())
json.dump(m,open(U+'meta.json','w'),ensure_ascii=False,indent=1); json.dump(tr,open(U+'tr.json','w'),ensure_ascii=False,indent=1); print(m['s_c60_02p']['desc'])
