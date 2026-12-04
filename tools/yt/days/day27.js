// Сцени дня 27: f27 e-shop dotazník · p27 autoškola · m27 banka a peníze · d27 knihovna · v27 ranní spěch · r27 víkend na chatě
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, txt, svg, INK, T } = K;

const lamp = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-60 0 L60 0 L35 -90 L-35 -90Z" fill="#ffd500" stroke="${INK}" stroke-width="6"/><path d="M0 0 V150" stroke="${INK}" stroke-width="8"/><ellipse cx="0" cy="155" rx="55" ry="14" fill="${INK}"/>`);
const vacuum = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-70" y="40" width="140" height="80" rx="30" fill="#e63946" stroke="${INK}" stroke-width="6"/><circle cx="-40" cy="125" r="16" fill="${INK}"/><circle cx="40" cy="125" r="16" fill="${INK}"/><path d="M40 40 Q90 -60 40 -160" stroke="${INK}" stroke-width="10" fill="none"/><rect x="10" y="-175" width="60" height="22" rx="8" fill="${INK}"/>`);
const steering = (x, y, s = 1) => T(x, y, s, 0, `<circle r="90" fill="none" stroke="${INK}" stroke-width="22"/><circle r="22" fill="${INK}"/><path d="M-85 10 H85 M0 20 V85" stroke="${INK}" stroke-width="18"/>`);
const alarm = (x, y, s = 1) => T(x, y, s, 0, `<circle r="80" fill="#fff" stroke="${INK}" stroke-width="10"/><circle cx="-60" cy="-75" r="28" fill="#e63946" stroke="${INK}" stroke-width="6"/><circle cx="60" cy="-75" r="28" fill="#e63946" stroke="${INK}" stroke-width="6"/><path d="M0 0 V-50 M0 0 L35 20" stroke="${INK}" stroke-width="10" stroke-linecap="round"/><path d="M-110 -20 l-30 -10 M110 -20 l30 -10 M-105 30 l-30 10 M105 30 l30 10" stroke="#e63946" stroke-width="8" stroke-linecap="round"/>`);
const bus = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-220" y="-110" width="440" height="200" rx="30" fill="#ffd500" stroke="${INK}" stroke-width="8"/>${[-160, -70, 20, 110].map(a => `<rect x="${a}" y="-80" width="70" height="60" rx="8" fill="#cfe8ff" stroke="${INK}" stroke-width="5"/>`).join('')}<circle cx="-130" cy="95" r="34" fill="${INK}"/><circle cx="130" cy="95" r="34" fill="${INK}"/>`);
const hut = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-160" y="-40" width="320" height="200" fill="#c98b55" stroke="${INK}" stroke-width="8"/>${[0, 40, 80, 120].map(a => `<path d="M-160 ${a} H160" stroke="#8a5a2b" stroke-width="5"/>`).join('')}<path d="M-200 -30 L0 -180 L200 -30Z" fill="#8a3b2b" stroke="${INK}" stroke-width="8"/><rect x="-40" y="60" width="80" height="100" fill="#5b3a1a" stroke="${INK}" stroke-width="6"/><rect x="70" y="10" width="60" height="50" fill="#cfe8ff" stroke="${INK}" stroke-width="5"/>`);
const rod = (x, y, s = 1) => T(x, y, s, -20, `<path d="M-120 120 L120 -140" stroke="${INK}" stroke-width="10" stroke-linecap="round"/><path d="M120 -140 Q170 -40 150 60" stroke="${INK}" stroke-width="3" fill="none"/><circle cx="150" cy="70" r="12" fill="#e63946"/><circle cx="-60" cy="55" r="18" fill="#9aa4b8" stroke="${INK}" stroke-width="5"/>`);
const mushroom = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-30 0 H30 L25 100 H-25Z" fill="#fff3d6" stroke="${INK}" stroke-width="6"/><path d="M-110 10 Q0 -150 110 10Z" fill="#8a3b2b" stroke="${INK}" stroke-width="6"/><circle cx="-40" cy="-40" r="14" fill="#fff"/><circle cx="30" cy="-55" r="10" fill="#fff"/>`);
const grill = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-120 0 Q0 110 120 0Z" fill="${INK}"/><path d="M-130 0 H130" stroke="${INK}" stroke-width="10"/><path d="M-70 60 L-110 200 M70 60 L110 200" stroke="${INK}" stroke-width="10"/>${[-60, 0, 60].map(a => `<ellipse cx="${a}" cy="-20" rx="26" ry="14" fill="#c0392b" stroke="${INK}" stroke-width="4"/>`).join('')}<path d="M-40 -60 q10 -20 0 -40 M20 -60 q10 -20 0 -40" stroke="#9aa4b8" stroke-width="6" fill="none"/>`);

