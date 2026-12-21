// Обкладинка рубрики «Pasti češtiny pro Ukrajince»: node tools/yt/thumb_pt.js pt01 1 "pozor|позор" "život|живіт" -> yt-upload/thumb3/pt01.jpg
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const K = require('../thumb3/kit.js');
const [key, n, ...pairs] = process.argv.slice(2); const Y = path.join(__dirname, '..', '..', 'yt-upload');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const scene = K.svg(K.room('#fde4e4', '#f8c9c9', '#9c6435') + K.P.bang(1050, 150, .8) + K.DAN(860, 400, { arms: "point", mouth: "open", shirt: "#2f80ed", s: 1.4 }));
const html = `<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff;background:#fff}
.bg{position:absolute;right:-120px;top:0;height:720px;width:1280px}.bg svg{width:1280px;height:720px}
.p{position:absolute;inset:0;background:linear-gradient(90deg,#b91c1c 0,#b91c1c 640px,transparent 860px)}
.c{position:absolute;left:52px;top:44px;bottom:44px;width:720px;display:flex;flex-direction:column}
.t{align-self:flex-start;background:#ffd500;color:#16203a;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px}
.h{margin-top:30px;font-size:58px;font-weight:900;line-height:1.05;text-shadow:0 4px 0 rgba(0,0,0,.25)}
.pr{margin-top:26px;display:flex;align-items:center;gap:18px;font-size:84px;font-weight:900;line-height:1}
.pr b{color:#ffd500;text-shadow:0 6px 0 rgba(0,0,0,.3)}.pr i{font-style:normal;font-size:70px}.pr s{color:#ffe1e1;text-decoration-color:#ffd500;text-decoration-thickness:6px;font-size:64px}
.f{margin-top:auto;font-size:32px;font-weight:900;color:#ffd500}</style></head><body><div class="bg">${scene}</div><div class="p"></div>
<div class="c"><div class="t">ČEŠTINA PRO UKRAJINCE</div><div class="h">${n>1?"Dalších 15 slov,<br>která chápete špatně":"15 slov, která<br>chápete špatně"}</div>
${pairs.map(p => { const [a, b] = p.split('|'); return `<div class="pr"><b>${esc(a)}</b><i>≠</i><s>${esc(b)}</s></div>`; }).join('')}
<div class="f">🪤 PASTI ČEŠTINY · DÍL ${n}</div></div></body></html>`;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await pg.setContent(html); await pg.waitForTimeout(500);
  await pg.screenshot({ path: path.join(Y, 'thumb3', `${key}.jpg`), type: 'jpeg', quality: 90 }); await b.close(); console.log('ok', key); })();
