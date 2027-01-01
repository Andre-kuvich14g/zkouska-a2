import json
K="https://zkouska-a2.cz/kurz/?utm_source=youtube&utm_medium=shorts&utm_campaign=kurz&utm_content=%s"; TG='https://t.me/zkouska_A2_cz'; SUB='https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1'
n=2; vid={'t':'https://youtu.be/uZqxy5YgQEI','p':'https://youtu.be/d7qqURf7Nso'}; web={'t':f'60dni/{n}/','p':f'60dni/{n}/praxe/'}
T={'t':dict(cs=("„Já je hlad!“ 😳 Co říká Nina špatně? #shorts","Nina má hlad, ale sousedka přinese deku. Najdete obě chyby? Napište do komentáře."),uk=("«Já je hlad!» 😳 Що не так сказала Ніна? #shorts","Ніна голодна, а сусідка несе ковдру. Знайдете обидві помилки? Напишіть у коментарі."),ru=("«Já je hlad!» 😳 Что не так сказала Нина? #shorts","Нина голодна, а соседка несёт одеяло. Найдёте обе ошибки? Напишите в комментарии."),en=("“Já je hlad!” 😳 What did Nina get wrong? #shorts","Nina is hungry, but her neighbour brings a blanket. Can you find both mistakes? Write them in the comments."),vi=("“Já je hlad!” 😳 Nina nói sai gì? #shorts","Nina đói, nhưng bà hàng xóm lại mang chăn. Bạn tìm được cả hai lỗi không? Hãy viết ở bình luận.")),
'p':dict(cs=("Hlad, zima, host u dveří: co řeknete česky? 4 sekundy ⏱️ #shorts","Tři situace, čtyři sekundy. Kolik máte bodů? Napište do komentáře."),uk=("Голод, холод, гість у дверях: що скажете чеською? 4 секунди ⏱️ #shorts","Три ситуації, чотири секунди. Скільки у вас балів? Напишіть у коментарі."),ru=("Голод, холод, гость в дверях: что скажете по-чешски? 4 секунды ⏱️ #shorts","Три ситуации, четыре секунды. Сколько у вас баллов? Напишите в комментарии."),en=("Hungry, cold, a guest at the door: what do you say in Czech? 4 seconds ⏱️ #shorts","Three situations, four seconds. How many points did you get? Write it in the comments."),vi=("Đói, lạnh, khách ở cửa: nói gì bằng tiếng Séc? 4 giây ⏱️ #shorts","Ba tình huống, bốn giây. Bạn được mấy điểm? Hãy viết ở bình luận."))}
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
