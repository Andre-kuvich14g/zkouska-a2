(function(){
var K='c60-done',done=[];try{done=JSON.parse(localStorage.getItem(K)||'[]')}catch(e){}
var now=new Date(),day=Math.floor((Date.UTC(now.getFullYear(),now.getMonth(),now.getDate())-Date.UTC(2027,0,1))/864e5)+1;
var w=document.getElementById('when');if(day>=1&&day<=60)w.textContent=w.dataset.today.replace('{d}',day);else if(day>60)w.textContent=w.dataset.end;
function paint(){document.querySelectorAll('[data-d]').forEach(function(e){var d=+e.dataset.d,o=d<=day;e.classList.toggle('on',o);e.classList.toggle('now',d===day&&e.tagName==='A');e.classList.toggle('ok',done.indexOf(d)>=0);
var c=e.querySelector('.ck');if(c){c.hidden=!o&&!e.classList.contains('les');c.firstElementChild.checked=done.indexOf(d)>=0}var m=e.querySelector('em');if(m&&o)m.textContent=m.dataset.r});
var p=document.getElementById('prog');p.hidden=day<1&&!done.length;p.textContent=p.dataset.t.replace('{n}',done.length)}
document.addEventListener('change',function(e){if(!e.target.closest('.ck'))return;var d=+e.target.value;done=done.filter(function(x){return x!==d});if(e.target.checked)done.push(d);try{localStorage.setItem(K,JSON.stringify(done))}catch(x){}paint()});
var v=document.querySelector('button.vid');v.addEventListener('click',function(){var f=document.createElement('iframe');f.className='vid';f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.id+'?autoplay=1&cc_load_policy=1&cc_lang_pref='+v.dataset.l+'&hl='+v.dataset.l;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=v.innerText;f.referrerPolicy='strict-origin-when-cross-origin';v.replaceWith(f)});
paint()})();
