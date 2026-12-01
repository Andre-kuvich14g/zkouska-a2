// Сцени дня 24: f24 autoškola · p24 schůzka s učitelkou · m24 televize a internet · d24 obchod s elektronikou · v24 zpožděný vlak · r24 jednodenní výlet
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, bubble, room, outdoor, txt, svg, INK, T } = K;

const tv = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-170" y="-110" width="340" height="210" rx="14" fill="#2b2f3a"/><rect x="-150" y="-92" width="300" height="172" rx="6" fill="#5cc4ff"/><path d="M-150 80 L-60 -10 L0 40 L60 -30 L150 80Z" fill="#22b14c"/><circle cx="90" cy="-50" r="20" fill="#ffd500"/><rect x="-14" y="100" width="28" height="40" fill="#2b2f3a"/><rect x="-80" y="136" width="160" height="16" rx="8" fill="#2b2f3a"/>`);
const wifi = (x, y, s = 1) => T(x, y, s, 0, [60, 100, 140].map(r => `<path d="M${-r * .7} ${-r * .7 + 60} A${r} ${r} 0 0 1 ${r * .7} ${-r * .7 + 60}" stroke="#2f80ed" stroke-width="16" fill="none" stroke-linecap="round"/>`).join('') + `<circle cy="70" r="16" fill="#2f80ed"/>`);
const lplate = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-120" y="-80" width="240" height="160" rx="12" fill="#fff" stroke="${INK}" stroke-width="7"/><rect x="-120" y="-80" width="240" height="48" rx="12" fill="#2f80ed"/>${txt(0, -45, 'AUTOŠKOLA', 30, '#fff')}${txt(0, 50, 'L', 90, '#e63946')}`);
const board2 = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="-90" width="400" height="180" rx="10" fill="#1d2433"/>${txt(0, -40, 'BRNO 14:20', 38, '#ffd500')}${txt(0, 30, '+ 60 min', 46, '#ff5a5f')}`);
const cup = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-50 -50 H50 L40 60 H-40Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M50 -20 q40 0 30 40 q-6 20 -36 20" stroke="${INK}" stroke-width="6" fill="none"/>${[-20, 10].map(a => `<path d="M${a} -70 q12 -20 0 -40" stroke="#9aa4b8" stroke-width="6" fill="none"/>`).join('')}`);
const paper = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-110" y="-80" width="220" height="160" fill="#f4f1e8" stroke="${INK}" stroke-width="5"/>${txt(0, -45, 'NOVINY', 28, INK)}${[-10, 15, 40].map(a => `<rect x="-90" y="${a}" width="180" height="10" fill="#9aa4b8"/>`).join('')}`);
const castle = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-60" width="320" height="200" fill="#d6ccb0" stroke="${INK}" stroke-width="7"/>${[-160, -80, 0, 80].map(a => `<rect x="${a}" y="-90" width="40" height="34" fill="#d6ccb0" stroke="${INK}" stroke-width="6"/>`).join('')}<rect x="-60" y="-200" width="120" height="150" fill="#c9bd9c" stroke="${INK}" stroke-width="7"/><path d="M-70 -200 L0 -280 L70 -200Z" fill="#e63946" stroke="${INK}" stroke-width="6"/><path d="M-36 140 V60 Q0 20 36 60 V140Z" fill="#6b4a2b"/>`);
const mountains = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-300 160 L-120 -140 L40 160Z" fill="#6b7590"/><path d="M-170 -60 L-120 -140 L-70 -60 L-100 -70 L-120 -50 L-140 -70Z" fill="#fff"/><path d="M-60 160 L120 -100 L300 160Z" fill="#8a94ad"/><path d="M75 -35 L120 -100 L165 -35 L140 -45 L120 -25 L100 -45Z" fill="#fff"/>`);
const lake = (x, y, s = 1) => T(x, y, s, 0, `<ellipse rx="300" ry="90" fill="#5cc4ff" stroke="#2f80ed" stroke-width="6"/><path d="M-200 0 q30 -14 60 0 q30 14 60 0 M40 20 q30 -14 60 0 q30 14 60 0" stroke="#fff" stroke-width="7" fill="none"/>`);
const OLD = (x, y, o = {}) => DAN(x, y, Object.assign({ hair: '#9aa4b8', shirt: '#6b7590' }, o));

