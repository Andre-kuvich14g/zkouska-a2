"""Гілка «Čeština A2 za 60 dní»: /60dni/ + /ru|en|vi/60dni/. python3 tools/c60/build.py
plan.txt = теми; videa.json = {"1":{"t":"YouTube ID теорії","p":"ID практики"}} — додавати в день виходу."""
import json,html,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); L=('uk','ru','en','vi'); E=html.escape
rows=[l.rstrip('\n').split('|') for l in open(H+'/plan.txt',encoding='utf-8') if l.strip() and l[0]!='#']; V=json.load(open(H+'/videa.json'))
W=[]
for r in rows:
    if r[0]=='W': W.append(dict(n=int(r[1]),cs=r[2],tr=r[3:],d=[]))
    else: W[-1]['d'].append((int(r[0]),r[1],r[2:]))
PR='QjIk4ASQo74'
T=dict(
uk=dict(title='Чеська A2 за 60 днів: безкоштовний курс з нуля',desc='Безкоштовний курс чеської з нуля до A2: 60 днів, 120 відеоуроків, щодня теорія й практика. Старт 1 січня 2027. План на кожен день.',n1='Чеська з нуля',n2='Іспит A2',n3='Аудіокурс',menu='Розділи сайту',h='Чеська з нуля до A2 за 60 днів',lead='Щодня два відео на YouTube: зранку теорія, увечері практика. Говоримо лише чеською, повільно й просто, із субтитрами українською.',b1='Дивитися анонс',b2='План на 60 днів',soon='Перший урок вийде 1 січня 2027',today='Сьогодні день {d} з 60',end='Курс завершено: доступні всі 60 днів',free='Безкоштовно, без реєстрації',vid='Анонс курсу, 14 хвилин',vn='Після натискання відео завантажиться з YouTube.',how='Як проходить один день',s=[('О 9:00: теорія','Нові слова, вимова й одна тема з граматики. Наприкінці коротка історія.'),('О 18:00: практика','Гра з кількома рівнями: слухаєте, читаєте, говорите вголос і рахуєте бали.'),('Позначте день','Натисніть «Пройдено». Позначка збережеться лише у вашому браузері.')],plan='План на 60 днів',pl='Кожна тема відкривається у свій день: теорія о 9:00, практика о 18:00 за празьким часом. Пропустили? Відео нікуди не зникне.',wk='Тиждень {n}',fin='Останні 4 дні',day='День {d}',out='вийде {x}',ready='відео скоро',th='Теорія',pr='Практика',done='Пройдено',prog='Пройдено днів: {n} з 60',win='Будинок номер 60: кожне вікно — один день',already='Уже трохи говорите чеською?',at='Оберіть у плані свою тему й починайте з неї. А якщо готуєтеся до іспиту, перейдіть до пробних тестів.',ab='До іспиту A2',sub='Підписатися на YouTube',tg='Telegram-канал',foot='Неофіційна навчальна платформа. Сайт показує відео з нашого каналу YouTube.',priv='Захист даних'),
ru=dict(title='Чешский A2 за 60 дней: бесплатный курс с нуля',desc='Бесплатный курс чешского с нуля до A2: 60 дней, 120 видеоуроков, каждый день теория и практика. Старт 1 января 2027. План на каждый день.',n1='Чешский с нуля',n2='Экзамен A2',n3='Аудиокурс',menu='Разделы сайта',h='Чешский с нуля до A2 за 60 дней',lead='Каждый день два видео на YouTube: утром теория, вечером практика. Говорим только по-чешски, медленно и просто, с русскими субтитрами.',b1='Смотреть анонс',b2='План на 60 дней',soon='Первый урок выйдет 1 января 2027',today='Сегодня день {d} из 60',end='Курс завершён: доступны все 60 дней',free='Бесплатно, без регистрации',vid='Анонс курса, 14 минут',vn='После нажатия видео загрузится с YouTube.',how='Как проходит один день',s=[('В 9:00: теория','Новые слова, произношение и одна тема по грамматике. В конце короткая история.'),('В 18:00: практика','Игра с несколькими уровнями: слушаете, читаете, говорите вслух и считаете баллы.'),('Отметьте день','Нажмите «Пройдено». Отметка сохранится только в вашем браузере.')],plan='План на 60 дней',pl='Каждая тема открывается в свой день: теория в 9:00, практика в 18:00 по пражскому времени. Пропустили? Видео никуда не исчезнет.',wk='Неделя {n}',fin='Последние 4 дня',day='День {d}',out='выйдет {x}',ready='видео скоро',th='Теория',pr='Практика',done='Пройдено',prog='Пройдено дней: {n} из 60',win='Дом номер 60: каждое окно — один день',already='Уже немного говорите по-чешски?',at='Выберите в плане свою тему и начинайте с неё. А если готовитесь к экзамену, переходите к пробным тестам.',ab='К экзамену A2',sub='Подписаться на YouTube',tg='Telegram-канал',foot='Неофициальная учебная платформа. Сайт показывает видео с нашего канала YouTube.',priv='Защита данных'),
en=dict(title='Czech A2 in 60 days: a free course from zero',desc='Free Czech course from zero to A2: 60 days, 120 video lessons, theory and practice every day. Starts 1 January 2027. See the plan for each day.',n1='Czech from zero',n2='A2 exam',n3='Audio course',menu='Site sections',h='Czech from zero to A2 in 60 days',lead='Two YouTube videos every day: theory in the morning, practice in the evening. Only Czech, slow and simple, with English subtitles.',b1='Watch the trailer',b2='See the 60-day plan',soon='The first lesson comes out on 1 January 2027',today='Today is day {d} of 60',end='The course is complete: all 60 days are available',free='Free, no sign-up',vid='Course trailer, 14 minutes',vn='The video loads from YouTube after you click.',how='What one day looks like',s=[('9:00: theory','New words, pronunciation and one grammar topic. A short story at the end.'),('18:00: practice','A game with several levels: listen, read, speak out loud and count your points.'),('Mark the day','Press “Done”. The mark is saved only in your browser.')],plan='The 60-day plan',pl='Each topic opens on its day: theory at 9:00, practice at 18:00 Prague time. Missed one? The video stays available.',wk='Week {n}',fin='The last 4 days',day='Day {d}',out='comes out {x}',ready='video coming soon',th='Theory',pr='Practice',done='Done',prog='Days done: {n} of 60',win='House number 60: every window is one day',already='Already speak some Czech?',at='Pick your topic in the plan and start there. If you are preparing for the exam, go to the mock tests.',ab='Go to the A2 exam',sub='Subscribe on YouTube',tg='Telegram channel',foot='Unofficial learning platform. The site shows videos from our YouTube channel.',priv='Privacy'),
vi=dict(title='Tiếng Séc A2 trong 60 ngày: khóa học miễn phí từ đầu',desc='Khóa tiếng Séc miễn phí từ đầu đến A2: 60 ngày, 120 bài video, mỗi ngày lý thuyết và thực hành. Bắt đầu 1 tháng 1 năm 2027.',n1='Tiếng Séc từ đầu',n2='Kỳ thi A2',n3='Khóa audio',menu='Các mục của trang',h='Tiếng Séc từ đầu đến A2 trong 60 ngày',lead='Mỗi ngày hai video trên YouTube: sáng lý thuyết, tối thực hành. Chỉ nói tiếng Séc, chậm và đơn giản, có phụ đề tiếng Việt.',b1='Xem giới thiệu',b2='Kế hoạch 60 ngày',soon='Bài đầu tiên ra ngày 1 tháng 1 năm 2027',today='Hôm nay là ngày {d} trên 60',end='Khóa học đã hoàn tất: có đủ 60 ngày',free='Miễn phí, không cần đăng ký',vid='Giới thiệu khóa học, 14 phút',vn='Video tải từ YouTube sau khi bạn bấm.',how='Một ngày học diễn ra thế nào',s=[('9:00: lý thuyết','Từ mới, phát âm và một chủ đề ngữ pháp. Cuối bài có câu chuyện ngắn.'),('18:00: thực hành','Trò chơi nhiều cấp độ: nghe, đọc, nói to và tính điểm.'),('Đánh dấu ngày','Bấm “Đã học”. Dấu chỉ được lưu trong trình duyệt của bạn.')],plan='Kế hoạch 60 ngày',pl='Mỗi chủ đề mở đúng ngày của nó: lý thuyết lúc 9:00, thực hành lúc 18:00 giờ Praha. Lỡ một ngày? Video vẫn còn đó.',wk='Tuần {n}',fin='4 ngày cuối',day='Ngày {d}',out='ra ngày {x}',ready='sắp có video',th='Lý thuyết',pr='Thực hành',done='Đã học',prog='Số ngày đã học: {n} trên 60',win='Ngôi nhà số 60: mỗi cửa sổ là một ngày',already='Đã biết chút tiếng Séc?',at='Chọn chủ đề của bạn trong kế hoạch và bắt đầu từ đó. Nếu bạn đang ôn thi, hãy đến phần thi thử.',ab='Đến kỳ thi A2',sub='Đăng ký kênh YouTube',tg='Kênh Telegram',foot='Nền tảng học tập không chính thức. Trang chiếu video từ kênh YouTube của chúng tôi.',priv='Bảo vệ dữ liệu'))
import datetime
D0=datetime.date(2027,1,1); dt=lambda d:(D0+datetime.timedelta(d-1)); BASE='https://zkouska-a2.cz'
P=dict(uk='/',ru='/ru/',en='/en/',vi='/vi/')
CSS=open(H+'/style.css',encoding='utf-8').read(); JS=open(H+'/app.js',encoding='utf-8').read()
def page(l):
    t=T[l]; i=L.index(l); u=P[l]+'60dni/'
    alts=''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{P[x]}60dni/">' for x in L)+f'<link rel="alternate" hreflang="x-default" href="{BASE}/60dni/">'
    langs=''.join(f'<a href="{P[x]}60dni/" lang="{x}"{" aria-current=page" if x==l else ""}>{dict(uk="UA",ru="RU",en="EN",vi="VI")[x]}</a>' for x in ('uk','en','ru','vi'))
    floors=''.join('<div class="fl">'+''.join(f'<a href="#d{d}" data-d="{d}" title="{E(t["day"].format(d=d))}: {E(c)}" aria-label="{E(t["day"].format(d=d))}: {E(c)}"><i></i><span>{d}</span></a>' for d,c,_ in w['d'])+'</div>' for w in reversed(W))
    weeks=''
    for w in W:
        nm=t['fin'] if w['n']==9 else t['wk'].format(n=w['n']); a,b=dt(w['d'][0][0]),dt(w['d'][-1][0])
        li=''
        for d,c,tr in w['d']:
            v=V.get(str(d),{}); x=dt(d); vv=''.join(f'<a class="go" href="https://youtu.be/{v[k]}" target="_blank" rel="noopener">{E(t[n])}</a>' for k,n in (('t','th'),('p','pr')) if v.get(k))
            li+=f'<li id="d{d}" data-d="{d}"><span class="dn">{d}</span><span class="tx"><b lang="cs">{E(c)}</b><small>{E(tr[i])}</small></span><span class="st">{vv or f"""<em data-r="{E(t["ready"])}">{E(t["out"].format(x=f"{x.day}. {x.month}."))}</em>"""}</span><label class="ck" hidden><input type="checkbox" value="{d}"> {E(t["done"])}</label></li>'
        weeks+=f'<section class="wk"><header><h3>{E(nm)}</h3><time>{a.day}. {a.month}. – {b.day}. {b.month}.</time><p><b lang="cs">{E(w["cs"])}</b><span>{E(w["tr"][i])}</span></p></header><ol>{li}</ol></section>'
    steps=''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a,b in t['s'])
    ld=json.dumps({"@context":"https://schema.org","@type":"Course","name":t['title'],"description":t['desc'],"inLanguage":"cs","isAccessibleForFree":True,"url":BASE+u,"provider":{"@type":"Organization","name":"Zkouška A2 nanečisto","url":BASE+"/"}},ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t['title'])}</title>
