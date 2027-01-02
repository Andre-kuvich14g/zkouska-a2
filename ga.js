/* Google Analytics лише після згоди (localStorage ga-consent = yes, банер на головній). Для сторінок без власного gtag. */
(function(){var c=null;try{c=localStorage.getItem('ga-consent')}catch(e){}
if(c!=='yes'||window.gtag)return;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
gtag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});gtag('js',new Date());gtag('config','G-YMHXGCMMH4');
var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-YMHXGCMMH4';document.head.appendChild(s);
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.href,n=/t\.me\//.test(h)?'click_telegram':/youtu/.test(h)?'click_youtube':/\/kurz\//.test(h)?'click_kurz':'';if(n)gtag('event',n,{page:location.pathname})})})();
