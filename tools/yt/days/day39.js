// Сцени дня 39: f39 brigáda · p39 doučování češtiny · m39 problémy a pomoc · d39 odbor pobytu cizinců · v39 dovolená u moře · r39 na letiště
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, KID, room, outdoor, svg, INK, T, txt } = K;
const bus = (x, y, s = 1, c = '#e63946', n = '19') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/><rect x="440" y="-34" width="70" height="40" rx="8" fill="${INK}"/>${txt(475, -4, n, 30, '#ffd500')}${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
const plane = (x, y, s = 1) => T(x, y, s, -8, `<rect x="0" y="40" width="420" height="70" rx="35" fill="#fff" stroke="${INK}" stroke-width="8"/><polygon points="160,70 260,70 200,-40 170,-40" fill="#4c8dff" stroke="${INK}" stroke-width="8"/><polygon points="160,90 260,90 200,190 170,190" fill="#4c8dff" stroke="${INK}" stroke-width="8"/><polygon points="20,50 60,50 30,-10 0,-10" fill="#ff6b6b" stroke="${INK}" stroke-width="8"/>${[300, 340, 380].map(wx => `<circle cx="${wx}" cy="68" r="10" fill="#bfe6ff"/>`).join('')}`);
exports.SC = {
  f39: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#9ad17a') + P.box(720, 520, .6) + P.form(880, 300, .4, -6, 'BRIGÁDA') + DAN(1060, 440, { arms: 'point', mouth: 'open', s: .9, shirt: '#ff8a3d' })),
  p39: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.books(720, 520, .6) + P.envelope(880, 300, .4) + DAN(1060, 430, { mouth: 'smile', s: .9 })),
  m39: () => svg(room('#fff0f0', '#ffd6d6', '#9aa4b8') + P.phone(720, 500, .6) + P.cross(880, 310, .4) + DAN(1060, 430, { arms: 'point', mouth: 'open', s: .9, shirt: '#e63946' })),
  d39: () => svg(room('#f3f0ff', '#ddd6ff', '#9aa4b8') + P.townhall(720, 520, .45) + P.stamp(880, 310, .45) + DAN(1060, 430, { mouth: 'open', s: .9, shirt: '#1f5fbf' })),
  v39: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#f4d58d') + P.icecream(720, 500, .6) + plane(820, 230, .45) + MIA(1060, 440, { mouth: 'smile', s: .9, shirt: '#ff8a3d' })),
  r39: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.suitcase(720, 520, .6) + plane(820, 230, .45) + MIA(1060, 440, { arms: 'point', mouth: 'open', s: .9, shirt: '#9b59b6' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v39_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + plane(380, 300, 1.1)),
  v39_2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#f4d58d') + P.icecream(560, 470, 1) + DAN(900, 470, { mouth: 'smile', s: .8 })),
  v39_3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#4cb8e6') + KID(560, 470, { mouth: 'smile', s: .8 }) + KID(820, 470, { mouth: 'open', s: .8, shirt: '#ff8a3d' })),
  v39_4: () => svg(outdoor('#ffb36b', '#ffd9a8', '#f4d58d') + P.phone(560, 470, 1) + MIA(900, 470, { arms: 'point', mouth: 'smile', s: .8 })),
};
exports.OPT = {
  r39_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.car(500, 470, 1)),
  r39_o2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.train(470, 470, .9)),
  r39_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + bus(380, 380, 1, '#2f80ed', 'BUS')),
};
exports.TH = [
  { id: 'f39', sec: 'f', lab: 'PSANÍ 1', hook: ['BRIGÁDA', 'V LÉTĚ'], ua: 'Підробіток улітку', badge: 'FORMULÁŘ · 8 BODŮ', num: '39/40' },
  { id: 'p39', sec: 'p', lab: 'PSANÍ 2', hook: ['DOUČOVÁNÍ', 'ČEŠTINY'], ua: 'Репетитор чеської', badge: 'E-MAIL · 12 BODŮ', num: '39/40' },
  { id: 'm39', sec: 'm', lab: 'MLUVENÍ 1', hook: ['PROBLÉMY', 'A POMOC'], ua: 'Проблеми й допомога', badge: '10 OTÁZEK + VZORY', num: '39/40' },
  { id: 'd39', sec: 'd', lab: 'MLUVENÍ 2', hook: ['NA ÚŘADĚ', 'TRVALÝ POBYT'], ua: 'Заява на ПМЖ', badge: '4 OTÁZKY · 12 BODŮ', num: '39/40' },
  { id: 'v39', sec: 'v', lab: 'MLUVENÍ 3', hook: ['DOVOLENÁ', 'U MOŘE'], ua: 'Відпустка на морі', badge: 'PŘÍBĚH · 10 BODŮ', num: '39/40' },
  { id: 'r39', sec: 'r', lab: 'MLUVENÍ 4', hook: ['JAK NA', 'LETIŠTĚ?'], ua: 'Як доїхати в аеропорт', badge: 'DIALOG · 7 BODŮ', num: '39/40' },
];
