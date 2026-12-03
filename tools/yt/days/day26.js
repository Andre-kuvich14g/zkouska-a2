// Сцени дня 26: f26 úřad práce · p26 gauč z inzerátu · m26 úřady · d26 cestovní kancelář · v26 piknik · r26 konec školního roku
const K = require('../../thumb3/kit.js'); const S2 = require('../../thumb3/scenes2.js');
const { P, DAN, MIA, EXA, KID, room, outdoor, txt, svg, INK, T } = K;

const rain = (x, y, s = 1) => T(x, y, s, 0, `<ellipse rx="160" ry="70" fill="#9aa4b8"/><ellipse cx="-90" cy="20" rx="90" ry="55" fill="#b7c0d1"/><ellipse cx="90" cy="20" rx="90" ry="55" fill="#b7c0d1"/>${[-100, -40, 20, 80].map(a => `<path d="M${a} 90 l-14 40" stroke="#2f80ed" stroke-width="10" stroke-linecap="round"/>`).join('')}`);
const umbrella = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 0 V200" stroke="${INK}" stroke-width="8"/><path d="M-130 10 Q0 -120 130 10Z" fill="#e63946"/><path d="M-130 10 Q-65 -30 0 10 Q65 -30 130 10" fill="#fff" opacity=".35"/>`);
const basket = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-110 -20 H110 L90 90 H-90Z" fill="#c98b55" stroke="${INK}" stroke-width="6"/>${[-60, -20, 20, 60].map(a => `<path d="M${a} -20 L${a * 0.8} 90" stroke="#8a5a2b" stroke-width="5"/>`).join('')}<path d="M-80 -20 Q0 -130 80 -20" stroke="${INK}" stroke-width="10" fill="none"/><rect x="-110" y="-34" width="220" height="20" rx="8" fill="#e63946"/><path d="M-110 -34 h20 v20 h-20Z M-70 -34 h20 v20 h-20Z M-30 -34 h20 v20 h-20Z M10 -34 h20 v20 h-20Z M50 -34 h20 v20 h-20Z M90 -34 h20 v20 h-20Z" fill="#fff"/>`);
const blanket = (x, y, s = 1) => T(x, y, s, 0, `<path d="M-220 40 L-160 -40 H200 L240 40Z" fill="#e63946" stroke="${INK}" stroke-width="6"/>${[-120, -40, 40, 120].map(a => `<path d="M${a} -40 L${a + 10} 40" stroke="#fff" stroke-width="10"/>`).join('')}`);
const plane = (x, y, s = 1) => T(x, y, s, -12, `<path d="M-160 0 Q-150 -26 -100 -26 H140 Q180 -26 180 0 Q180 26 140 26 H-100 Q-150 26 -160 0Z" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M-20 -20 L-80 -110 H-40 L60 -20Z M-20 20 L-80 110 H-40 L60 20Z" fill="#2f80ed" stroke="${INK}" stroke-width="5"/><path d="M130 -24 L170 -80 H190 L170 -10Z" fill="#2f80ed"/>`);

