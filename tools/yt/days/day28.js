// Сцени дня 28: f28 plavecká škola · p28 rozlučka s kolegou · m28 pošta a služby · d28 chlebíčky · v28 pečení dortu · r28 hodina volna
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const pool = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-260" y="-70" width="520" height="140" rx="20" fill="#5cc4ff" stroke="${INK}" stroke-width="8"/>${[-160, -40, 80, 200].map(a => `<path d="M${a - 50} 0 q25 -18 50 0 t50 0" stroke="#fff" stroke-width="6" fill="none"/>`).join('')}<path d="M-260 -20 H260" stroke="#e63946" stroke-width="6" stroke-dasharray="20 14"/>`);
const ring = (x, y, s = 1) => T(x, y, s, 0, `<circle r="70" fill="#e63946" stroke="${INK}" stroke-width="8"/><circle r="32" fill="#cfe8ff" stroke="${INK}" stroke-width="6"/>${[0, 90, 180, 270].map(a => `<rect x="-12" y="-72" width="24" height="40" fill="#fff" transform="rotate(${a})"/>`).join('')}`);
const glass = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-40 -90 H40 L30 20 Q0 40 -30 20Z" fill="#ffd500" stroke="${INK}" stroke-width="6"/><path d="M0 30 V100 M-35 100 H35" stroke="${INK}" stroke-width="8"/>`);
const scissors = (x, y, s = 1) => T(x, y, s, -20, `<circle cx="-50" cy="60" r="30" fill="none" stroke="${INK}" stroke-width="10"/><circle cx="50" cy="60" r="30" fill="none" stroke="${INK}" stroke-width="10"/><path d="M-30 35 L60 -110 M30 35 L-60 -110" stroke="#9aa4b8" stroke-width="14" stroke-linecap="round"/>`);
const tray = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="20" width="400" height="30" rx="12" fill="#c98b55" stroke="${INK}" stroke-width="6"/>${[-130, -45, 40, 125].map(a => `<rect x="${a - 35}" y="-30" width="70" height="48" rx="10" fill="#fff3d6" stroke="${INK}" stroke-width="5"/><circle cx="${a - 12}" cy="-14" r="10" fill="#e63946"/><path d="M${a} -20 h22" stroke="#22b14c" stroke-width="8"/>`).join('')}`);
const oven = (x, y, s = 1, fire = false) => T(x, y, s, 0, `<rect x="-150" y="-130" width="300" height="260" rx="16" fill="#e8ecf4" stroke="${INK}" stroke-width="8"/><rect x="-115" y="-60" width="230" height="160" rx="10" fill="${fire ? '#ff8a3d' : '#3a4a6b'}" stroke="${INK}" stroke-width="6"/>${[-80, -20, 40, 100].map(a => `<circle cx="${a}" cy="-100" r="12" fill="${INK}"/>`).join('')}${fire ? '<path d="M-40 60 q20 -60 40 -20 q20 -50 40 10" stroke="#e63946" stroke-width="10" fill="#ffd500"/>' : ''}`);
const egg = (x, y, s = 1) => T(x, y, s, 0, `<ellipse rx="34" ry="44" fill="#fff8e6" stroke="${INK}" stroke-width="6"/>`);
const bench = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-20" width="320" height="26" rx="8" fill="#c98b55" stroke="${INK}" stroke-width="6"/><rect x="-160" y="-80" width="320" height="22" rx="8" fill="#c98b55" stroke="${INK}" stroke-width="6"/><path d="M-130 6 V80 M130 6 V80" stroke="${INK}" stroke-width="10"/>`);
const cup = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-50 -40 H50 L40 60 H-40Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M50 -10 q40 10 0 40" stroke="${INK}" stroke-width="6" fill="none"/><path d="M-15 -60 q10 -20 0 -40 M15 -60 q10 -20 0 -40" stroke="#9aa4b8" stroke-width="6" fill="none"/>`);

