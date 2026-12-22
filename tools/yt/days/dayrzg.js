// Сцени епізоду G «Reálná zkouška v3: Jak zkouška opravdu probíhá» (22.12.2026). node tools/yt/scenes.js rzg
const K = require('../../thumb3/kit.js');
const { P, DAN, EXA, room, outdoor, night, city, svg, INK, T, txt, bubble, sun, cloud } = K;
const ROOM = (a = '#e6efff', b = '#c9dbff', f = '#7d8fb8', o) => room(a, b, f, o);
// власні дрібниці
const pass = (x, y, s = 1, r = -8) => T(x, y, s, r, `<rect width="150" height="200" rx="14" fill="#7a1f3d" stroke="${INK}" stroke-width="5"/><circle cx="75" cy="80" r="34" fill="none" stroke="#ffd500" stroke-width="6"/><path d="M41 80 h68 M75 46 v68" stroke="#ffd500" stroke-width="4"/>${txt(75, 165, 'PAS', 34, '#ffd500')}`);
const band = (x, y, s = 1, n = '17') => T(x, y, s, -8, `<rect x="0" y="0" width="260" height="70" rx="35" fill="#ff7a1a" stroke="${INK}" stroke-width="5"/><rect x="80" y="8" width="100" height="54" rx="12" fill="#fff" stroke="${INK}" stroke-width="4"/>${txt(130, 50, n, 40, INK)}`);
const nophone = (x, y, s = 1) => P.phone(x, y, s) + T(x - 10, y - 20, s, 0, `<circle cx="60" cy="100" r="95" fill="none" stroke="#e63946" stroke-width="16"/><path d="M-5 30 L125 170" stroke="#e63946" stroke-width="16" stroke-linecap="round"/>`);
const sheet = (x, y, s = 1, r = 0, t = 'ARCH') => T(x, y, s, r, `<rect width="230" height="300" rx="10" fill="#fff" stroke="${INK}" stroke-width="5"/>${txt(115, 46, t, 30, '#1f5fbf')}${[0, 1, 2, 3, 4].map(i => `<circle cx="40" cy="${90 + i * 42}" r="12" fill="${i % 2 ? '#fff' : INK}" stroke="${INK}" stroke-width="4"/><rect x="66" y="${84 + i * 42}" width="130" height="12" rx="6" fill="#c9d3e6"/>`).join('')}`);
const big = (x, y, t, fs = 120, c = '#ffd500') => `<text x="${x}" y="${y}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="${fs}" fill="${c}" stroke="${INK}" stroke-width="8" paint-order="stroke">${t}</text>`;
const bld = (x, y) => `<g transform="translate(${x},${y})"><rect width="520" height="330" fill="#f4f1ea" stroke="${INK}" stroke-width="6"/><rect x="-20" y="-40" width="560" height="50" rx="8" fill="#1f5fbf" stroke="${INK}" stroke-width="6"/>${txt(260, -4, 'ZKOUŠKA A2', 36, '#fff')}${[30, 150, 290, 410].map(wx => `<rect x="${wx}" y="40" width="80" height="90" rx="6" fill="#8fd3ff" stroke="${INK}" stroke-width="4"/>`).join('')}<rect x="200" y="190" width="120" height="140" rx="8" fill="#8a5a2b" stroke="${INK}" stroke-width="5"/><circle cx="300" cy="265" r="7" fill="#ffd500"/></g>`;