exports.SC = {
  f24: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + P.car(460, 380, .9, '#22b14c') + lplate(700, 200, .8) + P.form(980, 120, .5, -8, 'PŘIHLÁŠKA') + DAN(960, 420, { arms: 'hold', mouth: 'smile', s: .85 })),
  p24: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + P.school(600, 220, .7) + P.envelope(700, 470, .7, -8) + P.clock(1150, 110, .6, 4, 0) + DAN(980, 410, { arms: 'phone', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m24: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + tv(640, 330, 1) + wifi(1120, 110, .55) + P.laptop(560, 560, .6) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#e63946' }) + MIA(1130, 430, { arms: 'wave', s: .9, shirt: '#22b14c' })),
  d24: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.sign(560, 50, 420, 'ELEKTRO', '#2f80ed', '#fff', 52) + P.counter(560, 470, 330, '#2f80ed', '') + EXA(720, 370, { s: .8, shirt: '#ffd500', mouth: 'smile' }) + P.laptop(660, 420, .7) + P.tag(1100, 120, .9, '15 990 Kč') + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v24: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#9aa4b8') + board2(640, 160, .9) + P.train(560, 440, .8) + P.clock(1150, 110, .6, 2, 20) + OLD(1000, 420, { arms: 'down', mouth: 'open', s: .9 })),
  r24: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + castle(560, 360, .6) + mountains(760, 300, .5) + P.qmark(1100, 110, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v24_1: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#9aa4b8') + P.train(360, 440, 1.1) + P.ticket(640, 260, .8) + OLD(900, 380, { arms: 'hold', mouth: 'smile', s: 1.1 })),
  v24_2: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#9aa4b8') + board2(420, 220, 1.2) + OLD(900, 380, { arms: 'down', mouth: 'open', s: 1.1 })),
  v24_3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435', { window: [200, 60] }) + P.table(260, 560, 520) + cup(400, 470, 1) + paper(580, 460, .9) + OLD(900, 380, { arms: 'hold', mouth: 'smile', s: 1.1 })),
  v24_4: () => svg(outdoor('#1d2433', '#3a4a6b', '#4a5568') + P.train(360, 440, 1.1) + P.sign(160, 60, 380, 'BRNO', '#2f80ed', '#fff', 56) + P.clock(640, 140, .8, 10, 30) + OLD(900, 380, { arms: 'wave', mouth: 'smile', s: 1.1 })),
};
exports.OPT = {
  r24_o1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + castle(640, 380, 1.2)),
  r24_o2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + mountains(640, 380, 1.2)),
  r24_o3: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + lake(640, 470, 1.3)),
};
exports.TH = [
  { id: 'f24', sec: 'f', lab: 'PSANÍ 1', hook: ['PŘIHLÁŠKA', 'DO AUTOŠKOLY'], ua: 'Заявка в автошколу', badge: 'FORMULÁŘ · 8 BODŮ', num: '24/40' },
  { id: 'p24', sec: 'p', lab: 'PSANÍ 2', hook: ['SCHŮZKA', 'S UČITELKOU'], ua: 'E-mail: зустріч з учителькою', badge: 'E-MAIL · 12 BODŮ', num: '24/40' },
  { id: 'm24', sec: 'm', lab: 'MLUVENÍ 1', hook: ['TELEVIZE', 'A INTERNET'], ua: 'Телебачення та інтернет', badge: '10 OTÁZEK + VZORY', num: '24/40' },
  { id: 'd24', sec: 'd', lab: 'MLUVENÍ 2', hook: ['NOVÝ', 'NOTEBOOK'], ua: 'У магазині електроніки', badge: '4 OTÁZKY · 12 BODŮ', num: '24/40' },
  { id: 'v24', sec: 'v', lab: 'MLUVENÍ 3', hook: ['ZPOŽDĚNÝ', 'VLAK'], ua: 'Потяг запізнюється', badge: 'PŘÍBĚH · 10 BODŮ', num: '24/40' },
  { id: 'r24', sec: 'r', lab: 'MLUVENÍ 4', hook: ['VÝLET', 'V SOBOTU'], ua: 'Одноденна поїздка в суботу', badge: 'DIALOG · 7 BODŮ', num: '24/40' },
];
