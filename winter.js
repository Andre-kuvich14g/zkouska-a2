/* Зимова/святкова тема сайту (20.12.2026). Діє до 14.01.2027 включно, потім вимикається сама.
   Сніг (canvas, без кліків), гірлянда вгорі, святкова стрічка з ціною курсу, кнопка ❄ для вимкнення снігу.
   Поважає prefers-reduced-motion і збереження трафіку; на телефонах менше сніжинок. */
(function () {
  try {
    var now = new Date();
    if (now < new Date('2026-12-01T00:00:00') || now > new Date('2027-01-14T23:59:59')) return;
    if (window.__winter) return; window.__winter = 1;
    var lang = (document.documentElement.lang || 'uk').slice(0, 2);
    var T = {
      uk: ['🎄 Веселих свят і щасливого Нового року!', 'Аудіокурс «Zkouška A2 do sluchátek» + 🔥 додатковий бонус «Reálná zkouška 2026» — 449 Kč до 6.01', 'Детальніше', 'Сніг: увімк./вимк.', 'Закрити'],
      ru: ['🎄 С праздниками и счастливого Нового года!', 'Аудиокурс «Zkouška A2 do sluchátek» + 🔥 додатковий дополнительный бонус «Reálná zkouška 2026» — 449 Kč до 6.01', 'Подробнее', 'Снег: вкл./выкл.', 'Закрыть'],
      en: ['🎄 Merry Christmas and a Happy New Year!', 'Audio course “Zkouška A2 do sluchátek” + 🔥 bonus “Reálná zkouška 2026” – 449 CZK until 6 Jan', 'Learn more', 'Snow on/off', 'Close'],
      vi: ['🎄 Giáng sinh vui vẻ và chúc mừng năm mới!', 'Khóa học audio “Zkouška A2 do sluchátek” + 🔥 quà “Reálná zkouška 2026” – 449 Kč đến 6/1', 'Xem thêm', 'Bật/tắt tuyết', 'Đóng'],
      cs: ['🎄 Veselé Vánoce a šťastný nový rok!', 'Audiokurz „Zkouška A2 do sluchátek“ + 🔥 bonus „Reálná zkouška 2026“ – 449 Kč do 6. 1.', 'Více', 'Sníh zap./vyp.', 'Zavřít']
    }[lang] || null;
    T = T || ['🎄 Веселих свят і щасливого Нового року!', 'Аудіокурс «Zkouška A2 do sluchátek» + 🔥 додатковий бонус «Reálná zkouška 2026» — 449 Kč до 6.01', 'Детальніше', 'Сніг: увімк./вимк.', 'Закрити'];
    var kurz = '/kurz/';
    if (now > new Date('2027-01-06T23:59:59')) {  // після різдвяної акції — стандартна ціна 499 Kč (до 14.01)
      var P = { uk: 'Аудіокурс «Zkouška A2 do sluchátek» — 499 Kč', ru: 'Аудиокурс «Zkouška A2 do sluchátek» — 499 Kč', en: 'Audio course “Zkouška A2 do sluchátek” – 499 CZK', vi: 'Khóa học audio “Zkouška A2 do sluchátek” – 499 Kč', cs: 'Audiokurz „Zkouška A2 do sluchátek“ – 499 Kč' };
      T[1] = P[lang] || P.uk; T[0] = T[0].replace(/^🎄/, '❄');
    }
    else {  // зворотний відлік до кінця різдвяної ціни (25.12)
      var dl = Math.ceil((new Date('2027-01-06T23:59:59') - now) / 864e5);
      var W = { uk: dl === 1 ? ' · останній день!' : ' · ще ' + dl + ' дн.', ru: dl === 1 ? ' · последний день!' : ' · ещё ' + dl + ' дн.', en: dl === 1 ? ' · last day!' : ' · ' + dl + ' days left', vi: dl === 1 ? ' · ngày cuối!' : ' · còn ' + dl + ' ngày', cs: dl === 1 ? ' · poslední den!' : ' · ještě ' + dl + ' dní' };
      if (dl >= 1) T[1] += (W[lang] || W.uk);
    }
    var LS = function (k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } };

    var css = '' +
      '.wn-garland{position:relative;height:22px;overflow:hidden;pointer-events:none;z-index:5}' +
      '.wn-garland svg{display:block;width:100%;height:22px}' +
      '.wn-garland .b{animation:wnBlink 2.4s ease-in-out infinite}' +
      '.wn-garland .b:nth-child(3n){animation-delay:.8s}.wn-garland .b:nth-child(3n+1){animation-delay:1.6s}' +
      '@keyframes wnBlink{0%,100%{opacity:1}50%{opacity:.35}}' +
      '.wn-strip{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 12px;padding:8px 40px 8px 14px;position:relative;' +
      'background:linear-gradient(90deg,#0f3d2e,#14532d 45%,#7f1d1d);color:#fff;font:600 14px/1.35 "IBM Plex Sans",system-ui,sans-serif;text-align:center}' +
      '.wn-strip b{font-family:Bitter,Georgia,serif;font-weight:700}' +
      '.wn-strip a{color:#ffe08a;text-decoration:underline;text-underline-offset:3px}' +
      '.wn-strip .x{position:absolute;right:6px;top:50%;transform:translateY(-50%);background:transparent;border:0;color:#fff;font-size:18px;cursor:pointer;padding:6px;line-height:1}' +
      '.wn-strip .x:focus-visible,.wn-btn:focus-visible{outline:2px solid #ffe08a;outline-offset:2px}' +
      '.wn-btn{position:fixed;left:12px;bottom:12px;z-index:60;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.6);' +
      'background:rgba(20,83,45,.92);color:#fff;font-size:20px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25)}' +
      '.wn-snow{position:fixed;inset:0;pointer-events:none;z-index:50}' +
      '.brand b{position:relative}.brand b::after{content:" 🎄";font-size:.9em}' +
      '@media (max-width:600px){.wn-strip .t2{display:none}.wn-strip{font-size:13px}}' +
      '.hx{position:relative}.hx::after{content:"";position:absolute;left:0;right:38%;bottom:0;height:22px;-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent);mask-image:linear-gradient(90deg,#000 80%,transparent);pointer-events:none;overflow:hidden;z-index:0;border-radius:0 0 inherit inherit;' +
      'background:radial-gradient(36px 20px at 6% 100%,#fff 98%,transparent) ,radial-gradient(52px 22px at 18% 100%,#fff 98%,transparent),radial-gradient(44px 20px at 31% 100%,#fff 98%,transparent),' +
      'radial-gradient(60px 23px at 45% 100%,#fff 98%,transparent),radial-gradient(44px 20px at 58% 100%,#fff 98%,transparent),radial-gradient(56px 22px at 71% 100%,#fff 98%,transparent),' +
      'radial-gradient(40px 20px at 84% 100%,#fff 98%,transparent),radial-gradient(52px 21px at 96% 100%,#fff 98%,transparent),linear-gradient(#fff,#fff) bottom/100% 7px no-repeat;opacity:.95}' +
      '@media print{.wn-garland,.wn-strip,.wn-btn,.wn-snow{display:none!important}}';
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

    // Гірлянда
    var colors = ['#e11d48', '#f59e0b', '#22c55e', '#3b82f6', '#a855f7'];
    var n = 40, w = 1000, bulbs = '';
    for (var i = 0; i < n; i++) {
      var x = 12 + i * (w - 24) / (n - 1), y = 7 + 4 * Math.sin(i * Math.PI / 4.5);
      bulbs += '<g class="b"><ellipse cx="' + x.toFixed(1) + '" cy="' + (y + 6).toFixed(1) + '" rx="3.6" ry="5" fill="' + colors[i % 5] + '"/></g>';
    }
    var path = 'M0,7 ' + Array.from({ length: 41 }, function (_, k) { var x = k * w / 40; return 'L' + x.toFixed(1) + ',' + (7 + 4 * Math.sin(k * Math.PI / 4.5)).toFixed(1); }).join(' ');
    var g = document.createElement('div'); g.className = 'wn-garland'; g.setAttribute('aria-hidden', 'true');
    g.innerHTML = '<svg viewBox="0 0 1000 22" preserveAspectRatio="none"><path d="' + path + '" fill="none" stroke="#2f3e36" stroke-width="1.2"/>' + bulbs + '</svg>';

    // Святкова стрічка (можна закрити; не показуємо на сторінці оплати)
    var onPay = /\/kurz\/koupit/.test(location.pathname);
    var strip = null;
    if (!onPay && LS('wn-strip-off') !== '1') {
      strip = document.createElement('div'); strip.className = 'wn-strip'; strip.setAttribute('role', 'note');
      strip.innerHTML = '<b>' + T[0] + '</b><span><span class="t2">' + T[1] + ' · </span><a href="' + kurz + '?utm_source=site&utm_medium=winter_strip">' + T[2] + ' →</a></span>' +
        '<button class="x" type="button" aria-label="' + T[4] + '">×</button>';
      strip.querySelector('.x').addEventListener('click', function () { strip.remove(); LS('wn-strip-off', '1'); });
    }
    document.body.insertBefore(g, document.body.firstChild);
    if (strip) document.body.insertBefore(strip, document.body.firstChild);

    // Сніг
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var save = navigator.connection && navigator.connection.saveData;
    var btn = document.createElement('button'); btn.className = 'wn-btn'; btn.type = 'button'; btn.textContent = '❄'; btn.title = T[3]; btn.setAttribute('aria-label', T[3]);
    document.body.appendChild(btn);
    var cv = null, ctx, flakes = [], raf = 0, W = 0, H = 0;
    function size() { W = cv.width = innerWidth; H = cv.height = innerHeight; }
    function mk(top) { var r = Math.random(); return { x: Math.random() * W, y: top ? -10 : Math.random() * H, r: 1 + r * 2.6, s: .35 + r * .9, d: Math.random() * 6.28, a: .55 + Math.random() * .4 }; }
    function start() {
      if (cv) return;
      cv = document.createElement('canvas'); cv.className = 'wn-snow'; cv.setAttribute('aria-hidden', 'true'); document.body.appendChild(cv);
      ctx = cv.getContext('2d'); size(); addEventListener('resize', size);
      var count = innerWidth < 700 ? 28 : 55; flakes = []; for (var i = 0; i < count; i++) flakes.push(mk(false));
      (function loop() {
        if (document.hidden) { raf = requestAnimationFrame(loop); return; }
        ctx.clearRect(0, 0, W, H);
        for (var i = 0; i < flakes.length; i++) {
          var f = flakes[i]; f.y += f.s; f.d += .01; f.x += Math.sin(f.d) * .4;
          if (f.y > H + 5) flakes[i] = mk(true);
          ctx.beginPath(); ctx.fillStyle = 'rgba(214,228,247,' + f.a + ')'; ctx.shadowColor = 'rgba(70,100,150,.75)'; ctx.shadowBlur = 3;
          ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fill();
        }
        raf = requestAnimationFrame(loop);
      })();
    }
    function stop() { if (!cv) return; cancelAnimationFrame(raf); removeEventListener('resize', size); cv.remove(); cv = null; }
    var on = LS('wn-snow') !== '0' && !reduce && !save;
    if (on) start();
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    btn.addEventListener('click', function () { on = !on; LS('wn-snow', on ? '1' : '0'); btn.setAttribute('aria-pressed', on ? 'true' : 'false'); on ? start() : stop(); });
  } catch (e) { }
})();
