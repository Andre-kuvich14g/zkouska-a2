// Сцени дня 29: f29 letní tábor · p29 ztratil se pes · m29 příroda a výlety · d29 ve školce · v29 v kině · r29 svátek maminky
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const tent = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-170 110 L0 -130 L170 110Z" fill="#22b14c" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><path d="M0 -130 L0 110 M-40 110 L0 30 L40 110Z" fill="#14532d" stroke="${INK}" stroke-width="6"/>`);
const fire = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-60 60 L60 30 M-60 30 L60 60" stroke="#8a5a2b" stroke-width="16" stroke-linecap="round"/><path d="M0 30 Q-45 -20 -10 -90 Q0 -40 20 -60 Q50 -10 0 30Z" fill="#ff8a3d" stroke="${INK}" stroke-width="5"/><path d="M0 25 Q-15 -5 0 -35 Q15 -5 0 25Z" fill="#ffd500"/>`);
const dog = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="20" rx="90" ry="50" fill="#a0652c" stroke="${INK}" stroke-width="7"/><circle cx="90" cy="-30" r="45" fill="#a0652c" stroke="${INK}" stroke-width="7"/><ellipse cx="120" cy="-60" rx="16" ry="30" fill="#6b3d17" stroke="${INK}" stroke-width="5" transform="rotate(30 120 -60)"/><circle cx="100" cy="-38" r="6" fill="${INK}"/><circle cx="133" cy="-22" r="8" fill="${INK}"/><path d="M50 -5 Q90 10 110 -5" stroke="#e63946" stroke-width="10" fill="none"/>${[-60, -20, 30, 60].map(a => `<rect x="${a - 10}" y="55" width="20" height="45" rx="8" fill="#a0652c" stroke="${INK}" stroke-width="5"/>`).join('')}<path d="M-90 10 Q-140 -30 -120 -60" stroke="${INK}" stroke-width="10" fill="none" stroke-linecap="round"/>`);
const poster = (x, y, s = 1, t = 'HLEDÁ SE') => T(x, y, s, -4, `<rect x="-120" y="-150" width="240" height="300" rx="8" fill="#fff" stroke="${INK}" stroke-width="7"/><text x="0" y="-100" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#e63946">${t}</text><rect x="-80" y="-75" width="160" height="120" fill="#ffe1a6" stroke="${INK}" stroke-width="5"/><path d="M-80 75 H80 M-80 105 H40" stroke="${INK}" stroke-width="8"/>`);
const screen = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-300" y="-150" width="600" height="300" rx="10" fill="#cfe8ff" stroke="${INK}" stroke-width="8"/><path d="M-200 80 L-60 -40 L60 60 L140 0 L240 80Z" fill="#9aa4b8" opacity=".6"/>${[-240, -120, 0, 120, 240].map(a => `<path d="M${a - 50} 230 q50 -60 100 0" fill="#3a4a6b" stroke="${INK}" stroke-width="5"/>`).join('')}`);
const popcorn = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-50 -20 H50 L35 100 H-35Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M-25 -20 L-18 100 M0 -20 V100 M25 -20 L18 100" stroke="#e63946" stroke-width="10"/>${[-40, -15, 10, 35, -25, 0, 25].map((a, i) => `<circle cx="${a}" cy="${i < 4 ? -30 : -55}" r="20" fill="#fff3d6" stroke="${INK}" stroke-width="4"/>`).join('')}`);
const perfume = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-55" y="-30" width="110" height="130" rx="20" fill="#f9a8d4" stroke="${INK}" stroke-width="7"/><rect x="-20" y="-70" width="40" height="40" fill="#ffd500" stroke="${INK}" stroke-width="6"/>`);
const bag = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-90 -20 H90 L110 110 H-110Z" fill="#e63946" stroke="${INK}" stroke-width="7"/><path d="M-45 -20 Q0 -110 45 -20" stroke="${INK}" stroke-width="9" fill="none"/>`);

