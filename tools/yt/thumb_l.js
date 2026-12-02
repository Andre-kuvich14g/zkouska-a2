// Обкладинка Poslech lNN з шаблону l04.jpg (2.12.2026): node tools/yt/thumb_l.js 5 19
const { chromium } = require('playwright'); const fs = require('fs');
const N = +process.argv[2], MIN = process.argv[3] || '20', ROOT = '/home/claude/zkouska-a2';
const BG = 'data:image/jpeg;base64,' + fs.readFileSync(`${ROOT}/tools/yt/scenes/l_tpl.jpg`).toString('base64');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0}body{width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif}
img{position:absolute;inset:0}.c{position:absolute;left:36px;top:262px;width:505px;height:76px;background:linear-gradient(90deg,#be185d 88%,rgba(190,24,93,0))}
.t{position:absolute;left:44px;top:255px;font-size:84px;font-weight:900;color:#ffd500;letter-spacing:-1px;text-shadow:0 5px 0 #8a1040}
.n{position:absolute;right:36px;top:34px;width:140px;height:60px;background:#1d2433;border-radius:12px;color:#ffd500;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center}</style></head>
<body><img src="${BG}"><div class="c"></div><div class="t">Č. ${N} · ${MIN} MIN</div><div class="n">${N}/20</div></body></html>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.setContent(html); await p.waitForTimeout(200);
  const id = 'l' + String(N).padStart(2, '0');
  await p.screenshot({ path: `${ROOT}/yt-upload/${id}.jpg`, type: 'jpeg', quality: 92 }); await b.close(); console.log('ok', id); })();
