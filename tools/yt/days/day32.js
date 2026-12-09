// Сцени дня 32: f32 taneční studio · p32 prosba o hlídání · m32 moje země · d32 koupaliště · v32 nemocné dítě · r32 zimní sport
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, svg, INK, T } = K;

const disco = (x, y, s = 1) => T(x, y, s, 0, `<line x1="0" y1="-200" x2="0" y2="-90" stroke="${INK}" stroke-width="6"/><circle cx="0" cy="0" r="90" fill="#cfd6e6" stroke="${INK}" stroke-width="8"/>${[-50, -15, 20, 55].map(a => `<path d="M${a} -85 V85" stroke="#9aa4b8" stroke-width="5"/>`).join('')}${[-50, -15, 20, 55].map(b => `<path d="M-85 ${b} H85" stroke="#9aa4b8" stroke-width="5"/>`).join('')}<path d="M-40 -40 L-20 -50" stroke="#fff" stroke-width="12" stroke-linecap="round"/>`);
const pool = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-260" y="-70" width="520" height="140" rx="30" fill="#5cc4ff" stroke="${INK}" stroke-width="9"/><path d="M-220 -10 q30 -20 60 0 t60 0 t60 0 t60 0 t60 0 t60 0" stroke="#fff" stroke-width="9" fill="none"/>`);
const slide = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-40 -220 V120 M40 -220 V120" stroke="${INK}" stroke-width="9"/><path d="M40 -200 Q200 -150 140 0 Q100 100 260 120" stroke="#ff7a3d" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M40 -200 Q200 -150 140 0 Q100 100 260 120" stroke="${INK}" stroke-width="6" fill="none"/>`);
const skate = (x, y, s = 1) => T(x, y, s, -10, `<path d="M-80 -120 V20 H70 Q100 20 100 50 H-80Z" fill="#fff" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><path d="M-100 80 H120" stroke="#9aa4b8" stroke-width="12" stroke-linecap="round"/><path d="M-60 50 V80 M80 50 V80" stroke="${INK}" stroke-width="8"/>`);
const ski = (x, y, s = 1) => T(x, y, s, -25, `<path d="M-200 0 H200 Q230 0 230 -30" stroke="#e63946" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-200 50 H200 Q230 50 230 20" stroke="#2f80ed" stroke-width="22" fill="none" stroke-linecap="round"/>`);
const snow = (w = 1280) => `<path d="M0 560 Q320 520 640 560 T${w} 560 V720 H0Z" fill="#fff" stroke="${INK}" stroke-width="6"/>${[[150, 120], [420, 80], [700, 150], [900, 60], [1180, 200], [300, 250]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="9" fill="#fff" stroke="${INK}" stroke-width="3"/>`).join('')}`;
const pasta = (x, y, s = 1) => T(x, y, s, 0, `<ellipse cx="0" cy="20" rx="130" ry="45" fill="#fff" stroke="${INK}" stroke-width="8"/><path d="M-90 10 q20 -40 40 0 t40 0 t40 0 t40 0" stroke="#f4c542" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="-20" cy="-10" r="16" fill="#e63946" stroke="${INK}" stroke-width="4"/>`);

exports.SC = {
  f32: () => svg(room('#fde7ff', '#f4c2ff', '#9c6435') + disco(640, 260, .7) + P.notes(790, 160, .6) + P.form(860, 330, .45, -6, 'PŘIHLÁŠKA') + DAN(1000, 430, { arms: 'wave', mouth: 'smile', s: .9 }) + MIA(1150, 440, { arms: 'wave', mouth: 'smile', s: .85, shirt: '#e63946' })),
  p32: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + KID(620, 500, { mouth: 'smile' }) + KID(740, 510, { mouth: 'smile', shirt: '#ff7a3d', hair: '#7a3b12' }) + P.envelope(1150, 130, .5, -8) + EXA(980, 440, { s: .9, shirt: '#9b59b6', mouth: 'smile' })),
  m32: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#f2d24b') + P.mapPin(640, 300, .8, '#2f80ed') + P.house(800, 470, .5) + P.qmark(1150, 110, .6) + DAN(1000, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  d32: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + slide(600, 380, .6) + pool(720, 610, .6) + P.qmark(1150, 110, .55) + DAN(980, 430, { arms: 'point', mouth: 'open', s: .9 }) + KID(1130, 520, { mouth: 'smile' })),
  v32: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bed(700, 520, .6) + P.thermo(640, 300, .55) + P.pills(800, 300, .5) + MIA(1020, 440, { arms: 'hold', mouth: 'open', s: .9, shirt: '#9b59b6' })),
  r32: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#ffffff') + snow() + skate(600, 420, .5) + ski(780, 520, .45) + P.qmark(1150, 110, .6) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + KID(1120, 500, { mouth: 'smile', shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v32_1: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bed(640, 520, 1) + P.thermo(940, 280, .9) + KID(560, 470, { s: 1, mouth: 'open', shirt: '#2f80ed' })),
  v32_2: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.phone(560, 360, 1) + P.school(880, 330, .6) + MIA(330, 450, { arms: 'hold', mouth: 'open', s: 1, shirt: '#9b59b6' })),
  v32_3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + EXA(440, 440, { s: 1, shirt: '#fff', mouth: 'smile', collar: true }) + KID(780, 520, { s: .9, mouth: 'open' }) + P.cross(1050, 200, .6)),
  v32_4: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.bed(640, 520, 1) + P.pills(950, 330, .9) + KID(560, 470, { s: 1, mouth: 'smile', shirt: '#2f80ed' })),
};
exports.OPT = {
  r32_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#ffffff') + snow() + skate(640, 420, 1.3)),
  r32_o2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#ffffff') + snow() + ski(640, 460, 1.2)),
  r32_o3: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + pool(640, 470, 1.6)),
};
exports.TH = [
  { id: 'f32', sec: 'f', lab: 'PSANÍ 1', hook: ['TANEČNÍ', 'KURZ'], ua: 'Запис на танці', badge: 'FORMULÁŘ · 8 BODŮ', num: '32/40' },
  { id: 'p32', sec: 'p', lab: 'PSANÍ 2', hook: ['POHLÍDÁTE', 'DĚTI?'], ua: 'Прохання посидіти з дітьми', badge: 'E-MAIL · 12 BODŮ', num: '32/40' },
  { id: 'm32', sec: 'm', lab: 'MLUVENÍ 1', hook: ['MOJE', 'ZEMĚ'], ua: 'Моя країна', badge: '10 OTÁZEK + VZORY', num: '32/40' },
  { id: 'd32', sec: 'd', lab: 'MLUVENÍ 2', hook: ['NA', 'KOUPALIŠTI'], ua: 'На басейні', badge: '4 OTÁZKY · 12 BODŮ', num: '32/40' },
  { id: 'v32', sec: 'v', lab: 'MLUVENÍ 3', hook: ['NEMOCNÉ', 'DÍTĚ'], ua: 'Дитина захворіла', badge: 'PŘÍBĚH · 10 BODŮ', num: '32/40' },
  { id: 'r32', sec: 'r', lab: 'MLUVENÍ 4', hook: ['ZIMNÍ', 'SPORT'], ua: 'Взимку з дітьми', badge: 'DIALOG · 7 BODŮ', num: '32/40' },
];
// pasta — запас для p32 (діти їдять těstoviny)
exports._pasta = pasta;
