// Сцени дня 25: f25 účet v bance · p25 pronájem chaty · m25 telefon a technika · d25 pošta – vyzvednout balík · v25 ztracený pes · r25 dárek k Vánocům
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, txt, svg, INK, T } = K;

const dog = (x, y, s = 1, flip) => T(x, y, s, 0, `<g transform="scale(${flip ? -1 : 1},1)"><ellipse cx="0" cy="0" rx="90" ry="46" fill="#c98b55"/><circle cx="90" cy="-40" r="44" fill="#c98b55"/><ellipse cx="112" cy="-70" rx="16" ry="30" fill="#8a5a2b" transform="rotate(20 112 -70)"/><circle cx="104" cy="-46" r="7" fill="${INK}"/><circle cx="132" cy="-30" r="9" fill="${INK}"/><path d="M-90 -10 q-40 -30 -30 -60" stroke="#c98b55" stroke-width="16" fill="none" stroke-linecap="round"/>${[-60, -20, 30, 70].map(lx => `<rect x="${lx}" y="30" width="18" height="50" rx="8" fill="#c98b55"/>`).join('')}<path d="M110 -12 q14 14 30 4" stroke="#e63946" stroke-width="8" fill="none"/></g>`);
const cabin = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-170" y="-40" width="340" height="190" fill="#9c6435" stroke="${INK}" stroke-width="7"/>${[-10, 30, 70, 110].map(a => `<rect x="-170" y="${a}" width="340" height="6" fill="#7a4a24"/>`).join('')}<path d="M-210 -30 L0 -190 L210 -30Z" fill="#6b3f1d" stroke="${INK}" stroke-width="7"/><rect x="-40" y="50" width="80" height="100" fill="#4a2c12"/><rect x="-140" y="10" width="70" height="60" fill="#bfe6ff" stroke="${INK}" stroke-width="5"/><rect x="70" y="10" width="70" height="60" fill="#bfe6ff" stroke="${INK}" stroke-width="5"/>`);
const tree2 = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-14" y="40" width="28" height="80" fill="#7a4a24"/><path d="M0 -150 L90 0 L50 0 L110 80 L-110 80 L-50 0 L-90 0Z" fill="#1f8a3b" stroke="${INK}" stroke-width="5"/>`);
const xtree = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-16" y="120" width="32" height="50" fill="#7a4a24"/><path d="M0 -170 L80 -40 L45 -40 L110 60 L70 60 L130 140 L-130 140 L-70 60 L-110 60 L-45 -40 L-80 -40Z" fill="#1f8a3b" stroke="${INK}" stroke-width="6"/>${[[-30, -40, '#e63946'], [40, 20, '#ffd500'], [-60, 90, '#2f80ed'], [60, 100, '#e63946'], [0, 40, '#fff']].map(([a, b, c]) => `<circle cx="${a}" cy="${b}" r="14" fill="${c}"/>`).join('')}<path d="M0 -205 l12 26 28 3 -21 19 6 28 -25 -14 -25 14 6 -28 -21 -19 28 -3Z" fill="#ffd500"/>`);
const teddy = (x, y, s = 1) => T(x, y, s, 0, `<circle cx="-60" cy="-110" r="34" fill="#a8703f"/><circle cx="60" cy="-110" r="34" fill="#a8703f"/><circle cy="-60" r="80" fill="#c98b55" stroke="${INK}" stroke-width="5"/><ellipse cy="90" rx="100" ry="100" fill="#c98b55" stroke="${INK}" stroke-width="5"/><circle cx="-28" cy="-70" r="9" fill="${INK}"/><circle cx="28" cy="-70" r="9" fill="${INK}"/><ellipse cy="-36" rx="26" ry="18" fill="#f1d3b0"/><circle cy="-42" r="8" fill="${INK}"/>`);

