// «Духless» в стиле «Александра» (dynastixxx): плоский рисунок, объём — светом, глубиной и камерой.
// draw(t) рисует кадр t (с). Данные — window.TL (script.py).
'use strict';
const W = 1080, H = 1920;
const cv = document.getElementById('cv'), c = cv.getContext('2d');
const TLd = window.TL;
const ORANGE = '#ff9f1c', GOLD1 = '#ffe39a', GOLD2 = '#e0a12a', GOLD3 = '#8a5a12';

// ---------- утилиты ----------
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const sg = (t, a, b) => cl((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3);
const ei = x => x * x * x;
const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const eb = x => { const k = 1.9; return 1 + (k + 1) * Math.pow(x - 1, 3) + k * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
function rng(seed) { let s = (seed * 2654435761) >>> 0 || 7; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
function lg(x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
function rg(x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
function rr(x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function glow(x, y, r, col, a = 1) { c.save(); c.globalAlpha *= a; c.fillStyle = rg(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); c.fillRect(x - r, y - r, 2 * r, 2 * r); c.restore(); }
function cam(z, ox = 0, oy = 0, rot = 0) { c.translate(W / 2 + ox, H / 2 + oy); c.rotate(rot); c.scale(z, z); c.translate(-W / 2, -H / 2); }
function txt(s, x, y, font, col, align = 'center', base = 'alphabetic') { c.font = font; c.fillStyle = col; c.textAlign = align; c.textBaseline = base; c.fillText(s, x, y); }

// ---------- фон-кирпичи ----------
function sky(top, mid, bot, y1 = H) { c.fillStyle = lg(0, 0, 0, y1, [[0, top], [.6, mid], [1, bot]]); c.fillRect(-400, -400, W + 800, y1 + 400); }
function haze(y, h, col, a = 1) { c.save(); c.globalAlpha *= a; c.fillStyle = lg(0, y - h, 0, y + h, [[0, 'rgba(0,0,0,0)'], [.5, col], [1, 'rgba(0,0,0,0)']]); c.fillRect(-400, y - h, W + 800, 2 * h); c.restore(); }
const CITY = {};
function cityDef(seed, n, x0, x1, hmin, hmax, wmin, wmax, tall = 0) {
  const k = seed + ':' + n; if (CITY[k]) return CITY[k];
  const r = rng(seed), L = []; let x = x0;
  while (x < x1) {
    const w = lerp(wmin, wmax, r()); const isT = r() < tall;
    const h = isT ? lerp(hmax, hmax * 1.9, r()) : lerp(hmin, hmax, r() * r() + .2 * r());
    const win = []; const cols = Math.max(2, Math.floor(w / 22)), rows = Math.floor(h / 30);
    for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) if (r() < .33) win.push([i, j, r()]);
    L.push({ x, w, h, isT, win, cols, rows, sp: r() < .35, ph: r() * 6 });
    x += w * lerp(.75, 1.05, r());
  }
  return (CITY[k] = L);
}
function city(L, base, body, winCol, t, opt = {}) {
  for (const b of L) {
    const x = b.x, y = base - b.h;
    if (b.isT && opt.glass) {
      c.fillStyle = lg(x, y, x + b.w, y, [[0, opt.glass[0]], [.55, opt.glass[1]], [1, opt.glass[2]]]);
      c.beginPath(); c.moveTo(x, base); c.lineTo(x, y + 40); c.lineTo(x + b.w * .5, y); c.lineTo(x + b.w, y + 60); c.lineTo(x + b.w, base); c.fill();
      c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 2;
      for (let yy = y + 70; yy < base; yy += 26) { c.beginPath(); c.moveTo(x + 3, yy); c.lineTo(x + b.w - 3, yy - 8); c.stroke(); }
    } else { c.fillStyle = body; c.fillRect(x, y, b.w, b.h + 2); }
    if (winCol) {
      c.fillStyle = winCol; const cw = b.w / b.cols;
      for (const [i, j, p] of b.win) {
        const fl = opt.flick ? (Math.sin(t * (1 + p * 3) + p * 40) > -.92 ? 1 : .2) : 1;
        c.globalAlpha = (.45 + .55 * p) * fl * (opt.wa ?? 1);
        c.fillRect(x + i * cw + cw * .25, y + 18 + j * 30, cw * .5, 12);
      }
      c.globalAlpha = 1;
    }
    if (b.sp && opt.blink !== false) { c.fillStyle = '#222'; c.fillRect(x + b.w / 2 - 2, y - 40, 4, 40); const on = Math.sin(t * 3 + b.ph) > .3; if (on) glow(x + b.w / 2, y - 42, 22, 'rgba(255,40,40,.95)'); }
  }
}
function bokeh(seed, n, cols, t, y0 = 0, y1 = H, rmin = 10, rmax = 50, a = .5) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const x = r() * W * 1.2 - W * .1 + Math.sin(t * .3 + i) * 12, y = lerp(y0, y1, r()), rad = lerp(rmin, rmax, r()), col = cols[i % cols.length];
    c.globalAlpha = a * (.4 + .6 * r()) * (.75 + .25 * Math.sin(t * 1.3 + i * 2.1));
    c.fillStyle = rg(x, y, rad * .2, rad, [[0, col], [.7, col], [1, 'rgba(0,0,0,0)']]); c.beginPath(); c.arc(x, y, rad, 0, 7); c.fill();
  }
  c.globalAlpha = 1;
}
function dust(seed, n, col, t, a = .5) {
  const r = rng(seed); c.fillStyle = col;
  for (let i = 0; i < n; i++) { const x = (r() * W + t * lerp(-15, 25, r())) % W, y = (r() * H - t * lerp(5, 30, r()) + H * 3) % H, s = lerp(1.5, 4, r()); c.globalAlpha = a * (.3 + .7 * Math.abs(Math.sin(t * .8 + i))); c.fillRect(x, y, s, s); }
  c.globalAlpha = 1;
}
function snow(seed, n, t, a = .8) {
  const r = rng(seed); c.fillStyle = '#fff';
  for (let i = 0; i < n; i++) { const sp = lerp(60, 200, r()), s = lerp(2, 7, r()); const x = (r() * W + Math.sin(t + i) * 30 + t * 20) % W; const y = (r() * H + t * sp) % H; c.globalAlpha = a * s / 7; c.beginPath(); c.arc(x, y, s, 0, 7); c.fill(); }
  c.globalAlpha = 1;
}

// ---------- люди (без лиц) ----------
function manBack(x, y, s, col, rim, opt = {}) { // в костюме, со спины; y — низ кадра
  const P = (o) => {
    c.save(); c.translate(x + o[0], y + o[1]); c.scale(s, s);
    const hd = opt.headDown || 0;
    c.beginPath();
    c.moveTo(-230, 40); c.lineTo(-215, -150);
    c.quadraticCurveTo(-205, -265, -110, -290); c.quadraticCurveTo(-55, -300, -42, -320);
    c.lineTo(-40, -360 + hd * 20); c.lineTo(40, -360 + hd * 20); c.lineTo(42, -320);
    c.quadraticCurveTo(55, -300, 110, -290); c.quadraticCurveTo(205, -265, 215, -150); c.lineTo(230, 40); c.closePath(); c.fill();
    c.beginPath(); c.ellipse(0, -425 + hd * 30, 70, 82, 0, 0, 7); c.fill();
    c.beginPath(); c.ellipse(-68, -420 + hd * 30, 12, 22, 0, 0, 7); c.ellipse(68, -420 + hd * 30, 12, 22, 0, 0, 7); c.fill();
    c.restore();
  };
  c.fillStyle = rim; P([6 * s, -4 * s]); c.fillStyle = col; P([0, 0]);
  if (opt.collar) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = opt.collar; c.beginPath(); c.moveTo(-42, -318); c.lineTo(0, -300); c.lineTo(42, -318); c.lineTo(40, -330); c.lineTo(-40, -330); c.fill(); c.restore(); }
}
function person(x, y, s, col, rim, o = {}) { // фигура в полный рост (лица нет); y — ступни
  const sw = o.sway || 0, hood = o.hood, dress = o.dress;
  const P = (dx, dy) => {
    c.save(); c.translate(x + dx, y + dy); c.scale(s, s); c.rotate(sw * .03);
    c.beginPath();
    if (dress) { c.moveTo(-26, -150); c.lineTo(-60, -10); c.lineTo(60, -10); c.lineTo(26, -150); }
    else { c.roundRect(-34, -150, 30, 150, 10); c.roundRect(4, -150, 30, 150, 10); }
    c.fill();
    if (dress) { c.beginPath(); c.roundRect(-30, -10, 14, 12, 4); c.roundRect(16, -10, 14, 12, 4); c.fill(); }
    c.beginPath(); c.moveTo(-58, -300); c.quadraticCurveTo(-62, -150, -42, -140); c.lineTo(42, -140); c.quadraticCurveTo(62, -150, 58, -300);
    c.quadraticCurveTo(50, -330, 18, -338); c.lineTo(-18, -338); c.quadraticCurveTo(-50, -330, -58, -300); c.fill();
    c.beginPath(); c.roundRect(-74, -320, 22, 150, 11); c.roundRect(52, -320, 22, 150, 11); c.fill();
    c.beginPath(); c.ellipse(0, -380, 38, 46, 0, 0, 7); c.fill();
    if (hood) { c.beginPath(); c.ellipse(0, -386, 50, 58, 0, 0, 7); c.fill(); }
    if (o.hair) { c.beginPath(); c.moveTo(-40, -390); c.quadraticCurveTo(-56, -300, -30, -290); c.lineTo(30, -290); c.quadraticCurveTo(56, -300, 40, -390); c.fill(); }
    if (o.phone) { c.beginPath(); c.roundRect(48, -420, 30, 54, 6); c.fill(); c.beginPath(); c.roundRect(52, -400, 22, 80, 11); c.fill(); }
    if (o.sign) { c.fillRect(-4, -560, 8, 240); }
    c.restore();
  };
  c.fillStyle = rim; P(5 * s, -3 * s); c.fillStyle = col; P(0, 0);
}
function girl(x, y, s, col, rim, o = {}) { // в капюшоне, с рюкзаком, лица не видно
  const st = o.step || 0;
  const P = (dx, dy, fill) => {
    c.save(); c.translate(x + dx, y + dy); c.scale(s, s); c.fillStyle = fill;
    c.beginPath(); c.roundRect(-30 + st * 6, -175, 24, 175, 10); c.roundRect(6 - st * 6, -175, 24, 175, 10); c.fill();          // ноги
    c.beginPath(); c.ellipse(-18 + st * 6, -4, 22, 9, 0, 0, 7); c.ellipse(18 - st * 6, -4, 22, 9, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(-48, -330); c.quadraticCurveTo(-66, -250, -58, -160); c.lineTo(58, -160); c.quadraticCurveTo(66, -250, 48, -330); // куртка
    c.quadraticCurveTo(30, -352, 0, -354); c.quadraticCurveTo(-30, -352, -48, -330); c.fill();
    c.beginPath(); c.moveTo(-50, -325); c.quadraticCurveTo(-80, -260, -66, -175); c.lineTo(-48, -178); c.quadraticCurveTo(-56, -250, -36, -310); c.fill(); // руки
    c.beginPath(); c.moveTo(50, -325); c.quadraticCurveTo(80, -260, 66, -175); c.lineTo(48, -178); c.quadraticCurveTo(56, -250, 36, -310); c.fill();
    c.beginPath(); c.moveTo(-44, -350); c.quadraticCurveTo(-52, -440, 0, -446); c.quadraticCurveTo(52, -440, 44, -350); c.quadraticCurveTo(0, -330, -44, -350); c.fill(); // капюшон
    c.beginPath(); c.moveTo(-28, -380); c.quadraticCurveTo(-40, -330, -30, -300); c.lineTo(-16, -305); c.quadraticCurveTo(-24, -340, -14, -380); c.fill(); // пряди
    c.beginPath(); c.moveTo(28, -380); c.quadraticCurveTo(40, -330, 30, -300); c.lineTo(16, -305); c.quadraticCurveTo(24, -340, 14, -380); c.fill();
    c.restore();
  };
  P(4 * s, -3 * s, rim); P(0, 0, col);
  c.save(); c.translate(x, y); c.scale(s, s); // тень в капюшоне — лица нет
  c.fillStyle = 'rgba(0,0,0,.55)'; c.beginPath(); c.ellipse(0, -386, 24, 30, 0, 0, 7); c.fill();
  c.strokeStyle = o.strap || 'rgba(0,0,0,.45)'; c.lineWidth = 7; c.beginPath(); c.moveTo(-30, -340); c.lineTo(-34, -230); c.moveTo(30, -340); c.lineTo(34, -230); c.stroke();
  c.restore();
}
function car(x, y, s, body, light, o = {}) { // спорткар сбоку, едет вправо; y — дорога
  c.save(); c.translate(x, y); c.scale(s, s);
  if (o.trail) { c.fillStyle = lg(-900, 0, 0, 0, [[0, 'rgba(255,40,40,0)'], [1, 'rgba(255,60,60,.7)']]); c.fillRect(-900, -70, 900, 10); c.fillStyle = lg(0, 0, 1400, 0, [[0, 'rgba(255,240,210,.8)'], [1, 'rgba(255,240,210,0)']]); }
  c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.ellipse(0, 4, 300, 18, 0, 0, 7); c.fill();
  c.fillStyle = body;
  c.beginPath(); c.moveTo(-290, -20); c.quadraticCurveTo(-300, -70, -260, -80); c.lineTo(-120, -92); c.quadraticCurveTo(-60, -150, 20, -150);
  c.quadraticCurveTo(100, -148, 170, -100); c.lineTo(270, -86); c.quadraticCurveTo(305, -70, 300, -20); c.closePath(); c.fill();
  c.fillStyle = 'rgba(255,255,255,.18)'; c.beginPath(); c.moveTo(-90, -96); c.quadraticCurveTo(-40, -138, 20, -140); c.quadraticCurveTo(90, -136, 140, -100); c.closePath(); c.fill();
  c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(-250, -76, 480, 3);
  for (const wx of [-185, 190]) { c.fillStyle = '#0a0a0c'; c.beginPath(); c.arc(wx, -18, 46, 0, 7); c.fill(); c.fillStyle = '#5a5e66'; c.beginPath(); c.arc(wx, -18, 24, 0, 7); c.fill(); }
  glow(292, -58, 120, light); c.fillStyle = '#fff'; c.fillRect(282, -64, 14, 8);
  glow(-292, -58, 50, 'rgba(255,30,40,.9)');
  c.restore();
}
function grainInit() { const g = document.createElement('canvas'); g.width = g.height = 256; const x = g.getContext('2d'), im = x.createImageData(256, 256); const r = rng(9); for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } x.putImageData(im, 0, 0); return g; }
const GRAIN = grainInit();

// ---------- окно пентхауса (s0, s9) ----------
function penthouse(t, lt, mode) {
  const day = mode === 'dawn';
  sky(day ? '#3a4360' : '#070a1c', day ? '#9a7f93' : '#1b1640', day ? '#f1b48c' : '#b4475a', 1250);
  if (!day) bokeh(3, 26, ['#fff6d0'], lt, 40, 700, 1, 3, .9);
  glow(560, 1240, 620, day ? 'rgba(255,190,140,.5)' : 'rgba(255,120,90,.35)');
  const par = lt * 6;
  c.save(); c.translate(-par * .3, 0); city(cityDef(11, 40, -200, 1400, 60, 200, 40, 90, .05), 1250, day ? '#7c6d84' : '#1e1a34', day ? null : 'rgba(255,214,140,1)', lt, { wa: .6 }); c.restore();
  haze(1230, 90, day ? 'rgba(255,200,170,.5)' : 'rgba(255,110,110,.25)');
  c.save(); c.translate(-par * .7, 0);
  city(cityDef(12, 9, 520, 1400, 300, 520, 110, 170, .5), 1265, day ? '#5b5170' : '#121025', day ? null : 'rgba(255,210,150,1)', lt, { glass: day ? ['#6f7fa0', '#c8b3bf', '#5a5372'] : ['#1a2348', '#3a4b86', '#141a36'], flick: 1 });
  c.restore();
  // пол и отражения
  c.fillStyle = lg(0, 1265, 0, H, [[0, day ? '#2c2a38' : '#0b0a14'], [1, '#040407']]); c.fillRect(-200, 1265, W + 400, H);
  c.save(); c.globalAlpha = .22; c.translate(0, 2530); c.scale(1, -1); c.translate(-par * .7, 0);
  city(cityDef(12, 9, 520, 1400, 300, 520, 110, 170, .5), 1265, day ? '#5b5170' : '#121025', day ? null : 'rgba(255,210,150,1)', lt, { glass: day ? ['#6f7fa0', '#c8b3bf', '#5a5372'] : ['#1a2348', '#3a4b86', '#141a36'], blink: false });
  c.restore();
  // рама окна
  c.fillStyle = '#05050a'; for (const x of [-30, 330, 720, 1080]) c.fillRect(x - 14, -300, 28, 1600); c.fillRect(-200, 1250, W + 400, 22);
  c.fillStyle = 'rgba(255,255,255,.05)'; c.beginPath(); c.moveTo(340, 0); c.lineTo(520, 0); c.lineTo(330, 1250); c.lineTo(200, 1250); c.fill();
}

// ---------- сцены ----------
const S = {};
S.s0 = (lt, K, t) => {
  c.save(); cam(1 + lt * .02 + eo(sg(lt, K(8), K(8) + .4)) * .06, 0, 0);
  penthouse(t, lt, 'night');
  manBack(330, 1990, 1.25, '#06060b', 'rgba(255,150,120,.55)', { collar: '#d8d2d8' });
  c.restore();
  const k = sg(lt, K(2), K(4)); if (lt > K(2) - .1) bigNum(String(Math.round(29 * eo(k))), 560, 780, 330, sg(lt, K(2) - .1, K(2) + .15));
  if (lt > K(8)) glow(540, 1200, 900, 'rgba(255,200,140,.25)', 1 - sg(lt, K(8) + .2, K(8) + 1.2));
};
S.s1 = (lt, K, t) => {
  c.save(); cam(1.05 - lt * .015, 0, -lt * 20);
  sky('#1b2440', '#d1785a', '#ffd29a', 1500);
  glow(860, 900, 700, 'rgba(255,200,120,.45)');
  const vp = [540, -1600];
  const tower = (bx0, bx1, cols, g) => {
    c.fillStyle = g; c.beginPath(); c.moveTo(bx0, H); c.lineTo(lerp(bx0, vp[0], .55), lerp(H, vp[1], .55)); c.lineTo(lerp(bx1, vp[0], .55), lerp(H, vp[1], .55)); c.lineTo(bx1, H); c.fill();
    c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 2;
    for (let i = 1; i < cols; i++) { const bx = lerp(bx0, bx1, i / cols); c.beginPath(); c.moveTo(bx, H); c.lineTo(lerp(bx, vp[0], .55), lerp(H, vp[1], .55)); c.stroke(); }
    for (let j = 0; j < 40; j++) { const k = 1 - Math.pow(1 - j / 40, 1.8) * 1; const f = k * .55; c.beginPath(); c.moveTo(lerp(bx0, vp[0], f), lerp(H, vp[1], f)); c.lineTo(lerp(bx1, vp[0], f), lerp(H, vp[1], f)); c.stroke(); }
  };
  tower(-260, 420, 7, lg(-260, 0, 420, 0, [[0, '#0e1630'], [.7, '#33456e'], [1, '#e09a6a']]));
  tower(640, 1340, 7, lg(640, 0, 1340, 0, [[0, '#f2b27c'], [.25, '#5b6a92'], [1, '#121a34']]));
  c.fillStyle = 'rgba(255,230,190,.25)'; c.beginPath(); c.moveTo(420, H); c.lineTo(lerp(420, 540, .55), lerp(H, -1600, .55)); c.lineTo(lerp(450, 540, .55), lerp(H, -1600, .55)); c.lineTo(470, H); c.fill();
  // флаги на «российско-французского»
  const fk = eo(sg(lt, K(4) - .1, K(4) + .5));
  if (fk > 0) { flag(150, 1380, ['#fff', '#1c4fd1', '#d52b1e'], 'h', lt, fk); flag(790, 1380, ['#1c4fd1', '#fff', '#d52b1e'], 'v', lt + 1, fk); }
  c.restore();
  // вывеска банка
  const bk = eb(sg(lt, K(3) - .2, K(3) + .25));
  c.save(); c.translate(540, 1080); c.scale(bk, bk); c.globalAlpha = cl(bk);
  rr(-250, -70, 500, 140, 18); c.fillStyle = 'rgba(8,10,20,.82)'; c.fill(); c.strokeStyle = ORANGE; c.lineWidth = 4; c.stroke();
  txt('БАНК', 0, 32, '700 96px Osw', GOLD1); c.restore();
};
function flag(x, y, cols, dir, t, k) {
  c.fillStyle = '#2a2a30'; c.fillRect(x - 5, y - 560 * k, 10, 560 * k + 300);
  const fw = 260, fh = 170, x0 = x + 5, y0 = y - 560 * k;
  for (let i = 0; i < 40; i++) {
    const u = i / 40, dy = Math.sin(t * 5 - u * 6) * 14 * u, sh = .75 + .25 * Math.sin(t * 5 - u * 6 + 1);
    for (let j = 0; j < 3; j++) {
      c.fillStyle = cols[j]; c.globalAlpha = k;
      if (dir === 'h') c.fillRect(x0 + u * fw, y0 + dy + j * fh / 3, fw / 40 + 1, fh / 3 + 1);
      else if (Math.floor(u * 3) === j) c.fillRect(x0 + u * fw, y0 + dy, fw / 40 + 1, fh);
    }
    c.fillStyle = `rgba(0,0,0,${(1 - sh) * .9})`; c.fillRect(x0 + u * fw, y0 + dy, fw / 40 + 1, fh);
  }
  c.globalAlpha = 1;
}
S.s2 = (lt, K, t) => {
  const cut = K(2);
  if (lt < cut) { // машина
    c.save(); cam(1.04, 0, 0, -.02);
    sky('#04050c', '#0d1430', '#1c1f3a', 1000);
    bokeh(21, 40, ['#ffcf7a', '#ff6b4a', '#7ab8ff'], lt, 560, 960, 14, 46, .55);
    c.fillStyle = '#0c0c12'; c.fillRect(-200, 1000, W + 400, H);
    for (let i = 0; i < 9; i++) { const x = ((i * 260 - lt * 2200) % 2340 + 2340) % 2340 - 400; c.fillStyle = 'rgba(255,255,255,.55)'; c.fillRect(x, 1250, 140, 10); }
    c.fillStyle = 'rgba(255,255,255,.08)'; for (let i = 0; i < 14; i++) { const r = rng(i + 40); const y = 600 + r() * 700, x = ((r() * 3000 - lt * 4000 * (.5 + r())) % 3000 + 3000) % 3000 - 1000; c.fillRect(x, y, 380 + r() * 400, 3); }
    const cx = lerp(-300, 560, eo(sg(lt, 0, .9)));
    car(cx, 1180, 1.35, lg(0, -150, 0, 0, [[0, '#2a2f3c'], [.6, '#0d0f16'], [1, '#050507']]), 'rgba(255,240,210,.9)', { trail: 1 });
    c.restore();
  } else { // пентхаус на крыше
    const l2 = lt - cut;
    c.save(); cam(1.12 - l2 * .05, 0, 260 - eo(sg(l2, 0, 1.6)) * 380);
    sky('#060818', '#141a3c', '#3a2a50', 1600);
    bokeh(5, 30, ['#fff6d0'], lt, 0, 600, 1, 3, .9);
    city(cityDef(31, 40, -300, 1400, 80, 260, 40, 100, .1), 1700, '#100f22', 'rgba(255,214,140,1)', lt, { wa: .5 });
    haze(1650, 100, 'rgba(120,100,200,.3)');
    c.fillStyle = lg(300, 0, 780, 0, [[0, '#0b0c18'], [.5, '#1c2140'], [1, '#090a14']]); c.fillRect(300, 1060, 480, 1000);
    for (let j = 0; j < 30; j++) for (let i = 0; i < 9; i++) if ((i * 7 + j * 3) % 5 === 0) { c.fillStyle = 'rgba(255,210,150,.5)'; c.fillRect(318 + i * 52, 1100 + j * 34, 22, 12); }
    // стеклянный куб пентхауса
    c.fillStyle = lg(0, 880, 0, 1060, [[0, '#ffd59a'], [1, '#ff9e5a']]); c.fillRect(330, 880, 420, 180);
    c.fillStyle = '#0a0a12'; for (let i = 0; i <= 6; i++) c.fillRect(330 + i * 70 - 3, 880, 6, 180); c.fillRect(310, 862, 460, 22); c.fillRect(310, 1054, 460, 12);
    glow(540, 970, 420, 'rgba(255,190,120,.55)');
    manBack(520, 1052, .32, '#140c08', 'rgba(255,220,170,.8)');
    c.restore();
  }
  return lt < cut ? 0 : 1;
};
S.s3 = (lt, K, t) => {
  const z = 1 + eio(sg(lt, 0, 3.4)) * .35;
  c.save(); cam(z, -eio(sg(lt, 0, 3.4)) * 120, -eio(sg(lt, 0, 3.4)) * 40);
  c.fillStyle = lg(0, 0, 0, H, [[0, '#0b0710'], [1, '#160a14']]); c.fillRect(-200, -200, W + 400, H + 400);
  c.strokeStyle = 'rgba(255,255,255,.04)'; c.lineWidth = 3; for (let y = 0; y < 1500; y += 46) { c.beginPath(); c.moveTo(-200, y); c.lineTo(W + 200, y); c.stroke(); for (let x = (y / 46 % 2) * 60; x < W + 200; x += 120) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 46); c.stroke(); } }
  // неон
  const fl = (Math.sin(lt * 37) > -.85 || lt > 1) ? 1 : .3;
  glow(720, 640, 420, 'rgba(255,40,160,.45)', fl);
  c.save(); c.shadowColor = '#ff3cb4'; c.shadowBlur = 40 * fl; txt('КЛУБ', 720, 700, '700 190px Osw', fl > .5 ? '#ffd0f0' : '#7a3a66'); c.restore();
  // дверь
  const dk = eo(sg(lt, K(5) + .2, K(5) + 1.2));
  c.fillStyle = '#050307'; c.fillRect(600, 760, 260, 640);
  c.fillStyle = lg(0, 760, 0, 1400, [[0, '#ffd9a0'], [1, '#ff9a50']]); c.globalAlpha = dk; c.fillRect(600 + 130 * (1 - dk), 760, 260 * dk, 640); c.globalAlpha = 1;
  glow(730, 1100, 700, 'rgba(255,190,120,.55)', dk);
  c.fillStyle = lg(0, 1400, 0, H, [[0, '#1a0e16'], [1, '#050306']]); c.fillRect(-200, 1400, W + 400, 800);
  glow(730, 1420, 500, 'rgba(255,190,120,.35)', dk);
  // очередь
  for (let i = 0; i < 6; i++) person(-40 + i * 80, 1560 - i * 12, .95 - i * .06, '#0d0810', 'rgba(255,60,170,.45)', { sway: Math.sin(lt * 2 + i) });
  // столбики и канат
  const post = x => { c.fillStyle = lg(x - 14, 0, x + 14, 0, [[0, '#7a5a1e'], [.5, '#ffe39a'], [1, '#7a5a1e']]); c.fillRect(x - 10, 1330, 20, 230); c.beginPath(); c.arc(x, 1325, 20, 0, 7); c.fill(); };
  const ropeK = sg(lt, K(5), K(5) + .6);
  c.strokeStyle = '#a3122a'; c.lineWidth = 16; c.lineCap = 'round';
  c.beginPath(); c.moveTo(500, 1345);
  if (ropeK <= 0) c.quadraticCurveTo(590, 1440, 690, 1345);
  else { const a = eb(ropeK); c.quadraticCurveTo(lerp(590, 520, a), lerp(1440, 1480, a), lerp(690, 515, a), lerp(1345, 1540, a)); }
  c.stroke();
  post(500); post(690);
  // охранник
  const bx = 900, arm = eo(sg(lt, K(5) - .1, K(5) + .4));
  person(bx, 1580, 1.55, '#060407', 'rgba(255,190,120,.5)', {});
  c.save(); c.translate(bx - 60 * 1.55, 1580 - 320 * 1.55); c.rotate(-arm * 1.2); c.fillStyle = '#060407'; rr(-17, 0, 34, 230, 17); c.fill(); c.restore();
  c.restore();
};
S.s4 = (lt, K, t) => {
  c.save(); cam(1.02 + lt * .01);
  c.fillStyle = '#07080a'; c.fillRect(-100, -100, W + 200, H + 200);
  glow(540, 760, 900, 'rgba(255,200,110,.22)');
  // падающие купюры в глубине
  const r = rng(77);
  for (let i = 0; i < 46; i++) {
    const d = lerp(.35, 1.3, r()), x = r() * W, ph = r(), sp = lerp(220, 520, r()) * d;
    const y = ((ph * 2400 + lt * sp) % 2400) - 300, rot = Math.sin(lt * 2 + i) * .8 + i;
    c.save(); c.translate(x + Math.sin(lt + i) * 40, y); c.rotate(rot); c.scale(d, d * (.4 + .6 * Math.abs(Math.cos(lt * 3 + i))));
    c.fillStyle = d > .9 ? '#d9c79a' : '#8f8466'; c.globalAlpha = .35 + .5 * d; rr(-80, -38, 160, 76, 6); c.fill();
    c.strokeStyle = 'rgba(80,60,20,.6)'; c.lineWidth = 3; rr(-70, -28, 140, 56, 4); c.stroke(); c.restore();
  }
  c.globalAlpha = 1;
  // чек
  const rk = eo(sg(lt, .1, 1.4));
  c.save(); c.translate(540, 260); c.fillStyle = '#f3efe6'; c.fillRect(-190, 0, 380, 760 * rk);
  for (let i = 0; i < 9 && 70 + i * 70 < 760 * rk; i++) { c.fillStyle = '#c9c3b6'; c.fillRect(-150, 70 + i * 70, 180 - (i * 37 % 90), 14); c.fillRect(70, 70 + i * 70, 80, 14); }
  c.restore();
  // толпа с телефонами
  const ck = sg(lt, K(7) - .2, K(7) + .4);
  if (ck > 0) {
    for (let i = 0; i < 9; i++) { const x = -60 + i * 150, y = 2050 - eo(cl(ck * 1.4 - i * .05)) * 180; person(x, y, 1.6, '#030304', 'rgba(255,255,255,.25)', { phone: 1 }); }
    const r2 = rng(5); for (let i = 0; i < 12; i++) { const x = r2() * W, y = 1200 + r2() * 500, tt = (lt * 3 + r2() * 7) % 3; if (tt < .12 && lt > K(7)) glow(x, y, 160, 'rgba(255,255,255,.95)'); }
  }
  c.restore();
  // ИТОГО
  if (rk > .5) { const v = Math.round(1240000 * eo(sg(lt, .4, K(4) + .6)) / 1000) * 1000; numPlate('ИТОГО ₽ ' + v.toLocaleString('ru-RU'), 540, 1100, 1); }
};
S.s5 = (lt, K, t) => {
  const off = sg(lt, K(8) - .1, K(8) + .5);
  c.save(); cam(1.03 + Math.sin(lt * 8.67) * .006 * (1 - off));
  c.fillStyle = lg(0, 0, 0, H, [[0, '#12051e'], [1, '#2a0a30']]); c.fillRect(-100, -100, W + 200, H + 200);
  const flash = lt > K(6) && lt < K(6) + .25 ? 1 : 0;
  for (let i = 0; i < 6; i++) { // лучи
    const a = Math.sin(lt * .9 + i * 1.3) * .5 + (i - 2.5) * .12, x0 = 160 + i * 150;
    c.save(); c.translate(x0, -60); c.rotate(a); c.globalAlpha = (.18 + .25 * flash) * (1 - off);
    c.fillStyle = lg(0, 0, 0, 1700, [[0, i % 2 ? '#ff4fd8' : '#6a7bff'], [1, 'rgba(0,0,0,0)']]); c.beginPath(); c.moveTo(-14, 0); c.lineTo(14, 0); c.lineTo(160, 1700); c.lineTo(-160, 1700); c.fill(); c.restore();
  }
  c.globalAlpha = 1;
  bokeh(55, 30, ['#ff4fd8', '#8a7bff', '#ffd27a'], lt, 300, 1300, 10, 40, .5 * (1 - off));
  for (let row = 0; row < 3; row++) for (let i = 0; i < 9; i++) {
    const r = rng(row * 30 + i), x = -60 + i * 140 + r() * 60, s = .9 + row * .3, y = 1380 + row * 160 + Math.abs(Math.sin(lt * 4.3 + i + row)) * -30;
    person(x, y, s, row === 2 ? '#05020a' : '#12081c', 'rgba(255,80,220,.55)', { sway: Math.sin(lt * 4.3 + i), dress: r() < .4, hair: r() < .5 });
  }
  const mk = eo(sg(lt, K(7) - .1, K(7) + .4));
  if (mk > 0 && off < 1) { c.globalAlpha = 1 - off; person(lerp(-200, 250, mk), 2050, 2.6, '#040208', 'rgba(255,170,240,.8)', { dress: 1, hair: 1 }); person(lerp(1300, 860, mk), 2070, 2.7, '#040208', 'rgba(150,170,255,.8)', { dress: 1, hair: 1 }); c.globalAlpha = 1; }
  if (flash) { c.fillStyle = 'rgba(255,255,255,.18)'; c.fillRect(0, 0, W, H); }
  if (off > 0) { // утро: пусто, один бокал
    c.globalAlpha = off; c.fillStyle = lg(0, 0, 0, H, [[0, '#0c1424'], [1, '#1e2c44']]); c.fillRect(-100, -100, W + 200, H + 200);
    glow(540, 900, 700, 'rgba(150,190,255,.25)');
    c.fillStyle = '#0b111c'; c.fillRect(-100, 1180, W + 200, 900);
    c.strokeStyle = 'rgba(200,225,255,.8)'; c.lineWidth = 5; c.beginPath(); c.moveTo(470, 900); c.lineTo(490, 1150); c.lineTo(590, 1150); c.lineTo(610, 900); c.stroke();
    c.fillStyle = 'rgba(200,225,255,.12)'; c.fillRect(480, 1080, 120, 70);
    c.globalAlpha = 1;
  }
  c.restore();
};
S.s6 = (lt, K, t) => {
  c.save(); cam(1 + lt * .03);
  sky('#9aa6b4', '#c9ccd0', '#e9e4dc', 1300);
  glow(540, 700, 800, 'rgba(255,255,240,.55)');
  city(cityDef(61, 30, -200, 1400, 200, 520, 120, 200, 0), 1300, '#a7adb7', null, lt, { blink: false });
  haze(1250, 200, 'rgba(235,235,232,.8)');
  city(cityDef(62, 12, -300, 1500, 500, 900, 180, 260, 0), 1320, '#7d8591', null, lt, { blink: false });
  c.fillStyle = lg(0, 1300, 0, H, [[0, '#8e939b'], [1, '#5e636b']]); c.fillRect(-200, 1300, W + 400, 800);
  c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 3; for (let i = -6; i < 7; i++) { c.beginPath(); c.moveTo(540 + i * 30, 1300); c.lineTo(540 + i * 420, H); c.stroke(); }
  const k = sg(lt, 0, 1.8), s = lerp(.55, 1.2, eio(k)), bob = Math.abs(Math.sin(lt * 5)) * 8;
  girl(540, lerp(1460, 1760, eio(k)) - bob, s, '#2b2f36', 'rgba(255,255,250,.9)', { step: Math.sin(lt * 5) });
  snow(64, 60, lt, .5);
  c.restore();
  const lk = sg(lt, K(3) - .05, K(3) + .7); if (lk > 0 && lk < 1) { c.fillStyle = `rgba(255,250,240,${.55 * (1 - lk)})`; c.fillRect(0, 0, W, H); }
};
S.s7 = (lt, K, t) => {
  const cut = K(9); // «плевать»
  if (lt < cut) {
    c.save(); cam(1.04 + lt * .01, 0, 0);
    sky('#8d98a6', '#bfc3c8', '#d7d3cc', H);
    glow(760, 600, 700, 'rgba(255,255,245,.6)');
    city(cityDef(71, 10, -300, 1500, 700, 1100, 200, 280, 0), 1500, 'rgba(120,128,140,.6)', null, lt, { blink: false });
    c.fillStyle = lg(0, 1500, 0, H, [[0, '#8e939b'], [1, '#5e636b']]); c.fillRect(-200, 1500, W + 400, 600);
    c.fillStyle = 'rgba(255,255,255,.55)'; for (let i = 0; i < 7; i++) c.fillRect(-60 + i * 170, 1820, 110, 40); // зебра
    for (let i = 0; i < 5; i++) person(80 + i * 220, 1640, .7, 'rgba(70,76,86,.8)', 'rgba(255,255,255,.3)', { sway: Math.sin(lt + i) });
    girl(540, 2010, 2.35, '#2b2f36', 'rgba(255,255,250,.95)', {});
    snow(73, 50, lt, .45);
    c.restore();
    if (lt > K(1) - .1) bigNum('19', 540, 560, 280, sg(lt, K(1) - .1, K(1) + .15));
    const pk = eb(sg(lt, K(3) - .1, K(3) + .3)); if (pk > 0) tag('СТУДЕНТКА', 540, 720, pk);
    const ck = sg(lt, K(4), K(6)); if (ck > 0) { tag('РАБОТА ЗА КОПЕЙКИ', 540, 820, eb(cl(ck * 3))); }
  } else {
    const l2 = lt - cut;
    c.save(); cam(1.02);
    sky('#7e8a98', '#b7bcc2', '#cfcac2', 1350);
    city(cityDef(72, 30, -200, 1400, 200, 600, 120, 200, 0), 1350, '#9298a2', null, lt, { blink: false });
    c.fillStyle = '#6a6e75'; c.fillRect(-200, 1350, W + 400, 700);
    girl(lerp(560, 470, l2 / 3), 1640, 1.25, '#2b2f36', 'rgba(255,255,250,.9)', { step: Math.sin(l2 * 5) }); // уходит, не оборачивается
    // твоя машина проносится на переднем плане
    const ck = sg(l2, .15, 1.2);
    c.save(); c.globalAlpha = .95; for (let g = 0; g < 4; g++) { c.globalAlpha = .25; car(lerp(1900, -900, ck) + g * 40, 1980, 3.2, '#0b0c10', 'rgba(255,240,210,.8)'); } c.restore();
    snow(74, 50, lt, .5);
    c.restore();
  }
};
S.s8 = (lt, K, t) => {
  c.save(); cam(1.08, 80 - lt * 40, 0);
  sky('#5f6873', '#9aa0a7', '#b9b6b0', 1250);
  city(cityDef(81, 20, -300, 1500, 300, 700, 140, 220, 0), 1250, '#727a84', null, lt, { blink: false });
  c.fillStyle = '#4f535a'; c.fillRect(-300, 1250, W + 600, 900);
  // красный фаер — дым
  const r = rng(83); for (let i = 0; i < 26; i++) { const a = (lt * .5 + i / 26) % 1; c.globalAlpha = .35 * (1 - a); c.fillStyle = '#e04a3a'; c.beginPath(); c.arc(140 + Math.sin(i + lt) * 60 + a * 220, 1340 - a * 900, 60 + a * 200, 0, 7); c.fill(); }
  c.globalAlpha = 1; glow(150, 1360, 220, 'rgba(255,80,60,.9)');
  // растяжка
  const bk = eo(sg(lt, K(2) - .2, K(3)));
  c.save(); c.translate(540, 700); c.rotate(-.03); c.fillStyle = '#efe9dc'; c.fillRect(-470 * bk, -70, 940 * bk, 140);
  if (bk > .9) txt('СВОБОДНЫЕ РАДИКАЛЫ', 0, 28, '700 74px Osw', '#b3201a'); c.restore();
  for (let i = 0; i < 10; i++) { const rr2 = rng(i + 90); const x = -150 + i * 150, s = 1.1 + rr2() * .4, up = Math.sin(lt * 3 + i) * 10; const py = 1900 + rr2() * 80; person(x, py, s, '#1c1e23', 'rgba(255,255,255,.5)', { hood: rr2() < .5, sign: 1 });
    c.save(); c.translate(x, py - 560 * s + up); c.fillStyle = '#e8e4da'; rr(-90 * s, -110 * s, 180 * s, 110 * s, 6); c.fill(); c.strokeStyle = '#b3201a'; c.lineWidth = 8; for (let l = 0; l < 2; l++) { c.beginPath(); c.moveTo(-60 * s, (-80 + l * 40) * s); c.lineTo((30 - l * 30) * s, (-82 + l * 40) * s); c.stroke(); } c.restore(); }
  c.restore();
};
S.s9 = (lt, K, t) => {
  c.save(); cam(1.06 + lt * .02, 0, 0);
  penthouse(t, lt, 'dawn');
  manBack(560, 2000, 1.2, '#0c0b12', 'rgba(255,200,170,.6)', { headDown: eo(sg(lt, K(8), K(10))), collar: '#cfc9cf' });
  c.restore();
  const qk = eb(sg(lt, K(7) - .1, K(7) + .35));
  if (qk > 0) { c.save(); c.translate(540, 760); c.scale(qk, qk); c.globalAlpha = cl(qk); bigText('?', 0, 0, 480); c.restore(); }
};
S.s10 = (lt, K, t) => {
  c.save(); cam(1 + lt * .015);
  c.fillStyle = '#070707'; c.fillRect(-100, -100, W + 200, H + 200);
  glow(540, 820, 760, 'rgba(255,190,90,.22)');
  dust(101, 60, '#ffd9a0', lt, .4);
  const gk = sg(lt, K(12) - .1, K(13) + .4); // «не нужно» — гаснут
  const items = [icCar, icWatch, icBottle, icCard, icKey, icPhone];
  for (let i = 0; i < 6; i++) {
    const a = i / 6 * Math.PI * 2 + lt * .25, R = 380;
    const x = 540 + Math.cos(a) * R, y = 1060 + Math.sin(a) * R * .5;
    const fall = eo(cl(gk * 1.5 - i * .08));
    c.save(); c.translate(x, y + fall * 700); c.rotate(fall * (i % 2 ? 1 : -1)); c.globalAlpha = 1 - fall * .8;
    items[i](lerp(1, 0, cl(gk * 2)));
    c.restore();
  }
  c.restore();
  const yk = sg(lt, K(2) - .1, K(3) + .2);
  if (lt > K(1) - .2) { bigNum(String(Math.round(10 * eo(yk))), 540, 640, 330, sg(lt, K(1) - .2, K(1) + .1)); if (yk > .6) tag('ЛЕТ', 540, 840, eb(sg(yk, .6, 1))); }
};
function icon(col, f) { c.fillStyle = col; c.strokeStyle = col; c.lineWidth = 8; f(); }
const goldA = k => k > .5 ? lg(-60, -60, 60, 60, [[0, GOLD1], [1, GOLD2]]) : '#555';
function icCar(k) { icon(goldA(k), () => { c.scale(.38, .38); car(0, 60, 1, goldA(k), 'rgba(0,0,0,0)'); }); }
function icWatch(k) { icon(goldA(k), () => { c.beginPath(); c.arc(0, 0, 60, 0, 7); c.stroke(); c.fillRect(-25, -110, 50, 50); c.fillRect(-25, 60, 50, 50); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -40); c.moveTo(0, 0); c.lineTo(30, 10); c.stroke(); }); }
function icBottle(k) { icon(goldA(k), () => { rr(-35, -40, 70, 140, 16); c.fill(); c.fillRect(-14, -110, 28, 75); }); }
function icCard(k) { icon(goldA(k), () => { rr(-85, -55, 170, 110, 14); c.fill(); c.fillStyle = '#070707'; c.fillRect(-85, -25, 170, 22); }); }
function icKey(k) { icon(goldA(k), () => { c.beginPath(); c.arc(-40, 0, 38, 0, 7); c.stroke(); c.fillRect(-2, -6, 100, 14); c.fillRect(70, -6, 12, 40); }); }
function icPhone(k) { icon(goldA(k), () => { rr(-40, -75, 80, 150, 14); c.fill(); c.fillStyle = '#070707'; rr(-30, -60, 60, 110, 6); c.fill(); }); }
function panelki(t, wa) {
  for (const [x, w, h, sh] of [[-120, 360, 900, '#1a2030'], [300, 420, 1000, '#151a28'], [760, 420, 880, '#1a2030']]) {
    c.fillStyle = sh; c.fillRect(x, 1350 - h, w, h);
    const r = rng(x + 999);
    for (let j = 0; j < 18; j++) for (let i = 0; i < 8; i++) { const on = r() < .28; c.fillStyle = on ? `rgba(255,${190 + r() * 40},120,${wa})` : 'rgba(0,0,0,.25)'; c.fillRect(x + 20 + i * (w - 40) / 8, 1350 - h + 30 + j * (h - 60) / 18, (w - 40) / 8 - 14, (h - 60) / 18 - 20); }
  }
}
S.s11 = (lt, K, t) => {
  const pk = eio(sg(lt, K(13) - .2, K(15) + .3));
  c.save(); cam(1 + pk * .45, pk * 280, -pk * 160);
  sky('#05070d', '#121828', '#26283a', 1350);
  glow(540, 1340, 800, 'rgba(255,150,90,.18)');
  panelki(lt, .85);
  c.fillStyle = '#0c0e14'; c.fillRect(-200, 1350, W + 400, 800);
  c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(-200, 1350, W + 400, 8);
  // остановка
  c.fillStyle = 'rgba(120,170,200,.18)'; c.fillRect(-20, 1180, 520, 360); c.fillStyle = '#1b2230'; c.fillRect(-30, 1160, 540, 30); c.fillRect(-30, 1160, 14, 420); c.fillRect(480, 1160, 14, 420);
  glow(240, 1200, 300, 'rgba(200,230,255,.35)');
  person(250, 1620, 1.05, '#05060a', 'rgba(200,230,255,.6)', { hood: 1 });
  // машина проносится — следы фар
  const ck = sg(lt, K(6) - .3, K(9) + .3);
  if (ck > 0 && ck < 1) { const x = lerp(-700, 1800, ck); c.fillStyle = lg(x - 800, 0, x, 0, [[0, 'rgba(255,50,50,0)'], [1, 'rgba(255,60,60,.85)']]); c.fillRect(x - 800, 1700, 800, 12); car(x, 1780, 1.1, '#0a0b10', 'rgba(255,240,210,.95)'); glow(x + 300, 1720, 300, 'rgba(255,240,210,.5)'); }
  snow(111, 90, lt, .55);
  c.restore();
};
S.s12 = (lt, K, t) => {
  const fk = sg(lt, K(15), K(15) + .8); // «почувствовать»
  // верх — ты у окна
  c.save(); c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 760); c.lineTo(0, 1160); c.clip();
  c.save(); cam(.9 + lt * .01, 0, -420); penthouse(t, lt, 'night'); manBack(600, 1960, 1.05, '#06060b', 'rgba(255,150,120,.55)'); c.restore();
  if (fk > 0) { c.globalCompositeOperation = 'saturation'; c.fillStyle = `rgba(128,128,128,${fk})`; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'source-over'; }
  c.restore();
  // низ — он на остановке
  c.save(); c.beginPath(); c.moveTo(0, 1160); c.lineTo(W, 760); c.lineTo(W, H); c.lineTo(0, H); c.clip();
  c.save(); cam(1, 0, 340); sky('#05070d', '#121828', '#26283a', 1350); panelki(lt, .85); c.fillStyle = '#0c0e14'; c.fillRect(-200, 1350, W + 400, 800);
  person(300, 1620, 1.05, '#05060a', 'rgba(200,230,255,.6)', { hood: 1 }); snow(121, 60, lt, .5); c.restore();
  c.restore();
  c.strokeStyle = GOLD2; c.lineWidth = 8; c.beginPath(); c.moveTo(-10, 1164); c.lineTo(W + 10, 756); c.stroke();
  // пульс
  if (lt > K(9)) {
    const a = sg(lt, K(9), K(9) + .5);
    c.save(); c.globalAlpha = a; c.strokeStyle = '#7dff9a'; c.lineWidth = 6; c.shadowColor = '#3dff6a'; c.shadowBlur = 20;
    c.beginPath(); const beat = fk > .6 ? 1 : 0; const bx = 540 + 300 * (fk > .6 ? 1 - sg(lt, K(15) + .6, K(15) + 2.1) : 0);
    for (let x = 60; x <= 1020; x += 6) { let y = 960; if (beat && Math.abs(x - bx) < 60) { const u = (x - bx) / 60; y += u < 0 ? u * 40 : -Math.sin(u * Math.PI) * 220; } c.lineTo(x, y); }
    c.stroke(); c.restore();
  }
};
S.s13 = (lt, K, t) => {
  c.save(); cam(1.05 + lt * .02, 0, 0);
  c.fillStyle = '#040406'; c.fillRect(-100, -100, W + 200, H + 200);
  bokeh(131, 20, ['#ffb070', '#5a7bff'], lt, 0, 900, 30, 90, .35);
  const hk = eo(sg(lt, 0, .8));
  c.translate(0, (1 - hk) * 500);
  glow(540, 1000, 700, 'rgba(160,200,255,.35)');
  // рука
  c.fillStyle = lg(260, 0, 820, 0, [[0, '#2c1f1a'], [.45, '#8c6a58'], [1, '#3a2a24']]);
  c.beginPath(); c.moveTo(330, 2000); c.quadraticCurveTo(300, 1500, 330, 1350); c.lineTo(760, 1330); c.quadraticCurveTo(820, 1600, 760, 2000); c.fill();
  for (let i = 0; i < 4; i++) { rr(230, 760 + i * 135, 120, 110, 55); c.fill(); } // пальцы слева по краю
  // телефон
  c.save(); c.translate(540, 1000); c.rotate(-.04);
  rr(-260, -520, 520, 1040, 60); c.fillStyle = '#0d0e12'; c.fill(); c.strokeStyle = '#3a3c44'; c.lineWidth = 6; c.stroke();
  rr(-236, -496, 472, 992, 44); c.fillStyle = lg(0, -500, 0, 500, [[0, '#141a28'], [1, '#0a0c14']]); c.fill();
  txt('НЕДАВНИЕ', -200, -400, '500 34px Mono', '#7c8597', 'left');
  const sel = lt > K(10) - .1 ? 1 : lt > K(7) - .1 ? 0 : -1;
  const row = (i, name, sub, col) => {
    const y = -300 + i * 200, on = sel === i;
    if (on) { rr(-220, y - 20, 440, 170, 26); c.fillStyle = 'rgba(255,159,28,.18)'; c.fill(); c.strokeStyle = ORANGE; c.lineWidth = 4; c.stroke(); }
    c.fillStyle = col; c.beginPath(); c.arc(-140, y + 65, 52, 0, 7); c.fill(); txt(name[0], -140, y + 88, '700 60px Osw', '#fff');
    txt(name, -60, y + 60, '700 56px Osw', '#fff', 'left'); txt(sub, -60, y + 108, '500 28px Mono', '#8a93a6', 'left');
    c.fillStyle = '#2fd15e'; c.beginPath(); c.arc(160, y + 65, 38, 0, 7); c.fill(); txt('✆', 160, y + 82, '700 44px Man', '#fff');
  };
  if (lt > K(4) - .1) row(0, 'ЮЛЯ', 'мобильный', '#c0417a');
  if (lt > K(5) - .1) row(1, 'НАЧАЛЬНИК', 'банк · рабочий', '#3d5fa8');
  c.restore();
  // палец
  const tx = sel === 1 ? 700 : 690, ty = sel === 1 ? 1000 : sel === 0 ? 800 : 1300;
  c.fillStyle = lg(0, 1000, 0, 1600, [[0, '#9b7562'], [1, '#3a2a24']]);
  c.save(); c.translate(lerp(840, tx + 40, eo(sg(lt, K(4), K(4) + .6))), ty + 70); c.rotate(-.75); rr(-44, 0, 88, 360, 44); c.fill();
  c.fillStyle = 'rgba(255,220,200,.35)'; rr(-30, 8, 60, 70, 30); c.fill(); c.restore();
  c.restore();
};
S.s14 = (lt, K, t) => {
  const tk = sg(lt, K(7) - .2, K(7) + .3); // «Духless»
  c.save(); cam(1 + lt * .03);
  c.fillStyle = '#030304'; c.fillRect(-100, -100, W + 200, H + 200);
  glow(760, 700, 800, 'rgba(255,170,90,.35)');
  // голова в профиль контровым светом — лица не видно
  c.save(); c.translate(560, 1150); c.scale(2.2, 2.2); c.globalAlpha = 1 - tk * .7;
  c.fillStyle = 'rgba(255,200,140,.9)'; prof(6, -2); c.fillStyle = '#030304'; prof(0, 0);
  c.restore();
  c.restore();
  const nk = sg(lt, K(2) - .15, K(3) + .4);
  if (nk > 0 && tk < 1) { c.save(); c.globalAlpha = 1 - tk; const n = 'МАКС АНДРЕЕВ', shown = n.slice(0, Math.ceil(n.length * eo(nk))); bigText(shown, 540, 560, 150); tag('ДАНИЛА КОЗЛОВСКИЙ', 540, 680, cl(nk * 2 - 1)); c.restore(); }
  if (tk > 0) {
    c.save(); c.globalAlpha = tk; const s = lerp(1.25, 1, eo(tk)); c.translate(540, 900); c.scale(s, s);
    c.shadowColor = 'rgba(255,255,255,.4)'; c.shadowBlur = 40; txt('ДУХLESS', 0, 60, '700 230px Osw', '#f4efe6'); c.shadowBlur = 0;
    txt('2012 · РЕЖ. РОМАН ПРЫГУНОВ', 0, 150, '500 38px Mono', '#c9b48a'); c.restore();
    const st = eb(sg(lt, K(7) + .5, K(7) + .9)); if (st > 0) stamp('ДЕЛО РАСКРЫТО', 760, 1200, st);
  }
};
function prof(dx, dy) { c.save(); c.translate(dx, dy); c.beginPath(); c.moveTo(-120, 260); c.lineTo(-110, 120); c.quadraticCurveTo(-150, 40, -130, -60); c.quadraticCurveTo(-100, -170, 0, -170); c.quadraticCurveTo(90, -165, 105, -80); c.lineTo(110, -40); c.lineTo(140, 10); c.lineTo(112, 25); c.lineTo(118, 60); c.quadraticCurveTo(112, 80, 100, 90); c.quadraticCurveTo(90, 120, 40, 120); c.lineTo(40, 170); c.quadraticCurveTo(120, 200, 200, 260); c.closePath(); c.fill(); c.restore(); }
S.s15 = (lt, K, t) => {
  c.fillStyle = '#060507'; c.fillRect(0, 0, W, H);
  glow(540, 900, 800, 'rgba(255,159,28,.18)');
  dust(151, 50, '#ffd9a0', lt, .35);
  const k = eb(sg(lt, K(3), K(3) + .4));
  const btn = (y, a, txtS, col) => { const p = 1 + Math.sin(lt * 5 + a) * .025; c.save(); c.translate(540, y); c.scale(k * p, k * p); rr(-380, -90, 760, 180, 90); c.fillStyle = col; c.fill(); c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 4; c.stroke(); txt(txtS, 0, 30, '700 86px Osw', '#fff'); c.restore(); };
  if (k > 0) { btn(760, 0, '✆  ЮЛЕ', '#b8366f'); btn(980, 2, '✆  НАЧАЛЬНИКУ', '#2e4f95'); }
  const ck = sg(lt, K(3) + .6, K(3) + 1.2); if (ck > 0) { c.globalAlpha = ck; txt('ПИШИ В КОММЕНТАРИЯХ ↓', 540, 1160, '700 50px Osw', ORANGE); c.globalAlpha = 1; }
};

