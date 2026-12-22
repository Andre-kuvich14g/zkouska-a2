// Reálná v3 · A1 «Příběhy, které opravdu padly 1–4»: bolí břicho · zmrzlina · lampa nesvítí · auto se porouchalo. node tools/yt/scenes.js a1
const K = require('../../thumb3/kit.js');
const { P, DAN, MIA, KID, EXA, room, outdoor, svg, INK, T, txt, bubble, sun, cloud } = K;
const bus = (x, y, s = 1, c = '#1f5fbf', n = '12') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/><rect x="440" y="-34" width="70" height="40" rx="8" fill="${INK}"/>${txt(475, -4, n, 30, '#ffd500')}${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
const door = (x, y, t = 'DNES ZAVŘENO') => `<g transform="translate(${x},${y})"><rect width="220" height="330" rx="10" fill="#8a5a2b" stroke="${INK}" stroke-width="6"/><rect x="20" y="20" width="180" height="120" rx="8" fill="#bfe6ff"/><circle cx="190" cy="180" r="10" fill="#ffd500"/><rect x="-30" y="150" width="280" height="64" rx="10" fill="#e63946" stroke="${INK}" stroke-width="5"/>${txt(110, 193, t, 28, '#fff')}</g>`;
const banana = (x, y, s = 1) => T(x, y, s, -20, `<path d="M0 0 Q60 70 140 20 Q70 110 -6 20Z" fill="#ffd93b" stroke="${INK}" stroke-width="5"/>`);
const lamp = (x, y, s = 1, on = true) => T(x, y, s, 0, `${on ? `<circle cx="0" cy="-40" r="120" fill="#fff6a8" opacity=".55"/>` : ''}<path d="M-70 0 L-40 -90 H40 L70 0Z" fill="${on ? '#ffd500' : '#c9c9c9'}" stroke="${INK}" stroke-width="6"/><rect x="-6" y="0" width="12" height="260" fill="${INK}"/><ellipse cx="0" cy="265" rx="60" ry="14" fill="${INK}"/>`);
const smoke = (x, y, s = 1) => T(x, y, s, 0, [0, 1, 2].map(i => `<circle cx="${i * 30}" cy="${-i * 60}" r="${34 + i * 10}" fill="#9aa4b8" opacity=".85"/>`).join(''));
const castle = (x, y, s = 1) => T(x, y, s, 0, `<rect x="0" y="80" width="300" height="180" fill="#e8dcc8" stroke="${INK}" stroke-width="6"/>${[0, 120, 240].map(tx => `<rect x="${tx}" y="20" width="60" height="100" fill="#e8dcc8" stroke="${INK}" stroke-width="6"/><path d="M${tx - 6} 22 L${tx + 30} -40 L${tx + 66} 22Z" fill="#e63946" stroke="${INK}" stroke-width="6"/>`).join('')}<rect x="120" y="180" width="60" height="80" rx="30" fill="#8a5a2b"/>`);
const camera = (x, y, s = 1) => T(x, y, s, 0, `<rect x="0" y="10" width="110" height="74" rx="12" fill="${INK}"/><rect x="30" y="0" width="40" height="18" rx="4" fill="${INK}"/><circle cx="55" cy="47" r="24" fill="#8fd3ff" stroke="#fff" stroke-width="5"/>`);
const box = (x, y, s = 1) => T(x, y, s, 0, `<rect width="200" height="150" rx="8" fill="#c98b55" stroke="${INK}" stroke-width="6"/><path d="M0 40 H200 M100 0 V40" stroke="${INK}" stroke-width="5"/>`);
const shop = (o = '#fff0e0') => room(o, '#ffdcb5', '#9c6435') + P.sign(380, 50, 520, 'ELEKTRO', '#1f5fbf', '#fff', 50);
const PN = {
  // 1 · Bolí břicho (×3)
  a1b_1: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.sofa(360, 400, 1) + DAN(640, 400, { arms: 'hold', mouth: 'sad', shirt: '#6aa8ff' }) + bubble(770, 150, 220, 'Au!', 50, 'l')),
  a1b_2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.cross(330, 80, .9) + door(400, 210) + DAN(820, 420, { arms: 'hold', mouth: 'sad', shirt: '#6aa8ff' })),
  a1b_3: () => svg(room('#e9f6ff', '#d0ecff', '#9aa4b8') + P.cross(380, 70, .8) + EXA(820, 400, { hs: 'bun', glasses: false, shirt: '#fff', collar: false, flip: true }) + P.counter(640, 520, 420, '#0f766e', '') + P.pills(700, 420, .9) + DAN(450, 420, { arms: 'point', mouth: 'open', shirt: '#6aa8ff' })),
  a1b_4: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.sofa(320, 400, 1) + DAN(560, 400, { arms: 'hold', mouth: 'smile', shirt: '#6aa8ff' }) + banana(620, 420, .8) + MIA(900, 420, { mouth: 'smile', s: .9 })),
  // 2 · Zmrzlina
  a1z_1: () => svg(outdoor() + KID(600, 440, { arms: 'hold', mouth: 'smile' }) + P.icecream(700, 380, 1.2, 10)),
  a1z_2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + KID(620, 440, { mouth: 'sad', arms: 'down' }) + P.thermo(800, 360, 1, 20) + bubble(380, 160, 280, 'Bolí mě v krku', 34, 'r')),
  a1z_3: () => svg(room('#e9f6ff', '#d0ecff', '#9aa4b8') + P.cross(900, 70, .8) + EXA(820, 420, { hs: 'short', hair: '#9aa4b8', shirt: '#fff', collar: false, flip: true, arms: 'point' }) + KID(520, 460, { mouth: 'o' }) + bubble(380, 140, 220, 'Áá…', 46, 'r')),
  a1z_4: () => svg(room('#fff0f6', '#ffd6e8', '#9aa4b8') + P.bed(360, 430, 1) + KID(560, 380, { mouth: 'smile', s: .9 }) + P.pills(860, 440, .8) + P.zzz(780, 200, 1, '#6d3fc0')),
  // 3 · Lampa nesvítí
  a1l_1: () => svg(shop() + lamp(560, 270, .9, false) + DAN(760, 420, { arms: 'point', mouth: 'open', s: .9 }) + MIA(940, 420, { mouth: 'smile', s: .9 }) + P.tag(380, 330, .9, '990 Kč')),
  a1l_2: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + lamp(480, 270, .9, false) + DAN(740, 420, { arms: 'up', mouth: 'sad', s: .9 }) + MIA(920, 420, { mouth: 'sad', s: .9 }) + P.qmark(480, 120, .7)),
  a1l_3: () => svg(shop() + P.counter(560, 520, 560, '#1f5fbf', '') + EXA(940, 400, { hs: 'short', hair: '#4a3426', glasses: false, flip: true, shirt: '#ffb020' }) + box(600, 380, .8) + DAN(430, 420, { arms: 'point', mouth: 'open', s: .9 }) + bubble(500, 120, 380, 'Lampa nesvítí.', 38, 'l')),
  a1l_4: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + lamp(480, 270, .9, true) + DAN(740, 420, { arms: 'wave', mouth: 'smile', s: .9 }) + MIA(920, 420, { mouth: 'smile', s: .9 }) + P.check(1060, 160, .8)),
  // 4 · Auto se porouchalo
  a1a_1: () => svg(outdoor() + castle(820, 160, .7) + P.car(320, 420, 1.3, '#e63946') + cloud(600, 100, .7)),
  a1a_2: () => svg(outdoor('#9aa4b8', '#dfe5ee', '#8fbf6a') + P.car(380, 420, 1.3, '#e63946') + smoke(600, 380, 1) + DAN(860, 430, { arms: 'up', mouth: 'sad', s: .9 })),
  a1a_3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + bus(300, 330, .95) + DAN(920, 430, { mouth: 'smile', s: .85 }) + MIA(1040, 430, { s: .85, mouth: 'smile' })),
  a1a_4: () => svg(outdoor() + castle(300, 180, 1) + KID(780, 460, { arms: 'hold', mouth: 'smile' }) + camera(820, 360, .9) + DAN(960, 430, { s: .85, mouth: 'smile' })),
};
// бічні сцени для вступу / помилок
const SC = {
  a1th: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + door(1010, 200, 'ZAVŘENO') + P.sofa(620, 420, .9) + DAN(830, 410, { arms: 'hold', mouth: 'sad', shirt: '#6aa8ff' }) + bubble(740, 130, 200, 'Au!', 56, 'r') + P.pills(1140, 560, .7) + P.cross(1180, 60, .7)),
  a1s0: () => svg(room('#e6efff', '#c9dbff', '#7d8fb8') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true }) + DAN(790, 430, { arms: 'point', mouth: 'open' }) + P.nameplate(970, 560, 'ZKOUŠKA') + P.cards(880, 180, .5)),
  a1s1: () => svg(room('#ffecec', '#ffd0d0', '#b86a6a') + P.board(640, 120, 1.25, ['bolí ✗', 'bolelo ✓']) + DAN(1170, 430, { arms: 'point', flip: true, mouth: 'open', s: .85 })),
};
module.exports = { PN, SC };
