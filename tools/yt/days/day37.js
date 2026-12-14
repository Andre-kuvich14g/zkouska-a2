// Сцени дня 37: f37 veterinární klinika · p37 balík nepřišel · m37 domácnost a úklid · d37 na policii · v37 v zoo · r37 kolega slaví narozeniny
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, city, svg, INK, T, txt } = K;
const giraffe = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-60" y="-40" width="150" height="90" rx="40" fill="#ffc928"/>${[[-20, 0], [30, -10], [60, 20], [-40, 30]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="12" fill="#c98b55"/>`).join('')}<rect x="50" y="-260" width="34" height="240" rx="16" fill="#ffc928"/><ellipse cx="80" cy="-270" rx="46" ry="30" fill="#ffc928"/><circle cx="94" cy="-278" r="6" fill="${INK}"/>${[-50, -10, 40, 70].map(a => `<rect x="${a}" y="40" width="16" height="120" fill="#ffc928"/>`).join('')}`);
const elephant = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="0" rx="130" ry="90" fill="#9aa4b8"/><circle cx="-120" cy="-50" r="60" fill="#9aa4b8"/><ellipse cx="-80" cy="-60" rx="40" ry="55" fill="#b8c1d4"/><path d="M-165 -30 q-40 60 -10 120" stroke="#9aa4b8" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="-135" cy="-62" r="7" fill="${INK}"/>${[-80, -20, 40, 90].map(a => `<rect x="${a}" y="60" width="34" height="80" fill="#9aa4b8"/>`).join('')}`);
const dog = (x, y, s = 1, flip) => T(x, y, s, 0, `<g transform="scale(${flip ? -1 : 1},1)"><ellipse cx="0" cy="0" rx="90" ry="46" fill="#c98b55"/><circle cx="90" cy="-40" r="44" fill="#c98b55"/><ellipse cx="112" cy="-70" rx="16" ry="30" fill="#8a5a2b" transform="rotate(20 112 -70)"/><circle cx="104" cy="-46" r="7" fill="${INK}"/><circle cx="132" cy="-30" r="9" fill="${INK}"/><path d="M-90 -10 q-40 -30 -30 -60" stroke="#c98b55" stroke-width="16" fill="none" stroke-linecap="round"/>${[-60, -20, 30, 70].map(lx => `<rect x="${lx}" y="30" width="18" height="50" rx="8" fill="#c98b55"/>`).join('')}<path d="M110 -12 q14 14 30 4" stroke="#e63946" stroke-width="8" fill="none"/></g>`);
const bus = (x, y, s = 1, c = '#e63946', n = '19') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/><rect x="440" y="-34" width="70" height="40" rx="8" fill="${INK}"/>${txt(475, -4, n, 30, '#ffd500')}${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
const police = (x, y, s = 1) => T(x, y, s, 0, P.car(0, 0, 1, '#fff') + `<rect x="0" y="80" width="390" height="22" fill="#1f5fbf"/>${txt(195, 98, 'POLICIE', 22, '#fff')}<rect x="150" y="-22" width="70" height="22" rx="6" fill="#1f5fbf"/><rect x="150" y="-22" width="34" height="22" rx="6" fill="#5cc4ff"/>`);
const lion = (x, y, s = 1) => T(x, y, s, 0, `<circle cx="0" cy="0" r="120" fill="#c9762b" stroke="${INK}" stroke-width="8"/><circle cx="0" cy="10" r="78" fill="#f2b45a" stroke="${INK}" stroke-width="7"/><circle cx="-28" cy="-5" r="9" fill="${INK}"/><circle cx="28" cy="-5" r="9" fill="${INK}"/><path d="M-14 30 q14 14 28 0" fill="none" stroke="${INK}" stroke-width="6"/><path d="M-10 18 h20 l-10 10z" fill="${INK}"/>`);
const broom = (x, y, s = 1) => T(x, y, s, -15, `<rect x="-8" y="-220" width="16" height="260" rx="6" fill="#a0652e" stroke="${INK}" stroke-width="6"/><path d="M-70 40 h140 l20 110 h-180z" fill="#f2c94c" stroke="${INK}" stroke-width="7"/>`);
const beer = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-60" y="-90" width="120" height="180" rx="12" fill="#f6b93b" stroke="${INK}" stroke-width="8"/><path d="M-66 -95 q30 -45 66 -10 q36 -35 66 10z" fill="#fff" stroke="${INK}" stroke-width="7"/><path d="M60 -50 h40 v80 h-40" fill="none" stroke="${INK}" stroke-width="9"/>`);

