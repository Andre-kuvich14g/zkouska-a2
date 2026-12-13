// Promo thumbnails: node thumb_pr.js pr01 scene -> yt-upload/thumb_test/pr01_{a,b,c}.jpg + yt-upload/pr01.jpg
const { chromium } = require('playwright'); const fs = require('fs');
const id = process.argv[2] || 'pr01'; const ROOT = '/home/claude/zkouska-a2';
const SRC = 'data:image/png;base64,' + fs.readFileSync(`${ROOT}/tools/yt/scenes/${process.argv[3] || 'v36'}.png`).toString('base64');
const base = `*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.sc{position:absolute;right:-30px;top:0;width:720px;height:720px;object-fit:cover}.fade{position:absolute;inset:0}
.chip{display:inline-block;font-weight:900;font-size:30px;padding:8px 20px;border-radius:12px;letter-spacing:1px}
.stamp{position:absolute;font-weight:900;border:10px solid #e11d2a;color:#e11d2a;border-radius:18px;padding:6px 22px;transform:rotate(-10deg);background:rgba(255,255,255,.94);letter-spacing:2px}
.t{position:absolute;left:44px;font-weight:900;line-height:.92;letter-spacing:-2px}`;
const V = {
 a: `<body style="background:#9a2a0c"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#9a2a0c 52%,rgba(154,42,12,0) 72%)"></div>
 <div class="t" style="top:40px"><span class="chip" style="background:#ffd500;color:#9a2a0c">🔥 NOVINKA · OD 18. 12.</span></div>
 <div class="t" style="top:120px;font-size:124px;color:#fff">REÁLNÁ<br><span style="color:#ffd500">ZKOUŠKA</span><br>2026</div>
 <div class="t" style="top:520px;font-size:46px;color:#fff;letter-spacing:0">Témata, která lidé<br>opravdu dostali</div>
 <div class="stamp" style="right:40px;top:580px;font-size:50px">10 VARIANT</div></body>`,
 b: `<body style="background:#0f2a5c"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#0f2a5c 52%,rgba(15,42,92,0) 72%)"></div>
 <div class="t" style="top:40px"><span class="chip" style="background:#ff7a1a;color:#fff">ZKOUŠKA A2 · TRVALÝ POBYT</span></div>
 <div class="t" style="top:125px;font-size:104px;color:#fff">CO SE<br><span style="color:#ffd500">OPRAVDU</span><br>PTAJÍ?</div>
 <div class="t" style="top:500px;font-size:50px;color:#fff;letter-spacing:0">Mluvení + Psaní · 2026</div>
 <div class="stamp" style="right:40px;top:580px;font-size:50px">REÁLNÁ TÉMATA</div></body>`,
 c: `<body style="background:#fff8d6"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#fff8d6 50%,rgba(255,248,214,0) 70%)"></div>
 <div class="t" style="top:40px"><span class="chip" style="background:#9a2a0c;color:#fff">40 TÉMAT + 10 REÁLNÝCH</span></div>
 <div class="t" style="top:125px;font-size:116px;color:#0f2a5c">MIX<br><span style="color:#c4342b">OTÁZEK</span><br>A2</div>
 <div class="t" style="top:515px;font-size:46px;color:#0f2a5c;letter-spacing:0">+ ukázka Reálné zkoušky</div>
 <div class="stamp" style="right:40px;top:580px;font-size:50px">2026</div></body>`};
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
 fs.mkdirSync(`${ROOT}/yt-upload/thumb_test`, { recursive: true });
 for (const k of Object.keys(V)) { await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${base}</style></head>${V[k]}</html>`); await pg.waitForTimeout(150);
  await pg.screenshot({ path: `${ROOT}/yt-upload/thumb_test/${id}_${k}.jpg`, type: 'jpeg', quality: 90 }); }
 fs.copyFileSync(`${ROOT}/yt-upload/thumb_test/${id}_a.jpg`, `${ROOT}/yt-upload/${id}.jpg`); await b.close(); console.log('ok', id); })();
