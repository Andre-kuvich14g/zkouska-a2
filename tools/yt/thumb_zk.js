// Обкладинки рубрики «Zkouška nanečisto» (1.12.2026): node thumb_zk.js <N> -> yt-upload/thumb_test/zkNN_{a,b,c}.jpg + yt-upload/zkNN.jpg (=a)
const { chromium } = require('playwright'); const fs = require('fs');
const N = +process.argv[2] || 1; const id = 'zk' + String(N).padStart(2, '0');
const ROOT = '/home/claude/zkouska-a2'; const SC = `file://${ROOT}/tools/yt/scenes/`;
const img = process.argv[3] || 'v20';
const SRC = 'data:image/png;base64,' + fs.readFileSync(`${ROOT}/tools/yt/scenes/${img}.png`).toString('base64');
const base = `*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}
.sc{position:absolute;right:-110px;top:0;width:720px;height:720px;object-fit:cover}
.fade{position:absolute;inset:0}
.chip{display:inline-block;font-weight:900;font-size:30px;padding:8px 20px;border-radius:12px;letter-spacing:1px}
.stamp{position:absolute;font-weight:900;border:10px solid #e11d2a;color:#e11d2a;border-radius:18px;padding:6px 22px;transform:rotate(-12deg);background:rgba(255,255,255,.92);letter-spacing:2px}
.t{position:absolute;left:44px;font-weight:900;line-height:.92;letter-spacing:-2px}`;
const BG = '#0f2a5c', FADE = `<div class="fade" style="background:linear-gradient(90deg,${BG} 56%,rgba(15,42,92,0) 74%)"></div>`;
const HEAD = (top, fs) => `<div class="t" style="top:${top}px;font-size:${fs}px;color:#fff">ZKOUŠKA <span style="color:#ffd500">A2</span></div>`;
const V = {
  a: `<body style="background:${BG}"><img class="sc" src="${SRC}">${FADE}
  <div class="t" style="top:40px"><span class="chip" style="background:#ffd500;color:${BG}">TRVALÝ POBYT · FORMÁT 2026</span></div>
  ${HEAD(120, 124)}
  <div class="t" style="top:265px;font-size:84px;color:#fff;letter-spacing:-1px">CELÁ<br>NANEČISTO</div>
  <div class="t" style="top:500px;font-size:46px;color:#fff;letter-spacing:0;display:flex;gap:14px">
    <span style="background:#22c55e;border-radius:14px;padding:6px 16px">✓ Psaní</span><span style="background:#22c55e;border-radius:14px;padding:6px 16px">✓ Mluvení</span></div>
  <div class="stamp" style="right:40px;top:590px;font-size:52px">VARIANTA ${N}</div></body>`,
  b: `<body style="background:${BG}"><img class="sc" src="${SRC}">${FADE}
  <div class="t" style="top:40px"><span class="chip" style="background:#fff;color:${BG}">TRVALÝ POBYT · VARIANTA ${N}</span></div>
  ${HEAD(118, 124)}
  <div class="t" style="top:255px;font-size:96px;color:#ffd500">PROJDETE?</div>
  <div style="position:absolute;left:44px;top:390px;display:flex;flex-direction:column;gap:16px">
    <div style="background:#fff;border-radius:22px;padding:8px 26px;font-size:76px;font-weight:900;color:#15803d;box-shadow:0 8px 0 rgba(0,0,0,.25)">✓ 24 / 40</div>
    <div style="background:rgba(255,255,255,.85);border-radius:22px;padding:4px 26px;font-size:52px;font-weight:900;color:#8b1e17;width:max-content"><s>✗ 23 / 40</s></div></div></body>`,
  c: `<body style="background:${BG}"><img class="sc" src="${SRC}">${FADE}
  <div class="t" style="top:40px"><span class="chip" style="background:#e11d2a;color:#fff">⏱ JAKO NA SKUTEČNÉ ZKOUŠCE</span></div>
  ${HEAD(120, 124)}
  <div class="t" style="top:262px;font-size:150px;color:#ffd500">9 MINUT</div>
  <div class="t" style="top:430px;font-size:66px;color:#fff;letter-spacing:-1px">= celý test<br>+ vzorové odpovědi</div>
  <div class="stamp" style="right:40px;top:590px;font-size:52px">VARIANTA ${N}</div></body>`,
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