exports.SC = {
  f26: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.sign(560, 50, 440, 'ÚŘAD PRÁCE', '#2f80ed', '#fff', 46) + P.counter(560, 470, 330, '#2f80ed', '') + P.form(600, 330, .6, -6, 'DOTAZNÍK') + P.briefcase(760, 560, .55) + DAN(960, 420, { arms: 'hold', mouth: 'smile', s: .85 })),
  p26: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435') + P.sofa(560, 470, 1, '#22b14c') + P.laptop(820, 560, .5) + P.truck(380, 600, .45) + P.envelope(1120, 120, .55, 8) + DAN(980, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  m26: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#9aa4b8') + P.townhall(560, 330, .9) + P.form(800, 560, .5, -10, 'POBYT') + P.clock(1150, 110, .6, 9, 0) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#e63946' }) + MIA(1130, 430, { arms: 'wave', s: .9, shirt: '#22b14c' })),
  d26: () => svg(room('#eef3ff', '#cfdcff', '#9aa4b8') + P.sign(560, 50, 440, 'CK MOŘE', '#22b14c', '#fff', 52) + P.counter(560, 470, 330, '#22b14c', '') + EXA(720, 370, { s: .8, shirt: '#ffd500', mouth: 'smile' }) + plane(560, 230, .6) + P.tag(1100, 120, .8, '15 000 Kč') + DAN(1000, 420, { arms: 'point', mouth: 'open', s: .9 })),
  v26: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#6fcf57') + rain(520, 140, .9) + blanket(540, 560, .8) + basket(560, 470, .6) + umbrella(760, 330, .6) + DAN(960, 420, { arms: 'hold', mouth: 'open', shirt: '#2f80ed', s: .9 })),
  r26: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.school(520, 300, .6) + P.icecream(760, 520, .7) + P.qmark(1100, 110, .7) + DAN(960, 420, { arms: 'point', mouth: 'open', shirt: '#2f80ed' }) + MIA(1120, 430, { arms: 'hold', s: .9, shirt: '#e63946' })),
  outro: () => S2.promo(),
};
exports.PN = {
  v26_1: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435', { window: [200, 60] }) + P.table(320, 560, 520) + basket(420, 470, .9) + MIA(760, 400, { arms: 'hold', mouth: 'smile', s: 1.05 }) + KID(1000, 440, { arms: 'wave', mouth: 'smile', s: .9 })),
  v26_2: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.tree(220, 300, 1) + blanket(520, 600, 1) + basket(420, 530, .6) + DAN(820, 400, { arms: 'hold', mouth: 'smile', s: 1.05 }) + MIA(1020, 420, { arms: 'wave', mouth: 'smile', s: 1 })),
  v26_3: () => svg(outdoor('#8f9bb0', '#c8d0dc', '#6fcf57') + rain(460, 170, 1.3) + blanket(520, 600, 1) + DAN(860, 400, { arms: 'point', mouth: 'open', s: 1.1 })),
  v26_4: () => svg(room('#fff3d6', '#ffe1a6', '#9c6435', { window: [200, 60] }) + blanket(420, 600, .9) + basket(420, 530, .6) + DAN(780, 400, { arms: 'wave', mouth: 'smile', s: 1.05 }) + KID(1010, 440, { arms: 'wave', mouth: 'smile', s: .9 })),
};
exports.OPT = {
  r26_o1: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + blanket(640, 520, 1.2) + basket(640, 430, .9)),
  r26_o2: () => svg(room('#1d2433', '#3a4a6b', '#4a5568') + P.film(520, 380, 1.2) + P.popcorn(820, 420, 1.1)),
  r26_o3: () => svg(outdoor('#5cc4ff', '#d4f3ff', '#6fcf57') + P.icecream(640, 380, 1.8)),
};
exports.TH = [
  { id: 'f26', sec: 'f', lab: 'PSANÍ 1', hook: ['ÚŘAD', 'PRÁCE'], ua: 'Анкета на біржі праці', badge: 'FORMULÁŘ · 8 BODŮ', num: '26/40' },
  { id: 'p26', sec: 'p', lab: 'PSANÍ 2', hook: ['GAUČ', 'Z INZERÁTU'], ua: 'E-mail продавцю дивана', badge: 'E-MAIL · 12 BODŮ', num: '26/40' },
  { id: 'm26', sec: 'm', lab: 'MLUVENÍ 1', hook: ['NA', 'ÚŘADĚ'], ua: 'Установи й документи', badge: '10 OTÁZEK + VZORY', num: '26/40' },
  { id: 'd26', sec: 'd', lab: 'MLUVENÍ 2', hook: ['ZÁJEZD', 'K MOŘI'], ua: 'У турагентстві', badge: '4 OTÁZKY · 12 BODŮ', num: '26/40' },
  { id: 'v26', sec: 'v', lab: 'MLUVENÍ 3', hook: ['PIKNIK', 'V DEŠTI'], ua: 'Пікнік', badge: 'PŘÍBĚH · 10 BODŮ', num: '26/40' },
  { id: 'r26', sec: 'r', lab: 'MLUVENÍ 4', hook: ['KONEC', 'ŠKOLY'], ua: 'Кінець навчального року', badge: 'DIALOG · 7 BODŮ', num: '26/40' },
];
