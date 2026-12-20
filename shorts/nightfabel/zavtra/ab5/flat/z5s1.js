// План 1 (0–1,8 с): глазами Макса — Вадим бьёт ладонью в мокрое боковое стекло. Дверь — крупно и с мелочами.
'use strict';
const WIN = { x0: 78, y0: 1245, top: (x) => lerp(306, 372, x / W) };
function winPath(c, grow = 0) {
  c.beginPath();
  c.moveTo(WIN.x0 - grow, WIN.y0 + grow);
  c.lineTo(WIN.x0 - grow, WIN.top(WIN.x0) + 44);
  c.quadraticCurveTo(WIN.x0 - grow, WIN.top(WIN.x0) - grow, WIN.x0 + 46, WIN.top(WIN.x0 + 46) - grow);
  c.lineTo(W + 40, WIN.top(W + 40) - grow);
  c.lineTo(W + 40, WIN.y0 + grow); c.closePath();
}
const S1 = {};
// --- улица за стеклом: сталинский фасад через дорогу, витрины, фонарь — размыто (фокус на Вадиме)
function buildBG1() {
  const c = mk(1400, 1300), g = c.getContext('2d'), r = R(11);
  g.fillStyle = lgrad(g, 0, 0, 0, 1300, [[0, '#0d1222'], [.35, '#1b1a2a'], [1, '#2a1d1f']]); g.fillRect(0, 0, 1400, 1300);
  // фасад: подсветка снизу тёплая, вверх уходит в темноту
  g.fillStyle = lgrad(g, 0, 60, 0, 1150, [[0, '#2a2129'], [.45, '#5a3c33'], [.8, '#9a6240'], [1, '#c07a44']]);
  g.fillRect(0, 60, 1400, 1100);
  // карнизы и пилястры
  for (let y = 170; y < 900; y += 168) { g.fillStyle = 'rgba(255,214,160,.10)'; g.fillRect(0, y - 14, 1400, 10); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, y - 4, 1400, 8); }
  for (let x = 20; x < 1400; x += 230) { g.fillStyle = 'rgba(255,200,150,.07)'; g.fillRect(x, 60, 26, 960); }
  // окна
  for (let row = 0; row < 5; row++) for (let col = 0; col < 15; col++) {
    const x = 50 + col * 92, y = 90 + row * 168, p = r();
    const lit = p < .5, cool = p < .07;
    g.fillStyle = lit ? (cool ? '#9db6ff' : (p < .3 ? '#ffc76f' : '#ffdca0')) : '#1c1518';
    g.fillRect(x, y, 50, 98);
    if (lit) { g.fillStyle = cool ? 'rgba(120,150,255,.25)' : 'rgba(255,190,110,.22)'; g.fillRect(x - 14, y - 14, 78, 126); }
    g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(x + 23, y, 4, 98);
  }
  // первый этаж: арки витрин
  for (let k = 0; k < 6; k++) {
    const x = 10 + k * 240, y = 940;
    g.fillStyle = 'rgba(255,170,90,.35)'; g.beginPath(); g.roundRect(x - 30, y - 50, 250, 330, [120, 120, 0, 0]); g.fill();
    g.fillStyle = lgrad(g, 0, y, 0, y + 260, [[0, '#ffe3b0'], [1, '#ffb066']]);
    g.beginPath(); g.roundRect(x, y, 190, 270, [95, 95, 0, 0]); g.fill();
    g.fillStyle = 'rgba(80,40,20,.45)'; for (let j = 0; j < 4; j++) g.fillRect(x + 20 + j * 45, y + 150, 26, 120);
  }
  // фонарь слева сверху и мокрый асфальт под витринами
  glow(g, 160, 120, 210, '#ffd49a', .9); glow(g, 160, 120, 60, '#fff2d8', 1);
  g.fillStyle = lgrad(g, 0, 1170, 0, 1300, [[0, '#3a2620'], [1, '#1a1416']]); g.fillRect(0, 1170, 1400, 130);
  for (let k = 0; k < 6; k++) { g.fillStyle = 'rgba(255,180,100,.25)'; g.fillRect(40 + k * 240, 1180, 130, 120); }
  const b = mk(1400, 1300), bg = b.getContext('2d'); bg.filter = 'blur(13px)'; bg.drawImage(c, 0, 0);
  return b;
}
// --- капли на стекле
function drop(g, x, y, r) {
  g.fillStyle = rgrad(g, x - r * .3, y - r * .35, r * .05, r * 1.05, [[0, 'rgba(255,255,255,.5)'], [.3, 'rgba(190,205,230,.12)'], [.78, 'rgba(15,20,30,.28)'], [1, 'rgba(8,10,16,.5)']], x, y);
  ell(g, x, y, r, r * 1.06); g.fill();
  g.fillStyle = 'rgba(255,196,130,.38)'; ell(g, x + r * .12, y + r * .48, r * .42, r * .17); g.fill();
  g.fillStyle = 'rgba(255,255,255,.85)'; ell(g, x - r * .34, y - r * .42, Math.max(.8, r * .17), Math.max(.8, r * .14)); g.fill();
}
function buildDrops() {
  const c = mk(W, H), g = c.getContext('2d'), r = R(23), list = [];
  for (let i = 0; i < 420; i++) {
    const x = WIN.x0 + 10 + r() * (W - WIN.x0), y = WIN.top(x) + 10 + r() * (WIN.y0 - WIN.top(x) - 10), p = r();
    const rad = p < .78 ? 2 + r() * 4 : p < .97 ? 6 + r() * 5 : 11 + r() * 6;
    list.push([x, y, rad]);
    if (rad > 9 && r() < .6) { g.fillStyle = 'rgba(200,215,240,.09)'; g.fillRect(x - rad * .35, y - 60 - r() * 160, rad * .7, 60 + 160 * r()); }
  }
  for (const [x, y, rad] of list) drop(g, x, y, rad);
  return { c, list };
}
// --- интерьер: потолок, стойка с ремнём, дверная карта со стёжкой, ручка, кнопки, динамик
function quiltArea(g, x0, y0, x1, y1, cell, base, dark, thread, light) {
  g.save(); g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.clip();
  g.fillStyle = dark; g.fillRect(x0, y0, x1 - x0, y1 - y0);
  const h = cell / 2;
  for (let j = -1; j * h < y1 - y0 + cell; j++) for (let i = -1; i * cell < x1 - x0 + cell; i++) {
    const cx = x0 + i * cell + (j % 2 ? h : 0), cy = y0 + j * h;
    g.fillStyle = rgrad(g, cx - h * .2, cy - h * .25, 2, h * 1.05, [[0, light], [.55, base], [1, dark]]);
    poly(g, [[cx, cy - h + 2], [cx + h - 2, cy], [cx, cy + h - 2], [cx - h + 2, cy]]); g.fill();
  }
  g.lineWidth = 1.6; g.strokeStyle = thread; g.setLineDash([6, 5]);
  for (let s = -2; s < 60; s++) {
    for (const sg of [1, -1]) {
      const bx = x0 + s * cell - (sg < 0 ? 0 : (y1 - y0)) ;
      for (const off of [-4, 4]) { g.beginPath(); g.moveTo(bx + off, sg > 0 ? y1 : y0); g.lineTo(bx + off + (y1 - y0), sg > 0 ? y0 : y1); g.stroke(); }
    }
  }
  g.setLineDash([]); g.restore();
}
function buildInt1() {
  const c = mk(W, H), g = c.getContext('2d');
  // общий тёмный салон
  g.fillStyle = lgrad(g, 0, 0, 0, H, [[0, '#1d1917'], [.2, '#141110'], [1, '#0d0b0a']]); g.fillRect(0, 0, W, H);
  // потолок: ткань, тёплый свет с улицы, ручка-поручень
  g.fillStyle = lgrad(g, 0, 0, 0, 330, [[0, '#120f0e'], [1, '#2b2522']]); g.fillRect(0, 0, W, 330);
  g.fillStyle = 'rgba(255,190,120,.06)'; ell(g, 560, 300, 520, 90); g.fill();
  g.save(); g.translate(560, 236); g.rotate(.04);
  g.fillStyle = '#0c0a09'; g.beginPath(); g.roundRect(-170, -26, 340, 52, 26); g.fill();
  g.fillStyle = lgrad(g, 0, -20, 0, 20, [[0, '#3a3431'], [.5, '#1c1817'], [1, '#0e0c0b']]); g.beginPath(); g.roundRect(-150, -16, 300, 30, 15); g.fill();
  g.strokeStyle = 'rgba(255,220,180,.25)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-130, -12); g.lineTo(130, -12); g.stroke();
  g.restore();
  // стойка B слева с ремнём безопасности
  g.fillStyle = lgrad(g, 0, 0, 90, 0, [[0, '#0c0a0a'], [1, '#1f1a18']]); g.fillRect(0, 280, 84, 1000);
  g.save(); g.translate(22, 400); g.rotate(.06);
  g.fillStyle = lgrad(g, -24, 0, 24, 0, [[0, '#2c2d33'], [.5, '#45464e'], [1, '#26272c']]); g.fillRect(-24, 0, 48, 900);
  g.strokeStyle = 'rgba(255,255,255,.05)'; g.lineWidth = 1; for (let y = 0; y < 900; y += 5) { g.beginPath(); g.moveTo(-24, y); g.lineTo(24, y + 6); g.stroke(); }
  g.fillStyle = lgrad(g, -30, 0, 30, 0, [[0, '#6c737c'], [.5, '#d7dde4'], [1, '#5d636b']]); g.beginPath(); g.roundRect(-30, -30, 60, 44, 10); g.fill();
  g.fillStyle = '#111'; g.fillRect(-18, -18, 36, 8);
  g.restore();
  // уплотнитель вокруг стекла
  g.save(); winPath(g, 16); g.fillStyle = '#070708'; g.fill(); winPath(g, 4); g.strokeStyle = 'rgba(150,160,175,.35)'; g.lineWidth = 2; g.stroke(); g.restore();
  // ---- дверь (ниже линии стекла)
  const y0 = WIN.y0;
  g.fillStyle = '#060607'; g.fillRect(0, y0, W, 18);                               // щель стекла (бархотка)
  g.fillStyle = lgrad(g, 0, y0 + 18, 0, y0 + 110, [[0, '#4a3d36'], [.18, '#2a221e'], [1, '#161210']]); // верхний валик кожи
  g.beginPath(); g.roundRect(0, y0 + 16, W, 96, [26, 26, 8, 8]); g.fill();
  g.strokeStyle = 'rgba(214,170,120,.55)'; g.lineWidth = 1.8; g.setLineDash([9, 6]);
  g.beginPath(); g.moveTo(0, y0 + 46); g.lineTo(W, y0 + 46); g.stroke(); g.beginPath(); g.moveTo(0, y0 + 96); g.lineTo(W, y0 + 96); g.stroke(); g.setLineDash([]);
  g.fillStyle = lgrad(g, 0, y0 + 112, 0, y0 + 122, [[0, '#f4f7fa'], [.5, '#9aa3ad'], [1, '#4b5158']]); g.fillRect(0, y0 + 112, W, 10);  // хромовая полоса
  g.fillStyle = lgrad(g, 0, y0 + 122, 0, y0 + 230, [[0, '#231c19'], [1, '#191412']]); g.fillRect(0, y0 + 122, W, 112);
  // ручка двери в нише
  g.fillStyle = '#0b0909'; g.beginPath(); g.roundRect(760, y0 + 140, 250, 76, 30); g.fill();
  g.fillStyle = rgrad(g, 885, y0 + 170, 10, 140, [[0, '#1d1816'], [1, '#050404']]); g.beginPath(); g.roundRect(768, y0 + 146, 234, 64, 26); g.fill();
  g.fillStyle = lgrad(g, 0, y0 + 160, 0, y0 + 190, [[0, '#ffffff'], [.3, '#c9d1da'], [.65, '#717981'], [1, '#2f3338']]);
  g.beginPath(); g.roundRect(792, y0 + 160, 196, 28, 14); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 2; g.beginPath(); g.moveTo(806, y0 + 164); g.lineTo(974, y0 + 164); g.stroke();
  // подсветка салона (янтарная линия)
  g.save(); g.shadowColor = 'rgba(255,170,70,.9)'; g.shadowBlur = 18; g.fillStyle = '#ffb04a'; g.fillRect(0, y0 + 232, W, 4); g.restore();
  // стёганая вставка
  quiltArea(g, 0, y0 + 246, W, y0 + 470, 92, '#8a5232', '#4a2a18', 'rgba(236,200,150,.75)', '#b8784a');
  g.fillStyle = lgrad(g, 0, y0 + 240, 0, y0 + 470, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.45)']]); g.fillRect(0, y0 + 246, W, 224);
  g.fillStyle = '#120e0c'; g.fillRect(0, y0 + 240, W, 7); g.fillRect(0, y0 + 468, W, 8);    // кант
  // подлокотник и пульт стеклоподъёмников
  g.fillStyle = lgrad(g, 0, y0 + 476, 0, y0 + 600, [[0, '#3b302b'], [.25, '#241d1a'], [1, '#110e0d']]);
  g.beginPath(); g.roundRect(260, y0 + 476, W - 230, 124, [40, 0, 0, 30]); g.fill();
  g.strokeStyle = 'rgba(214,170,120,.5)'; g.lineWidth = 1.6; g.setLineDash([8, 6]); g.beginPath(); g.moveTo(300, y0 + 500); g.lineTo(W, y0 + 500); g.stroke(); g.setLineDash([]);
  g.fillStyle = lgrad(g, 0, y0 + 512, 0, y0 + 580, [[0, '#2b2d33'], [.12, '#0b0b0d'], [1, '#050506']]);
  g.beginPath(); g.roundRect(560, y0 + 512, 440, 70, 16); g.fill();
  g.fillStyle = 'rgba(255,255,255,.22)'; g.beginPath(); g.roundRect(572, y0 + 516, 416, 10, 5); g.fill();
  for (let k = 0; k < 4; k++) {
    const x = 585 + k * 100;
    g.fillStyle = lgrad(g, 0, y0 + 528, 0, y0 + 570, [[0, '#d9dfe6'], [1, '#59606a']]); g.beginPath(); g.roundRect(x, y0 + 528, 76, 42, 10); g.fill();
    g.fillStyle = lgrad(g, 0, y0 + 531, 0, y0 + 567, [[0, '#2a2b30'], [1, '#0a0a0c']]); g.beginPath(); g.roundRect(x + 4, y0 + 531, 68, 36, 8); g.fill();
    g.save(); g.shadowColor = '#ffb04a'; g.shadowBlur = 8; g.fillStyle = '#ffc066'; g.fillRect(x + 32, y0 + 536, 12, 3); g.restore();
  }
  // карман и динамик
  g.fillStyle = '#0b0908'; g.fillRect(0, y0 + 600, W, 80);
  g.save(); g.translate(250, y0 + 640);
  g.fillStyle = lgrad(g, 0, -95, 0, 95, [[0, '#e8edf2'], [.5, '#8a929b'], [1, '#3a3f45']]); ell(g, 0, 0, 120, 64); g.fill();
  g.fillStyle = '#0d0d0f'; ell(g, 0, 0, 110, 57); g.fill();
  g.fillStyle = 'rgba(160,170,185,.35)';
  for (let yy = -52; yy <= 52; yy += 9) for (let xx = -104; xx <= 104; xx += 9) if ((xx / 110) ** 2 + (yy / 57) ** 2 < .9) { g.beginPath(); g.arc(xx + (yy % 18 ? 4 : 0), yy, 2, 0, 7); g.fill(); }
  g.restore();
  // свет из окна ложится на верх двери
  g.fillStyle = lgrad(g, 0, y0, 0, y0 + 300, [[0, 'rgba(255,190,130,.16)'], [1, 'rgba(255,190,130,0)']]); g.fillRect(0, y0, W, 300);
  // вырезаем окно
  g.globalCompositeOperation = 'destination-out'; g.fillStyle = '#000'; winPath(g); g.fill(); g.globalCompositeOperation = 'source-over';
  return c;
}

