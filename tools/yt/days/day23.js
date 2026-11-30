// Сцени дня 23: f23 pojišťovna (hlášení škody) · p23 oprava pračky · m23 kultura · d23 v lékárně · v23 reklamace bot · r23 dárek do nového bytu
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, bubble, room, outdoor, txt, svg, INK, T } = K;

const washer = (x, y, s = 1, broken = false) => T(x, y, s, 0, `<rect x="-130" y="-160" width="260" height="320" rx="18" fill="#f4f6fa" stroke="${INK}" stroke-width="7"/><rect x="-130" y="-160" width="260" height="60" rx="18" fill="#dfe4ee" stroke="${INK}" stroke-width="7"/><circle cx="-80" cy="-130" r="12" fill="#2f80ed"/><circle cx="-40" cy="-130" r="12" fill="#22b14c"/><circle r="90" cy="30" fill="#9fd3ff" stroke="${INK}" stroke-width="8"/><path d="M-60 50 Q0 80 60 50" stroke="#5aa9e6" stroke-width="8" fill="none"/>` + (broken ? `<path d="M-150 170 Q-60 200 0 175 Q80 150 170 185" stroke="#5cc4ff" stroke-width="18" fill="none" stroke-linecap="round"/>` : ''));
const mask = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-120 -60 Q0 -110 120 -60 Q120 40 0 90 Q-120 40 -120 -60Z" fill="#ffd500" stroke="${INK}" stroke-width="7"/><path d="M-70 -20 q20 -16 40 0 M30 -20 q20 -16 40 0" stroke="${INK}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-40 30 Q0 64 40 30" stroke="${INK}" stroke-width="8" fill="none" stroke-linecap="round"/>`);
const curtain = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-260" y="-200" width="520" height="40" fill="#8b1e2b"/><path d="M-260 -160 Q-200 0 -250 200 H-120 Q-170 0 -110 -160Z" fill="#c0283a"/><path d="M260 -160 Q200 0 250 200 H120 Q170 0 110 -160Z" fill="#c0283a"/>`);
const bottle = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-40" y="-110" width="80" height="30" rx="6" fill="#fff" stroke="${INK}" stroke-width="5"/><rect x="-60" y="-80" width="120" height="180" rx="20" fill="#c97a2b" stroke="${INK}" stroke-width="6"/><rect x="-50" y="-30" width="100" height="70" rx="6" fill="#fff"/>${txt(0, 15, 'SIRUP', 22, INK)}`);
const lamp = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-90 -120 H90 L60 -20 H-60Z" fill="#ffd500" stroke="${INK}" stroke-width="7"/><rect x="-8" y="-20" width="16" height="160" fill="${INK}"/><rect x="-70" y="140" width="140" height="24" rx="10" fill="${INK}"/>`);
const frame = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-110" width="320" height="220" rx="8" fill="#c98b55" stroke="${INK}" stroke-width="7"/><rect x="-130" y="-80" width="260" height="160" fill="#bfe6ff"/><path d="M-130 80 L-50 -10 L10 50 L60 0 L130 80Z" fill="#22b14c"/><circle cx="70" cy="-40" r="22" fill="#ffd500"/>`);
const receipt = (x, y, s = 1, r = 0) => T(x, y, s, r, `<path d="M0 0 H150 V200 l-15 -12 l-15 12 l-15 -12 l-15 12 l-15 -12 l-15 12 l-15 -12 l-15 12 l-15 -12 l-15 12Z" fill="#fff" stroke="${INK}" stroke-width="5"/>${[40, 70, 100, 130].map(a => `<rect x="20" y="${a}" width="${a === 130 ? 70 : 110}" height="10" fill="#9aa4b8"/>`).join('')}`);
const rainy = (x, y, s = 1) => T(x, y, s, 0, `<ellipse rx="160" ry="70" fill="#9aa4b8"/><ellipse cx="-90" cy="20" rx="90" ry="55" fill="#b7c0d1"/><ellipse cx="90" cy="20" rx="90" ry="55" fill="#b7c0d1"/>${[-100, -40, 20, 80].map(a => `<path d="M${a} 90 l-14 40" stroke="#2f80ed" stroke-width="10" stroke-linecap="round"/>`).join('')}`);
const PANI = (x, y, o = {}) => MIA(x, y, Object.assign({ hair: '#8a5a2b', shirt: '#9b59b6' }, o));

