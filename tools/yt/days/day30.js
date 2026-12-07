// Сцени дня 30: f30 pronájem bytu · p30 půjčení auta · m30 zvířata · d30 v kině · v30 svatba · r30 Silvestr
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, night, svg, INK, T } = K;

const dog = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="20" rx="90" ry="50" fill="#a0652c" stroke="${INK}" stroke-width="7"/><circle cx="90" cy="-30" r="45" fill="#a0652c" stroke="${INK}" stroke-width="7"/><ellipse cx="120" cy="-60" rx="16" ry="30" fill="#6b3d17" stroke="${INK}" stroke-width="5" transform="rotate(30 120 -60)"/><circle cx="100" cy="-38" r="6" fill="${INK}"/><circle cx="133" cy="-22" r="8" fill="${INK}"/>${[-60, -20, 30, 60].map(a => `<rect x="${a - 10}" y="55" width="20" height="45" rx="8" fill="#a0652c" stroke="${INK}" stroke-width="5"/>`).join('')}<path d="M-90 10 Q-140 -30 -120 -60" stroke="${INK}" stroke-width="10" fill="none" stroke-linecap="round"/>`);
const cat = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="30" rx="70" ry="55" fill="#ff9f43" stroke="${INK}" stroke-width="7"/><circle cx="0" cy="-50" r="45" fill="#ff9f43" stroke="${INK}" stroke-width="7"/><path d="M-38 -78 L-30 -120 L-8 -90Z M38 -78 L30 -120 L8 -90Z" fill="#ff9f43" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="-16" cy="-55" r="6" fill="${INK}"/><circle cx="16" cy="-55" r="6" fill="${INK}"/><path d="M70 50 Q130 20 110 -30" stroke="${INK}" stroke-width="10" fill="none" stroke-linecap="round"/>`);
const screen = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-300" y="-150" width="600" height="300" rx="10" fill="#cfe8ff" stroke="${INK}" stroke-width="8"/><path d="M-200 80 L-60 -40 L60 60 L140 0 L240 80Z" fill="#9aa4b8" opacity=".6"/>`);
const church = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-120" y="-40" width="240" height="200" fill="#fff3d6" stroke="${INK}" stroke-width="8"/><path d="M-140 -40 L0 -150 L140 -40Z" fill="#e63946" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><rect x="-25" y="-260" width="50" height="110" fill="#fff3d6" stroke="${INK}" stroke-width="7"/><path d="M0 -330 V-270 M-25 -305 H25" stroke="${INK}" stroke-width="10"/><path d="M-40 160 V60 Q0 20 40 60 V160" fill="#9c6435" stroke="${INK}" stroke-width="7"/>`);
const flowers = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 120 L-30 0 M0 120 L0 -10 M0 120 L30 0" stroke="#22b14c" stroke-width="10"/>${[[-35, -10, '#e63946'], [0, -30, '#ffd500'], [35, -10, '#f9a8d4']].map(([a, b, c]) => `<circle cx="${a}" cy="${b}" r="28" fill="${c}" stroke="${INK}" stroke-width="5"/>`).join('')}`);
const wcake = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-120" y="40" width="240" height="90" rx="10" fill="#fff" stroke="${INK}" stroke-width="7"/><rect x="-85" y="-40" width="170" height="80" rx="10" fill="#fff" stroke="${INK}" stroke-width="7"/><rect x="-50" y="-110" width="100" height="70" rx="10" fill="#fff" stroke="${INK}" stroke-width="7"/><circle cx="0" cy="-130" r="18" fill="#e63946" stroke="${INK}" stroke-width="5"/><path d="M-120 85 H120 M-85 0 H85" stroke="#f9a8d4" stroke-width="10"/>`);
const notes = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 0 V-90 L60 -110 V-20" stroke="${INK}" stroke-width="9" fill="none"/><ellipse cx="-12" cy="2" rx="20" ry="15" fill="${INK}"/><ellipse cx="48" cy="-18" rx="20" ry="15" fill="${INK}"/>`);
const fireworks = (x, y, s = 1, c = '#ffd500') => T(x, y, s, 0, Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6; return `<path d="M${Math.cos(a) * 30} ${Math.sin(a) * 30} L${Math.cos(a) * 110} ${Math.sin(a) * 110}" stroke="${c}" stroke-width="10" stroke-linecap="round"/>`; }).join('') + `<circle r="18" fill="#fff"/>`);
const homeTV = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-110" width="320" height="200" rx="14" fill="#3a4a6b" stroke="${INK}" stroke-width="8"/><text x="0" y="10" text-anchor="middle" font-family="Inter" font-weight="900" font-size="64" fill="#ffd500">2027</text><path d="M-60 90 L-90 150 M60 90 L90 150" stroke="${INK}" stroke-width="10"/>`);

