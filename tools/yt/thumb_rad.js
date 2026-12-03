// Обкладинка «Čeština A2 do sluchátek (rádio)»: node tools/yt/thumb_rad.js rad_m1 'MLUVENÍ 1' '25 TÉMAT' '42 MIN'
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [key, part, n, min] = process.argv.slice(2); const Y = path.join(__dirname, '..', '..', 'yt-upload');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff;background:radial-gradient(circle at 78% 50%,#3b5bdb 0,#1e2a78 45%,#10173f 100%)}
.w{position:absolute;right:70px;top:110px;font-size:400px;line-height:1;filter:drop-shadow(0 20px 30px rgba(0,0,0,.4))}
.wave{position:absolute;right:40px;bottom:70px;display:flex;gap:12px;align-items:flex-end}.wave i{display:block;width:18px;border-radius:9px;background:#ffd500}
.c{position:absolute;left:60px;top:50px;bottom:50px;width:700px;display:flex;flex-direction:column}
.t{align-self:flex-start;background:#ffd500;color:#16203a;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px}
.h{margin-top:auto;font-size:92px;font-weight:900;line-height:1;letter-spacing:-2px;color:#ffd500;text-shadow:0 6px 0 rgba(0,0,0,.3)}
.l{white-space:nowrap;font-size:58px;font-weight:900;margin-top:16px;text-shadow:0 4px 0 rgba(0,0,0,.25)}
.f{margin-top:auto;display:flex;gap:16px}.f b{font-size:40px;font-weight:900;background:#fff;color:#1e2a78;padding:6px 18px;border-radius:12px}</style></head><body>
<div class="w">🎧</div><div class="wave">${[40,90,60,130,80,150,70,110,50,90,40].map(h=>`<i style="height:${h}px"></i>`).join('')}</div>
<div class="c"><div class="t">ZKOUŠKA A2 · TRVALÝ POBYT</div><div class="h">DO SLUCHÁTEK</div><div class="l">${part} · ${process.argv[6]||"otázky + vzory"}</div><div class="f"><b>${n}</b><b>${min}</b><b>🚗 🚶 🏠</b></div></div></body></html>`;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await pg.setContent(html); await pg.waitForTimeout(500); const out = path.join(Y, `${key}.jpg`);
  await pg.screenshot({ path: out, type: 'jpeg', quality: 90 }); fs.mkdirSync(path.join(Y, 'thumb3'), { recursive: true }); fs.copyFileSync(out, path.join(Y, 'thumb3', `${key}.jpg`));
  await b.close(); console.log('ok', out); })();
