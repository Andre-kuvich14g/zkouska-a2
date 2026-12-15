// Сцени дня 38: f38 Hotel Slunce · p38 firemní výlet · m38 zdravý životní styl · d38 hotel recepce · v38 vaření pro hosty · r38 volný den
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, KID, room, outdoor, city, svg, INK, T, txt } = K;
const bus = (x, y, s = 1, c = '#e63946', n = '19') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/><rect x="440" y="-34" width="70" height="40" rx="8" fill="${INK}"/>${txt(475, -4, n, 30, '#ffd500')}${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
exports.SC = {
  f38: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.hotel(720, 470, .5) + P.form(880, 290, .4, -6, 'REZERVACE') + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9 })),
  p38: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + bus(640, 430, .45, '#2f80ed', 'VÝLET') + P.envelope(880, 300, .4) + DAN(1060, 440, { mouth: 'smile', s: .9, shirt: '#ff8a3d' })),
  m38: () => svg(room('#eafaf3', '#c8f0dd', '#9aa4b8') + P.dumbbell(720, 520, .6) + P.plant(880, 330, .45) + DAN(1060, 430, { arms: 'point', mouth: 'smile', s: .9, shirt: '#2f9e6e' })),
  d38: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.bell(720, 520, .6) + P.key(880, 300, .45) + DAN(1060, 430, { mouth: 'open', s: .9, shirt: '#1f5fbf' })),
  v38: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.plate(720, 520, .6) + P.cake(880, 330, .35) + DAN(1060, 430, { mouth: 'smile', s: .9, shirt: '#ffffff' })),
  r38: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.sofa(720, 540, .35) + P.cart(880, 330, .4) + MIA(1060, 440, { arms: 'point', mouth: 'open', s: .9, shirt: '#9b59b6' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v38_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.cart(640, 470, 1) + DAN(900, 470, { mouth: 'smile', s: .8 })),
  v38_2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.plate(560, 470, 1.1) + DAN(900, 470, { arms: 'point', mouth: 'open', s: .8, shirt: '#ffffff' })),
  v38_3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.gift(560, 470, 1) + DAN(820, 470, { mouth: 'smile', s: .75 }) + MIA(1040, 470, { mouth: 'smile', s: .75 })),
  v38_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.table(640, 520, 1) + P.plate(640, 400, .6) + KID(980, 480, { mouth: 'smile', s: .8 })),
};
exports.OPT = {
  r38_o1: () => svg(room('#eafaf3', '#c8f0dd', '#9aa4b8') + P.sunbed(640, 470, 2.2)),
  r38_o2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.cart(640, 470, 1.1)),
  r38_o3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.sofa(640, 500, .9)),
};
exports.TH = [
  { id: 'f38', sec: 'f', lab: 'PSANÍ 1', hook: ['HOTEL', 'REZERVACE'], ua: 'Бронювання готелю', badge: 'FORMULÁŘ · 8 BODŮ', num: '38/40' },
  { id: 'p38', sec: 'p', lab: 'PSANÍ 2', hook: ['FIREMNÍ', 'VÝLET'], ua: 'Екскурсія з колегами', badge: 'E-MAIL · 12 BODŮ', num: '38/40' },
  { id: 'm38', sec: 'm', lab: 'MLUVENÍ 1', hook: ['ZDRAVÝ', 'ŽIVOT'], ua: 'Здоровий спосіб життя', badge: '10 OTÁZEK + VZORY', num: '38/40' },
  { id: 'd38', sec: 'd', lab: 'MLUVENÍ 2', hook: ['V HOTELU', 'NA RECEPCI'], ua: 'На рецепції готелю', badge: '4 OTÁZKY · 12 BODŮ', num: '38/40' },
  { id: 'v38', sec: 'v', lab: 'MLUVENÍ 3', hook: ['VAŘENÍ', 'PRO HOSTY'], ua: 'Обід для гостей', badge: 'PŘÍBĚH · 10 BODŮ', num: '38/40' },
  { id: 'r38', sec: 'r', lab: 'MLUVENÍ 4', hook: ['VOLNÝ', 'DEN'], ua: 'Спільний вихідний', badge: 'DIALOG · 7 BODŮ', num: '38/40' },
];
