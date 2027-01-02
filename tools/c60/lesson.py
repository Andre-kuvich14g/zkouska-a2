# Самовчитель: lekce/NN.t|p.<мова>.txt → /60dni/N/ (теорія) і /60dni/N/praxe/ (практика)
import re,os,json,html,datetime,video
H=os.path.dirname(os.path.abspath(__file__)); import subprocess,sys; subprocess.run([sys.executable,H+'/sklad.py'],check=True); R=os.path.dirname(os.path.dirname(H)); BASE='https://zkouska-a2.cz'
PX=dict(uk='/',ru='/ru/',en='/en/',vi='/vi/'); V=json.load(open(H+'/videa.json',encoding='utf-8')); PO=json.load(open(H+'/lekce/postavy.json',encoding='utf-8'))
E=lambda s:html.escape(s,quote=True)
SB=dict(uk=('Щодня два нові відео: теорія о 9:00, практика о 18:00. Щоб не пропустити наступний урок, підпишіться:','YouTube-канал','Telegram-канал'),ru=('Каждый день два новых видео: теория в 9:00, практика в 18:00. Чтобы не пропустить следующий урок, подпишитесь:','YouTube-канал','Telegram-канал'),en=('Two new videos every day: theory at 9:00, practice at 18:00. Subscribe so you don’t miss the next lesson:','YouTube channel','Telegram channel (in Ukrainian)'),vi=('Mỗi ngày hai video mới: lý thuyết lúc 9:00, thực hành lúc 18:00. Đăng ký để không bỏ lỡ bài tiếp theo:','Kênh YouTube','Kênh Telegram (tiếng Ukraina)'))
U=dict(uk=dict(all='Слухати діалог',zh='Натисніть на чеське слово або речення, і ви його почуєте.',home='Дім 60',les='Урок {n}',th='Теорія',pr='Практика',site='На головну',toc='Зміст',vid='Відео до уроку: теорія о 9:00, практика о 18:00, {d}. Читати й робити вправи можна вже зараз.',vt='Дивитися теорію',vp='Дивитися практику',np='Далі: практика',nt='Повернутися до теорії',plan='План на 60 днів',done='Урок пройдено',chk='Перевірити',ok='Правильно!',no='Правильна відповідь:',dia='Майже! Перевірте гачки й рисочки.',again='Ще ні. Спробуйте ще раз.',show='Показати відповідь',score='Ваш результат: {a} з {b} ({p} %)',sc0='Тут рахуються ваші відповіді: 0 з {b}',inp='Ваша відповідь',reset='Почати вправи спочатку',foot='Незалежний навчальний проєкт. Вправи й тексти авторські, це не офіційні матеріали іспиту.',priv='Приватність',mon=['січня','лютого','березня'],tab='',of='{n} з 60',sfx='Чеська за 60 днів'),
ru=dict(all='Слушать диалог',zh='Нажмите на чешское слово или предложение, и вы его услышите.',home='Дом 60',les='Урок {n}',th='Теория',pr='Практика',site='На главную',toc='Содержание',vid='Видео к уроку: теория в 9:00, практика в 18:00, {d}. Читать и делать упражнения можно уже сейчас.',vt='Смотреть теорию',vp='Смотреть практику',np='Дальше: практика',nt='Вернуться к теории',plan='План на 60 дней',done='Урок пройден',chk='Проверить',ok='Правильно!',no='Правильный ответ:',dia='Почти! Проверьте крючки и чёрточки.',again='Пока нет. Попробуйте ещё раз.',show='Показать ответ',score='Ваш результат: {a} из {b} ({p} %)',sc0='Здесь считаются ваши ответы: 0 из {b}',inp='Ваш ответ',foot='Независимый учебный проект. Упражнения и тексты авторские, это не официальные материалы экзамена.',priv='Конфиденциальность',mon=['января','февраля','марта'],sfx='Чешский за 60 дней'),
en=dict(all='Play the dialogue',zh='Tap any Czech word or sentence to hear it.',home='House 60',les='Lesson {n}',th='Theory',pr='Practice',site='Home',toc='Contents',vid='Videos for this lesson: theory at 9:00, practice at 18:00, {d}. You can read and do the exercises right now.',vt='Watch the theory',vp='Watch the practice',np='Next: practice',nt='Back to theory',plan='60-day plan',done='Lesson done',chk='Check',ok='Correct!',no='Correct answer:',dia='Almost! Check the hooks and strokes.',again='Not yet. Try again.',show='Show the answer',score='Your score: {a} of {b} ({p}%)',sc0='Your answers are counted here: 0 of {b}',inp='Your answer',foot='An independent learning project. Exercises and texts are our own; these are not official exam materials.',priv='Privacy',mon=['January','February','March'],sfx='Czech in 60 days'),
vi=dict(all='Nghe hội thoại',zh='Bấm vào từ hoặc câu tiếng Séc để nghe.',home='Ngôi nhà 60',les='Bài {n}',th='Lý thuyết',pr='Thực hành',site='Trang chủ',toc='Mục lục',vid='Video của bài: lý thuyết lúc 9:00, thực hành lúc 18:00, {d}. Bạn có thể đọc và làm bài tập ngay bây giờ.',vt='Xem lý thuyết',vp='Xem thực hành',np='Tiếp theo: thực hành',nt='Quay lại lý thuyết',plan='Kế hoạch 60 ngày',done='Đã học xong bài',chk='Kiểm tra',ok='Đúng rồi!',no='Đáp án đúng:',dia='Gần đúng! Hãy kiểm tra lại các dấu.',again='Chưa đúng. Hãy thử lại.',show='Xem đáp án',score='Kết quả của bạn: {a} trên {b} ({p} %)',sc0='Câu trả lời của bạn được tính ở đây: 0 trên {b}',inp='Câu trả lời của bạn',foot='Dự án học tập độc lập. Bài tập và bài đọc do chúng tôi biên soạn, không phải tài liệu thi chính thức.',priv='Quyền riêng tư',mon=['tháng 1','tháng 2','tháng 3'],sfx='Tiếng Séc trong 60 ngày'))
AV={'Nina':'nina','Daniel':'daniel','Petr':'petr','Tomáš':'tomas','Paní Nováková':'pani','Eva':'eva','Háček':'kot','Kocour Háček':'kot'}; COL=dict(nina='#ffcf5c',tomas='#8fe0d2',daniel='#b9e4bd',pani='#f3b7d2',petr='#ffd0b0',kot='#c9d4ff',eva='#b7ead9')
def L_(s,l='uk'): return l if s.startswith('§') or re.search('[а-яіїєґ]',s,re.I) else 'cs'
def inl(s):
    s=html.escape(s.strip(),quote=False); b=lambda x:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',x)
    s=re.sub(r'\{(.+?)\}',lambda m:'<span class="cz" lang="cs">'+re.sub(r'\*\*(.+?)\*\*',r'<u>\1</u>',m[1])+'</span>',s); return b(s)
