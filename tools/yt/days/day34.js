// Сцени дня 34: f34 servis pračky · p34 kurz plavání · m34 děti a výchova · d34 servis pračky (telefon) · v34 výlet do Prahy · r34 v sobotu na kole
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const washer = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-120" y="-150" width="240" height="300" rx="20" fill="#f2f5fb" stroke="${INK}" stroke-width="9"/><rect x="-120" y="-150" width="240" height="60" rx="20" fill="#dfe5f1" stroke="${INK}" stroke-width="9"/><circle cx="70" cy="-120" r="12" fill="#2f80ed" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="30" r="85" fill="#bfe3ff" stroke="${INK}" stroke-width="9"/><circle cx="0" cy="30" r="55" fill="#8fd3ff" stroke="${INK}" stroke-width="5"/>`);
const puddle = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="0" rx="150" ry="28" fill="#8fd3ff" stroke="${INK}" stroke-width="6"/>`);
const pool = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-260" y="-70" width="520" height="140" rx="30" fill="#5cc4ff" stroke="${INK}" stroke-width="9"/><path d="M-220 -10 q30 -20 60 0 t60 0 t60 0 t60 0 t60 0 t60 0" stroke="#fff" stroke-width="9" fill="none"/>`);
const castle = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="-40" width="400" height="140" fill="#e9dcc3" stroke="${INK}" stroke-width="8"/><path d="M-60 -40 V-220 L0 -290 L60 -220 V-40" fill="#e9dcc3" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><path d="M-30 -220 V-300 L0 -340 L30 -300 V-220" fill="#2f9e6e" stroke="${INK}" stroke-width="7"/>${[-150, -90, 90, 150].map(a => `<rect x="${a - 15}" y="0" width="30" height="45" rx="12" fill="#5b5f8a" stroke="${INK}" stroke-width="5"/>`).join('')}`);
const forest = (x, y, s = 1) => T(x, y, s, 0, [-160, -60, 40, 140].map((a, i) => `<path d="M${a} 120 L${a} 60 M${a - 70} 60 L${a} -${80 + (i % 2) * 40} L${a + 70} 60Z" fill="#2f9e6e" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`).join(''));
const river = (w = 1280) => `<path d="M0 600 Q320 560 640 600 T${w} 590 V720 H0Z" fill="#5cc4ff" stroke="${INK}" stroke-width="6"/>`;

exports.SC = {
  f34: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + washer(620, 400, .75) + puddle(620, 560, .6) + P.form(880, 320, .45, -6, 'OBJEDNÁVKA') + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9 })),
  p34: () => svg(room('#eaf7ff', '#c9ecff', '#9aa4b8') + pool(700, 560, .7) + KID(600, 470, { mouth: 'smile', shirt: '#ff7a3d', hair: '#7a3b12' }) + P.envelope(1150, 130, .5, -8) + DAN(1020, 430, { mouth: 'smile', s: .9 })),
  m34: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.school(600, 300, .5) + P.ball(720, 520, .45) + KID(860, 510, { mouth: 'smile' }) + DAN(1050, 430, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  d34: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + washer(600, 410, .7) + P.phone(800, 330, .6) + P.qmark(1150, 110, .55) + DAN(1000, 430, { arms: 'point', mouth: 'open', s: .9 })),
  v34: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + castle(640, 380, .7) + P.train(430, 560, .45) + P.icecream(860, 470, .5) + MIA(1040, 440, { mouth: 'smile', s: .9, shirt: '#9b59b6' })),
  r34: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + river() + forest(600, 360, .6) + P.bike(780, 520, .6) + P.qmark(1150, 110, .6) + DAN(1020, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  outro: () => S2.promo(),
};
exports.PN = {
  v34_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.train(640, 480, 1.1) + DAN(300, 450, { mouth: 'smile', s: .9 })),
  v34_2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + castle(640, 400, 1.1)),
  v34_3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + river() + P.phone(820, 330, .8) + MIA(450, 450, { mouth: 'smile', s: 1, shirt: '#9b59b6' })),
  v34_4: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + river() + P.icecream(640, 400, 1) + KID(880, 500, { mouth: 'smile' })),
};
exports.OPT = {
  r34_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + river() + P.bike(640, 460, 1.2)),
  r34_o2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + forest(640, 400, 1.3)),
  r34_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.townhall(640, 400, .9)),
};
exports.TH = [
  { id: 'f34', sec: 'f', lab: 'PSANÍ 1', hook: ['NEFUNGUJE', 'PRAČKA'], ua: 'Ремонт пральної машини', badge: 'FORMULÁŘ · 8 BODŮ', num: '34/40' },
  { id: 'p34', sec: 'p', lab: 'PSANÍ 2', hook: ['KURZ', 'PLAVÁNÍ'], ua: 'Запис дитини на плавання', badge: 'E-MAIL · 12 BODŮ', num: '34/40' },
  { id: 'm34', sec: 'm', lab: 'MLUVENÍ 1', hook: ['DĚTI A', 'VÝCHOVA'], ua: 'Діти й виховання', badge: '10 OTÁZEK + VZORY', num: '34/40' },
  { id: 'd34', sec: 'd', lab: 'MLUVENÍ 2', hook: ['VOLÁTE', 'DO SERVISU'], ua: 'Дзвінок у сервіс', badge: '4 OTÁZKY · 12 BODŮ', num: '34/40' },
  { id: 'v34', sec: 'v', lab: 'MLUVENÍ 3', hook: ['VÝLET', 'DO PRAHY'], ua: 'Поїздка до Праги', badge: 'PŘÍBĚH · 10 BODŮ', num: '34/40' },
  { id: 'r34', sec: 'r', lab: 'MLUVENÍ 4', hook: ['V SOBOTU', 'NA KOLE'], ua: 'У суботу на велосипеді', badge: 'DIALOG · 7 BODŮ', num: '34/40' },
];
