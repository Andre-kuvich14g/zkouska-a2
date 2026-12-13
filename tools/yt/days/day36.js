// Сцени дня 36: f36 kurz první pomoci · p36 změna termínu u lékaře · m36 auto a řízení · d36 u zubaře · v36 nefunguje výtah · r36 učit se česky
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, city, svg, INK, T } = K;

const lift = (x, y, s = 1, broken = true) => T(x, y, s, 0, `<rect x="-130" y="-220" width="260" height="440" rx="10" fill="#c9d3e6" stroke="${INK}" stroke-width="9"/><line x1="0" y1="-210" x2="0" y2="210" stroke="${INK}" stroke-width="7"/><rect x="-60" y="-290" width="120" height="50" rx="8" fill="#22303f" stroke="${INK}" stroke-width="6"/><text x="0" y="-255" font-family="Arial" font-weight="900" font-size="34" fill="#ff4d4d" text-anchor="middle">${broken ? 'X' : '8'}</text>` + (broken ? `<rect x="-120" y="-40" width="240" height="70" rx="10" fill="#ffd36b" stroke="${INK}" stroke-width="6" transform="rotate(-8)"/><text x="0" y="8" font-family="Arial" font-weight="900" font-size="34" fill="${INK}" text-anchor="middle" transform="rotate(-8)">MIMO PROVOZ</text>` : ''));
const stairs = (x, y, s = 1) => T(x, y, s, 0, Array.from({ length: 6 }, (_, i) => `<rect x="${-180 + i * 60}" y="${120 - i * 50}" width="${360 - i * 60}" height="50" fill="#e8d7b9" stroke="${INK}" stroke-width="6"/>`).join(''));
const bag = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-60 -40 h120 l15 140 h-150z" fill="#ffe08a" stroke="${INK}" stroke-width="7"/><path d="M-30 -40 q30 -60 60 0" fill="none" stroke="${INK}" stroke-width="7"/><circle cx="-20" cy="-55" r="18" fill="#6fcf57" stroke="${INK}" stroke-width="5"/><rect x="5" y="-80" width="22" height="45" fill="#ff6b6b" stroke="${INK}" stroke-width="5"/>`);
const tooth = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-70 -80 q70 -40 140 0 q20 60 -10 120 q-15 60 -30 60 q-15 0 -20 -60 q-5 60 -20 60 q-15 0 -30 -60 q-30 -60 -30 -120z" fill="#fff" stroke="${INK}" stroke-width="8"/>`);
const firstaid = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-120" y="-80" width="240" height="160" rx="18" fill="#fff" stroke="${INK}" stroke-width="8"/><rect x="-22" y="-55" width="44" height="110" fill="#ff4d4d"/><rect x="-55" y="-22" width="110" height="44" fill="#ff4d4d"/><rect x="-40" y="-110" width="80" height="35" rx="10" fill="none" stroke="${INK}" stroke-width="8"/>`);
const cal = (x, y, s = 1, d = '10') => T(x, y, s, 0, `<rect x="-100" y="-90" width="200" height="190" rx="16" fill="#fff" stroke="${INK}" stroke-width="8"/><rect x="-100" y="-90" width="200" height="55" rx="16" fill="#ff6b6b" stroke="${INK}" stroke-width="8"/><text x="0" y="60" font-family="Arial" font-weight="900" font-size="90" fill="${INK}" text-anchor="middle">${d}</text><path d="M-70 -40 L70 90 M70 -40 L-70 90" stroke="#ff4d4d" stroke-width="12" opacity=".85"/>`);
const tech = (x, y) => DAN(x, y, { arms: 'point', mouth: 'smile', s: .85, shirt: '#ff8a3d' });

exports.SC = {
  f36: () => svg(room('#eaf7ff', '#c9ecff', '#9aa4b8') + firstaid(700, 520, .55) + P.form(880, 300, .4, -6, 'PŘIHLÁŠKA') + DAN(1050, 430, { arms: 'point', mouth: 'open', s: .9, shirt: '#2f80ed' })),
  p36: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + cal(720, 500, .6) + P.envelope(880, 280, .4, -8) + DAN(1050, 430, { mouth: 'open', s: .9 })),
  m36: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.car(770, 540, .5) + P.key(900, 300, .4) + DAN(1060, 430, { arms: 'point', mouth: 'smile', s: .9, shirt: '#2f9e6e' })),
  d36: () => svg(room('#eef8ff', '#d4eefc', '#9aa4b8') + tooth(730, 500, .7) + P.qmark(890, 250, .45) + MIA(1050, 440, { mouth: 'open', s: .9, shirt: '#ffffff' })),
  v36: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + lift(720, 420, .6) + bag(880, 580, .5) + MIA(1050, 440, { mouth: 'open', s: .9, shirt: '#9b59b6' })),
  r36: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.books(720, 540, .45) + P.phone(870, 520, .33) + P.film(900, 260, .3) + DAN(1080, 430, { arms: 'point', mouth: 'open', s: .9 })),
  outro: () => S2.promo(),
};
exports.PN = {
  v36_1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + lift(640, 420, 1)),
  v36_2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + stairs(520, 420, 1) + bag(760, 520, .7) + MIA(880, 440, { mouth: 'open', s: .9, shirt: '#9b59b6' })),
  v36_3: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.phone(520, 430, .9) + MIA(820, 440, { mouth: 'open', s: .9, shirt: '#9b59b6' })),
  v36_4: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + lift(520, 420, .9, false) + tech(860)),
};
exports.OPT = {
  r36_o1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.phone(640, 430, 1.4)),
  r36_o2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.books(640, 460, 1.3)),
  r36_o3: () => svg(room('#2a2f45', '#3a4160', '#22263a') + P.film(640, 400, 1.2) + P.popcorn(900, 520, .7)),
};
exports.TH = [
  { id: 'f36', sec: 'f', lab: 'PSANÍ 1', hook: ['PRVNÍ', 'POMOC'], ua: 'Курс першої допомоги', badge: 'FORMULÁŘ · 8 BODŮ', num: '36/40' },
  { id: 'p36', sec: 'p', lab: 'PSANÍ 2', hook: ['ZMĚNA', 'TERMÍNU'], ua: 'Перенести візит до лікаря', badge: 'E-MAIL · 12 BODŮ', num: '36/40' },
  { id: 'm36', sec: 'm', lab: 'MLUVENÍ 1', hook: ['AUTO A', 'ŘÍZENÍ'], ua: 'Авто й водіння', badge: '10 OTÁZEK + VZORY', num: '36/40' },
  { id: 'd36', sec: 'd', lab: 'MLUVENÍ 2', hook: ['U', 'ZUBAŘE'], ua: 'На рецепції в зубного', badge: '4 OTÁZKY · 12 BODŮ', num: '36/40' },
  { id: 'v36', sec: 'v', lab: 'MLUVENÍ 3', hook: ['NEFUNGUJE', 'VÝTAH'], ua: 'Не працює ліфт', badge: 'PŘÍBĚH · 10 BODŮ', num: '36/40' },
  { id: 'r36', sec: 'r', lab: 'MLUVENÍ 4', hook: ['UČÍME SE', 'ČESKY'], ua: 'Вчимо чеську разом', badge: 'DIALOG · 7 BODŮ', num: '36/40' },
];
