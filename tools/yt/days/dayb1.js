// Reálná v3 · B1 «Zkoušející nesouhlasí 1–4» (Mluvení 4) + D1 «Otázky, které padly: Zdraví + Jídlo» (Mluvení 1). node tools/yt/scenes.js b1
const K = require('../../thumb3/kit.js');
const { P, DAN, MIA, KID, EXA, room, outdoor, svg, INK, T, txt, bubble, sun, cloud } = K;
const bus = (x, y, s = 1, c = '#1f5fbf', n = 'BRATISLAVA') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/>${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
const lamp = (x, y, s = 1) => T(x, y, s, 0, `<circle cx="0" cy="-40" r="120" fill="#fff6a8" opacity=".55"/><path d="M-70 0 L-40 -90 H40 L70 0Z" fill="#ffd500" stroke="${INK}" stroke-width="6"/><rect x="-6" y="0" width="12" height="260" fill="${INK}"/><ellipse cx="0" cy="265" rx="60" ry="14" fill="${INK}"/>`);
const tv = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-150" y="-100" width="300" height="190" rx="14" fill="${INK}"/><rect x="-136" y="-88" width="272" height="164" rx="8" fill="#5ab0ff"/><path d="M-136 40 Q-60 -20 0 30 T136 10 V76 H-136Z" fill="#2bb673"/><rect x="-40" y="90" width="80" height="30" fill="${INK}"/><rect x="-80" y="118" width="160" height="12" rx="6" fill="${INK}"/>`);
const racket = (x, y, s = 1) => T(x, y, s, -30, `<ellipse cx="0" cy="-70" rx="60" ry="80" fill="none" stroke="#e63946" stroke-width="12"/><path d="M-50 -70 H50 M0 -145 V5 M-40 -110 H40 M-40 -30 H40 M-25 -140 V0 M25 -140 V0" stroke="#c9c9c9" stroke-width="3"/><rect x="-10" y="8" width="20" height="110" rx="8" fill="${INK}"/>`) + `<circle cx="${x + 110 * s}" cy="${y + 40 * s}" r="${28 * s}" fill="#d7f03b" stroke="${INK}" stroke-width="5"/>`;
const pool = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="-60" width="400" height="180" rx="20" fill="#5ac8fa" stroke="${INK}" stroke-width="6"/>${[0, 50, 100].map(d => `<path d="M-180 ${-20 + d} q25 -18 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>`).join('')}<path d="M150 -60 V-170 M190 -60 V-170 M150 -140 H190 M150 -100 H190" stroke="#9aa4b8" stroke-width="10"/>`);
const pot = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-120 -40 H120 L100 80 Q0 110 -100 80Z" fill="#9aa4b8" stroke="${INK}" stroke-width="6"/><rect x="-140" y="-56" width="280" height="24" rx="12" fill="#6b7280" stroke="${INK}" stroke-width="5"/><path d="M-40 -90 q10 -30 0 -50 M10 -90 q10 -30 0 -50 M60 -90 q10 -30 0 -50" stroke="#c9c9c9" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-60 -60 L-40 -110 H40 L60 -60Z" fill="#fff" stroke="${INK}" stroke-width="5"/>`);
const stadium = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="40" rx="260" ry="110" fill="#c9c9c9" stroke="${INK}" stroke-width="6"/><ellipse cx="0" cy="40" rx="200" ry="70" fill="#4caf50" stroke="${INK}" stroke-width="5"/><path d="M0 -30 V110" stroke="#fff" stroke-width="5"/><circle cx="0" cy="40" r="26" fill="none" stroke="#fff" stroke-width="5"/>${[-220, 220].map(lx => `<rect x="${lx - 6}" y="-150" width="12" height="160" fill="${INK}"/><rect x="${lx - 36}" y="-170" width="72" height="34" rx="6" fill="#ffd500" stroke="${INK}" stroke-width="4"/>`).join('')}`);
const OPTR = (bg) => room(...bg);
const BG = [['#e9f6ff', '#d0ecff', '#9aa4b8'], ['#fff6e0', '#ffe3a8', '#9c6435'], ['#e8fff0', '#c8f2d6', '#5aa77a'], ['#eef3ff', '#cfdcff', '#7d8fb8']];
const OPT = {
  b1a_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.train(470, 380, 1.1)),
  b1a_o2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + bus(400, 360, .9)),
  b1a_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.car(420, 420, 1.4, '#e63946')),
  b1o_o1: () => svg(OPTR(BG[1]) + lamp(640, 300, 1.1)),
  b1o_o2: () => svg(OPTR(BG[1]) + P.plant(640, 470, 1.4)),
  b1o_o3: () => svg(OPTR(BG[1]) + tv(640, 380, 1.2)),
  b1k_o1: () => svg(outdoor() + racket(600, 360, 1.3)),
  b1k_o2: () => svg(OPTR(BG[0]) + pool(640, 420, 1)),
  b1k_o3: () => svg(OPTR(BG[2]) + pot(640, 420, 1)),
  b1s_o1: () => svg(OPTR(BG[3]) + P.dumbbell(640, 420, 1.6, -15)),
  b1s_o2: () => svg(OPTR(BG[0]) + pool(640, 420, 1)),
  b1s_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + stadium(640, 400, .95)),
};
const SC = {
  // B1: екзаменаторка не погоджується
  b1s0: () => svg(room('#e6efff', '#c9dbff', '#7d8fb8') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true, arms: 'up', mouth: 'open' }) + DAN(790, 430, { arms: 'point', mouth: 'open' }) + bubble(900, 120, 300, 'Ale…', 50, 'r') + P.nameplate(970, 560, 'ZKOUŠKA')),
  b1s1: () => svg(room('#e8fff0', '#c8f2d6', '#5aa77a') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true, mouth: 'smile' }) + DAN(790, 430, { arms: 'wave', mouth: 'smile', shirt: '#2bb673' }) + bubble(620, 110, 420, 'To je pravda, ale…', 38, 'l') + P.check(1180, 150, .7)),
  b1th: () => svg(room('#ffecec', '#ffd0d0', '#b86a6a') + EXA(1130, 400, { flip: true, arms: 'up', mouth: 'open' }) + DAN(800, 420, { arms: 'point', mouth: 'open' }) + bubble(920, 110, 240, 'Ale…', 54, 'r')),
  // D1: здоров'я і їжа
  d1z: () => svg(room('#e9f6ff', '#d0ecff', '#9aa4b8') + P.cross(1150, 80, .8) + EXA(1080, 420, { hs: 'bun', glasses: false, shirt: '#fff', collar: false, flip: true }) + DAN(760, 430, { arms: 'point', mouth: 'open', shirt: '#6aa8ff' }) + P.thermo(640, 170, .9, 20) + P.pills(900, 560, .7)),
  d1j: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.table(600, 560, 680, '#5a4636') + P.pizza(700, 470, .9) + P.plate(960, 500, .9) + DAN(1120, 420, { arms: 'hold', mouth: 'smile', flip: true, s: .9 }) + bubble(640, 120, 300, 'Dobrou chuť!', 36, 'l')),
  d1th: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.cross(1180, 60, .7) + P.table(600, 560, 680, '#5a4636') + P.pizza(720, 480, .8) + P.pills(960, 500, .8) + DAN(1120, 420, { arms: 'point', mouth: 'open', flip: true, s: .9 }) + P.qmark(1000, 130, .9)),
};
module.exports = { OPT, SC };