exports.SC = {
  f23: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + P.car(420, 360, .9, '#2f80ed') + P.bang(560, 360, .7, '!') + P.form(980, 120, .5, -8, 'POJIŠŤOVNA') + DAN(960, 420, { arms: 'hold', mouth: 'open', s: .85 })),
  p23: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + washer(680, 400, 1, true) + P.envelope(1080, 110, .7, 8) + DAN(1000, 420, { arms: 'phone', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m23: () => svg(room('#2b2f3a', '#3a4050', '#1d2029') + curtain(700, 380, 1) + mask(700, 380, .9) + DAN(960, 420, { arms: 'up', mouth: 'open', shirt: '#e63946' }) + MIA(1120, 430, { arms: 'wave', s: .9, shirt: '#22b14c' })),
  d23: () => svg(room('#eaf6ef', '#c9ecd6', '#9aa4b8') + P.sign(560, 50, 400, 'LÉKÁRNA', '#22b14c', '#fff', 52) + P.counter(560, 470, 330, '#22b14c', '') + EXA(720, 370, { s: .8, shirt: '#ffffff', mouth: 'smile' }) + bottle(640, 380, .7) + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v23: () => svg(room('#fff6dd', '#ffe7a8', '#9c6435') + P.shoe(560, 470, 1.1) + P.crack(720, 420, 1.2) + receipt(820, 300, .8, 10) + PANI(1060, 420, { arms: 'point', mouth: 'open', s: .9 })),
  r23: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435', { window: [600, 70] }) + P.gift(620, 520, .9, '#e63946') + P.qmark(760, 160, .7) + P.box(540, 380, .8, 0, '') + DAN(980, 410, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1160, 420, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v23_1: () => svg(room('#fff6dd', '#ffe7a8', '#9c6435') + P.sign(160, 50, 420, 'OBUV', '#2f80ed', '#fff', 56) + P.shoe(300, 460, 1.3) + P.tag(560, 360, .9, '1 200 Kč') + PANI(900, 380, { arms: 'hold', mouth: 'smile', s: 1.1 })),
  v23_2: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#6fa45a') + rainy(400, 140, 1.1) + P.shoe(300, 520, 1.2, 0) + P.crack(450, 480, 1.4) + PANI(900, 380, { arms: 'down', mouth: 'open', s: 1.1 })),
  v23_3: () => svg(room('#eef3ff', '#cfdcff', '#9c6435', { window: [200, 60] }) + P.table(260, 560, 520) + receipt(420, 330, 1.1, -8) + P.qmark(620, 200, .8) + PANI(900, 380, { arms: 'hold', mouth: 'open', s: 1.1 })),
  v23_4: () => svg(room('#fff6dd', '#ffe7a8', '#9c6435') + P.counter(140, 460, 420, '#ff9f00', '') + EXA(320, 360, { s: 1.0, mouth: 'smile' }) + P.box(250, 300, .9, 0, '') + P.check(470, 230, .9) + PANI(820, 380, { arms: 'wave', mouth: 'smile', s: 1.1 })),
};
exports.OPT = {
  r23_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + lamp(640, 380, 1.6)),
  r23_o2: () => svg(room('#eaf6e2', '#cdebbd', '#9c6435') + P.plant(640, 560, 2.0)),
  r23_o3: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + frame(640, 360, 1.4)),
};
exports.TH = [
  { id: 'f23', sec: 'f', lab: 'PSANÍ 1', hook: ['HLÁŠENÍ', 'ŠKODY'], ua: 'Страховка: повідомлення про шкоду', badge: 'FORMULÁŘ · 8 BODŮ', num: '23/40' },
  { id: 'p23', sec: 'p', lab: 'PSANÍ 2', hook: ['ROZBITÁ', 'PRAČKA'], ua: 'E-mail у сервіс: ремонт пральки', badge: 'E-MAIL · 12 BODŮ', num: '23/40' },
  { id: 'm23', sec: 'm', lab: 'MLUVENÍ 1', hook: ['KULTURA'], ua: 'Культура', badge: '10 OTÁZEK + VZORY', num: '23/40' },
  { id: 'd23', sec: 'd', lab: 'MLUVENÍ 2', hook: ['V', 'LÉKÁRNĚ'], ua: 'В аптеці: ліки від кашлю', badge: '4 OTÁZKY · 12 BODŮ', num: '23/40' },
  { id: 'v23', sec: 'v', lab: 'MLUVENÍ 3', hook: ['REKLAMACE', 'BOT'], ua: 'Повернення взуття', badge: 'PŘÍBĚH · 10 BODŮ', num: '23/40' },
  { id: 'r23', sec: 'r', lab: 'MLUVENÍ 4', hook: ['DÁREK', 'DO BYTU'], ua: 'Подарунок на новосілля', badge: 'DIALOG · 7 BODŮ', num: '23/40' },
];
