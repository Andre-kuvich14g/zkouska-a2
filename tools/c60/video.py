# Програвач уроку: кнопка з обкладинкою -> iframe YouTube. До часу виходу (Teorie 9:00, Praxe 18:00 Прага) замість нього напис; відкривається саме.
import datetime,html
E=lambda s:html.escape(s,quote=True)
W=dict(
uk=dict(t='Теорія',p='Практика',les='Урок {n}',soon2='Вийде о {h} за празьким часом, {d}',yt='Відкрити на YouTube',sub='Субтитри вашою мовою: кнопка CC.',now='Відео дня: урок {n}',go='Текст і вправи до уроку {n}'),
ru=dict(t='Теория',p='Практика',les='Урок {n}',soon2='Выйдет в {h} по пражскому времени, {d}',yt='Открыть на YouTube',sub='Субтитры на вашем языке: кнопка CC.',now='Видео дня: урок {n}',go='Текст и упражнения к уроку {n}'),
en=dict(t='Theory',p='Practice',les='Lesson {n}',soon2='Comes out at {h} Prague time, {d}',yt='Open on YouTube',sub='Subtitles in your language: press CC.',now='Video of the day: lesson {n}',go='Text and exercises for lesson {n}'),
vi=dict(t='Lý thuyết',p='Thực hành',les='Bài {n}',soon2='Ra lúc {h} giờ Praha, {d}',yt='Mở trên YouTube',sub='Phụ đề tiếng Việt: bấm CC.',now='Video hôm nay: bài {n}',go='Bài đọc và bài tập của bài {n}'))
def iso(n,k): return f"{datetime.date(2027,1,1)+datetime.timedelta(n-1)}T{'09' if k=='t' else '18'}:00:00+01:00"
def player(l,n,k,vid):
    w=W[l]; d=datetime.date(2027,1,1)+datetime.timedelta(n-1); nm=f"{w['les'].format(n=n)}. {w[k]}"
    return f'''<div class="vbox" data-od="{iso(n,k)}"><button type="button" class="vid" data-id="{vid}" data-l="{l}" aria-label="{E(nm)}" style="background-image:url(/img/c60/v/{n:02d}{k}.webp)"><span class="play" aria-hidden="true"></span></button><p class="vsoon" hidden>{E(w['soon2'].format(h='9:00' if k=='t' else '18:00',d=f'{d.day}. {d.month}.'))}</p><p class="note">{E(w['sub'])} <a href="https://youtu.be/{vid}" target="_blank" rel="noopener">{E(w['yt'])}</a></p></div>'''
def latest(l,V,u,has):
    if not V: return ''
    # останні 7 днів із відео; скрипт показує найновіший, що вже вийшов
    w=W[l]; o=''
    for i,n in enumerate(sorted(map(int,V))[-7:]):
        v=V[str(n)]
        o+=f'''<section class="sec dnes" data-dn="{iso(n,'t')}"{' hidden' if i else ''}><h2>{E(w['now'].format(n=n))}</h2><div class="v2">{''.join(player(l,n,k,v[k]) for k in 'tp' if v.get(k))}</div>{f'<p class="act"><a class="btn main" href="{u}{n}/">{E(w["go"].format(n=n))}</a></p>' if has(n) else ''}</section>'''
    return '<div id="dnes">'+o+'</div>'
JS="""(function(){function g(){document.querySelectorAll('[data-od]').forEach(function(b){var o=Date.now()>=Date.parse(b.dataset.od);if(b.classList.contains('vbox')){b.querySelector('.vsoon').hidden=o;b.classList.toggle('wait',!o);var v=b.querySelector('button.vid');if(v)v.disabled=!o;b.querySelector('.note').hidden=!o}else b.hidden=!o});document.querySelectorAll('[data-do]').forEach(function(b){b.hidden=Date.now()>=Date.parse(b.dataset.do)});var D=[].slice.call(document.querySelectorAll('[data-dn]')),L=D.filter(function(x){return Date.now()>=Date.parse(x.dataset.dn)}).pop()||D[0];D.forEach(function(x){if(x!==L&&x.querySelector('iframe'))return;x.hidden=x!==L})}g();setInterval(g,30000);
document.addEventListener('click',function(e){var v=e.target.closest&&e.target.closest('button.vid');if(!v||v.disabled)return;var f=document.createElement('iframe');f.className='vid';f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.id+'?autoplay=1&cc_load_policy=1&cc_lang_pref='+v.dataset.l+'&hl='+v.dataset.l;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=v.getAttribute('aria-label');f.referrerPolicy='strict-origin-when-cross-origin';v.replaceWith(f)})})();"""
