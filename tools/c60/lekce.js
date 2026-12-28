(function(){
var T=__T__,K=__K__,$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function get(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
if(innerWidth<941){var td=document.querySelector('.toc details');if(td)td.open=false}
var S=document.getElementById('score'),a=0,b=0;
function score(ok){b++;if(ok)a++;if(!S)return;S.firstElementChild.textContent=S.dataset.t.replace('{a}',a).replace('{b}',b).replace('{p}',Math.round(a/b*100));S.querySelector('i b').style.width=b/S.dataset.n*100+'%'}
function fb(li,bad,h,more){var f=li.querySelector('.fb');f.hidden=false;f.className='fb'+(bad?' bad':'');f.innerHTML=h+(more&&f.dataset.c?' '+f.dataset.c:'')}
var norm=function(s){return s.toLowerCase().normalize('NFC').replace(/[.,!?…:;"'„“”‚‘’()–-]/g,' ').replace(/\s+/g,' ').trim()},bare=function(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'')};
var esc=function(s){return s.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})};
document.addEventListener('click',function(e){var x=e.target.closest('button');if(!x)return;var li=x.closest('.ex');
if(x.closest('.op')){var g=x.hasAttribute('data-a');$('button',x.parentNode).forEach(function(z){z.disabled=true;if(z.hasAttribute('data-a'))z.classList.add('y')});if(!g)x.classList.add('n');score(g);
fb(li,!g,g?'<b>'+T.ok+'</b>':'<b>'+T.no+'</b> <span class="cz">'+x.parentNode.querySelector('[data-a]').innerHTML+'</span>'+(/[.!?…]$/.test(x.parentNode.querySelector('[data-a]').textContent)?'':'.'),1)}
else if(x.closest('.in'))check(li);
else if(x.closest('.let')){var i=li.querySelector('input'),p=i.selectionStart==null?i.value.length:i.selectionStart,q=i.selectionEnd==null?p:i.selectionEnd;i.value=i.value.slice(0,p)+x.textContent+i.value.slice(q);i.focus();i.setSelectionRange(p+1,p+1)}
else if(x.dataset.show!=null){var A=JSON.parse(li.dataset.a);fb(li,true,'<b>'+T.no+'</b> <span class="cz" lang="cs">'+esc(A[0])+'</span>'+(/[.!?…]$/.test(A[0])?'':'.'),1);end(li)}
else if(x.id==='fin'){var D=get('c60-done',[]),d=+x.dataset.d,k=D.indexOf(d);k<0?D.push(d):D.splice(k,1);put('c60-done',D);fin()}});
function end(li){li.dataset.end=1;li.querySelector('input').disabled=true;li.querySelector('.go').disabled=true;var l=li.querySelector('.let');if(l)l.remove()}
function check(li){if(li.dataset.end)return;var i=li.querySelector('input'),v=norm(i.value),A=JSON.parse(li.dataset.a);if(!v){i.focus();return}
var ok=A.some(function(z){return norm(z)===v});if(!li.dataset.try){li.dataset.try=1;score(ok)}
i.classList.toggle('y',ok);i.classList.toggle('n',!ok);
if(ok){fb(li,false,'<b>'+T.ok+'</b> <span class="cz" lang="cs">'+esc(A[0])+'</span>',1);end(li);return}
var near=A.some(function(z){return bare(norm(z))===bare(v)});fb(li,true,'<b>'+(near?T.dia:T.again)+'</b> <button type="button" data-show>'+T.show+'</button>')}
document.addEventListener('focusin',function(e){if(!e.target.matches('.in input'))return;var li=e.target.closest('.ex');if(li.querySelector('.let'))return;$('.let').forEach(function(z){z.remove()});var d=document.createElement('div');d.className='let';'áčďéěíňóřšťúůýž'.split('').forEach(function(c){var b=document.createElement('button');b.type='button';b.textContent=c;b.addEventListener('mousedown',function(e){e.preventDefault()});d.appendChild(b)});li.querySelector('.in').after(d)});
document.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.matches('.in input'))check(e.target.closest('.ex'))});
var C=$('.chk input'),cs=get(K+'-c',[]);C.forEach(function(c,i){c.checked=!!cs[i];c.addEventListener('change',function(){put(K+'-c',C.map(function(z){return z.checked?1:0}))})});
function fin(){var f=document.getElementById('fin');if(!f)return;var on=get('c60-done',[]).indexOf(+f.dataset.d)>=0;f.classList.toggle('d',on);f.setAttribute('aria-pressed',on);if(!f.dataset.l)f.dataset.l=f.textContent;f.textContent=(on?'✓ ':'')+f.dataset.l}
fin()})();