exports.SC = {
  f25: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bank(560, 300, .75) + P.card(780, 520, .7, -12) + P.form(980, 120, .5, -8, 'NOVÝ ÚČET') + DAN(960, 420, { arms: 'hold', mouth: 'smile', s: .85 })),
  p25: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + cabin(560, 380, .8) + tree2(300, 380, .8) + dog(760, 560, .5) + P.envelope(1120, 120, .55, 8) + DAN(980, 420, { arms: 'phone', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m25: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.phone(560, 320, 1.1, -8) + P.laptop(700, 560, .6) + P.tag(1120, 110, .6, '10 000 Kč') + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#e63946' }) + MIA(1130, 430, { arms: 'wave', s: .9, shirt: '#22b14c' })),
  d25: () => svg(room('#fff8d6', '#ffe9a6', '#9aa4b8') + P.sign(560, 50, 420, 'POŠTA', '#ffd500', INK, 56) + P.counter(560, 470, 330, '#ffd500', '3') + EXA(720, 370, { s: .8, shirt: '#2f80ed', mouth: 'smile' }) + P.parcel(560, 400, .7) + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v25: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(400, 300, .9) + dog(640, 520, .8) + P.qmark(1120, 110, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  r25: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + xtree(520, 360, .9) + P.gift(720, 560, .7) + P.qmark(1120, 110, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v25_1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(220, 300, 1) + dog(520, 520, 1) + P.ball(700, 580, .7) + DAN(900, 380, { arms: 'wave', mouth: 'smile', s: 1.1 })),
  v25_2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(220, 300, 1) + dog(560, 560, .7, true) + P.qmark(700, 200, 1) + DAN(900, 380, { arms: 'point', mouth: 'open', s: 1.1 })),
  v25_3: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + P.laptop(360, 470, 1) + P.phone(620, 330, .9, -10) + KID(900, 400, { arms: 'phone', mouth: 'open', s: 1.1 })),
  v25_4: () => svg(outdoor('#1d2433', '#3a4a6b', '#4a5568') + P.house(340, 330, 1.2) + dog(620, 560, .8) + DAN(920, 380, { arms: 'wave', mouth: 'smile', s: 1.1 })),
};
exports.OPT = {
  r25_o1: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + teddy(640, 380, 1.3)),
  r25_o2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.bike(640, 420, 1.6)),
  r25_o3: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + P.books(640, 400, 1.8)),
};
exports.TH = [
  { id: 'f25', sec: 'f', lab: 'PSANÍ 1', hook: ['NOVÝ ÚČET', 'V BANCE'], ua: 'Відкриття рахунку в банку', badge: 'FORMULÁŘ · 8 BODŮ', num: '25/40' },
  { id: 'p25', sec: 'p', lab: 'PSANÍ 2', hook: ['PRONÁJEM', 'CHATY'], ua: 'E-mail: оренда дачі', badge: 'E-MAIL · 12 BODŮ', num: '25/40' },
  { id: 'm25', sec: 'm', lab: 'MLUVENÍ 1', hook: ['TELEFON', 'A TECHNIKA'], ua: 'Телефон і техніка', badge: '10 OTÁZEK + VZORY', num: '25/40' },
  { id: 'd25', sec: 'd', lab: 'MLUVENÍ 2', hook: ['BALÍK', 'NA POŠTĚ'], ua: 'Забрати посилку на пошті', badge: '4 OTÁZKY · 12 BODŮ', num: '25/40' },
  { id: 'v25', sec: 'v', lab: 'MLUVENÍ 3', hook: ['ZTRACENÝ', 'PES'], ua: 'Загублений пес', badge: 'PŘÍBĚH · 10 BODŮ', num: '25/40' },
  { id: 'r25', sec: 'r', lab: 'MLUVENÍ 4', hook: ['DÁREK', 'K VÁNOCŮM'], ua: 'Подарунок дітям на Різдво', badge: 'DIALOG · 7 BODŮ', num: '25/40' },
];
