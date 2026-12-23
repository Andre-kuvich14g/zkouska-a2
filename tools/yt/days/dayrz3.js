// Reálná v3 · A2, A3 (Mluvení 3), B2, B3 (Mluvení 4) + бічні сцени C/D/E/F/H і бонусу. node tools/yt/scenes.js rz3
const K = require('../../thumb3/kit.js');
const { P, DAN, MIA, KID, EXA, room, outdoor, night, svg, INK, T, txt, bubble, sun, cloud } = K;
const R1 = () => room('#fff6e0', '#ffe3a8', '#9c6435'), R2 = () => room('#e9f6ff', '#d0ecff', '#9aa4b8'), R3 = () => room('#e8fff0', '#c8f2d6', '#5aa77a'), R4 = () => room('#fff0f6', '#ffd6e8', '#9aa4b8');
const beach = () => `<rect width="1280" height="720" fill="#8fd3ff"/><rect y="330" width="1280" height="160" fill="#2b9de0"/><path d="M0 330 q80 -14 160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/><rect y="470" width="1280" height="250" fill="#f6d98b"/>`;
const storm = () => `<rect width="1280" height="720" fill="#5b6b82"/><rect y="330" width="1280" height="160" fill="#3a5a7a"/><rect y="470" width="1280" height="250" fill="#c9b27a"/>` + [200, 520, 840, 1100].map(x => `<ellipse cx="${x}" cy="90" rx="170" ry="60" fill="#3b4556"/>`).join('') + `<path d="M660 120 l-40 90 h40 l-50 110" stroke="#ffd500" stroke-width="12" fill="none" stroke-linejoin="round"/>` + Array.from({ length: 40 }, (_, i) => `<path d="M${(i * 37) % 1280} ${150 + (i * 53) % 300} l-12 34" stroke="#cfe3ff" stroke-width="4"/>`).join('');
const blanket = (x, y) => `<g transform="translate(${x},${y})"><path d="M0 0 L260 0 L300 80 L-40 80Z" fill="#e63946" stroke="${INK}" stroke-width="5"/><path d="M40 0 L20 80 M120 0 L120 80 M200 0 L220 80" stroke="#fff" stroke-width="10"/></g>`;
const busB = (x, y, s = 1, broken = false) => T(x, y, s, 0, `<rect x="0" y="0" width="520" height="210" rx="30" fill="#1f5fbf"/>${[30, 140, 250, 360].map(wx => `<rect x="${wx}" y="28" width="90" height="80" rx="12" fill="#bfe6ff"/>`).join('')}<rect x="460" y="28" width="44" height="120" rx="8" fill="#bfe6ff"/>${[90, 420].map((cx, i) => `<circle cx="${cx}" cy="212" r="38" fill="${INK}"/><circle cx="${cx}" cy="212" r="15" fill="#9aa4b8"/>${broken && i === 1 ? `<path d="M${cx - 40} 190 l80 40 M${cx + 40} 190 l-80 40" stroke="#e63946" stroke-width="10"/>` : ''}`).join('')}`);
const taxi = (x, y, s = 1) => P.car(x, y, s, '#ffcc00') + `<g transform="translate(${x + 120 * s},${y - 40 * s}) scale(${s})"><rect width="110" height="40" rx="8" fill="${INK}"/>${txt(55, 30, 'TAXI', 28, '#ffcc00')}</g>`;
const mountain = () => outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + `<path d="M-40 520 L260 120 L520 520Z" fill="#8aa0b8"/><path d="M200 200 L260 120 L320 200 Z" fill="#fff"/><path d="M380 520 L700 180 L1020 520Z" fill="#7a91aa"/><path d="M640 250 L700 180 L760 250Z" fill="#fff"/>`;
const amb = (x, y, s = 1) => T(x, y, s, 0, `<rect width="420" height="200" rx="24" fill="#fff" stroke="${INK}" stroke-width="6"/><rect x="300" y="20" width="100" height="80" rx="10" fill="#bfe6ff"/><rect x="0" y="120" width="420" height="22" fill="#e63946"/><path d="M130 40 h40 v40 h40 v40 h-40 v40 h-40 v-40 h-40 v-40 h40z" fill="#e63946"/>${[90, 330].map(cx => `<circle cx="${cx}" cy="202" r="36" fill="${INK}"/>`).join('')}<rect x="180" y="-26" width="60" height="26" rx="6" fill="#2f80ed"/>`);
const cast = (x, y) => `<g transform="translate(${x},${y})"><rect width="70" height="190" rx="20" fill="#fff" stroke="${INK}" stroke-width="6"/><path d="M10 40 h50 M10 80 h50 M10 120 h50" stroke="#c9d3e6" stroke-width="6"/></g>`;
const cakeFall = (x, y) => P.cake(x, y, 1) + `<path d="M${x - 60} ${y + 110} q60 -30 120 0" stroke="${INK}" stroke-width="6" fill="none"/>` + P.crack(x, y + 80, .6);
const flowers = (x, y, s = 1) => T(x, y, s, 0, `<path d="M0 0 L-40 160 L40 160Z" fill="#2bb673" stroke="${INK}" stroke-width="5"/>${[[-40, -20, '#ff5a5f'], [0, -50, '#ffd500'], [40, -20, '#c06bff'], [-10, 0, '#ff8ab3'], [25, -5, '#ff7a1a']].map(([a, b, c]) => `<circle cx="${a}" cy="${b}" r="26" fill="${c}" stroke="${INK}" stroke-width="4"/>`).join('')}`);
const wine = (x, y) => `<g transform="translate(${x},${y})"><path d="M0 0 h50 l-6 70 q-19 20 -38 0z" fill="#fff" stroke="${INK}" stroke-width="5"/><path d="M5 25 h40 l-4 40 q-16 14 -32 0z" fill="#9b1c3b"/><rect x="21" y="78" width="8" height="50" fill="${INK}"/><rect x="5" y="126" width="40" height="8" rx="4" fill="${INK}"/></g>`;
const bill = (x, y) => `<g transform="translate(${x},${y}) rotate(-8)"><rect width="140" height="190" rx="8" fill="#fff" stroke="${INK}" stroke-width="5"/>${txt(70, 40, 'ÚČET', 28, '#e63946')}<path d="M20 70 h100 M20 100 h100 M20 130 h70" stroke="#c9d3e6" stroke-width="8"/>${txt(70, 175, '890 Kč', 26, INK)}</g>`;
const machine = (x, y, broken) => `<g transform="translate(${x},${y})"><rect width="150" height="260" rx="14" fill="#ff7a1a" stroke="${INK}" stroke-width="6"/><rect x="20" y="20" width="110" height="70" rx="8" fill="${broken ? '#333' : '#bfe6ff'}"/>${broken ? txt(75, 65, 'MIMO', 26, '#e63946') : ''}<rect x="40" y="120" width="70" height="20" rx="6" fill="${INK}"/><rect x="40" y="170" width="70" height="40" rx="6" fill="#fff"/></g>`;
const tram = (x, y, s = 1) => T(x, y, s, 0, `<rect width="560" height="220" rx="26" fill="#e63946"/><rect y="150" width="560" height="20" fill="#fff" opacity=".6"/>${[30, 150, 270, 390].map(wx => `<rect x="${wx}" y="28" width="100" height="90" rx="10" fill="#bfe6ff"/>`).join('')}<path d="M280 0 L330 -70 M330 -70 H420" stroke="${INK}" stroke-width="6"/>`);
const poolScene = () => outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + `<rect x="300" y="430" width="700" height="200" rx="24" fill="#5ac8fa" stroke="${INK}" stroke-width="6"/>` + [0, 60].map(d => `<path d="M330 ${480 + d} q35 -18 70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0" fill="none" stroke="#fff" stroke-width="6"/>`).join('');
const PN = {
  // A2 · Piknik a bouřka
  a2p_1: () => svg(beach() + blanket(380, 520) + DAN(560, 420, { mouth: 'smile', s: .8 }) + MIA(760, 420, { mouth: 'smile', s: .8 }) + P.pizza(520, 560, .5)),
  a2p_2: () => svg(beach() + sun(1000, 100, 60) + DAN(500, 330, { arms: 'up', mouth: 'smile', s: .8 }) + MIA(720, 330, { arms: 'up', mouth: 'open', s: .8 })),
  a2p_3: () => svg(storm() + DAN(500, 420, { arms: 'up', mouth: 'o', s: .85 }) + MIA(720, 420, { arms: 'up', mouth: 'o', s: .85 })),
  a2p_4: () => svg(R1() + P.sign(420, 60, 400, 'KAVÁRNA', '#9c6435', '#fff', 44) + P.table(380, 560, 520, '#5a4636') + DAN(540, 420, { arms: 'hold', mouth: 'smile', s: .85 }) + MIA(780, 420, { mouth: 'smile', s: .85 }) + `<g transform="translate(600,460)"><rect width="50" height="80" rx="8" fill="#ffd500" stroke="${INK}" stroke-width="5"/><rect width="50" height="18" fill="#fff"/></g>`),
  // A2 · Autobus → taxi → hotel
  a2b_1: () => svg(outdoor() + P.sign(330, 150, 160, 'BUS', '#1f5fbf', '#fff', 40) + MIA(700, 420, { mouth: 'smile', s: .9 }) + P.suitcase(820, 500, .8) + P.clock(940, 120, .6, 60, 0)),
  a2b_2: () => svg(outdoor() + busB(300, 330, .9, true) + MIA(940, 440, { mouth: 'sad', arms: 'up', s: .8 }) + P.bang(560, 160, .8)),
  a2b_3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + taxi(360, 420, 1.2) + MIA(900, 430, { mouth: 'smile', arms: 'phone', s: .85 })),
  a2b_4: () => svg(R2() + P.hotel(320, 90, .6) + P.counter(560, 520, 460, '#6d3fc0', '') + EXA(860, 400, { hs: 'short', hair: '#4a3426', glasses: false, flip: true, shirt: '#ffb020' }) + MIA(470, 420, { mouth: 'smile', s: .9 }) + P.key(700, 420, .6)),
  // A2 · Zlomená noha
  a2h_1: () => svg(mountain() + DAN(600, 430, { mouth: 'smile', s: .8 }) + MIA(800, 430, { mouth: 'smile', s: .8 }) + P.backpack(560, 500, .4)),
  a2h_2: () => svg(mountain() + T(560, 560, .85, -80, `<g>${DAN(0, 0, { mouth: 'o' })}</g>`) + MIA(880, 430, { arms: 'up', mouth: 'o', s: .8 }) + P.bang(520, 300, .7)),
  a2h_3: () => svg(mountain() + amb(380, 400, .9) + MIA(900, 430, { arms: 'phone', mouth: 'open', s: .8 })),
  a2h_4: () => svg(R2() + P.cross(900, 70, .7) + P.bed(360, 440, 1) + DAN(560, 380, { mouth: 'smile', s: .85 }) + cast(640, 470) + EXA(960, 420, { hs: 'bun', glasses: false, shirt: '#fff', collar: false, flip: true, s: .85 })),
  // A2 · Dort spadl
  a2d_1: () => svg(R1() + P.table(380, 560, 520, '#5a4636') + DAN(800, 420, { arms: 'hold', mouth: 'smile', s: .9 }) + P.cake(560, 460, .9)),
  a2d_2: () => svg(outdoor() + DAN(700, 420, { arms: 'up', mouth: 'o', s: .9 }) + cakeFall(520, 520) + P.bang(420, 200, .7)),
  a2d_3: () => svg(outdoor() + DAN(520, 420, { arms: 'hold', mouth: 'smile', s: .9 }) + flowers(640, 360, .9) + MIA(860, 420, { mouth: 'smile', s: .9 }) + P.heart(760, 160, .6)),
  a2d_4: () => svg(night() + P.table(380, 560, 520, '#5a4636') + DAN(500, 420, { mouth: 'smile', s: .85 }) + MIA(820, 420, { mouth: 'smile', s: .85 }) + wine(600, 430) + flowers(700, 470, .5)),
  // A3 · Peněženka v restauraci
  a3r_1: () => svg(R1() + P.table(380, 560, 520, '#5a4636') + DAN(500, 420, { mouth: 'smile', s: .85 }) + MIA(820, 420, { mouth: 'smile', s: .85 }) + P.plate(600, 500, .7)),
  a3r_2: () => svg(R1() + P.table(380, 560, 520, '#5a4636') + DAN(460, 420, { mouth: 'open', s: .85 }) + EXA(860, 400, { hs: 'short', hair: '#333', glasses: false, flip: true, shirt: '#fff', s: .85 }) + bill(620, 300)),
  a3r_3: () => svg(R1() + DAN(560, 400, { arms: 'up', mouth: 'o', s: .9 }) + P.wallet(760, 300, 1) + P.qmark(900, 160, .7)),
  a3r_4: () => svg(R1() + P.table(380, 560, 520, '#5a4636') + DAN(500, 420, { mouth: 'smile', s: .85 }) + MIA(820, 420, { mouth: 'smile', arms: 'phone', s: .85 }) + P.check(950, 180, .6)),
  // A3 · Peněženka v tramvaji
  a3t_1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + machine(480, 260, true) + KID(760, 440, { mouth: 'sad', arms: 'up', s: 1.1 })),
  a3t_2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + tram(320, 290, .9) + KID(560, 460, { mouth: 'o', arms: 'up', s: 1.1 }) + P.qmark(700, 160, .7)),
  a3t_3: () => svg(R2() + MIA(800, 420, { arms: 'point', mouth: 'open', s: .9 }) + P.wallet(560, 560, .8) + KID(440, 460, { mouth: 'o', s: 1.05 })),
  a3t_4: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + P.ticket(580, 300, 1) + KID(800, 460, { mouth: 'smile', arms: 'wave', s: 1.1 }) + P.check(460, 180, .7)),
  // A3 · Bazén / koupaliště
  a3b_1: () => svg(poolScene() + KID(560, 380, { mouth: 'smile', arms: 'up' }) + KID(780, 380, { mouth: 'smile', arms: 'up', shirt: '#ff7a1a' })),
  a3b_2: () => svg(outdoor() + P.sunbed(380, 480, 1) + P.sunbed(700, 480, 1) + DAN(560, 430, { mouth: 'smile', s: .7 }) + MIA(880, 430, { mouth: 'smile', s: .7 })),
  a3b_3: () => svg(outdoor() + KID(560, 440, { arms: 'hold', mouth: 'smile' }) + P.icecream(640, 380, 1, 10) + KID(800, 440, { arms: 'hold', mouth: 'smile', shirt: '#ff7a1a' }) + P.icecream(880, 380, 1, -10)),
  a3b_4: () => svg(night() + DAN(520, 430, { mouth: 'smile', s: .8 }) + MIA(700, 430, { mouth: 'smile', s: .8 }) + KID(860, 470, { mouth: 'smile', s: .9 }) + P.zzz(980, 200, .8, '#ffd500')),
};
const pool = (x, y, s = 1) => T(x, y, s, 0, `<rect x="-200" y="-60" width="400" height="180" rx="20" fill="#5ac8fa" stroke="${INK}" stroke-width="6"/>${[0, 50, 100].map(d => `<path d="M-180 ${-20 + d} q25 -18 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>`).join('')}`);
const OPT = {
  // B2 · Brigáda pro dceru: kuchař / zahrada / pokladní
  b2b_o1: () => svg(R1() + `<g transform="translate(560,240)"><path d="M0 60 q-30 -60 40 -70 q40 -50 80 0 q70 10 40 70z" fill="#fff" stroke="${INK}" stroke-width="6"/><rect x="0" y="60" width="160" height="40" fill="#fff" stroke="${INK}" stroke-width="6"/></g>` + P.plate(640, 470, 1)),
  b2b_o2: () => svg(outdoor() + P.tree(520, 300, 1) + `<g transform="translate(720,380)"><rect x="0" y="0" width="16" height="200" fill="#8a5a2b"/><path d="M-40 200 h96 l-20 40 h-56z" fill="#9aa4b8" stroke="${INK}" stroke-width="5"/></g>`),
  b2b_o3: () => svg(R2() + P.counter(420, 520, 440, '#2bb673', '') + P.cart(520, 400, .8) + P.coins(760, 430, .8)),
  // B2 · Nachlazení: jablka / česnek / prášky
  b2n_o1: () => svg(R3() + [[560, 450], [660, 470], [760, 450]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="56" fill="#e63946" stroke="${INK}" stroke-width="5"/><path d="M${x} ${y - 56} q8 -26 24 -30" stroke="#5a4636" stroke-width="6" fill="none"/>`).join('')),
  b2n_o2: () => svg(R3() + `<g transform="translate(640,420)"><path d="M0 -110 q-110 40 -90 120 q20 60 90 60 q70 0 90 -60 q20 -80 -90 -120z" fill="#fff6e6" stroke="${INK}" stroke-width="6"/><path d="M0 -110 v170 M-50 -60 q20 60 10 110 M50 -60 q-20 60 -10 110" stroke="#c9b27a" stroke-width="5" fill="none"/></g>`),
  b2n_o3: () => svg(R3() + P.pills(640, 420, 1.6)),
  // B2 · Grilování: pátek večer / sobota / neděle oběd
  b2g_o1: () => svg(night() + `<g transform="translate(560,380)"><rect width="160" height="120" rx="10" fill="#fff" stroke="${INK}" stroke-width="5"/>${txt(80, 50, 'PÁTEK', 30, '#e63946')}${txt(80, 100, 'večer', 30, INK)}</g>`),
  b2g_o2: () => svg(outdoor() + `<g transform="translate(560,380)"><rect width="160" height="120" rx="10" fill="#fff" stroke="${INK}" stroke-width="5"/>${txt(80, 50, 'SOBOTA', 30, '#2f80ed')}${txt(80, 100, 'přes den', 28, INK)}</g>`),
  b2g_o3: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + P.plate(640, 470, 1.1) + `<g transform="translate(560,300)"><rect width="160" height="70" rx="10" fill="#fff" stroke="${INK}" stroke-width="5"/>${txt(80, 48, 'NEDĚLE', 30, '#2bb673')}</g>`),
  // B2 · Byt: centrum / okraj / vesnice
  b2y_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#c9c9c9') + `<g transform="translate(520,200)">${[0, 1, 2].map(i => `<rect x="${i * 90}" y="${80 - i * 40}" width="80" height="${240 + i * 40}" fill="${['#9aa4b8', '#7d8fb8', '#b0b8c8'][i]}" stroke="${INK}" stroke-width="5"/>`).join('')}</g>` + P.mapPin(640, 170, .8)),
  b2y_o2: () => svg(outdoor() + `<g transform="translate(520,260)"><rect width="240" height="280" fill="#e8dcc8" stroke="${INK}" stroke-width="6"/>${[0, 1, 2].map(r => [0, 1].map(c => `<rect x="${30 + c * 110}" y="${30 + r * 80}" width="70" height="50" fill="#bfe6ff" stroke="${INK}" stroke-width="4"/>`).join('')).join('')}</g>`),
  b2y_o3: () => svg(outdoor() + P.house(640, 470, 1) + P.tree(820, 330, .7)),
  // B3 · Zoo informace: pokladna / průvodce (kniha) / mobil
  b3z_o1: () => svg(outdoor() + `<g transform="translate(500,260)"><rect width="280" height="260" fill="#ffd93b" stroke="${INK}" stroke-width="6"/><rect x="40" y="60" width="200" height="110" fill="#bfe6ff" stroke="${INK}" stroke-width="5"/>${txt(140, 230, 'POKLADNA', 34, INK)}</g>`),
  b3z_o2: () => svg(R1() + P.books(640, 460, 1.1)),
  b3z_o3: () => svg(R2() + P.phone(640, 420, 1.6)),
  // B3 · Kam jít: míčová hra / tenis / hokej
  b3s_o1: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + P.ball(640, 470, 1.4)),
  b3s_o2: () => svg(outdoor() + `<g transform="translate(600,360) rotate(-30)"><ellipse cx="0" cy="-70" rx="60" ry="80" fill="none" stroke="#e63946" stroke-width="12"/><rect x="-10" y="8" width="20" height="110" rx="8" fill="${INK}"/></g><circle cx="740" cy="400" r="30" fill="#d7f03b" stroke="${INK}" stroke-width="5"/>`),
  b3s_o3: () => svg(room('#eef7ff', '#d8ecff', '#bfe6ff') + `<g transform="translate(560,330)"><path d="M0 0 l20 200 q0 30 40 30 h80" stroke="${INK}" stroke-width="16" fill="none" stroke-linecap="round"/><ellipse cx="200" cy="250" rx="40" ry="14" fill="${INK}"/></g>`),
  // B3 · Kde počkat na autobus: tržiště / fotbal / restaurace
  b3c_o1: () => svg(outdoor() + `<g transform="translate(470,300)">${[0, 1].map(i => `<g transform="translate(${i * 180},0)"><path d="M0 0 h160 l-20 50 h-120z" fill="${['#e63946', '#2bb673'][i]}" stroke="${INK}" stroke-width="5"/><rect x="20" y="50" width="120" height="150" fill="#ffd93b" stroke="${INK}" stroke-width="5"/></g>`).join('')}</g>`),
  b3c_o2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + P.ball(640, 470, 1) + `<path d="M480 300 v-120 h320 v120" stroke="#fff" stroke-width="14" fill="none"/>`),
  b3c_o3: () => svg(R1() + P.sign(500, 90, 280, 'RESTAURACE', '#9c6435', '#fff', 34) + P.table(460, 540, 360, '#5a4636') + P.plate(640, 500, .8)),
};
const SC = {
  // C (Mluvení 2): ви ставите питання за карткою
  c0s: () => svg(R2() + P.counter(860, 530, 420, '#1f5fbf', '') + EXA(1120, 400, { flip: true, arms: 'hold', mouth: 'smile' }) + DAN(760, 420, { arms: 'point', mouth: 'open', s: .95 }) + bubble(640, 120, 300, 'Kolik stojí…?', 38, 'l') + P.cards(1080, 120, .45)),
  c0q: () => svg(R1() + P.board(640, 120, 1.25, ['Kdy…?', 'Kolik…?', 'Můžu…?']) + DAN(1170, 430, { arms: 'point', flip: true, mouth: 'open', s: .85 })),
  // D (Mluvení 1)
  d2s: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + sun(1150, 100, 56) + cloud(760, 110, .8) + DAN(860, 420, { arms: 'wave', mouth: 'smile', shirt: '#ff7a1a' }) + P.ball(1080, 560, .6)),
  d3s: () => svg(R2() + P.board(620, 120, .9, ['Práce', 'Čeština']) + DAN(1000, 420, { arms: 'point', mouth: 'open', shirt: '#6aa8ff' }) + P.briefcase(1150, 520, .6)),
  d4s: () => svg(R4() + P.cart(640, 440, .9) + MIA(1100, 420, { arms: 'wave', mouth: 'smile', flip: true }) + DAN(880, 420, { mouth: 'smile', s: .95 }) + P.gift(700, 260, .6)),
  // F (pasti)
  f1s: () => svg(R1() + P.books(640, 470, .8) + DAN(1000, 420, { arms: 'hold', mouth: 'o' }) + P.qmark(760, 160, .9) + P.bang(1160, 150, .6)),
  f2s: () => svg(R4() + P.speaker(640, 220, 1) + P.waves(780, 250, .9) + DAN(1080, 420, { arms: 'up', mouth: 'o' }) + P.headphones(1080, 300, .9) + P.bang(1180, 130, .6)),
  // H (generální zkouška)
  h0s: () => svg(R2() + P.table(600, 560, 680, '#5a4636') + DAN(900, 410, { arms: 'hold', mouth: 'smile', shirt: '#2bb673' }) + P.clock(1150, 130, .9, 240, 0) + P.form(640, 260, .6, -6, 'ZKOUŠKA') + P.stars(700, 520, .7)),
  // бонус: спокій, підтримка
  bz1: () => svg(night() + DAN(860, 420, { mouth: 'smile', arms: 'wave' }) + P.stars(700, 160, 1) + P.heart(1100, 180, .8)),
  bz2: () => svg(outdoor('#8fd3ff', '#e6f6ff', '#6fcf57') + sun(1150, 100, 64) + DAN(880, 400, { arms: 'up', mouth: 'smile', shirt: '#2bb673' }) + P.check(680, 160, 1) + P.stars(700, 600, .8)),
};
module.exports = { PN, OPT, SC };
