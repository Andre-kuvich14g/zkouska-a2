// Обкладинка «Sváteční zkouška A2» (5.12.2026): node thumb_bx.js <id> "<TITLE1>" "<TITLE2>" "<sub>" <om1,om2,om3> [bg] -> yt-upload/<id>.jpg
const { chromium } = require('playwright'); const fs = require('fs');
const [id, t1, t2, sub, oms, bg = '#b71c1c'] = process.argv.slice(2);
const OM = '/home/claude/zkouska-a2/img/om/';
const svg = c => 'data:image/svg+xml;base64,' + fs.readFileSync(OM + c + '.svg').toString('base64');
const [a, b, c] = oms.split(',');
const snow = Array.from({ length: 70 }, (_, i) => { const h = Math.sin(i * 12.9898) * 43758.5453, g = Math.sin(i * 78.233) * 12345.678; const x = Math.floor((h - Math.floor(h)) * 1280), y = Math.floor((g - Math.floor(g)) * 720), r = 3 + (i * 7) % 6; return `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" opacity=".${3 + i % 5}"/>`; }).join('');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;background:radial-gradient(circle at 75% 40%,#e53935,${bg} 70%);position:relative;color:#fff}
.sn{position:absolute;inset:0}.chip{position:absolute;left:44px;top:40px;font-weight:900;font-size:32px;padding:10px 22px;border-radius:14px;background:#ffd500;color:#7a0d0d;letter-spacing:1px}
.t{position:absolute;left:44px;top:120px;font-weight:900;font-size:118px;line-height:.92;letter-spacing:-3px;text-shadow:0 6px 0 rgba(0,0,0,.25)}
.t span{display:block}.t .y{color:#ffd500}
.s{position:absolute;left:44px;bottom:118px;font-size:40px;font-weight:800;background:#fff;color:#b71c1c;padding:10px 24px;border-radius:14px}
.b{position:absolute;left:44px;bottom:40px;font-size:34px;font-weight:800;color:#fff}
.m{position:absolute;right:20px;top:60px;width:470px}.a{position:absolute;right:400px;bottom:30px;width:230px;transform:rotate(-8deg)}.c{position:absolute;right:30px;bottom:10px;width:260px;transform:rotate(8deg)}
.stamp{position:absolute;right:40px;top:30px;font-weight:900;font-size:44px;border:8px solid #ffd500;color:#ffd500;border-radius:16px;padding:4px 18px;transform:rotate(10deg)}</style></head>
<body><svg class="sn" width="1280" height="720">${snow}</svg><div class="chip">🎁 BONUS · TRVALÝ POBYT A2</div>
<div class="t"><span>${t1}</span><span class="y">${t2}</span></div><div class="s">${sub}</div><div class="b">Poslech + Psaní + Mluvení · celý test</div>
<img class="m" src="${svg(a)}"><img class="a" src="${svg(b)}"><img class="c" src="${svg(c)}"><div class="stamp">CELÝ TEST</div></body></html>`;
(async () => { const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1280, height: 720 } });
  await pg.setContent(html); await pg.waitForTimeout(150);
  await pg.screenshot({ path: `/home/claude/zkouska-a2/yt-upload/${id}.jpg`, type: 'jpeg', quality: 90 }); await br.close(); console.log('ok', id); })();