// ---------- крупные числа, плашки, штамп ----------
function bigNum(s, x, y, size, a = 1) {
  const pop = eb(cl(a)); c.save(); c.translate(x, y); c.scale(pop, pop); c.globalAlpha = cl(a);
  c.font = `700 ${size}px Osw`; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.lineJoin = 'round'; c.strokeStyle = '#1a0f02'; c.lineWidth = size * .09; c.strokeText(s, 0, 0);
  c.fillStyle = lg(0, -size / 2, 0, size / 2, [[0, GOLD1], [.55, GOLD2], [1, GOLD3]]); c.fillText(s, 0, 0);
  c.restore();
}
function bigText(s, x, y, size) { c.font = `700 ${size}px Osw`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.strokeStyle = '#1a0f02'; c.lineWidth = size * .08; c.strokeText(s, x, y); c.fillStyle = lg(0, y - size / 2, 0, y + size / 2, [[0, GOLD1], [.55, GOLD2], [1, GOLD3]]); c.fillText(s, x, y); }
function tag(s, x, y, k) { c.save(); c.translate(x, y); c.scale(k, k); c.globalAlpha = cl(k); c.font = '700 44px Mono'; const w = c.measureText(s).width + 56; rr(-w / 2, -40, w, 80, 8); c.fillStyle = 'rgba(8,8,10,.85)'; c.fill(); c.strokeStyle = ORANGE; c.lineWidth = 3; c.stroke(); txt(s, 0, 15, '700 44px Mono', '#fff'); c.restore(); }
function numPlate(s, x, y, k) { tag(s, x, y, k); }
function stamp(s, x, y, k) { c.save(); c.translate(x, y); c.rotate(-.18); const sc = lerp(2.2, 1, cl(k)); c.scale(sc, sc); c.globalAlpha = cl(k) * .92; c.strokeStyle = '#e0342a'; c.lineWidth = 8; c.font = '700 70px Osw'; const w = c.measureText(s).width + 60; rr(-w / 2, -60, w, 120, 10); c.stroke(); txt(s, 0, 26, '700 70px Osw', '#e0342a'); c.restore(); }

