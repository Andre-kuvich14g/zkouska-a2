// Обкладинки «Reálná zkouška 2026»: node thumb_rz.js <N 1-10> "<téma1 · téma2>" scene -> yt-upload/thumb_test/zk{60+N}_{a,b}.jpg + yt-upload/zk{60+N}.jpg
const { chromium } = require('playwright'); const fs = require('fs');
const N = +process.argv[2]; const BADGE = process.argv[5] || ('VARIANTA ' + process.argv[2]); const CHIP = process.argv[6] || '🔥 TÉMATA Z REÁLNÉ ZKOUŠKY'; const id = 'zk' + (60 + N); const topics = process.argv[3] || ''; const ROOT = '/home/claude/zkouska-a2';
const SRC = 'data:image/png;base64,' + fs.readFileSync(`${ROOT}/tools/yt/scenes/${process.argv[4] || 'v36'}.png`).toString('base64');
const base = `*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.sc{position:absolute;right:-30px;top:0;width:720px;height:720px;object-fit:cover}.fade{position:absolute;inset:0}
.chip{display:inline-block;font-weight:900;font-size:30px;padding:8px 20px;border-radius:12px;letter-spacing:1px}
.stamp{position:absolute;font-weight:900;border:10px solid #ffd500;color:#9a2a0c;border-radius:18px;padding:6px 22px;transform:rotate(-10deg);background:#ffd500;letter-spacing:2px}
.t{position:absolute;left:44px;font-weight:900;line-height:.92;letter-spacing:-2px}`;
const V = {
 a: `<body style="background:#9a2a0c"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#9a2a0c 52%,rgba(154,42,12,0) 72%)"></div>
 <div class="t" style="top:40px"><span class="chip" style="background:#ffd500;color:#9a2a0c">${CHIP}</span></div>
 <div class="t" style="top:125px;font-size:118px;color:#fff">REÁLNÁ<br><span style="color:#ffd500">ZKOUŠKA</span><br>2026</div>
 <div class="t" style="top:520px;font-size:42px;color:#fff;letter-spacing:0;max-width:640px;line-height:1.1">${topics}</div>
 <div class="stamp" style="right:40px;top:585px;font-size:52px">${BADGE}</div></body>`,
 b: `<body style="background:#0f2a5c"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#0f2a5c 52%,rgba(15,42,92,0) 72%)"></div>
 <div class="t" style="top:40px"><span class="chip" style="background:#ff7a1a;color:#fff">ZKOUŠKA A2 · TRVALÝ POBYT 2026</span></div>
 <div class="t" style="top:125px;font-size:104px;color:#fff">CO LIDÉ<br><span style="color:#ffd500">OPRAVDU</span><br>DOSTALI</div>
 <div class="t" style="top:525px;font-size:44px;color:#fff;letter-spacing:0">Psaní + celé Mluvení</div>
 <div class="stamp" style="right:40px;top:585px;font-size:52px">${BADGE}</div></body>`};
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
 fs.mkdirSync(`${ROOT}/yt-upload/thumb_test`, { recursive: true });
 for (const k of Object.keys(V)) { await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${base}</style></head>${V[k]}</html>`); await pg.waitForTimeout(150);
  await pg.screenshot({ path: `${ROOT}/yt-upload/thumb_test/${id}_${k}.jpg`, type: 'jpeg', quality: 90 }); }
 fs.copyFileSync(`${ROOT}/yt-upload/thumb_test/${id}_a.jpg`, `${ROOT}/yt-upload/${id}.jpg`); await b.close(); console.log('ok', id); })();