<meta name="description" content="{E(t['desc'])}">
<link rel="canonical" href="{BASE}{u}">{alts}
<link rel="icon" type="image/png" sizes="32x32" href="/img/app/favicon-32.png">
<meta property="og:title" content="{E(t['title'])}"><meta property="og:description" content="{E(t['desc'])}"><meta property="og:url" content="{BASE}{u}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}/img/og/og-60dni.jpg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@500;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top"><a class="logo" href="{P[l]}">Zkouška A2 nanečisto</a>
<nav aria-label="{E(t['menu'])}"><a href="{u}" aria-current="page">{E(t['n1'])}</a><a href="{P[l]}">{E(t['n2'])}</a><a href="/kurz/">{E(t['n3'])}</a></nav>
<div class="langs">{langs}</div></header>
<main>
<section class="hero"><div class="ht"><p class="when" id="when" data-today="{E(t['today'])}" data-end="{E(t['end'])}">{E(t['soon'])}</p><h1>{E(t['h'])}</h1><p class="lead">{E(t['lead'])}</p>
<p class="act"><a class="btn main" href="#anons">{E(t['b1'])}</a><a class="btn" href="#plan">{E(t['b2'])}</a></p><p class="free">{E(t['free'])}</p></div>
<div class="house" role="group" aria-label="{E(t['win'])}"><div class="roof"></div><div class="wall">{floors}<div class="gr"><div class="door"></div><div class="plate" aria-hidden="true">60</div></div></div><p class="cap">{E(t['win'])}</p></div></section>
<section id="anons" class="anons"><h2>{E(t['vid'])}</h2><button class="vid" data-id="{PR}" data-l="{l}" aria-label="{E(t['b1'])}"><span class="play" aria-hidden="true"></span><span class="vt" lang="cs">Čeština A2 za 60 dní</span></button><p class="note">{E(t['vn'])}</p></section>
<section class="how"><h2>{E(t['how'])}</h2><ol>{steps}</ol></section>
<section id="plan" class="plan"><h2>{E(t['plan'])}</h2><p class="lead">{E(t['pl'])}</p><p class="prog" id="prog" data-t="{E(t['prog'])}" hidden></p>{weeks}</section>
<section class="exam"><h2>{E(t['already'])}</h2><p>{E(t['at'])}</p><p class="act"><a class="btn" href="{P[l]}">{E(t['ab'])}</a><a class="btn" href="https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1" target="_blank" rel="noopener">{E(t['sub'])}</a><a class="btn" href="https://t.me/zkouska_A2_cz" target="_blank" rel="noopener">{E(t['tg'])}</a></p></section>
</main>
<footer><p>{E(t['foot'])} <a href="/ochrana-osobnich-udaju.html">{E(t['priv'])}</a></p></footer>
<script>{JS}</script>
</body></html>
'''
for l in L:
    d=R+P[l]+'60dni'; os.makedirs(d,exist_ok=True); open(d+'/index.html','w',encoding='utf-8').write(page(l)); print('OK',P[l]+'60dni/')