// ---------- HUD (как у «Александра») ----------
const CH = [['01', 'ВСЁ ЕСТЬ'], ['02', 'ОНА'], ['03', 'ДЕСЯТЬ ЛЕТ'], ['04', 'ВЫБОР']];
const CHT = CH.map(([n]) => TLd.scenes.find(s => s.ch === n).t0);
function hud(t, s, lt) {
  const k = sg(lt, 0, .35);
  // уголки
  c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 4;
  for (const [x, y, dx, dy] of [[40, 210, 1, 1], [W - 40, 210, -1, 1], [40, 1600, 1, -1], [W - 40, 1600, -1, -1]]) { c.beginPath(); c.moveTo(x, y + dy * 50); c.lineTo(x, y); c.lineTo(x + dx * 50, y); c.stroke(); }
  // слева: ● ТЕМА · МЕСТО
  const [a, b] = s.hud.replace('● ', '').split(' · ');
  c.save(); c.globalAlpha = k; c.font = '700 34px Mono'; c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillStyle = (Math.floor(t * 2) % 2) ? '#ff3b30' : '#a8261f'; c.beginPath(); c.arc(76, 262, 11, 0, 7); c.fill();
  c.fillStyle = '#fff'; c.fillText(a, 100, 263); if (b) { const w = c.measureText(a + ' · ').width; c.fillStyle = '#cfcfcf'; c.fillText(' · ', 100 + c.measureText(a).width, 263); c.fillStyle = ORANGE; c.fillText(b, 100 + w, 263); }
  c.restore();
  // справа: год
  const yr = s.id === 's10' ? String(2002 + Math.round(10 * eo(sg(lt, 0, 2.2)))) : '2012';
  c.save(); c.font = '700 84px Osw'; c.textAlign = 'right'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.strokeStyle = 'rgba(0,0,0,.6)'; c.lineWidth = 8; c.strokeText(yr, W - 72, 276); c.fillStyle = '#fff'; c.fillText(yr, W - 72, 276);
  c.font = '500 26px Mono'; c.fillStyle = '#bdbdbd'; c.fillText('МОСКВА', W - 74, 336); c.restore();
  // низ: глава, полоса, тайм-код
  const y = 1540;
  c.save(); c.font = '700 30px Mono'; c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillStyle = '#9a9a9a'; c.fillText('ГЛАВА', 70, y - 52); c.fillStyle = '#fff'; c.fillText(s.ch + ' · ' + s.chn, 70 + c.measureText('ГЛАВА ').width, y - 52);
  c.textAlign = 'right'; c.fillStyle = '#bdbdbd'; const tc = Math.floor(t); c.fillText(`00:${String(Math.floor(tc / 60)).padStart(2, '0')}:${String(tc % 60).padStart(2, '0')}`, W - 70, y - 52);
  c.fillStyle = 'rgba(255,255,255,.22)'; c.fillRect(70, y - 3, W - 140, 6);
  const p = t / TLd.dur; c.fillStyle = ORANGE; c.fillRect(70, y - 3, (W - 140) * p, 6);
  for (const ct of CHT) { const x = 70 + (W - 140) * ct / TLd.dur; c.fillStyle = '#fff'; c.fillRect(x - 2, y - 14, 4, 28); }
  const dx = 70 + (W - 140) * p; c.translate(dx, y); c.rotate(Math.PI / 4); c.fillStyle = '#fff'; c.fillRect(-11, -11, 22, 22); c.restore();
}