exports.SC = {
  f30: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.house(420, 330, .9) + P.key(700, 560, .6, -20) + P.form(770, 250, .5, -6, 'ŽÁDOST') + DAN(1020, 420, { arms: 'point', mouth: 'smile', s: .9 })),
  p30: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.car(520, 500, 1) + P.envelope(1150, 130, .5, -8) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m30: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(220, 300, .9) + dog(640, 560, .6) + cat(830, 560, .45) + P.qmark(1150, 110, .6) + DAN(1000, 420, { arms: 'point', mouth: 'open', shirt: '#22b14c', s: .9 })),
  d30: () => svg(room('#2a3350', '#3a4a6b', '#4a5568') + screen(640, 130, .45) + P.counter(640, 500, 330, '#9c6435', 'KINO') + EXA(700, 370, { s: .8, shirt: '#e63946', mouth: 'smile' }) + popcorn(1150, 520, .6) + DAN(1000, 430, { arms: 'point', mouth: 'open', s: .9 })),
  v30: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + church(360, 380, .9) + wcake(700, 560, .6) + DAN(900, 440, { arms: 'wave', mouth: 'smile', shirt: '#2a3350', s: .85 }) + MIA(1060, 450, { arms: 'hold', mouth: 'smile', s: .85, shirt: '#ffffff' })),
  r30: () => svg(night() + fireworks(300, 180, .9) + fireworks(560, 120, .6, '#e63946') + fireworks(760, 220, .7, '#5cc4ff') + P.qmark(1150, 110, .6) + DAN(960, 430, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 440, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
const popcorn = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-50 -20 H50 L35 100 H-35Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M-25 -20 L-18 100 M0 -20 V100 M25 -20 L18 100" stroke="#e63946" stroke-width="10"/>${[-40, -15, 10, 35, -25, 0, 25].map((a, i) => `<circle cx="${a}" cy="${i < 4 ? -30 : -55}" r="20" fill="#fff3d6" stroke="${INK}" stroke-width="4"/>`).join('')}`);
exports.PN = {
  v30_1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + church(400, 360, 1) + DAN(780, 450, { arms: 'down', mouth: 'smile', shirt: '#2a3350', s: 1 }) + MIA(960, 460, { arms: 'down', mouth: 'smile', s: 1, shirt: '#ffffff' })),
  v30_2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + flowers(560, 420, .9) + P.gift(380, 540, .7) + DAN(800, 450, { arms: 'hold', mouth: 'smile', shirt: '#2a3350', s: .95 }) + MIA(980, 460, { arms: 'hold', mouth: 'smile', s: .95, shirt: '#ffffff' }) + EXA(240, 460, { s: .9, shirt: '#9b59b6', mouth: 'smile' })),
  v30_3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.table(640, 580, 520) + wcake(640, 430, .9) + DAN(330, 440, { arms: 'wave', mouth: 'smile', shirt: '#2a3350', s: .95 }) + MIA(950, 450, { arms: 'hold', mouth: 'smile', s: .95, shirt: '#ffffff' })),
  v30_4: () => svg(night() + notes(300, 220, .9) + notes(1000, 180, .7) + DAN(520, 460, { arms: 'wave', mouth: 'smile', shirt: '#2a3350', s: 1 }) + MIA(760, 460, { arms: 'wave', mouth: 'smile', s: 1, shirt: '#ffffff' })),
};
exports.OPT = {
  r30_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + homeTV(640, 380, 1.3)),
  r30_o2: () => svg(night() + fireworks(420, 300, 1.2) + fireworks(820, 260, 1, '#e63946')),
  r30_o3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.balloon(420, 300, 1.2) + P.pizza(820, 460, 1.1) + notes(640, 250, 1)),
};
exports.TH = [
  { id: 'f30', sec: 'f', lab: 'PSANÍ 1', hook: ['PRONÁJEM', 'BYTU'], ua: 'Заявка на оренду квартири', badge: 'FORMULÁŘ · 8 BODŮ', num: '30/40' },
  { id: 'p30', sec: 'p', lab: 'PSANÍ 2', hook: ['PŮJČÍŠ MI', 'AUTO?'], ua: 'Позичити авто в друга', badge: 'E-MAIL · 12 BODŮ', num: '30/40' },
  { id: 'm30', sec: 'm', lab: 'MLUVENÍ 1', hook: ['ZVÍŘATA'], ua: 'Тварини', badge: '10 OTÁZEK + VZORY', num: '30/40' },
  { id: 'd30', sec: 'd', lab: 'MLUVENÍ 2', hook: ['V', 'KINĚ'], ua: 'Купуємо квитки в кіно', badge: '4 OTÁZKY · 12 BODŮ', num: '30/40' },
  { id: 'v30', sec: 'v', lab: 'MLUVENÍ 3', hook: ['SVATBA'], ua: 'Весілля', badge: 'PŘÍBĚH · 10 BODŮ', num: '30/40' },
  { id: 'r30', sec: 'r', lab: 'MLUVENÍ 4', hook: ['SILVESTR'], ua: 'Як святкуємо Новий рік', badge: 'DIALOG · 7 BODŮ', num: '30/40' },
];
