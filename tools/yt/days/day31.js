// Сцени дня 31: f31 cestovní kancelář · p31 kadeřník · m31 Česko · d31 mobilní tarif · v31 pracovní pohovor · r31 jídlo na výlet
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, room, outdoor, svg, INK, T } = K;

const castle = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-60" width="320" height="200" fill="#e9dcc3" stroke="${INK}" stroke-width="8"/>${[-160, 120].map(a => `<rect x="${a}" y="-170" width="70" height="310" fill="#e9dcc3" stroke="${INK}" stroke-width="8"/><path d="M${a - 10} -170 L${a + 35} -250 L${a + 80} -170Z" fill="#e63946" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`).join('')}<path d="M-30 140 V60 Q0 30 30 60 V140" fill="#9c6435" stroke="${INK}" stroke-width="7"/>`);
const scissors = (x, y, s = 1) => T(x, y, s, -30, `<circle cx="-40" cy="60" r="28" fill="none" stroke="${INK}" stroke-width="10"/><circle cx="40" cy="60" r="28" fill="none" stroke="${INK}" stroke-width="10"/><path d="M-25 38 L40 -90 M25 38 L-40 -90" stroke="#9aa4b8" stroke-width="14" stroke-linecap="round"/>`);
const mirror = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="0" rx="110" ry="150" fill="#cfe8ff" stroke="${INK}" stroke-width="9"/><path d="M-50 -60 L10 -110 M-30 -10 L40 -70" stroke="#fff" stroke-width="12" stroke-linecap="round"/>`);
const cv = (x, y, s = 1) => T(x, y, s, -5, `<rect x="-110" y="-140" width="220" height="280" rx="8" fill="#fff" stroke="${INK}" stroke-width="7"/><circle cx="-50" cy="-80" r="30" fill="#ffd500" stroke="${INK}" stroke-width="5"/><path d="M0 -95 H80 M0 -65 H70 M-80 -10 H80 M-80 20 H80 M-80 50 H60 M-80 80 H80" stroke="${INK}" stroke-width="8"/>`);
const apple = (x, y, s = 1) => T(x, y, s, 0, `<circle cx="0" cy="10" r="70" fill="#e63946" stroke="${INK}" stroke-width="8"/><path d="M0 -55 Q10 -90 30 -100" stroke="#6b3d17" stroke-width="10" fill="none"/><path d="M10 -70 Q60 -100 70 -60 Q30 -50 10 -70Z" fill="#22b14c" stroke="${INK}" stroke-width="5"/>`);
const sandw = (x, y, s = 1) => T(x, y, s, 0, [[-120, 0], [0, -20], [120, 0]].map(([a, b]) => `<rect x="${a - 50}" y="${b - 25}" width="100" height="50" rx="10" fill="#f4d28c" stroke="${INK}" stroke-width="6"/><circle cx="${a - 20}" cy="${b - 25}" r="14" fill="#e63946" stroke="${INK}" stroke-width="4"/><circle cx="${a + 15}" cy="${b - 27}" r="12" fill="#22b14c" stroke="${INK}" stroke-width="4"/>`).join(''));

exports.SC = {
  f31: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + castle(620, 380, .6) + P.suitcase(780, 580, .55) + P.form(860, 230, .45, -6, 'OBJEDNÁVKA') + DAN(1060, 420, { arms: 'point', mouth: 'smile', s: .9 })),
  p31: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + mirror(620, 330, .75) + scissors(780, 330, .6) + P.envelope(1150, 130, .5, -8) + DAN(960, 430, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m31: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + castle(620, 380, .6) + P.flag(800, 300, .6) + P.qmark(1150, 110, .6) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#22b14c', s: .9 })),
  d31: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.counter(640, 500, 330, '#9c6435', 'MOBIL') + P.phone(560, 380, .7) + EXA(720, 370, { s: .8, shirt: '#22b14c', mouth: 'smile' }) + P.qmark(1150, 110, .55) + DAN(1000, 430, { arms: 'point', mouth: 'open', s: .9 })),
  v31: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.table(820, 560, 360) + cv(800, 430, .45) + EXA(620, 440, { s: .8, shirt: '#2a3350', mouth: 'smile' }) + MIA(1040, 450, { arms: 'down', mouth: 'smile', s: .85, shirt: '#9b59b6' })),
  r31: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.backpack(640, 540, .55) + apple(790, 580, .4) + P.qmark(1150, 110, .6) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v31_1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.laptop(700, 430, 1.0) + MIA(330, 440, { arms: 'point', mouth: 'smile', s: 1.05, shirt: '#9b59b6' })),
  v31_2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + cv(640, 380, 1) + P.envelope(900, 300, .7, 8) + MIA(330, 450, { arms: 'hold', mouth: 'smile', s: 1, shirt: '#9b59b6' })),
  v31_3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.table(640, 580, 520) + EXA(420, 440, { s: 1, shirt: '#2a3350', mouth: 'open' }) + MIA(860, 450, { arms: 'down', mouth: 'smile', s: 1, shirt: '#9b59b6' })),
  v31_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.phone(560, 380, .9) + P.check(820, 250, .8) + MIA(1000, 450, { arms: 'wave', mouth: 'smile', s: 1, shirt: '#9b59b6' })),
};
exports.OPT = {
  r31_o1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + sandw(640, 420, 1.6)),
  r31_o2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + apple(540, 430, 1.4) + apple(760, 460, 1.1)),
  r31_o3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.pizza(640, 430, 1.4)),
};
exports.TH = [
  { id: 'f31', sec: 'f', lab: 'PSANÍ 1', hook: ['CESTOVNÍ', 'KANCELÁŘ'], ua: 'Замовлення поїздки', badge: 'FORMULÁŘ · 8 BODŮ', num: '31/40' },
  { id: 'p31', sec: 'p', lab: 'PSANÍ 2', hook: ['KE', 'KADEŘNÍKOVI'], ua: 'Запис до перукаря', badge: 'E-MAIL · 12 BODŮ', num: '31/40' },
  { id: 'm31', sec: 'm', lab: 'MLUVENÍ 1', hook: ['ČESKO'], ua: 'Чехія', badge: '10 OTÁZEK + VZORY', num: '31/40' },
  { id: 'd31', sec: 'd', lab: 'MLUVENÍ 2', hook: ['NOVÝ', 'TARIF'], ua: 'Новий мобільний тариф', badge: '4 OTÁZKY · 12 BODŮ', num: '31/40' },
  { id: 'v31', sec: 'v', lab: 'MLUVENÍ 3', hook: ['PRACOVNÍ', 'POHOVOR'], ua: 'Співбесіда', badge: 'PŘÍBĚH · 10 BODŮ', num: '31/40' },
  { id: 'r31', sec: 'r', lab: 'MLUVENÍ 4', hook: ['JÍDLO', 'NA VÝLET'], ua: 'Що взяти на прогулянку', badge: 'DIALOG · 7 BODŮ', num: '31/40' },
];
