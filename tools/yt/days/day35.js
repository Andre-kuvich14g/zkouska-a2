// Сцени дня 35: f35 fotbalový turnaj · p35 díky za pomoc (stěhování) · m35 sousedé a dům · d35 půjčovna aut · v35 zimní den · r35 sousedka je nemocná
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const snow = (n = 26) => Array.from({ length: n }, (_, i) => `<circle cx="${(i * 97) % 1280}" cy="${(i * 53) % 600 + 20}" r="${6 + (i % 3) * 3}" fill="#fff" stroke="#c9d6ea" stroke-width="2"/>`).join('');
const ice = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="0" rx="300" ry="70" fill="#d8f1ff" stroke="${INK}" stroke-width="8"/><path d="M-200 -10 l60 20 M40 -20 l80 25 M-60 30 l50 -15" stroke="#8fc6e8" stroke-width="6"/>`);
const snowman = (x, y, s = 1) => T(x, y, s, 0, `<circle cx="0" cy="60" r="90" fill="#fff" stroke="${INK}" stroke-width="8"/><circle cx="0" cy="-70" r="60" fill="#fff" stroke="${INK}" stroke-width="8"/><circle cx="-20" cy="-80" r="7" fill="${INK}"/><circle cx="20" cy="-80" r="7" fill="${INK}"/><path d="M0 -68 l40 10 l-40 8z" fill="#ff8a3d" stroke="${INK}" stroke-width="4"/>`);
const tea = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-60" y="-50" width="120" height="110" rx="18" fill="#ffd36b" stroke="${INK}" stroke-width="8"/><path d="M60 -20 q50 0 50 30 q0 30 -50 30" fill="none" stroke="${INK}" stroke-width="8"/><path d="M-25 -70 q15 -25 0 -50 M15 -70 q15 -25 0 -50" stroke="#9aa4b8" stroke-width="6" fill="none"/>`);
const soup = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-120 -20 h240 q0 120 -120 120 q-120 0 -120 -120z" fill="#ffb35c" stroke="${INK}" stroke-width="8"/><path d="M-40 -40 q15 -30 0 -60 M20 -40 q15 -30 0 -60" stroke="#9aa4b8" stroke-width="6" fill="none"/>`);
const flowers = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 120 V-20 M-40 120 L-30 -10 M40 120 L30 -10" stroke="#2f9e6e" stroke-width="8"/>` + [[0, -40], [-40, -30], [40, -30], [-20, -70], [20, -70]].map(([a, b], i) => `<circle cx="${a}" cy="${b}" r="26" fill="${['#ff6b8a', '#ffd36b', '#b38cff', '#ff8a3d', '#ff6b8a'][i]}" stroke="${INK}" stroke-width="6"/>`).join('') + `<path d="M-60 60 h120 l-20 70 h-80z" fill="#9b59b6" stroke="${INK}" stroke-width="7"/>`);

exports.SC = {
  f35: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + P.ball(600, 520, .6) + P.form(820, 320, .45, -6, 'REGISTRACE') + DAN(1050, 430, { arms: 'point', mouth: 'open', s: .9, shirt: '#2f80ed' })),
  p35: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.box(520, 520, .6) + P.box(640, 560, .5) + P.pizza(780, 520, .45) + P.envelope(1150, 130, .5, -8) + DAN(1020, 430, { mouth: 'smile', s: .9 })),
  m35: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.house(600, 380, .6) + P.key(820, 520, .5) + MIA(1040, 440, { mouth: 'smile', s: .9, shirt: '#9b59b6' })),
  d35: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.car(620, 500, .7) + P.key(840, 330, .5) + P.qmark(1150, 110, .55) + DAN(1020, 430, { arms: 'point', mouth: 'open', s: .9 })),
  v35: () => svg(outdoor('#bfe3ff', '#f4fbff', '#ffffff') + snow() + ice(600, 600, .7) + snowman(860, 430, .6) + KID(1060, 500, { mouth: 'smile', shirt: '#ff7a3d' })),
  r35: () => svg(room('#eaf7ff', '#c9ecff', '#9aa4b8') + P.bed(560, 500, .6) + soup(800, 520, .45) + P.qmark(1150, 110, .6) + DAN(1020, 430, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  outro: () => S2.promo(),
};
exports.PN = {
  v35_1: () => svg(outdoor('#bfe3ff', '#f4fbff', '#ffffff') + snow(40) + P.house(640, 400, .9)),
  v35_2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + KID(520, 480, { mouth: 'smile', shirt: '#ff7a3d' }) + KID(760, 480, { mouth: 'smile', shirt: '#2f80ed', hair: '#7a3b12' })),
  v35_3: () => svg(outdoor('#bfe3ff', '#f4fbff', '#ffffff') + snow() + ice(640, 560, 1) + KID(640, 420, { mouth: 'smile', shirt: '#ff7a3d' })),
  v35_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + tea(520, 460, 1) + KID(820, 480, { mouth: 'smile', shirt: '#2f80ed' })),
};
exports.OPT = {
  r35_o1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.cart(640, 440, 1.2)),
  r35_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + soup(640, 440, 1.3)),
  r35_o3: () => svg(room('#eaf7ff', '#c9ecff', '#9aa4b8') + flowers(640, 420, 1.3)),
};
exports.TH = [
  { id: 'f35', sec: 'f', lab: 'PSANÍ 1', hook: ['FOTBALOVÝ', 'TURNAJ'], ua: 'Реєстрація на футбольний турнір', badge: 'FORMULÁŘ · 8 BODŮ', num: '35/40' },
  { id: 'p35', sec: 'p', lab: 'PSANÍ 2', hook: ['DÍKY ZA', 'POMOC!'], ua: 'Подяка за допомогу з переїздом', badge: 'E-MAIL · 12 BODŮ', num: '35/40' },
  { id: 'm35', sec: 'm', lab: 'MLUVENÍ 1', hook: ['SOUSEDÉ', 'A DŮM'], ua: 'Сусіди й будинок', badge: '10 OTÁZEK + VZORY', num: '35/40' },
  { id: 'd35', sec: 'd', lab: 'MLUVENÍ 2', hook: ['PŮJČOVNA', 'AUT'], ua: 'Прокат авто', badge: '4 OTÁZKY · 12 BODŮ', num: '35/40' },
  { id: 'v35', sec: 'v', lab: 'MLUVENÍ 3', hook: ['ZIMNÍ', 'DEN'], ua: 'Зимовий день', badge: 'PŘÍBĚH · 10 BODŮ', num: '35/40' },
  { id: 'r35', sec: 'r', lab: 'MLUVENÍ 4', hook: ['SOUSEDKA JE', 'NEMOCNÁ'], ua: 'Сусідка захворіла', badge: 'DIALOG · 7 BODŮ', num: '35/40' },
];
