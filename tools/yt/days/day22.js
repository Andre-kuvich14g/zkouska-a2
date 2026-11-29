// Сцени дня 22: f22 zubní ordinace (registrace) · p22 objednávka dortu · m22 narozeniny · d22 voláte do pizzerie · v22 u zubaře · r22 v neděli bude pršet
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, bubble, room, outdoor, txt, svg, INK, T } = K;

const tooth = (x, y, s = 1, sad = false) => T(x, y, s, 0, `<path d="M-70 -80 Q-90 -120 -40 -120 Q0 -100 40 -120 Q90 -120 70 -80 Q80 0 50 80 Q40 110 25 80 L10 20 Q0 10 -10 20 L-25 80 Q-40 110 -50 80 Q-80 0 -70 -80Z" fill="#fff" stroke="${INK}" stroke-width="7"/><circle cx="-24" cy="-50" r="8" fill="${INK}"/><circle cx="24" cy="-50" r="8" fill="${INK}"/><path d="${sad ? 'M-22 -10 Q0 -26 22 -10' : 'M-22 -20 Q0 0 22 -20'}" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`);
const chair = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-160 40 H120 Q170 40 180 -20 L200 -60" stroke="#2f80ed" stroke-width="40" fill="none" stroke-linecap="round"/><rect x="-20" y="50" width="30" height="110" fill="#9aa4b8"/><rect x="-90" y="150" width="170" height="24" rx="10" fill="#6b7590"/><circle cx="140" cy="-180" r="40" fill="#ffd500" stroke="${INK}" stroke-width="6"/><path d="M140 -140 V-60" stroke="${INK}" stroke-width="8"/>`);
const pills = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-60" y="-90" width="120" height="160" rx="16" fill="#fff" stroke="${INK}" stroke-width="6"/><rect x="-60" y="-90" width="120" height="44" rx="12" fill="#e63946"/>${txt(0, 20, '+', 80, '#e63946')}`);
const bigcake = (x, y, s = 1, n = 5) => T(x, y, s, 0, `<rect x="-150" y="-40" width="300" height="120" rx="20" fill="#f4a3c0" stroke="${INK}" stroke-width="6"/><rect x="-110" y="-120" width="220" height="90" rx="18" fill="#ffd1e0" stroke="${INK}" stroke-width="6"/>${Array.from({ length: n }, (_, i) => { const cx = -80 + i * 160 / (n - 1); return `<rect x="${cx - 7}" y="-180" width="14" height="60" fill="#2f80ed"/><path d="M${cx} -205 q12 14 0 24 q-12 -10 0 -24" fill="#ffb000"/>`; }).join('')}`);
const rain = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="0" rx="150" ry="70" fill="#9aa4b8"/><ellipse cx="-80" cy="20" rx="90" ry="55" fill="#b7c0d1"/><ellipse cx="90" cy="20" rx="90" ry="55" fill="#b7c0d1"/>${[-90, -30, 30, 90].map(a => `<path d="M${a} 90 l-14 40" stroke="#2f80ed" stroke-width="10" stroke-linecap="round"/>`).join('')}`);
const pin = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 -60 Q34 -60 34 -20 L24 90 H-24 L-34 -20 Q-34 -60 0 -60Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M-26 0 H26" stroke="#e63946" stroke-width="10"/><circle cy="-80" r="8" fill="none"/>`);
const bowl = (x, y, s = 1) => T(x, y, s, 0, `<circle r="90" fill="#2b2f3a"/><circle cx="-24" cy="-30" r="12" fill="#fff"/><circle cx="12" cy="-38" r="12" fill="#fff"/><circle cx="-4" cy="-6" r="12" fill="#fff"/>` + pin(200, 0, 1) + pin(290, -10, 1) + pin(245, 40, .9));
const museum = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-220 -40 L0 -160 L220 -40Z" fill="#e8e2d0" stroke="${INK}" stroke-width="7"/><rect x="-200" y="-40" width="400" height="30" fill="#d6ccb0" stroke="${INK}" stroke-width="6"/>${[-160, -80, 0, 80, 160].map(a => `<rect x="${a - 18}" y="-10" width="36" height="180" fill="#f4efe0" stroke="${INK}" stroke-width="5"/>`).join('')}<rect x="-220" y="170" width="440" height="34" fill="#d6ccb0" stroke="${INK}" stroke-width="6"/>${txt(0, -70, 'MUZEUM', 34, INK)}`);
const cinema = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="-140" width="400" height="260" rx="16" fill="#2b2f3a"/><rect x="-170" y="-110" width="340" height="190" fill="#5cc4ff"/>${txt(0, 0, '🎬', 90)}<path d="M-60 120 l60 -40 l60 40" fill="#e63946"/>`);
const OLD = (x, y, o = {}) => DAN(x, y, Object.assign({ hair: '#9aa4b8', shirt: '#6b7590' }, o));

exports.SC = {
  f22: () => svg(room('#eaf6ff', '#cfe9ff', '#9aa4b8') + P.sign(600, 50, 380, 'ZUBNÍ ORDINACE', '#2f80ed', '#fff', 40) + tooth(690, 330, .9) + P.form(980, 120, .5, -8, 'REGISTRACE') + DAN(980, 420, { arms: 'hold', mouth: 'smile', s: .9 })),
  p22: () => svg(room('#fff0f5', '#ffd6e5', '#9c6435') + bigcake(700, 420, .9) + P.envelope(1080, 120, .7, 8) + MIA(1020, 420, { arms: 'phone', mouth: 'open', shirt: '#22b14c', s: .9 })),
  m22: () => svg(room('#fdecef', '#f9c9d2', '#9c6435') + bigcake(640, 470, .75) + P.gift(560, 560, .7, '#2f80ed') + DAN(940, 410, { arms: 'up', mouth: 'open', shirt: '#e63946' }) + KID(1120, 470, { s: .75, arms: 'wave', mouth: 'open' })),
  d22: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.sign(560, 50, 400, 'PIZZERIE', '#e63946', '#fff', 48) + P.pizza(700, 400, .9) + P.qmark(1100, 110, .6) + DAN(980, 410, { arms: 'phone', mouth: 'open', shirt: '#2f80ed' })),
  v22: () => svg(room('#eaf6ff', '#cfe9ff', '#9aa4b8') + chair(680, 420, .9) + tooth(1100, 150, .55, true) + OLD(960, 420, { arms: 'down', mouth: 'open', s: .9 })),
  r22: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#6fa45a') + rain(700, 140, 1) + P.qmark(1100, 110, .7) + DAN(940, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1110, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v22_1: () => svg(room('#eef3ff', '#cfdcff', '#9c6435', { window: [900, 60] }) + tooth(420, 330, 1.1, true) + OLD(820, 380, { arms: 'down', mouth: 'open', s: 1.1 })),
  v22_2: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + bubble(160, 80, 420, 'Ordinace MUDr. Malé', 34, 'r') + OLD(820, 380, { arms: 'phone', mouth: 'open', s: 1.1 }) + P.clock(300, 330, .9, 8, 0)),
  v22_3: () => svg(room('#eaf6ff', '#cfe9ff', '#9aa4b8') + chair(520, 420, 1.1) + EXA(880, 360, { s: 1.05, shirt: '#ffffff', mouth: 'smile' })),
  v22_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435', { window: [200, 60] }) + P.table(300, 560, 420) + pills(500, 470, 1) + OLD(880, 380, { arms: 'hold', mouth: 'smile', s: 1.1 })),
};
exports.OPT = {
  r22_o1: () => svg(room('#2b2f3a', '#3a4050', '#1d2029') + cinema(640, 380, 1.4)),
  r22_o2: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + bowl(500, 420, 1.4)),
  r22_o3: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#6fa45a') + museum(640, 400, 1.3)),
};
exports.TH = [
  { id: 'f22', sec: 'f', lab: 'PSANÍ 1', hook: ['REGISTRACE', 'U ZUBAŘE'], ua: 'Реєстрація в стоматолога', badge: 'FORMULÁŘ · 8 BODŮ', num: '22/40' },
  { id: 'p22', sec: 'p', lab: 'PSANÍ 2', hook: ['OBJEDNÁVKA', 'DORTU'], ua: 'E-mail: замовлення торта', badge: 'E-MAIL · 12 BODŮ', num: '22/40' },
  { id: 'm22', sec: 'm', lab: 'MLUVENÍ 1', hook: ['NAROZE-', 'NINY'], ua: 'День народження', badge: '10 OTÁZEK + VZORY', num: '22/40' },
  { id: 'd22', sec: 'd', lab: 'MLUVENÍ 2', hook: ['VOLÁTE DO', 'PIZZERIE'], ua: 'Дзвінок у піцерію', badge: '4 OTÁZKY · 12 BODŮ', num: '22/40' },
  { id: 'v22', sec: 'v', lab: 'MLUVENÍ 3', hook: ['U', 'ZUBAŘE'], ua: 'У зубного лікаря', badge: 'PŘÍBĚH · 10 BODŮ', num: '22/40' },
  { id: 'r22', sec: 'r', lab: 'MLUVENÍ 4', hook: ['BUDE', 'PRŠET!'], ua: 'Дощова неділя: що робимо?', badge: 'DIALOG · 7 BODŮ', num: '22/40' },
];