// --- Вадим анфас: голова, костюм, рука на стекле
const VC = { skin: '#d8a283', skinL: '#f0c3a0', skinD: '#a76b55', skinDD: '#6d3f33', hair: '#24170f', hairL: '#5a4232',
  suit: '#2c313d', suitL: '#40485a', suitD: '#191c25', shirt: '#dfe5ec', shirtD: '#a3aebd', tie: '#5b1f2b', tieL: '#83343f' };
function face(g, e) {          // e: {mouth 0..1 (крик), plead 0..1, blink 0..1}
  const C = VC, m = e.mouth, pl = e.plead;
  const F = [[4, -150], [60, -142], [96, -106], [106, -52], [104, 2], [97, 50], [84, 94], [62, 128], [28, 150], [-6, 156], [-40, 147], [-67, 122], [-85, 88], [-95, 45], [-99, 0], [-97, -54], [-87, -106], [-52, -142]];
  // шея и тень под челюстью
  g.save(); poly(g, [[-52, 100], [56, 100], [64, 250], [-60, 250]]); g.fillStyle = mixh(C.skin, C.skinD, .45); g.fill(); g.clip();
  g.fillStyle = 'rgba(70,35,28,.6)'; ell(g, 0, 148, 90, 40); g.fill(); g.fillStyle = 'rgba(70,35,28,.3)'; g.fillRect(20, 100, 60, 150); g.restore();
  // уши
  for (const s of [1, -1]) {
    const ex = s > 0 ? 100 : -96;
    g.fillStyle = s > 0 ? C.skinD : C.skin; spath(g, [[ex, -20], [ex + 14 * s, -32], [ex + 25 * s, -12], [ex + 23 * s, 24], [ex + 13 * s, 52], [ex - 2 * s, 56]]); g.fill();
    g.fillStyle = 'rgba(90,45,35,.45)'; ell(g, ex + 12 * s, 10, 6, 18); g.fill();
  }
  // лицо
  g.save(); spath(g, F); g.fillStyle = C.skin; g.fill(); g.clip();
  g.fillStyle = lgrad(g, -40, 0, 110, 0, [[0, 'rgba(0,0,0,0)'], [.42, 'rgba(0,0,0,0)'], [.62, rgba(C.skinD, .55)], [1, rgba(C.skinDD, .75)]]); g.fillRect(-120, -170, 240, 340);
  g.fillStyle = rgba(C.skinL, .55); ell(g, -52, -96, 46, 30, -.2); g.fill(); ell(g, -62, 28, 26, 30); g.fill();
  g.fillStyle = 'rgba(60,40,32,.08)'; ell(g, -8, 112, 92, 52); g.fill(); g.fillStyle = 'rgba(60,40,32,.1)'; ell(g, -6, 74, 46, 12); g.fill();   // щетина
  g.fillStyle = 'rgba(120,60,45,.25)'; ell(g, -48, -12, 34, 18); g.fill(); ell(g, 34, -12, 34, 18); g.fill();  // глазницы
  // мокрые блики
  g.fillStyle = 'rgba(255,255,255,.7)'; for (const [x, y, r] of [[-60, -108, 3], [-34, -120, 2], [-72, 22, 2.5], [-10, 34, 2], [70, 20, 1.6]]) { ell(g, x, y, r, r * 1.4); g.fill(); }
  // кромка холодного света справа
  g.beginPath(); g.rect(52, -200, 120, 400); g.clip();
  spath(g, F); g.strokeStyle = 'rgba(150,185,255,.7)'; g.lineWidth = 9; g.stroke();
  g.restore();
  // брови: внутренние концы вверх (мольба) и сведены (крик)
  const bIn = -38 - 6 * m - 12 * pl, bOut = -44 + 2 * pl;
  for (const s of [-1, 1]) {
    const xi = s < 0 ? -18 + 4 * m : 10 - 4 * m, xo = s < 0 ? -84 : 72;
    g.fillStyle = C.hair; spath(g, [[xi, bIn - 8], [(xi + xo) / 2, (bIn + bOut) / 2 - 8], [xo, bOut - 3], [xo - 4 * s, bOut + 4], [(xi + xo) / 2, (bIn + bOut) / 2 + 3], [xi, bIn + 7]]); g.fill();
  }
  if (m > .1 || pl > .1) { g.strokeStyle = 'rgba(110,60,45,.5)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-8, -52); g.lineTo(-10, -30); g.stroke(); g.beginPath(); g.moveTo(-50, -70 - 4 * pl); g.quadraticCurveTo(-4, -78 - 6 * pl, 40, -70 - 4 * pl); g.stroke(); }
  // глаза
  const open = (1 - (e.blink || 0)) * (1 + .15 * m);
  for (const [cx, w] of [[-46, 40], [33, 38]]) {
    const cy = -8, hh = 7 * open;
    g.save(); g.beginPath(); g.moveTo(cx - w / 2, cy); g.bezierCurveTo(cx - w / 4, cy - hh * 1.6, cx + w / 4, cy - hh * 1.5, cx + w / 2, cy - 1);
    g.bezierCurveTo(cx + w / 4, cy + hh * 1.05, cx - w / 4, cy + hh * 1.1, cx - w / 2, cy); g.closePath();
    g.fillStyle = '#e6ddd5'; g.fill(); g.clip();
    g.fillStyle = '#4a2c1e'; ell(g, cx + 3, cy - 1, 9.5, 9.5); g.fill(); g.fillStyle = '#120b08'; ell(g, cx + 3, cy - 1, 4.5, 4.5); g.fill();
    g.fillStyle = 'rgba(80,45,35,.35)'; g.fillRect(cx - w, cy - 20, 2 * w, 12);
    g.restore();
    g.strokeStyle = '#2b1a13'; g.lineWidth = 3.5; g.beginPath(); g.moveTo(cx - w / 2, cy); g.bezierCurveTo(cx - w / 4, cy - hh * 1.6, cx + w / 4, cy - hh * 1.5, cx + w / 2 + 3, cy - 2); g.stroke();
    g.strokeStyle = 'rgba(140,80,60,.6)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(cx - w / 2 + 4, cy - hh * 1.6 - 5); g.quadraticCurveTo(cx, cy - hh * 2.2 - 6, cx + w / 2 - 2, cy - hh * 1.5 - 5); g.stroke();
  }
  // нос: тень справа от спинки и под кончиком
  g.fillStyle = 'rgba(120,62,48,.55)'; spath(g, [[2, -18], [10, 10], [16, 44], [4, 50], [-2, 20]]); g.fill();
  g.fillStyle = 'rgba(100,50,38,.6)'; ell(g, -4, 62, 24, 7); g.fill();
  g.fillStyle = '#4a2418'; ell(g, -13, 57, 5.5, 3); g.fill(); ell(g, 6, 57, 5.5, 3); g.fill();
  g.strokeStyle = rgba(C.skinL, .7); g.lineWidth = 3; g.beginPath(); g.moveTo(-9, -14); g.lineTo(-10, 40); g.stroke();
  // носогубки
  if (m > .05) { g.strokeStyle = `rgba(110,55,42,${.55 * m})`; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-28, 60); g.quadraticCurveTo(-44, 84, -42, 108); g.stroke(); g.beginPath(); g.moveTo(18, 60); g.quadraticCurveTo(34, 84, 32, 108); g.stroke(); }
  // рот
  const mw = lerp(30, 43, m), top = 84 - 5 * m, bot = lerp(96, 142, m) + 4 * pl, cyM = 92;
  g.fillStyle = '#3a0d12';
  g.beginPath(); g.moveTo(-6 - mw, cyM + 4 * pl); g.bezierCurveTo(-6 - mw * .6, top - 2, -6 + mw * .6, top - 2, -6 + mw, cyM + 4 * pl);
  g.bezierCurveTo(-6 + mw * .7, bot, -6 - mw * .7, bot, -6 - mw, cyM + 4 * pl); g.closePath(); g.fill();
  if (m > .15) {
    g.save(); g.clip(); g.fillStyle = '#ece4d8'; g.fillRect(-60, top - 6, 110, 10 + 4 * m);
    g.fillStyle = '#a3424b'; ell(g, -6, bot - 4, mw * .7, 12 * m); g.fill(); g.restore();
  }
  g.strokeStyle = '#9a5546'; g.lineWidth = 4; g.beginPath(); g.moveTo(-6 - mw - 2, cyM + 4 * pl); g.bezierCurveTo(-6 - mw * .6, top - 6, -6 + mw * .6, top - 6, -6 + mw + 2, cyM + 4 * pl); g.stroke();
  g.strokeStyle = 'rgba(190,110,95,.9)'; g.lineWidth = 6; g.beginPath(); g.moveTo(-6 - mw * .7, bot + 2); g.quadraticCurveTo(-6, bot + 9, -6 + mw * .7, bot + 2); g.stroke();
  // волосы, мокрые
  const HP = [[-104, -28], [-110, -92], [-96, -150], [-58, -188], [0, -199], [64, -187], [104, -150], [116, -94], [111, -32], [100, -62], [92, -96], [60, -114], [20, -120], [-20, -113], [-52, -104], [-82, -92], [-97, -60]];
  spath(g, HP); g.fillStyle = C.hair; g.fill();
  g.save(); spath(g, HP); g.clip();
  g.strokeStyle = rgba(C.hairL, .8); g.lineWidth = 4; for (const [a, b, c2, d] of [[-80, -140, -10, -180], [-40, -160, 50, -170], [-90, -100, -40, -150], [20, -150, 80, -120]]) { g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo((a + c2) / 2, (b + d) / 2 - 18, c2, d); g.stroke(); }
  g.beginPath(); g.rect(30, -260, 140, 230); g.clip();
  g.strokeStyle = 'rgba(160,190,255,.5)'; g.lineWidth = 9; spath(g, HP); g.stroke();
  g.restore();
  g.fillStyle = C.hair; for (const [x, y] of [[-34, -112], [-8, -117]]) { g.beginPath(); g.moveTo(x - 7, y); g.quadraticCurveTo(x - 8, y + 18, x - 14, y + 34); g.quadraticCurveTo(x + 2, y + 16, x + 8, y); g.fill(); }
}
function body(g, cut) {
  const C = VC;
  // пиджак: плечи шире головы в 2,6 раза
  const J = [[-70, 205], [-180, 238], [-262, 300], [-300, 420], [-316, cut], [318, cut], [300, 420], [262, 300], [180, 236], [74, 205]];
  spath(g, J, true, .35); g.fillStyle = lgrad(g, -300, 0, 300, 0, [[0, C.suitL], [.5, C.suit], [1, C.suitD]]); g.fill();
  g.save(); spath(g, J, true, .35); g.clip();
  g.strokeStyle = 'rgba(255,170,100,.55)'; g.lineWidth = 10; spath(g, J, true, .35); g.stroke();            // тёплая кромка от витрин сзади
  g.fillStyle = 'rgba(0,0,0,.22)'; for (const [x, y] of [[-150, 520], [120, 560], [-40, 700]]) { ell(g, x, y, 90, 14, .5); g.fill(); }
  g.fillStyle = 'rgba(10,14,22,.35)'; for (let i = 0; i < 14; i++) { ell(g, -250 + i * 37, 300 + (i * 53) % 150, 9, 12); g.fill(); }   // мокрые пятна
  g.restore();
  // рубашка и галстук (узел ослаблен)
  g.fillStyle = C.shirt; poly(g, [[-66, 200], [66, 200], [8, 440], [-10, 440]]); g.fill();
  g.fillStyle = C.shirtD; poly(g, [[0, 200], [66, 200], [8, 440]]); g.fill();
  g.fillStyle = C.tie; poly(g, [[-20, 246], [22, 244], [14, 276], [-12, 278]]); g.fill();
  g.fillStyle = lgrad(g, -20, 0, 20, 0, [[0, C.tieL], [1, C.tie]]); poly(g, [[-12, 276], [14, 274], [26, 440], [-20, 440]]); g.fill();
  g.strokeStyle = 'rgba(255,190,190,.18)'; g.lineWidth = 5; for (let y = 286; y < 440; y += 26) { g.beginPath(); g.moveTo(-20, y + 14); g.lineTo(26, y); g.stroke(); }
  g.fillStyle = '#f1f5f9'; poly(g, [[-68, 196], [-24, 262], [-6, 232], [-30, 196]]); g.fill();
  g.fillStyle = '#c4cdd8'; poly(g, [[70, 196], [26, 260], [8, 232], [32, 196]]); g.fill();
  // лацканы
  g.fillStyle = C.suitL; poly(g, [[-74, 206], [-132, 330], [-98, 336], [-12, 460], [-60, 250]]); g.fill();
  g.fillStyle = C.suitD; poly(g, [[78, 206], [134, 330], [100, 336], [14, 460], [62, 250]]); g.fill();
  g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-132, 330); g.lineTo(-12, 460); g.stroke();
}
// ладонь, прижатая к стеклу: видна сторона ладони (правая рука — большой палец справа)
function palmShape(g, fill) {
  const F = [[-70, -66, -.32, 112, 38, 32], [-24, -84, -.1, 136, 41, 35], [24, -86, .06, 142, 42, 36], [68, -70, .24, 124, 40, 34]];
  const P = [[-92, -58], [-56, -90], [0, -98], [56, -94], [92, -60], [104, 6], [94, 64], [62, 100], [0, 112], [-58, 102], [-90, 58], [-100, 0]];
  spath(g, P); fill();
  for (const [fx, fy, a, len, w0, w1] of F) { capPath(g, [fx, fy], [fx + Math.sin(a) * len, fy - Math.cos(a) * len], w0, w1); fill(); }
  capPath(g, [72, 52], [72 + Math.sin(.95) * 66, 52 - Math.cos(.95) * 66], 50, 40); fill();
  return { F, P };
}
function palm(g, x, y, s, ang, press) {
  const C = VC;
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  g.save(); g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 22; g.fillStyle = C.skinD; palmShape(g, () => g.fill()); g.restore();
  g.fillStyle = C.skin; const { F, P } = palmShape(g, () => g.fill());
  // объём: край в тень, центр ладони чуть темнее, подушечки там, где кожа прижата
  g.save(); g.beginPath(); palmShape(g, () => {}); g.clip();
  g.fillStyle = rgrad(g, -10, -10, 40, 170, [[0, 'rgba(0,0,0,0)'], [1, rgba(C.skinD, .7)]]); g.fillRect(-200, -260, 400, 420);
  g.fillStyle = 'rgba(150,80,62,.18)'; ell(g, 0, 10, 52, 46); g.fill();
  g.restore();
  g.fillStyle = `rgba(248,214,190,${.45 * press})`;
  for (const [px, py, rx, ry] of [[-30, 74, 52, 26], [64, 52, 26, 36], [-58, -50, 24, 18], [-6, -64, 26, 18], [46, -60, 24, 18]]) { ell(g, px, py, rx, ry); g.fill(); }
  for (const [fx, fy, a, len] of F) {
    const tx = fx + Math.sin(a) * (len - 14), ty = fy - Math.cos(a) * (len - 14);
    g.fillStyle = `rgba(250,220,198,${.55 * press})`; ell(g, tx, ty, 14, 17, a); g.fill();
    g.strokeStyle = 'rgba(120,60,45,.4)'; g.lineWidth = 2.2;
    for (const k of [.42, .72]) { const cx = fx + Math.sin(a) * len * k, cy = fy - Math.cos(a) * len * k; g.beginPath(); g.moveTo(cx - Math.cos(a) * 14, cy - Math.sin(a) * 14); g.lineTo(cx + Math.cos(a) * 14, cy + Math.sin(a) * 14); g.stroke(); }
  }
  g.strokeStyle = 'rgba(110,55,42,.45)'; g.lineWidth = 3;
  g.beginPath(); g.moveTo(-90, -24); g.quadraticCurveTo(-14, -6, 64, -48); g.stroke();
  g.beginPath(); g.moveTo(-96, 14); g.quadraticCurveTo(-24, 22, 34, -4); g.stroke();
  g.beginPath(); g.moveTo(52, -34); g.quadraticCurveTo(8, 40, 26, 108); g.stroke();
  g.restore();
}
// рукав от запястья вниз за край двери; запястье — низ ладони
function sleeve(g, x, y, s, ang) {
  const C = VC, wx = x - Math.sin(ang) * 104 * s, wy = y + Math.cos(ang) * 104 * s;
  const ex = wx - 120 * s, ey = WIN.y0 + 80;
  const nx = (ey - wy), ny = -(ex - wx), L = Math.hypot(nx, ny), ux = nx / L, uy = ny / L;
  const w0 = 66 * s, w1 = 96 * s;
  g.fillStyle = lgrad(g, wx - 120 * s, 0, wx + 90 * s, 0, [[0, C.suitL], [1, C.suitD]]);
  poly(g, [[wx + ux * w0, wy + uy * w0], [ex + ux * w1, ey + uy * w1], [ex - ux * w1, ey - uy * w1], [wx - ux * w0, wy - uy * w0]]); g.fill();
  g.fillStyle = 'rgba(255,170,100,.35)'; poly(g, [[wx - ux * w0, wy - uy * w0], [ex - ux * w1, ey - uy * w1], [ex - ux * (w1 - 12), ey - uy * (w1 - 12)], [wx - ux * (w0 - 10), wy - uy * (w0 - 10)]]); g.fill();
  const cx = wx + (ex - wx) * .1, cy = wy + (ey - wy) * .1, cw = 62 * s;
  g.fillStyle = C.shirt; poly(g, [[wx + ux * cw, wy + uy * cw], [cx + ux * (cw + 4), cy + uy * (cw + 4)], [cx - ux * (cw + 4), cy - uy * (cw + 4)], [wx - ux * cw, wy - uy * cw]]); g.fill();
  g.fillStyle = 'rgba(0,0,0,.2)'; poly(g, [[wx, wy], [cx, cy], [cx + ux * (cw + 4), cy + uy * (cw + 4)], [wx + ux * cw, wy + uy * cw]]); g.fill();
}
function vadimPOV(g, t) {
  // голова: крик на 0,15–0,6, потом мольба; голова подаётся к стеклу
  const shout = ss(.06, .16, t) * (1 - ss(.55, .78, t)), plead = ss(.6, 1.0, t);
  const kc = Math.max(0, Math.sin(t * 11)) * .08 * shout;
  const lean = ss(0, .14, t) * (1 - .4 * ss(.4, 1.2, t));
  const sob = Math.sin(t * 9) * 3 * plead;
  const hx0 = 655 + 8 * Math.sin(t * 2.1), hy0 = 640 - 22 * lean + sob, s = 1.32 + .07 * lean;
  g.save(); g.translate(hx0, hy0); g.scale(s, s); g.rotate(-.03 + .05 * plead);
  g.save(); g.translate(0, -26); body(g, (WIN.y0 + 90 - hy0) / s); g.restore();
  face(g, { mouth: clamp(shout + kc + .18 * plead), plead, blink: t > 1.38 && t < 1.46 ? 1 : 0 });
  g.restore();
}
function S1draw(c, t, shake = true) {
  if (!S1.bg) { S1.bg = buildBG1(); S1.drops = buildDrops(); S1.int = buildInt1(); }
  const dt = t - T_SLAM, sh = shake && dt > 0 ? Math.exp(-dt * 9) * Math.sin(dt * 70) : 0;
  const hand0 = t < T_SLAM;
  c.save();
  c.translate(0, sh * 14 + Math.sin(t * 1.7) * 3); c.rotate(sh * .006);
  // улица (меньше двигается — далеко)
  c.drawImage(S1.bg, -150 + t * 10, 150 - sh * 6);
  // фары проезжающих машин за спиной Вадима
  for (const [t0, dir, col, y] of [[.2, -1, '#fff1d8', 1130], [.9, 1, '#ff4030', 1150], [1.3, -1, '#ffe6c0', 1120]]) {
    const u = (t - t0) / 1.1; if (u < 0 || u > 1) continue;
    const x = dir < 0 ? lerp(1300, -200, u) : lerp(-200, 1300, u);
    glow(c, x, y, 120, col, .55); glow(c, x + 150 * -dir, y + 6, 110, col, .45);
  }
  rainStreaks(c, t, 140, 3, .16, 70, .12, [0, 250, W, WIN.y0]);
  vadimPOV(c, t);
  // рука: подлёт и удар
  const u = ss(-.02, T_SLAM, t), slide = 34 * ss(.7, 1.8, t);
  const hx = lerp(280, 330, eo(u)), hy = lerp(900, 735, eo(u)) + slide, hs = lerp(1.1, 1.3, eo(u)) * (1 + .04 * Math.max(0, 1 - Math.abs(dt) * 12));
  if (hand0) {      // подлёт: смаз вдоль движения
    const L = mk(W, H), lg = L.getContext('2d'), K = 6;
    for (let k = 0; k < K; k++) { const q = k / (K - 1); const T = mk(W, H), tg = T.getContext('2d');
      sleeve(tg, hx - 30 * q, hy + 110 * q, hs, -.12); palm(tg, hx - 30 * q, hy + 110 * q, hs, -.12, 0); lg.globalAlpha = 1 / (k + 1); lg.drawImage(T, 0, 0); }
    c.drawImage(L, 0, 0);
  } else { sleeve(c, hx, hy, hs, -.12); palm(c, hx, hy, hs, -.12, 1); }
  // стекло: тонировка, отражение салона, капли, брызги от удара
  c.save(); winPath(c); c.clip();
  c.fillStyle = 'rgba(40,55,80,.12)'; c.fillRect(0, 0, W, H);
  c.fillStyle = lgrad(c, 600, 300, 900, 900, [[0, 'rgba(255,255,255,.07)'], [.5, 'rgba(255,255,255,0)']]); c.fillRect(0, 0, W, H);
  c.fillStyle = lgrad(c, 0, WIN.y0 - 220, 0, WIN.y0, [[0, 'rgba(200,210,225,0)'], [1, 'rgba(200,210,225,.13)']]); c.fillRect(0, 0, W, H);   // запотело снизу
  if (dt > 0) {   // капли подпрыгивают от удара
    const k = Math.exp(-dt * 7);
    c.drawImage(S1.drops.c, 0, 0);
    const r = R(91);
    for (let i = 0; i < 70; i++) {
      const a = r() * Math.PI * 2, sp = 300 + 900 * r(), d = sp * Math.min(dt, .35) * (1 - .9 * Math.min(dt, .35)), rr = 2 + 5 * r();
      const x = hx + Math.cos(a) * (120 + d), y = hy + Math.sin(a) * (110 + d) + 400 * dt * dt;
      if (dt < .45) { c.globalAlpha = 1 - dt / .45; drop(c, x, y, rr); c.globalAlpha = 1; }
    }
    c.strokeStyle = `rgba(220,235,255,${.35 * k})`; c.lineWidth = 3; ell(c, hx, hy, 150 + 700 * dt, 130 + 600 * dt); c.stroke();
  } else c.drawImage(S1.drops.c, 0, 0);
  // стекающие капли
  const r2 = R(55);
  for (let i = 0; i < 9; i++) {
    const x = WIN.x0 + 40 + r2() * (W - 120), y0 = WIN.top(x) + 30 + r2() * 300, sp = 120 + 260 * r2(), y = y0 + ((t + r2() * 3) * sp) % (WIN.y0 - y0);
    c.fillStyle = 'rgba(210,225,245,.12)'; c.fillRect(x - 3, y0, 6, y - y0); drop(c, x, y, 7 + r2() * 4);
  }
  c.restore();
  c.drawImage(S1.int, 0, 0);
  c.restore();
}
