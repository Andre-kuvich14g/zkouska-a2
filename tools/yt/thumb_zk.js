// Обкладинки рубрики «Zkouška nanečisto» (1.12.2026): node thumb_zk.js <N> -> yt-upload/thumb_test/zkNN_{a,b,c}.jpg + yt-upload/zkNN.jpg (=a)
const { chromium } = require('playwright'); const fs = require('fs');
const N = +process.argv[2] || 1; const id = 'zk' + String(N).padStart(2, '0');
const ROOT = '/home/claude/zkouska-a2'; const SC = `file://${ROOT}/tools/yt/scenes/`;
const img = process.argv[3] || 'v20';
const SRC = 'data:image/png;base64,' + fs.readFileSync(`${ROOT}/tools/yt/scenes/${img}.png`).toString('base64');
const base = `*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.sc{position:absolute;right:-30px;top:0;width:720px;height:720px;object-fit:cover}
.fade{position:absolute;inset:0}
.chip{display:inline-block;font-weight:900;font-size:30px;padding:8px 20px;border-radius:12px;letter-spacing:1px}
.stamp{position:absolute;font-weight:900;border:10px solid #e11d2a;color:#e11d2a;border-radius:18px;padding:6px 22px;transform:rotate(-12deg);background:rgba(255,255,255,.92);letter-spacing:2px}
.t{position:absolute;left:44px;font-weight:900;line-height:.92;letter-spacing:-2px}`;
const V = {
  a: `<body style="background:#0f2a5c"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#0f2a5c 52%,rgba(15,42,92,.0) 72%)"></div>
  <div class="t" style="top:40px"><span class="chip" style="background:#ffd500;color:#0f2a5c">TRVALÝ POBYT · FORMÁT 2026</span></div>
  <div class="t" style="top:118px;font-size:128px;color:#fff">CELÁ<br><span style="color:#ffd500">ZKOUŠKA</span><br>A2</div>
  <div class="t" style="top:520px;font-size:58px;color:#fff;letter-spacing:0">Uděláte ji? <span style="background:#22c55e;border-radius:14px;padding:0 14px">✓ body</span></div>
  <div class="stamp" style="right:40px;top:590px;font-size:52px">NANEČISTO · ${N}</div></body>`,
  b: `<body style="background:#c4342b"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#c4342b 50%,rgba(196,52,43,0) 70%)"></div>
  <div class="t" style="top:40px"><span class="chip" style="background:#fff;color:#c4342b">ZKOUŠKA A2 · TRVALÝ POBYT</span></div>
  <div class="t" style="top:120px;font-size:112px;color:#fff">PROJDETE?</div>
  <div style="position:absolute;left:44px;top:290px;display:flex;flex-direction:column;gap:18px">
    <div style="background:#fff;border-radius:22px;padding:10px 28px;font-size:84px;font-weight:900;color:#15803d;box-shadow:0 8px 0 rgba(0,0,0,.2)">✓ 24 / 40</div>
    <div style="background:rgba(255,255,255,.85);border-radius:22px;padding:6px 28px;font-size:58px;font-weight:900;color:#8b1e17;width:max-content"><s>✗ 23 / 40</s></div></div>
  <div class="t" style="top:640px;font-size:40px;color:#ffd500;letter-spacing:0">Celá ústní zkouška + psaní</div></body>`,
  c: `<body style="background:#fff8d6"><img class="sc" src="${SRC}"><div class="fade" style="background:linear-gradient(90deg,#fff8d6 50%,rgba(255,248,214,0) 70%)"></div>
  <div class="t" style="top:40px"><span class="chip" style="background:#1f4e9c;color:#fff">ZKOUŠKA A2 NANEČISTO</span></div>
  <div class="t" style="top:120px;font-size:190px;color:#c4342b;font-variant-numeric:tabular-nums">12:00</div>
  <div class="t" style="top:330px;font-size:104px;color:#0f2a5c">CELÝ TEST<br>JAKO NA<br>ZKOUŠCE</div>
  <div class="stamp" style="right:50px;top:590px;font-size:50px">VARIANTA ${N}</div></body>`,
};
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
  fs.mkdirSync(`${ROOT}/yt-upload/thumb_test`, { recursive: true });
  for (const k of Object.keys(V)) {
    await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${base}</style></head>${V[k]}</html>`);
    await pg.waitForTimeout(150);
    await pg.screenshot({ path: `${ROOT}/yt-upload/thumb_test/${id}_${k}.jpg`, type: 'jpeg', quality: 90 });
  }
  fs.copyFileSync(`${ROOT}/yt-upload/thumb_test/${id}_a.jpg`, `${ROOT}/yt-upload/${id}.jpg`);
  await b.close(); console.log('ok', id);
})();