exports.SC = {
  f28: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + pool(600, 560, .9) + ring(1150, 140, .6) + P.form(720, 280, .55, -6, 'PŘIHLÁŠKA') + KID(820, 470, { s: .7, mouth: 'smile' }) + DAN(1010, 420, { arms: 'point', mouth: 'smile', s: .85 })),
  p28: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.envelope(700, 160, .6, -8) + P.gift(620, 520, .6) + glass(1150, 160, .6) + P.laptop(760, 500, .7) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#e63946', s: .9 })),
  m28: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.parcel(640, 540, .7) + P.stamp(760, 230, .6) + scissors(1150, 170, .55) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#22b14c' })),
  d28: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.counter(700, 480, 420, '#9c6435', '') + tray(700, 450, .7) + EXA(760, 360, { s: .8, shirt: '#22b14c', mouth: 'smile' }) + P.box(1150, 150, .45) + DAN(1020, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v28: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8', { window: [200, 60] }) + oven(680, 470, .7, true) + P.cake(760, 220, .6) + egg(1170, 150, .9) + MIA(980, 430, { arms: 'hold', mouth: 'open', shirt: '#e63946', s: .9 })),
  r28: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(640, 300, .9) + bench(700, 600, .7) + cup(1150, 150, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v28_1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.cart(820, 470, 1) + egg(760, 360, 1) + egg(840, 350, 1) + MIA(420, 420, { arms: 'hold', mouth: 'smile', shirt: '#e63946', s: 1.05 })),
  v28_2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.table(640, 560, 440) + P.books(820, 470, .6) + egg(560, 500, .8) + P.cake(660, 470, .6) + MIA(330, 420, { arms: 'point', mouth: 'open', shirt: '#e63946', s: 1.05 })),
  v28_3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + oven(760, 440, 1, true) + P.phone(320, 230, .7) + P.bang(960, 180, .8) + MIA(380, 420, { arms: 'wave', mouth: 'open', shirt: '#e63946', s: 1.05 })),
  v28_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.cake(640, 470, 1) + P.balloon(1050, 200, .8) + MIA(380, 420, { arms: 'hold', mouth: 'smile', shirt: '#e63946', s: 1 }) + EXA(900, 410, { s: 1, shirt: '#9b59b6', mouth: 'smile' })),
};
exports.OPT = {
  r28_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.table(640, 560, 420) + cup(640, 430, 1.4)),
  r28_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.cake(640, 430, 1.4)),
  r28_o3: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(460, 300, 1) + bench(720, 520, 1)),
};
exports.TH = [
  { id: 'f28', sec: 'f', lab: 'PSANÍ 1', hook: ['KURZ', 'PLAVÁNÍ'], ua: 'Курс плавання для сина', badge: 'FORMULÁŘ · 8 BODŮ', num: '28/40' },
  { id: 'p28', sec: 'p', lab: 'PSANÍ 2', hook: ['ROZLUČKA', 'S KOLEGOU'], ua: 'Прощальна вечірка колеги', badge: 'E-MAIL · 12 BODŮ', num: '28/40' },
  { id: 'm28', sec: 'm', lab: 'MLUVENÍ 1', hook: ['POŠTA', 'A SLUŽBY'], ua: 'Пошта й послуги', badge: '10 OTÁZEK + VZORY', num: '28/40' },
  { id: 'd28', sec: 'd', lab: 'MLUVENÍ 2', hook: ['CHLEBÍČKY', 'NA OSLAVU'], ua: 'Канапки на свято', badge: '4 OTÁZKY · 12 BODŮ', num: '28/40' },
  { id: 'v28', sec: 'v', lab: 'MLUVENÍ 3', hook: ['PEČENÍ', 'DORTU'], ua: 'Випікання торта', badge: 'PŘÍBĚH · 10 BODŮ', num: '28/40' },
  { id: 'r28', sec: 'r', lab: 'MLUVENÍ 4', hook: ['HODINA', 'VOLNA'], ua: 'Година вільного часу', badge: 'DIALOG · 7 BODŮ', num: '28/40' },
];