exports.SC = {
  f29: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + tent(520, 420, .9) + fire(780, 600, .8) + P.tree(200, 300, .9) + P.form(760, 250, .5, -6, 'PŘIHLÁŠKA') + KID(880, 470, { s: .7, mouth: 'smile' }) + DAN(1060, 420, { arms: 'point', mouth: 'smile', s: .85 })),
  p29: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(240, 300, .9) + poster(620, 330, .9) + dog(640, 300, .35) + P.envelope(1150, 130, .5, -8) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#e63946', s: .9 })),
  m29: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(300, 300, 1) + P.tree(520, 330, .8) + tent(720, 480, .6) + P.qmark(1150, 110, .6) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#22b14c' })),
  d29: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.counter(640, 470, 330, '#9c6435', '') + EXA(720, 370, { s: .8, shirt: '#22b14c', mouth: 'smile' }) + KID(420, 460, { s: .7, mouth: 'smile' }) + P.qmark(1150, 110, .55) + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v29: () => svg(room('#2a3350', '#3a4a6b', '#4a5568') + screen(600, 300, .8) + popcorn(1100, 450, .8) + DAN(860, 450, { arms: 'hold', mouth: 'smile', shirt: '#2f80ed', s: .85 }) + MIA(1000, 460, { arms: 'down', mouth: 'smile', s: .85, shirt: '#e63946' })),
  r29: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + perfume(380, 520, .7) + bag(560, 540, .6) + P.cake(760, 500, .6) + P.qmark(1150, 110, .6) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v29_1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.laptop(640, 500, 1.1) + T(900, 220, .9, 0, `<rect x="-100" y="-55" width="200" height="110" rx="12" fill="#ffd500" stroke="${INK}" stroke-width="7"/><text x="0" y="15" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="${INK}">KINO</text>`) + DAN(330, 420, { arms: 'point', mouth: 'smile', shirt: '#2f80ed', s: 1.05 })),
  v29_2: () => svg(room('#2a3350', '#3a4a6b', '#4a5568') + screen(640, 230, .9) + popcorn(420, 520, .7) + DAN(560, 480, { arms: 'hold', mouth: 'smile', shirt: '#2f80ed', s: .9 }) + MIA(760, 490, { arms: 'down', mouth: 'smile', s: .9, shirt: '#e63946' })),
  v29_3: () => svg(room('#2a3350', '#3a4a6b', '#4a5568') + screen(640, 200, .8) + P.phone(1000, 330, .6) + P.bang(1120, 170, .7) + MIA(520, 480, { arms: 'point', mouth: 'open', s: .9, shirt: '#e63946' }) + EXA(900, 480, { s: .9, shirt: '#9b59b6', mouth: 'open' })),
  v29_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.table(640, 560, 440) + P.cake(640, 470, .5) + DAN(420, 430, { arms: 'wave', mouth: 'smile', shirt: '#2f80ed', s: 1 }) + MIA(860, 430, { arms: 'hold', mouth: 'smile', s: 1, shirt: '#e63946' })),
};
exports.OPT = {
  r29_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + perfume(640, 420, 1.5)),
  r29_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + bag(640, 400, 1.4)),
  r29_o3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.cake(640, 430, 1.4)),
};
exports.TH = [
  { id: 'f29', sec: 'f', lab: 'PSANÍ 1', hook: ['LETNÍ', 'TÁBOR'], ua: 'Дитячий літній табір', badge: 'FORMULÁŘ · 8 BODŮ', num: '29/40' },
  { id: 'p29', sec: 'p', lab: 'PSANÍ 2', hook: ['ZTRATIL SE', 'PES'], ua: 'Загубився пес', badge: 'E-MAIL · 12 BODŮ', num: '29/40' },
  { id: 'm29', sec: 'm', lab: 'MLUVENÍ 1', hook: ['PŘÍRODA', 'A VÝLETY'], ua: 'Природа й прогулянки', badge: '10 OTÁZEK + VZORY', num: '29/40' },
  { id: 'd29', sec: 'd', lab: 'MLUVENÍ 2', hook: ['VE', 'ŠKOLCE'], ua: 'У дитячому садку', badge: '4 OTÁZKY · 12 BODŮ', num: '29/40' },
  { id: 'v29', sec: 'v', lab: 'MLUVENÍ 3', hook: ['V', 'KINĚ'], ua: 'У кіно', badge: 'PŘÍBĚH · 10 BODŮ', num: '29/40' },
  { id: 'r29', sec: 'r', lab: 'MLUVENÍ 4', hook: ['SVÁTEK', 'MAMINKY'], ua: 'Подарунок мамі', badge: 'DIALOG · 7 BODŮ', num: '29/40' },
];