exports.SC = {
  f37: () => svg(room('#eafaf3', '#c8f0dd', '#9aa4b8') + dog(700, 520, .6) + P.form(880, 290, .4, -6, 'NOVÝ PACIENT') + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9, shirt: '#2f9e6e' })),
  p37: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.parcel(720, 520, .6) + P.qmark(880, 270, .45) + DAN(1060, 430, { mouth: 'open', s: .9 })),
  m37: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + broom(720, 520, .8) + P.sofa(860, 560, .35) + DAN(1060, 430, { arms: 'point', mouth: 'smile', s: .9, shirt: '#ff8a3d' })),
  d37: () => svg(room('#eaf1ff', '#c9d8ff', '#8a96b0') + P.wallet(720, 520, .6) + P.qmark(860, 270, .4) + DAN(1060, 430, { mouth: 'open', s: .9, shirt: '#1f5fbf' })),
  v37: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + elephant(760, 500, .45) + P.icecream(900, 330, .4) + MIA(1060, 440, { mouth: 'smile', s: .9, shirt: '#9b59b6' })),
  r37: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.cake(720, 520, .55) + P.gift(880, 330, .4) + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9 })),
  outro: () => S2.promo(),
};
exports.PN = {
  v37_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + bus(380, 380, 1, '#2f80ed', 'ZOO')),
  v37_2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + elephant(560, 420, .9) + KID(960, 480, { mouth: 'open', s: .8 })),
  v37_3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + lion(560, 420, 1.1) + giraffe(900, 420, .7)),
  v37_4: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + P.icecream(560, 440, 1) + KID(860, 480, { mouth: 'smile', s: .8 })),
};
exports.OPT = {
  r37_o1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.plate(640, 470, 1.2)),
  r37_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + beer(640, 440, 1.3)),
  r37_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#5cb85c') + P.ball(640, 460, 1.3)),
};
exports.TH = [
  { id: 'f37', sec: 'f', lab: 'PSANÍ 1', hook: ['U', 'VETERINÁŘE'], ua: 'Новий пацієнт у ветклініці', badge: 'FORMULÁŘ · 8 BODŮ', num: '37/40' },
  { id: 'p37', sec: 'p', lab: 'PSANÍ 2', hook: ['BALÍK', 'NEPŘIŠEL'], ua: 'Посилка не прийшла', badge: 'E-MAIL · 12 BODŮ', num: '37/40' },
  { id: 'm37', sec: 'm', lab: 'MLUVENÍ 1', hook: ['DOMÁCNOST', 'A ÚKLID'], ua: 'Дім і прибирання', badge: '10 OTÁZEK + VZORY', num: '37/40' },
  { id: 'd37', sec: 'd', lab: 'MLUVENÍ 2', hook: ['NA', 'POLICII'], ua: 'На поліції', badge: '4 OTÁZKY · 12 BODŮ', num: '37/40' },
  { id: 'v37', sec: 'v', lab: 'MLUVENÍ 3', hook: ['V', 'ZOO'], ua: 'Неділя в зоопарку', badge: 'PŘÍBĚH · 10 BODŮ', num: '37/40' },
  { id: 'r37', sec: 'r', lab: 'MLUVENÍ 4', hook: ['KOLEGA', 'SLAVÍ'], ua: 'Колега святкує день народження', badge: 'DIALOG · 7 BODŮ', num: '37/40' },
];
