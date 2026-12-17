// Сцени дня 40: f40 průzkum o dopravě · p40 návštěva u babičky · m40 knihy · d40 jazyková škola · v40 ztracený kufr · r40 svatební dárek
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, KID, room, outdoor, svg, INK, T, txt } = K;
const bus = (x, y, s = 1, c = '#e63946', n = '19') => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="${c}"/><rect x="0" y="150" width="520" height="16" fill="#fff" opacity=".6"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/><rect x="440" y="-34" width="70" height="40" rx="8" fill="${INK}"/>${txt(475, -4, n, 30, '#ffd500')}${[90, 420].map(cx => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>`).join('')}`);
const plane = (x, y, s = 1) => T(x, y, s, -8, `<rect x="0" y="40" width="420" height="70" rx="35" fill="#fff" stroke="${INK}" stroke-width="8"/><polygon points="160,70 260,70 200,-40 170,-40" fill="#4c8dff" stroke="${INK}" stroke-width="8"/><polygon points="160,90 260,90 200,190 170,190" fill="#4c8dff" stroke="${INK}" stroke-width="8"/><polygon points="20,50 60,50 30,-10 0,-10" fill="#ff6b6b" stroke="${INK}" stroke-width="8"/>${[300, 340, 380].map(wx => `<circle cx="${wx}" cy="68" r="10" fill="#bfe6ff"/>`).join('')}`);
const wine = (x, y, s = 1) => T(x, y, s, 0, `<rect x="40" y="0" width="40" height="70" rx="8" fill="#2d6a4f" stroke="${INK}" stroke-width="8"/><rect x="10" y="60" width="100" height="240" rx="30" fill="#2d6a4f" stroke="${INK}" stroke-width="8"/><rect x="25" y="140" width="70" height="80" rx="10" fill="#f7e9c4"/>`);
exports.SC = {
  f40: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + bus(560, 430, .4, '#e63946', '19') + P.form(880, 300, .4, -6, 'DOPRAVA') + DAN(1060, 440, { arms: 'point', mouth: 'open', s: .9 })),
  p40: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.cake(720, 520, .5) + P.envelope(880, 300, .4) + MIA(1060, 440, { mouth: 'smile', s: .9, shirt: '#9b59b6' })),
  m40: () => svg(room('#eef3ff', '#cfdcff', '#9c6435') + P.shelf(720, 520, .5) + P.books(880, 330, .45) + DAN(1060, 430, { arms: 'point', mouth: 'smile', s: .9, shirt: '#2f9e6e' })),
  d40: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.board(720, 470, .45) + P.notes(880, 310, .4) + DAN(1060, 430, { mouth: 'open', s: .9, shirt: '#1f5fbf' })),
  v40: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.suitcase(720, 520, .6) + P.qmark(880, 300, .45) + MIA(1060, 440, { mouth: 'open', s: .9, shirt: '#ff8a3d' })),
  r40: () => svg(room('#fff0f6', '#ffd6e8', '#9aa4b8') + P.heart(720, 480, .5) + P.gift(880, 330, .45) + MIA(1060, 440, { arms: 'point', mouth: 'smile', s: .9, shirt: '#e64980' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v40_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + plane(380, 300, 1.1)),
  v40_2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.qmark(560, 470, 1) + MIA(900, 470, { mouth: 'open', s: .8, shirt: '#ff8a3d' })),
  v40_3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.form(560, 470, 1, -4, 'KUFR') + MIA(900, 470, { arms: 'point', mouth: 'open', s: .8, shirt: '#ff8a3d' })),
  v40_4: () => svg(room('#fff6e0', '#ffe3a8', '#9c6435') + P.suitcase(560, 480, 1) + MIA(900, 470, { mouth: 'smile', s: .8, shirt: '#ff8a3d' })),
};
exports.OPT = {
  r40_o1: () => svg(room('#fff0f6', '#ffd6e8', '#9aa4b8') + P.coins(640, 470, 1.1)),
  r40_o2: () => svg(room('#fff0f6', '#ffd6e8', '#9aa4b8') + P.palette(640, 470, 1.1)),
  r40_o3: () => svg(room('#fff0f6', '#ffd6e8', '#9aa4b8') + wine(580, 330, 1)),
};
exports.TH = [
  { id: 'f40', sec: 'f', lab: 'PSANÍ 1', hook: ['PRŮZKUM', 'O DOPRAVĚ'], ua: 'Опитування про транспорт', badge: 'FORMULÁŘ · 8 BODŮ', num: '40/40' },
  { id: 'p40', sec: 'p', lab: 'PSANÍ 2', hook: ['NÁVŠTĚVA', 'U BABIČKY'], ua: 'У гості до бабусі', badge: 'E-MAIL · 12 BODŮ', num: '40/40' },
  { id: 'm40', sec: 'm', lab: 'MLUVENÍ 1', hook: ['KNIHY', 'A ČTENÍ'], ua: 'Книжки й читання', badge: '10 OTÁZEK + VZORY', num: '40/40' },
  { id: 'd40', sec: 'd', lab: 'MLUVENÍ 2', hook: ['JAZYKOVÁ', 'ŠKOLA'], ua: 'У мовній школі', badge: '4 OTÁZKY · 12 BODŮ', num: '40/40' },
  { id: 'v40', sec: 'v', lab: 'MLUVENÍ 3', hook: ['ZTRACENÝ', 'KUFR'], ua: 'Загублена валіза', badge: 'PŘÍBĚH · 10 BODŮ', num: '40/40' },
  { id: 'r40', sec: 'r', lab: 'MLUVENÍ 4', hook: ['SVATEBNÍ', 'DÁREK'], ua: 'Подарунок на весілля', badge: 'DIALOG · 7 BODŮ', num: '40/40' },
];