// ---------- субтитры: 1–3 слова, сказанное белым, ключевое оранжевым ----------
const CHUNKS = (() => {
  const L = [], ws = TLd.words; let cur = [];
  const flush = () => { if (cur.length) L.push(cur), cur = []; };
  ws.forEach((w, i) => {
    cur.push(w); const len = cur.map(x => x.w).join(' ').length;
    const nxt = ws[i + 1];
    if (/[.,!?:»—]$/.test(w.w) || cur.length >= 3 || len > 13 || !nxt || nxt.sc !== w.sc || (nxt && nxt.t0 - w.t1 > .2)) flush();
  });
  return L.map(ch => ({ ws: ch, t0: ch[0].t0, t1: ch[ch.length - 1].t1 }));
})();
function subs(t) {
  let ch = null; for (let i = 0; i < CHUNKS.length; i++) { const a = CHUNKS[i], n = CHUNKS[i + 1]; if (t >= a.t0 - .04 && t < (n ? Math.min(n.t0 - .04, a.t1 + .6) : a.t1 + .9)) { ch = a; break; } }
  if (!ch) return;
  const size = 118, y = 1340; c.font = `700 ${size}px Osw`;
  const parts = ch.ws.map(w => ({ ...w, s: w.w.toUpperCase().replace(/[«»]/g, '') }));
  const sp = 26, ws = parts.map(p => c.measureText(p.s).width); let tot = ws.reduce((a, b) => a + b, 0) + sp * (parts.length - 1);
  const sc = tot > 960 ? 960 / tot : 1;
  const pop = eb(sg(t, ch.t0 - .04, ch.t0 + .14));
  c.save(); c.translate(540, y); c.scale(sc * (.85 + .15 * pop), sc * (.85 + .15 * pop)); c.textBaseline = 'middle'; c.textAlign = 'left'; c.lineJoin = 'round';
  let x = -tot / 2;
  parts.forEach((p, i) => {
    const said = t >= p.t0 - .02;
    c.lineWidth = 16; c.strokeStyle = 'rgba(0,0,0,.85)'; c.strokeText(p.s, x, 0);
    c.fillStyle = p.key ? (said ? ORANGE : '#8a6a3a') : (said ? '#ffffff' : '#8b8f97'); c.fillText(p.s, x, 0);
    x += ws[i] + sp;
  });
  c.restore();
}