def parse(src,l,part):
    t=U[l]; lines=src.split('\n'); meta={}; secs=[]; i=0; out=None; nq=0; chk=False
    while i<len(lines):
        s=lines[i].strip(); i+=1
        if not s: continue
        if s[0]=='@': k,v=s[1:].split(' ',1); meta[k]=v; continue
        if s.startswith('## '):
            a,b=s[3:].split(' | ',1); out=[]; secs.append((a,b,out)); chk=False
            for p in PO.get(part,{}).get(a,[]):
                if p.get('scene'): out.append(f'<img class="scn" src="/img/c60/{p["scene"]}.webp" alt="" width="1000" height="547" loading="lazy">')
                else: out.append(f'<figure class="ch {p.get("side","r")}" aria-hidden="true">'+(f'<figcaption lang="{L_(p["say"])}">{E(p["say"])}</figcaption>' if p.get('say') else '')+f'<img src="/img/c60/{p["img"]}.webp" alt="" loading="lazy"></figure>')
            continue
        if s.startswith('### '): chk='галочку' in s or '✓' in s; out.append(f'<h3>{inl(s[4:].lstrip("✓"))}</h3>'); continue
        if s[0]=='|':
            rows=[s]
            while i<len(lines) and lines[i].strip().startswith('|'): rows.append(lines[i].strip()); i+=1
            rows=[[c.strip() for c in r.strip('|').split('|')] for r in rows]; h=rows[0]; cs=[c.startswith('*') for c in h]
            assert all(len(r)==len(h) for r in rows),rows
            out.append(f'<div class="tb" tabindex="0"><table class="c{len(h)}"><thead><tr>'+''.join(f'<th scope="col">{inl(c.lstrip("*"))}</th>' for c in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td{" lang=cs class=k" if z else ""}>{inl(c)}</td>' for c,z in zip(r,cs))+'</tr>' for r in rows[1:])+'</tbody></table></div>'); continue
        if s[0]=='~':
            m=re.match(r'~(\w+) (.+?): (.+)',s); 
            who=dict(tip='tomas',warn='kot',rule='tomas',info='pani')[m[1]]
            out.append(f'<aside class="bx {m[1]}"><img src="/img/c60/av-{who}.webp" alt="" width="58" height="58" loading="lazy"><div><b class="bt">{inl(m[2])}</b><p>{inl(m[3])}</p></div></aside>'); continue
        if s[0]=='>':
            d=[s]
            while i<len(lines) and lines[i].strip().startswith('>'): d.append(lines[i].strip()); i+=1
            o=''; last=None; side=0
            for x in d:
                n,r=x[1:].strip().split(': ',1); c,_,u=r.partition(' = '); a=AV.get(n)
                if last is not None and n!=last: side^=1
                last=n; im=f'<img src="/img/c60/av-{a}.webp" alt="" width="52" height="52" loading="lazy" style="--c:{COL[a]}">' if a else f'<span class="ini" aria-hidden="true">{E(n[0])}</span>'
                o+=f'<li class="{"b" if side else "a"}">{im}<div><b class="nm" lang="cs">{E(n)}</b><p lang="cs">{inl(c)}</p>{f"<small>{inl(u)}</small>" if u else ""}</div></li>'
            out.append(f'<div class="dw"><button type="button" class="all" hidden>{E(t["all"])}</button><ul class="dlg">{o}</ul></div>'); continue
        if s[0]=='?':
            k=s[1]; ttl=s[3:]; q=[]
            while i<len(lines) and lines[i].strip(): q.append([x.strip() for x in lines[i].strip().split('||')]); i+=1
            o=''
            for x in q:
                com=inl(x[2]) if len(x)>2 else ''; Q=x[0].lstrip('§'); ol=x[1].startswith('§'); qc=L_(x[0])=="cs"; x[1]=x[1].lstrip('§'); ql=f'<p class="q"{" lang=cs" if qc and "{" not in Q else ""}>{inl(Q)}</p>'
                if k=='c':
                    op=[z.strip() for z in x[1].split(' / ')]; assert sum(z.endswith('*') for z in op)==1,x; nq+=1
                    o+=f'<li class="ex" data-k="c">{ql}<div class="op">'+''.join(f'<button type="button" lang="{l if ol else L_(z,l)}"{" data-a" if z.endswith("*") else ""}>{inl(z[:-1] if z.endswith("*") else z)}</button>' for z in op)+f'</div><p class="fb" hidden data-c="{E(com)}" role="status"></p></li>'
                elif k=='i':
                    nq+=1; an=[z.strip() for z in x[1].split(' / ')]
                    o+=f'<li class="ex" data-k="i" data-a="{E(json.dumps(an,ensure_ascii=False))}">{ql}<div class="in"><input type="text" lang="cs" autocapitalize="off" autocomplete="off" autocorrect="off" spellcheck="false" aria-label="{E(t["inp"])}"><button type="button" class="go">{E(t["chk"])}</button></div><p class="fb" hidden data-c="{E(com)}" role="status"></p></li>'
                else: o+=f'<li><details><summary{" lang=cs" if qc else ""}>{inl(Q)}</summary><p>{inl(x[1])}{" "+com if com else ""}</p></details></li>'
            out.append(f'<section class="qz k{k}"><h3>{inl(ttl)}</h3><ol>{o}</ol></section>'); continue
        if re.match(r'- |\d+\. ',s):
            ol=s[0]!='-'; it=[s]
            while i<len(lines) and re.match(r'- |\d+\. ',lines[i].strip()): it.append(lines[i].strip()); i+=1
            it=[re.sub(r'^(- |\d+\. )','',x) for x in it]; g='ol' if ol else 'ul'
            out.append(f'<{g} class="chk">'+''.join(f'<li><label><input type="checkbox"> <span>{inl(x)}</span></label></li>' for x in it)+f'</{g}>' if chk else f'<{g} class="ls">'+''.join(f'<li>{inl(x)}</li>' for x in it)+f'</{g}>'); continue
        out.append(f'<p>{inl(s)}</p>')
    for _,_,o in secs:
        if o and o[0].startswith('<figure') and not (len(o)>1 and o[1].startswith('<p>') and len(re.sub('<.+?>','',o[1]))>=170): o[0]=o[0].replace('class="ch ','class="ch row ',1)
    return meta,secs,nq
Z=json.load(open(H+'/zvuk.json',encoding='utf-8')) if os.path.exists(H+'/zvuk.json') else {}
BAD=re.compile(r'[а-яіїєґ_…*]|^-|\w-\w',re.I)
def zv(body,used):
    # чеські фрагменти з озвученням: data-z=хеш запису з наших відео, порожній = голос браузера
    def f(m):
        tag,at,inn=m[1],m[2],m[3]; t=html.unescape(re.sub(r'\s+',' ',re.sub('<.+?>','',inn))).strip(); ws=re.findall(r'[^\W\d_]+',t)
        if t in Z: used.add(t); z=Z[t]
        elif BAD.search(t) or not ws or any(len(w)<2 and w.lower() not in 'aiouváéíóúsz' for w in ws) or max(map(len,ws))<3 and len(ws)<3: return m[0]
        else: z=''
        return f'<{tag}{at} data-z="{z}">{inn}</{tag}>'
    body=re.sub(r'<(td)( lang=cs class=k)>(.*?)</td>',f,body,flags=re.S)
    body=re.sub(r'<(p)( lang="cs")>(.*?)</p>',f,body,flags=re.S)
    body=re.sub(r'<(button)( type="button" lang="cs"[^>]*)>(.*?)</button>',f,body,flags=re.S)
    return re.sub(r'<(span)( class="cz" lang="cs")>(.*?)</span>',f,body,flags=re.S)
CSS=open(H+'/style.css',encoding='utf-8').read().split('/* сцена')[0]+open(H+'/lekce.css',encoding='utf-8').read()+next(x for x in open(H+'/style.css',encoding='utf-8') if x.startswith('.vid{')); JS=open(H+'/lekce.js',encoding='utf-8').read()
def page(l,n,part):
    t=U[l]; f=f'{H}/lekce/{n:02d}.{part}.{l}.txt'; m,secs,nq=parse(open(f,encoding='utf-8').read(),l,f'{n:02d}.{part}'); u=f'{PX[l]}60dni/{n}/'; me=u+('praxe/' if part=='p' else '')
    ls=[x for x in PX if os.path.exists(f'{H}/lekce/{n:02d}.{part}.{x}.txt')]; al=(f'<link rel="alternate" hreflang="x-default" href="{BASE}/60dni/{n}/{"praxe/" if part=="p" else ""}">' if len(ls)>1 else '')+''.join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{PX[x]}60dni/{n}/{"praxe/" if part=="p" else ""}">' for x in ls)
    dd=datetime.date(2027,1,1)+datetime.timedelta(n-1); v=V.get(str(n),{}); vb=v.get(part)
    vid='' if vb else f'<p class="vn">{E(t["vid"].format(d=f"{dd.day} {t["mon"][dd.month-1]}"))}</p>'; pl=f'<section class="lv" id="video">{video.player(l,n,part,vb)}</section>' if vb else ''
    tabs=f'<nav class="tabs" aria-label="{E(t["les"].format(n=n))}"><a href="{u}"{" aria-current=page" if part=="t" else ""}>{t["th"]}</a><a href="{u}praxe/"{" aria-current=page" if part=="p" else ""}>{t["pr"]}</a></nav>'
    toc=''.join(f'<li><a href="#{a}">{inl(b)}</a></li>' for a,b,_ in secs)
    body=''.join(f'<section class="s" id="{a}"><h2>{inl(b)}</h2>{zv("".join(o),set())}</section>' for a,b,o in secs)
    hp=PO[f'{n:02d}.{part}']['_hero']; his=''.join(f'<img src="/img/c60/{x}.webp" alt="">' for x in hp)
    ld=json.dumps({"@context":"https://schema.org","@type":"LearningResource","name":m['title'],"description":m['desc'],"inLanguage":[l,"cs"],"learningResourceType":"lesson","educationalLevel":"A1","isAccessibleForFree":True,"isPartOf":{"@type":"Course","name":"Čeština A2 za 60 dní","url":BASE+PX[l]+"60dni/"},"url":BASE+me},ensure_ascii=False)
    lg=''.join(f'<a href="{PX[x]}60dni/{n}/{"praxe/" if part=="p" else ""}" lang="{x}"{" aria-current=page" if x==l else ""}>{dict(uk="UA",ru="RU",en="EN",vi="VI")[x]}</a>' for x in ls) if len(ls)>1 else ''
    end=f'<a class="btn main" href="{u}praxe/">{t["np"]}</a>' if part=='t' else f'<button type="button" class="btn main" id="fin" data-d="{n}">{t["done"]}</button><a class="btn" href="{u}">{t["nt"]}</a>'
    sc=f'<div class="score" id="score" data-n="{nq}" data-t="{E(t["score"])}"><p>{E(t["sc0"].format(b=nq))}</p><i><b></b></i></div>' if nq and part=='p' else ''
    js=JS.replace('__T__',json.dumps({k:t[k] for k in ('ok','no','dia','again','show')},ensure_ascii=False)).replace('__K__',json.dumps(f'c60-{n}{part}'))
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(m['title'])} | {t['sfx']}</title>
<meta name="description" content="{E(m['desc'])}">
<link rel="canonical" href="{BASE}{me}">{al}
<link rel="icon" type="image/png" sizes="32x32" href="/img/app/favicon-32.png">
<meta property="og:title" content="{E(m['title'])}"><meta property="og:description" content="{E(m['desc'])}"><meta property="og:url" content="{BASE}{me}"><meta property="og:type" content="article"><meta property="og:image" content="{BASE}/img/og/og-dim60.jpg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@700;800;900&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body class="p-{part}">
<header class="top"><a class="logo" href="{PX[l]}">Zkouška A2 nanečisto</a>
<nav><a href="{PX[l]}60dni/">{t['home']}</a><a href="{PX[l]}60dni/#plan">{t['plan']}</a></nav><div class="langs">{lg}</div></header>
<main>
<section class="lh"><div><p class="ln"><span>{n}</span>{E(t['les'].format(n=n))} / 60</p><p class="lcz" lang="cs">{E(m['cz'])}</p><h1>{E(m['title'].split('. ',1)[1])}</h1><p class="ld">{inl(m['lead'])}</p>{vid}</div><div class="lp" aria-hidden="true">{his}</div></section>
{tabs}
{pl}<p class="zh">{t['zh']}</p>
<div class="cols"><aside class="toc"><details open><summary>{t['toc']}</summary><ol>{toc}</ol></details>{sc}</aside>
<article>{body}
<div class="end act">{end}<a class="btn" href="{PX[l]}60dni/#d{n}">{t['plan']}</a></div>
<div class="subs"><p>{SB[l][0]}</p><p class="act"><a class="btn" href="https://www.youtube.com/@zkouska-a2cz?sub_confirmation=1" target="_blank" rel="noopener">{SB[l][1]}</a><a class="btn" href="https://t.me/zkouska_A2_cz" target="_blank" rel="noopener">{SB[l][2]}</a></p></div></article></div>
</main>
<footer><p>{E(t['foot'])} <a href="/ochrana-osobnich-udaju.html">{E(t['priv'])}</a></p></footer>
<script>{video.JS if vb else ''}{js}</script>
<script src="/ga.js" defer></script></body></html>
'''
for f in sorted(os.listdir(H+'/lekce')):
    x=re.match(r'(\d\d)\.([tp])\.(\w\w)\.txt$',f)
    if not x: continue
    n,part,l=int(x[1]),x[2],x[3]; d=f'{R}{PX[l]}60dni/{n}'+('/praxe' if part=='p' else ''); os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w',encoding='utf-8').write(page(l,n,part)); print('OK',d[len(R):])
