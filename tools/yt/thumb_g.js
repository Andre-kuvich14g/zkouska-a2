// Обкладинки Reálná zkouška v3 (серія G/A–H): node thumb_g.js <id> <scene> "<L1>|<L2>|<L3>" "<sub>" "<badge>" -> yt-upload/thumb_test/<id>_{a,b,c}.jpg + yt-upload/<id>.jpg
const { chromium } = require('playwright'); const fs = require('fs'); const ROOT = '/home/claude/zkouska-a2';
const [id, scn, lines, sub, badge] = process.argv.slice(2); const [l1, l2, l3] = lines.split('|');
const svgf = `${ROOT}/tools/yt/scenes/full/${scn}.svg`;
const SC = fs.readFileSync(svgf, 'utf8').replace(/width="1280" height="720"/, 'width="1280" height="720" preserveAspectRatio="xMidYMid slice"');
const base = `*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.sc{position:absolute;left:0;top:0;width:1280px;height:720px}.sc svg{width:1280px;height:720px}.fade{position:absolute;inset:0}
.chip{display:inline-block;font-weight:900;font-size:32px;padding:10px 22px;border-radius:14px;letter-spacing:1px}
.stamp{position:absolute;font-weight:900;border-radius:18px;padding:8px 24px;transform:rotate(-8deg);letter-spacing:1px;box-shadow:0 8px 0 rgba(0,0,0,.25)}
.t{position:absolute;left:44px;font-weight:900;line-height:.95;letter-spacing:-2px;text-shadow:0 6px 0 rgba(0,0,0,.25)}`;
const V = {
 a: ['#9a2a0c', '#ffd500', '#9a2a0c', '#ffd500', '#9a2a0c'],
 b: ['#0f2a5c', '#ff7a1a', '#fff', '#ffd500', '#0f2a5c'],
 c: ['#14532d', '#ffd500', '#14532d', '#ffd500', '#14532d'] };
const page = ([bg, chipBg, chipFg, acc, stFg]) => `<body style="background:${bg}"><div class="sc">${SC}</div><div class="fade" style="background:linear-gradient(90deg,${bg} 40%,${bg}aa 50%,rgba(0,0,0,0) 57%)"></div>
 <div class="t" style="top:38px"><span class="chip" style="background:${chipBg};color:${chipFg}">🔥 REÁLNÁ ZKOUŠKA 2026</span></div>
 <div class="t" style="top:130px;font-size:${l2.length > 9 ? 96 : 112}px;color:#fff">${l1}<br><span style="color:${acc}">${l2}</span><br>${l3}</div>
 <div class="t" style="top:520px;font-size:40px;color:#fff;letter-spacing:0;max-width:600px;line-height:1.12;text-shadow:none">${sub}</div>
 <div class="stamp" style="right:36px;top:596px;font-size:46px;background:${acc};color:${stFg}">${badge}</div></body>`;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
 fs.mkdirSync(`${ROOT}/yt-upload/thumb_test`, { recursive: true });
 for (const [k, c] of Object.entries(V)) { await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${base}</style></head>${page(c)}</html>`); await pg.waitForTimeout(150);
  await pg.screenshot({ path: `${ROOT}/yt-upload/thumb_test/${id}_${k}.jpg`, type: 'jpeg', quality: 90 }); }
 fs.copyFileSync(`${ROOT}/yt-upload/thumb_test/${id}_a.jpg`, `${ROOT}/yt-upload/${id}.jpg`); await b.close(); console.log('ok', id); })();
