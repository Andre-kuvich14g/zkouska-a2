// Сцени дня 33: f33 školní obědy · p33 taxi na letiště · m33 plány do budoucna · d33 čistírna · v33 hlučný soused · r33 večer přijdou kamarádi
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const coat = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 -150 V-120" stroke="${INK}" stroke-width="6"/><path d="M-30 -150 Q0 -175 30 -150" stroke="${INK}" stroke-width="6" fill="none"/><path d="M-90 -110 L90 -110 L110 140 L-110 140Z" fill="#8a5a3b" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><path d="M0 -110 V140" stroke="${INK}" stroke-width="5"/>${[-40, 10, 60].map(b => `<circle cx="18" cy="${b}" r="7" fill="#f4c542" stroke="${INK}" stroke-width="3"/>`).join('')}`);
const plane = (x, y, s = 1) => T(x, y, s, -12, `<path d="M-180 0 Q-180 -30 -140 -30 H140 Q190 -30 200 0 Q190 30 140 30 H-140 Q-180 30 -180 0Z" fill="#fff" stroke="${INK}" stroke-width="8"/><path d="M-20 -25 L-80 -120 H-40 L40 -25Z M-20 25 L-80 120 H-40 L40 25Z" fill="#2f80ed" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M-170 -25 L-200 -90 H-170 L-130 -28" fill="#e63946" stroke="${INK}" stroke-width="6"/>`);
const chess = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-90" y="-90" width="180" height="180" fill="#fff" stroke="${INK}" stroke-width="8"/>${[0, 1, 2, 3].map(r => [0, 1, 2, 3].filter(c => (r + c) % 2).map(c => `<rect x="${-90 + c * 45}" y="${-90 + r * 45}" width="45" height="45" fill="${INK}"/>`).join('')).join('')}`);
const guitar = (x, y, s = 1) => T(x, y, s, -30, `<rect x="-12" y="-220" width="24" height="170" fill="#9c6435" stroke="${INK}" stroke-width="6"/><path d="M0 -60 C-90 -60 -100 20 -60 40 C-110 80 -80 170 0 170 C80 170 110 80 60 40 C100 20 90 -60 0 -60Z" fill="#f2a541" stroke="${INK}" stroke-width="8"/><circle cx="0" cy="40" r="22" fill="${INK}"/>`);

exports.SC = {
  f33: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.school(560, 300, .5) + P.plate(700, 480, .6) + P.form(880, 330, .45, -6, 'DOTAZNÍK') + KID(1020, 520, { mouth: 'smile' }) + DAN(1150, 430, { mouth: 'smile', s: .85 })),
  p33: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + plane(640, 160, .5) + P.car(680, 520, .7) + P.suitcase(880, 520, .5) + P.envelope(1150, 130, .5, -8) + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9 })),
  m33: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.grad(620, 300, .6) + P.house(800, 470, .5) + P.qmark(1150, 110, .6) + DAN(1000, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  d33: () => svg(room('#f3f0ff', '#ddd6ff', '#9aa4b8') + P.counter(640, 520, .8) + coat(600, 330, .6) + P.qmark(1150, 110, .55) + DAN(980, 430, { arms: 'point', mouth: 'open', s: .9 })),
  v33: () => svg(room('#2b2f55', '#3d4378', '#5b5f8a') + P.notes(620, 220, .7) + P.speaker(560, 440, .6) + P.bed(820, 520, .55) + MIA(1020, 440, { mouth: 'open', s: .9, shirt: '#9b59b6' })),
  r33: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + chess(560, 420, .5) + guitar(740, 430, .5) + P.film(900, 300, .5) + P.qmark(1150, 110, .6) + DAN(1060, 430, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  outro: () => S2.promo(),
};
exports.PN = {
  v33_1: () => svg(room('#2b2f55', '#3d4378', '#5b5f8a') + P.speaker(560, 420, 1) + P.notes(820, 250, 1)),
  v33_2: () => svg(room('#2b2f55', '#3d4378', '#5b5f8a') + P.bed(640, 520, 1) + P.zzz(900, 250, .8) + MIA(380, 450, { mouth: 'open', s: 1, shirt: '#9b59b6' })),
  v33_3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bell(900, 300, .8) + MIA(450, 450, { arms: 'point', mouth: 'open', s: 1, shirt: '#9b59b6' })),
  v33_4: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + DAN(450, 440, { mouth: 'smile', s: 1 }) + MIA(800, 450, { mouth: 'smile', s: 1, shirt: '#9b59b6' }) + P.heart(640, 200, .6)),
};
exports.OPT = {
  r33_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + chess(640, 420, 1.4)),
  r33_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + guitar(640, 440, 1.2) + P.notes(900, 220, .8)),
  r33_o3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.film(640, 360, 1.2) + P.popcorn(900, 500, .7)),
};
exports.TH = [
  { id: 'f33', sec: 'f', lab: 'PSANÍ 1', hook: ['ŠKOLNÍ', 'OBĚDY'], ua: 'Анкета про шкільні обіди', badge: 'FORMULÁŘ · 8 BODŮ', num: '33/40' },
  { id: 'p33', sec: 'p', lab: 'PSANÍ 2', hook: ['TAXI NA', 'LETIŠTĚ'], ua: 'Таксі в аеропорт', badge: 'E-MAIL · 12 BODŮ', num: '33/40' },
  { id: 'm33', sec: 'm', lab: 'MLUVENÍ 1', hook: ['PLÁNY DO', 'BUDOUCNA'], ua: 'Плани на майбутнє', badge: '10 OTÁZEK + VZORY', num: '33/40' },
  { id: 'd33', sec: 'd', lab: 'MLUVENÍ 2', hook: ['V', 'ČISTÍRNĚ'], ua: 'У хімчистці', badge: '4 OTÁZKY · 12 BODŮ', num: '33/40' },
  { id: 'v33', sec: 'v', lab: 'MLUVENÍ 3', hook: ['HLUČNÝ', 'SOUSED'], ua: 'Гучний сусід', badge: 'PŘÍBĚH · 10 BODŮ', num: '33/40' },
  { id: 'r33', sec: 'r', lab: 'MLUVENÍ 4', hook: ['PŘIJDOU', 'KAMARÁDI'], ua: 'Увечері прийдуть друзі', badge: 'DIALOG · 7 BODŮ', num: '33/40' },
];