const SC = {
  // 0 гачок: ніч перед іспитом, хвилювання
  g00: () => svg(night() + P.bed(640, 470, 1) + DAN(940, 400, { mouth: 'o', arms: 'up', shirt: '#6aa8ff' }) + P.clock(1150, 150, 1, 200, 0) + P.qmark(700, 130, .8) + bubble(820, 180, 150, '?!', 54, 'l')),
  // 1 огляд: будівля іспиту, сонце, Даніель із рюкзаком
  g01: () => svg(outdoor('#39b6ff', '#c6efff', '#6fcf57') + sun(1180, 90, 60) + cloud(800, 90, .7) + bld(640, 230) + DAN(1150, 420, { arms: 'wave', shirt: '#2bb673', s: .9 }) + P.backpack(1040, 470, .5)),
  // 2 що взяти: паспорт, ручка, вода, мобіль вимкнути
  g02: () => svg(ROOM('#fff7cc', '#ffe98a', '#9c6435') + P.table(600, 560, 680, '#5a4636') + pass(660, 330, 1) + P.pen(860, 470, 1.1, 30) + `<g transform="translate(1180,330)"><rect x="-34" y="0" width="68" height="200" rx="22" fill="#8fd3ff" stroke="${INK}" stroke-width="5"/><rect x="-20" y="-26" width="40" height="30" rx="6" fill="#1f5fbf" stroke="${INK}" stroke-width="5"/></g>` + nophone(930, 120, .9) + P.check(700, 140, .8) + P.check(1200, 230, .6)),
  // 3 реєстрація: перевірка документа, браслет із номером
  g03: () => svg(ROOM('#e9f6ff', '#d0ecff', '#9aa4b8') + EXA(1120, 380, { flip: true, arms: 'hold' }) + P.counter(860, 530, 420, '#1f5fbf', '') + DAN(760, 420, { arms: 'hold', mouth: 'open', s: .95 }) + pass(980, 420, .5, 10) + band(640, 110, 1, '17') + bubble(960, 150, 270, 'Číslo 17', 42, 'r')),
  // 4 Čtení: читання, годинник 40 хв
  g04: () => svg(ROOM() + P.table(600, 560, 680, '#5a4636') + DAN(900, 410, { arms: 'hold', mouth: 'smile', shirt: '#2bb673' }) + sheet(640, 300, .7, -6, 'ČTENÍ') + P.books(1080, 460, .6) + P.clock(1150, 130, .9, 240, 0) + big(1150, 290, '40 min', 54, '#fff')),
  // 5 Poslech: динамік, хвилі, 2×
  g05: () => svg(ROOM('#f3ecff', '#e0d0ff', '#8a7ab8') + P.table(600, 560, 680, '#5a4636') + P.speaker(660, 200, 1.1) + P.waves(800, 230, 1) + DAN(1080, 420, { arms: 'hold', mouth: 'o', shirt: '#6d3fc0' }) + P.headphones(1080, 300, .9) + big(760, 520, '2×', 130)),
  // 6 Psaní: форма + лист, мало часу
  g06: () => svg(ROOM('#fff1e6', '#ffd8bd', '#c98b55') + P.table(600, 560, 680, '#5a4636') + P.form(620, 240, .9, -6, 'FORMULÁŘ') + P.envelope(900, 420, .8, 6) + DAN(1100, 420, { arms: 'hold', mouth: 'open', s: .95 }) + P.pen(1000, 470, .9, 20) + P.clock(1160, 120, .85, 300, 300) + big(980, 300, '25 min', 54, '#e63946')),
  // 7 Ústní: екзаменатор за столом, «Odkud jste?»
  g07: () => svg(ROOM('#e6efff', '#c9dbff', '#7d8fb8') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true }) + DAN(790, 430, { arms: 'down', mouth: 'open' }) + P.nameplate(970, 560, 'ZKOUŠKA') + bubble(880, 150, 340, 'Odkud jste?', 44, 'r') + P.clock(660, 140, .7, 90, 0)),
  // 8 екзаменатор мовчить: «…» і чекає
  g08: () => svg(ROOM('#eef2f7', '#dbe3ee', '#7d8fb8') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true, mouth: 'sad' }) + DAN(790, 430, { arms: 'up', mouth: 'o' }) + bubble(960, 160, 200, '…', 70, 'r') + P.qmark(700, 160, .7) + P.nameplate(970, 560, 'ZKOUŠKA')),
  // 9 рятівні фрази: «Můžete to zopakovat?»
  g09: () => svg(ROOM('#e8fff0', '#c8f2d6', '#5aa77a') + P.table(640, 560, 640, '#5a4636') + EXA(1130, 420, { flip: true, mouth: 'smile' }) + DAN(790, 430, { arms: 'point', mouth: 'open', shirt: '#2bb673' }) + bubble(600, 120, 470, 'Můžete to zopakovat?', 40, 'l') + P.check(1180, 140, .7)),
  // 10 бали: дошка 42/70 і 24/40
  g10: () => svg(ROOM('#fff7cc', '#ffe98a', '#9c6435') + P.board(640, 120, 1.3, ['42 / 70', '24 / 40']) + DAN(1180, 420, { arms: 'point', flip: true, mouth: 'open', s: .9 }) + P.stars(680, 520, .9)),
  // 11 помилки: хрестики, тривога
  g11: () => svg(ROOM('#ffecec', '#ffd0d0', '#b86a6a') + DAN(900, 400, { arms: 'up', mouth: 'sad', shirt: '#e63946' }) + P.bang(680, 160, 1) + P.bang(1150, 200, .8) + sheet(1080, 330, .6, 10, 'PSANÍ') + `<path d="M1090 360 l100 140 M1190 360 l-100 140" stroke="#e63946" stroke-width="18" stroke-linecap="round"/>`),
  // 12 результат: успіх
  g12: () => svg(outdoor('#39b6ff', '#c6efff', '#6fcf57') + sun(1150, 100, 64) + DAN(900, 400, { arms: 'up', mouth: 'smile', shirt: '#2bb673' }) + P.balloon(700, 160, 1, '#ff5a5f') + P.balloon(1160, 260, .9, '#ffd500') + P.envelope(640, 420, .8, -10) + P.check(1100, 520, .9) + P.stars(700, 640, .7)),
};
module.exports = { SC };