// ---------- крючок в первые секунды ----------
function hook(t) {
  const a = 1 - sg(t, 2.6, 3.0); if (a <= 0) return;
  c.save(); c.globalAlpha = a; const k = eb(sg(t, 0, .25)) || 1; c.translate(540, 470); c.scale(k, k);
  rr(-440, -86, 880, 172, 22); c.fillStyle = 'rgba(255,255,255,.96)'; c.fill();
  txt('ТЫ — ГЕРОЙ ФИЛЬМА.', 0, -12, '700 66px Osw', '#111'); txt('УГАДАЕШЬ, КАКОГО?', 0, 60, '700 50px Osw', '#d4361f');
  c.restore();
}

// ---------- кадр ----------
const SCN = TLd.scenes.map(s => ({ ...s, ws: TLd.words.filter(w => w.sc === s.id) }));
let lastSub = -1;
function draw(t) {
  const si = Math.max(0, SCN.findIndex(s => t >= s.t0 && t < s.t1)); const s = SCN[si < 0 ? SCN.length - 1 : si];
  const lt = t - s.t0;
  const K = i => (s.ws[Math.min(i, s.ws.length - 1)].t0 - s.t0);
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.shadowBlur = 0;
  // удар на склейке
  const pk = 1 - eo(sg(lt, 0, .3));
  c.save(); const sh = pk * 14; c.translate(W / 2 + Math.sin(t * 90) * sh, H / 2 + Math.cos(t * 77) * sh); c.scale(1 + pk * .06, 1 + pk * .06); c.translate(-W / 2, -H / 2);
  S[s.id](lt, K, t);
  c.restore();
  if (pk > 0 && si > 0) { c.fillStyle = `rgba(255,245,230,${pk * .22})`; c.fillRect(0, 0, W, H); }
  // виньетка и зерно
  c.fillStyle = rg(W / 2, H * .45, H * .28, H * .78, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.62)']]); c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .07; c.globalCompositeOperation = 'overlay'; const ox = (t * 997) % 256, oy = (t * 613) % 256; c.translate(-ox, -oy); c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.fillRect(0, 0, W + 256, H + 256); c.restore();
  hud(t, s, lt);
  subs(t);
  hook(t);
}
window.draw = draw;
window.ready = document.fonts.ready.then(() => Promise.all(['700 10px Osw', '500 10px Osw', '700 10px Mono', '500 10px Mono', '800 10px Man'].map(f => document.fonts.load(f, 'АБВabc2012₽'))));
window.DUR = TLd.dur;
window.cues = () => { // события для звука: склейки и ключевые слова
  const L = SCN.map(s => ({ t: s.t0, k: 'cut', id: s.id }));
  TLd.words.filter(w => w.key).forEach(w => L.push({ t: w.t0, k: 'key' }));
  return L;
};