exports.SC = {
  f27: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.laptop(560, 480, .9) + P.form(760, 330, .55, -6, 'DOTAZNÍK') + P.box(700, 600, .5) + vacuum(560, 330, .5) + lamp(1150, 380, .6) + DAN(960, 420, { arms: 'point', mouth: 'smile', s: .85 })),
  p27: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + P.sign(560, 60, 440, 'AUTOŠKOLA', '#22b14c', '#fff', 50) + P.car(560, 470, .9, '#2f80ed') + steering(1120, 150, .55) + P.envelope(320, 160, .55, -8) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#e63946', s: .9 })),
  m27: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bank(560, 330, .9) + P.coins(760, 560, .7) + P.card(380, 560, .6) + P.wallet(1150, 130, .55) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#22b14c' })),
  d27: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.shelf(400, 300, 1) + P.books(400, 300, 1) + P.counter(640, 470, 330, '#9c6435', '') + EXA(720, 370, { s: .8, shirt: '#2f80ed', mouth: 'smile' }) + P.card(1100, 130, .55) + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v27: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8', { window: [200, 60] }) + alarm(640, 300, .8) + bus(560, 620, .4) + P.zzz(800, 150, .8) + DAN(960, 420, { arms: 'hold', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  r27: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + hut(480, 360, .8) + P.tree(200, 300, .9) + P.qmark(1100, 110, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v27_1: () => svg(room('#2a3350', '#3a4a6b', '#4a5568') + P.bed(560, 480, 1.1) + alarm(980, 300, .9) + P.zzz(620, 220, 1) + DAN(560, 420, { arms: 'down', mouth: 'smile', s: .9 })),
  v27_2: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8', { window: [200, 60] }) + P.clock(1050, 150, .8, 8, 0) + P.rack(320, 360, .9) + DAN(700, 400, { arms: 'wave', mouth: 'open', shirt: '#2f80ed', s: 1.1 })),
  v27_3: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + bus(760, 470, .9) + P.sign(1050, 80, 240, 'STOP', '#22b14c', '#fff', 40) + DAN(300, 400, { arms: 'wave', mouth: 'open', shirt: '#2f80ed', s: 1.05 })),
  v27_4: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.clock(1080, 140, .7, 9, 0) + P.table(560, 560, 420) + MIA(860, 410, { arms: 'point', mouth: 'open', s: 1, shirt: '#e63946' }) + DAN(460, 420, { arms: 'down', mouth: 'open', shirt: '#2f80ed', s: 1 })),
};
exports.OPT = {
  r27_o1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + `<rect x="0" y="520" width="1280" height="200" fill="#2f80ed" opacity=".6"/>` + rod(640, 380, 1.4)),
  r27_o2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(300, 280, 1) + mushroom(640, 470, 1.4) + mushroom(860, 520, .9)),
  r27_o3: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + grill(640, 420, 1.4)),
};
exports.TH = [
  { id: 'f27', sec: 'f', lab: 'PSANÍ 1', hook: ['E-SHOP', 'DOTAZNÍK'], ua: 'Анкета інтернет-магазину', badge: 'FORMULÁŘ · 8 BODŮ', num: '27/40' },
  { id: 'p27', sec: 'p', lab: 'PSANÍ 2', hook: ['DOTAZ', 'NA AUTOŠKOLU'], ua: 'E-mail в автошколу', badge: 'E-MAIL · 12 BODŮ', num: '27/40' },
  { id: 'm27', sec: 'm', lab: 'MLUVENÍ 1', hook: ['BANKA', 'A PENÍZE'], ua: 'Банк і гроші', badge: '10 OTÁZEK + VZORY', num: '27/40' },
  { id: 'd27', sec: 'd', lab: 'MLUVENÍ 2', hook: ['V', 'KNIHOVNĚ'], ua: 'У бібліотеці', badge: '4 OTÁZKY · 12 BODŮ', num: '27/40' },
  { id: 'v27', sec: 'v', lab: 'MLUVENÍ 3', hook: ['RANNÍ', 'SPĚCH'], ua: 'Ранковий поспіх', badge: 'PŘÍBĚH · 10 BODŮ', num: '27/40' },
  { id: 'r27', sec: 'r', lab: 'MLUVENÍ 4', hook: ['VÍKEND', 'NA CHATĚ'], ua: 'Вихідні на дачі', badge: 'DIALOG · 7 BODŮ', num: '27/40' },
];
