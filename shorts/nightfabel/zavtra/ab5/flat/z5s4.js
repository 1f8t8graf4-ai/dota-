// План 3 (3,1–4,1 с): сбоку у самой земли — заднее колесо срывается в луже, брызги назад;
// машина уходит из кадра — за ней остаётся Вадим, тянет руку вслед.
'use strict';
const S4 = {}, PXM = 565, GY = 1150, HOR = 896, CAR_X0 = 70, WR = 210, WX = .95;   // px на метр, земля, горизонт
const carDX = t => t < 3.22 ? 0 : .5 * 7.5 * Math.pow(t - 3.22, 2) * PXM;
function carPts() {   // силуэт кузова в метрах (x — от заднего бампера, y — вверх)
  return [[.02, .3], [0, .52], [.03, .82], [.1, .98], [.38, 1.06], [.66, 1.09], [1.18, 1.41], [1.7, 1.46], [3.0, 1.45], [3.34, 1.37], [3.95, 1.03], [4.8, .9], [4.92, .52], [4.85, .24],
    [4.3, .2], [4.22, .4], [3.85, .79], [3.48, .4], [3.4, .2], [1.42, .2], [1.35, .42], [.95, .8], [.55, .42], [.48, .24]];
}
const M2 = (x, y) => [x * PXM + 40, 1000 - y * PXM];     // метры → холст машины
function buildCar4() {
  const c = mk(2900, 1100), g = c.getContext('2d');
  const P = carPts().map(([x, y]) => M2(x, y));
  // кузов: чёрный лак, сверху отражает небо
  spath(g, P, true, .25); g.fillStyle = '#07080b'; g.fill();
  g.save(); spath(g, P, true, .25); g.clip();
  g.fillStyle = lgrad(g, 0, M2(0, 1.46)[1], 0, M2(0, .86)[1], [[0, '#3a4a6e'], [.5, '#151a26'], [1, '#08090d']]); g.fillRect(0, 0, 2900, M2(0, .86)[1]);
  // плечевая линия — резкий блик
  g.strokeStyle = 'rgba(210,225,255,.85)'; g.lineWidth = 3; g.beginPath(); g.moveTo(...M2(.06, .9)); g.bezierCurveTo(...M2(1.2, .93), ...M2(3, .93), ...M2(4.8, .86)); g.stroke();
  g.strokeStyle = 'rgba(0,0,0,.8)'; g.lineWidth = 6; g.beginPath(); g.moveTo(...M2(.06, .87)); g.bezierCurveTo(...M2(1.2, .9), ...M2(3, .9), ...M2(4.8, .83)); g.stroke();
  g.fillStyle = lgrad(g, 0, M2(0, .6)[1], 0, M2(0, .2)[1], [[0, 'rgba(0,0,0,0)'], [1, 'rgba(60,70,90,.35)']]); g.fillRect(0, M2(0, .6)[1], 2900, 400);   // низ ловит мокрый асфальт
  // стыки дверей и ручки
  g.strokeStyle = '#000'; g.lineWidth = 3;
  for (const x of [1.42, 2.45, 3.42]) { g.beginPath(); g.moveTo(...M2(x, .24)); g.lineTo(...M2(x + .06, 1.0)); g.stroke(); }
  for (const x of [1.95, 2.95]) { g.fillStyle = lgrad(g, 0, M2(0, .95)[1], 0, M2(0, .91)[1], [[0, '#f4f7fb'], [1, '#5a626c']]); const [hx, hy] = M2(x, .95); g.beginPath(); g.roundRect(hx, hy, 150, 22, 11); g.fill(); }
  g.restore();
  // стёкла: тёмные, с отражением витрин
  const G = [[.74, 1.08], [1.2, 1.38], [2.95, 1.39], [3.25, 1.08]].map(([x, y]) => M2(x, y));
  spath(g, G, true, .15); g.fillStyle = '#05070b'; g.fill();
  g.save(); spath(g, G, true, .15); g.clip();
  for (const [x, w, a] of [[.9, .3, .25], [1.6, .5, .18], [2.5, .35, .22]]) { const [px, py] = M2(x, 1.2); g.fillStyle = `rgba(255,190,120,${a})`; g.filter = 'blur(14px)'; g.fillRect(px, py - 60, w * PXM, 120); g.filter = 'none'; }
  g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 40; g.beginPath(); g.moveTo(...M2(1.0, 1.0)); g.lineTo(...M2(1.6, 1.45)); g.stroke();
  g.fillStyle = '#000'; const [bx, by] = M2(2.05, 1.42); g.fillRect(bx, by, 60, .36 * PXM);   // стойка B
  g.restore();
  g.strokeStyle = lgrad(g, 0, M2(0, 1.4)[1], 0, M2(0, 1.05)[1], [[0, '#cfd6de'], [1, '#6d747c']]); g.lineWidth = 5; spath(g, G, true, .15); g.stroke();   // хромовая рамка
  // задний фонарь: красная полоса с заходом за угол
  const [tx, ty] = M2(.0, .92);
  g.save(); g.shadowColor = 'rgba(255,40,20,1)'; g.shadowBlur = 40;
  g.fillStyle = lgrad(g, tx, 0, tx + .42 * PXM, 0, [[0, '#ff6a50'], [.4, '#ff2a1a'], [1, '#a0120c']]);
  g.beginPath(); g.roundRect(tx + 6, ty, .42 * PXM, .07 * PXM, 10); g.fill(); g.restore();
  g.fillStyle = '#ffd0c0'; g.fillRect(tx + 14, ty + 10, .3 * PXM, 5);
  // выхлоп, отражатель
  const [ex, ey] = M2(.2, .3); g.fillStyle = lgrad(g, ex, ey - 16, ex, ey + 16, [[0, '#f0f4f8'], [1, '#4a5058']]); ell(g, ex, ey, 40, 15); g.fill(); g.fillStyle = '#050505'; ell(g, ex, ey + 1, 32, 10); g.fill();
  const [rx, ry] = M2(.04, .5); g.fillStyle = '#8a1410'; g.beginPath(); g.roundRect(rx, ry, 18, 40, 6); g.fill();
  // колёсные арки (чёрные ниши)
  for (const wx of [WX, 3.85]) { const [ax, ay] = M2(wx, .372); g.fillStyle = '#030303'; g.beginPath(); g.arc(ax, ay, .41 * PXM, Math.PI, 0); g.fill(); g.fillRect(ax - .41 * PXM, ay - 1, .82 * PXM, (.372 - .19) * PXM); }   // ниша — только до порога кузова
  return c;
}
function buildBG4() {
  const c = mk(1500, 1300), g = c.getContext('2d'), r = R(41);
  // фасад через дорогу — тёплая подсветка снизу
  g.fillStyle = lgrad(g, 0, 0, 0, 980, [[0, '#1a1622'], [.55, '#4a3330'], [.9, '#9a6040'], [1, '#c57d45']]); g.fillRect(0, 0, 1500, 980);
  for (let row = 0; row < 6; row++) for (let col = 0; col < 16; col++) {
    const x = 20 + col * 94, y = 40 + row * 120, p = r(); g.fillStyle = p < .45 ? (p < .06 ? '#a5bcff' : '#ffcd7c') : '#1d1517'; g.fillRect(x, y, 46, 74);
  }
  for (let k = 0; k < 7; k++) {             // арки витрин
    const x = k * 220 - 20, y = 770;
    g.fillStyle = 'rgba(255,170,90,.4)'; g.beginPath(); g.roundRect(x - 20, y - 30, 200, 240, [100, 100, 0, 0]); g.fill();
    g.fillStyle = lgrad(g, 0, y, 0, y + 190, [[0, '#ffe8bd'], [1, '#ffae60']]); g.beginPath(); g.roundRect(x, y, 160, 200, [80, 80, 0, 0]); g.fill();
    g.fillStyle = 'rgba(90,45,20,.5)'; for (let j = 0; j < 3; j++) g.fillRect(x + 18 + j * 46, y + 110, 28, 90);
  }
  // тротуар, люди с зонтами, фонари
  g.fillStyle = '#5a3a2a'; g.fillRect(0, 975, 1500, 40);
  for (const [x, s] of [[260, 1], [1080, .9]]) {
    g.fillStyle = '#120e10'; g.beginPath(); g.roundRect(x - 16 * s, 860, 32 * s, 120 * s, 10); g.fill(); g.beginPath(); g.arc(x, 850, 14 * s, 0, 7); g.fill();
    g.beginPath(); g.ellipse(x, 830, 60 * s, 26 * s, 0, Math.PI, 0); g.fill();
  }
  for (const x of [120, 760, 1380]) { g.fillStyle = '#151318'; g.fillRect(x - 8, 200, 16, 800); glow(g, x, 210, 150, '#ffd49a', .9); }
  const b = mk(1500, 1300), bg = b.getContext('2d'); bg.filter = 'blur(10px)'; bg.drawImage(c, 0, 0); return b;
}
// колесо: шина, диск со спицами (вращение и смаз), тормозной диск, суппорт (не вращается)
function wheelLayer(drawFn, R2, ang, spread) {
  const sz = Math.ceil(R2 * 2 + 20), L = mk(sz, sz), lg = L.getContext('2d'), T = mk(sz, sz), tg = T.getContext('2d');
  const K = spread > .02 ? Math.min(18, Math.ceil(spread / .03) + 2) : 1;
  for (let k = 0; k < K; k++) {
    tg.setTransform(1, 0, 0, 1, 0, 0); tg.clearRect(0, 0, sz, sz); tg.translate(sz / 2, sz / 2);
    tg.rotate(ang + (K > 1 ? (k / (K - 1) - .5) * spread : 0)); drawFn(tg);
    lg.globalAlpha = 1 / (k + 1); lg.drawImage(T, 0, 0);
  }
  return L;
}
function wheel(c, cx, cy, ang, spread) {
  const Rr = WR * .76;
  // шина
  c.fillStyle = '#0e0f11'; ell(c, cx, cy, WR, WR); c.fill();
  c.fillStyle = rgrad(c, cx, cy, Rr, WR, [[0, '#1c1d21'], [.6, '#141518'], [1, '#08090a']]); ell(c, cx, cy, WR - 4, WR - 4); c.fill();
  c.strokeStyle = 'rgba(160,175,200,.35)'; c.lineWidth = 6; c.beginPath(); c.arc(cx, cy, WR - 8, -2.5, -.7); c.stroke();
  c.fillStyle = 'rgba(255,255,255,.08)'; c.font = '700 22px Mont'; c.save(); c.translate(cx, cy); c.rotate(ang);
  if (spread < .1) for (let k = 0; k < 2; k++) { c.rotate(Math.PI); c.fillText('225/40 R19', -60, -WR + 34); }
  c.restore();
  // тормозной диск (вращается)
  const disc = wheelLayer(g => {
    g.fillStyle = rgrad(g, 0, 0, Rr * .2, Rr * .9, [[0, '#2a2c30'], [.4, '#7b8087'], [1, '#4b4f55']]); g.beginPath(); g.arc(0, 0, Rr * .86, 0, 7); g.fill();
    g.fillStyle = '#1a1b1e'; for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2; g.beginPath(); g.arc(Math.cos(a) * Rr * .68, Math.sin(a) * Rr * .68, 4, 0, 7); g.fill(); }
  }, Rr, ang, spread);
  c.drawImage(disc, cx - disc.width / 2, cy - disc.height / 2);
  // суппорт (стоит на месте, сзади-сверху)
  c.save(); c.translate(cx, cy); c.rotate(-2.35);
  c.fillStyle = lgrad(c, Rr * .55, 0, Rr * .95, 0, [[0, '#5a0f0b'], [.5, '#a61c15'], [1, '#6a110c']]);
  c.beginPath(); c.arc(0, 0, Rr * .95, -.42, .42); c.arc(0, 0, Rr * .58, .42, -.42, true); c.closePath(); c.fill();
  c.restore();
  // спицы (5 двойных), обод, колпачок
  const spokes = wheelLayer(g => {
    g.strokeStyle = lgrad(g, 0, -Rr, 0, Rr, [[0, '#f2f5f8'], [.5, '#a9b0b8'], [1, '#5f666e']]); g.lineWidth = 14; g.beginPath(); g.arc(0, 0, Rr - 7, 0, 7); g.stroke();
    g.strokeStyle = 'rgba(0,0,0,.5)'; g.lineWidth = 3; g.beginPath(); g.arc(0, 0, Rr - 15, 0, 7); g.stroke();
    for (let k = 0; k < 5; k++) {
      g.save(); g.rotate(k / 5 * Math.PI * 2);
      for (const s of [-1, 1]) {
        g.fillStyle = lgrad(g, -12, 0, 12, 0, [[0, s < 0 ? '#e9edf1' : '#8d949c'], [1, s < 0 ? '#b6bdc5' : '#596068']]);
        g.beginPath(); g.moveTo(s * 6, -Rr * .2); g.lineTo(s * 26, -Rr + 16); g.lineTo(s * 8, -Rr + 16); g.lineTo(s * 2, -Rr * .2); g.closePath(); g.fill();
      }
      g.fillStyle = '#0c0d0f'; g.beginPath(); g.arc(0, -Rr * .27, 5, 0, 7); g.fill();
      g.restore();
    }
    g.fillStyle = rgrad(g, -6, -8, 2, Rr * .26, [[0, '#f8fafc'], [.6, '#9aa1a9'], [1, '#4c525a']]); g.beginPath(); g.arc(0, 0, Rr * .23, 0, 7); g.fill();
    g.fillStyle = '#16181b'; g.beginPath(); g.arc(0, 0, Rr * .12, 0, 7); g.fill();
    g.strokeStyle = '#c9ced4'; g.lineWidth = 2; g.beginPath(); g.arc(0, 0, Rr * .08, 0, 7); g.stroke();
  }, Rr, ang, spread);
  c.drawImage(spokes, cx - spokes.width / 2, cy - spokes.height / 2);
  if (spread > .3) { c.strokeStyle = 'rgba(200,210,225,.12)'; c.lineWidth = 3; for (const rr of [.4, .62, .9]) { c.beginPath(); c.arc(cx, cy, WR * rr, 0, 7); c.stroke(); } }
}
// брызги: частицы считаются аналитически по времени вылета
function spray(c, t, wx) {
  const r = R(77), g0 = 3000;
  c.save(); c.lineCap = 'round';
  for (let i = 0; i < 620; i++) {
    const te = 3.12 + Math.pow(r(), 1.6) * .8, life = .35 + .5 * r(), tau = t - te;
    const vx = -(700 + 2000 * r()) * (te < 3.5 ? 1 : .6), vy = -(250 + 1300 * Math.pow(r(), .7)), up = r() < .3;
    const w = 1.5 + 4 * r(), a0 = .35 + .5 * r(), side = r();
    if (tau < 0 || tau > life) continue;
    const ex = wx(te) - WR * (up ? .5 : .85), ey = up ? GY - WR * 1.4 : GY - 14 - 20 * side;
    const x = ex + vx * tau, y = ey + vy * tau + .5 * g0 * tau * tau;
    if (y > GY + 30) continue;
    const vyy = vy + g0 * tau, k = .014;
    c.strokeStyle = `rgba(222,232,248,${a0 * (1 - tau / life)})`; c.lineWidth = w;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x - vx * k, y - vyy * k); c.stroke();
  }
  // водяная пыль
  for (let i = 0; i < 26; i++) {
    const te = 3.14 + r() * .75, tau = t - te; if (tau < 0 || tau > 1.2) continue;
    const x = wx(te) - WR - 120 * tau - 400 * r() * tau, y = GY - 40 - 200 * tau * r(), rad = 40 + 220 * tau;
    glow(c, x, y, rad, '#c8d4e8', .16 * (1 - tau / 1.2));
  }
  c.restore();
}
// Вадим в профиль, против света витрин: силуэт с тёплой кромкой
const VPOSE = {
  stand: { lean: .02, neck: .05, legN: [.04, 0], legF: [-.06, .02], armN: [.5, 1.1], armF: [.2, .5] },
  step: { lean: .12, neck: .1, legN: [-.18, -.05], legF: [.42, .1], armN: [1.4, 1.7], armF: [-.4, -.2] },
  reach: { lean: .26, neck: .12, legN: [-.34, -.12], legF: [.55, .25], armN: [1.85, 2.0], armF: [-.6, -.3] },
};
function vadimSide(c, t) {
  const p = poseAt([[3.4, VPOSE.stand], [3.62, VPOSE.step], [3.86, VPOSE.reach], [4.2, VPOSE.reach]], t);
  const x = 300 + 110 * ss(3.55, 4.1, t);
  const o = Object.assign({ x, y: 1004, h: 57, suit: '#141821', suitF: '#0c0e14', skin: '#4a332b', skinF: '#3a2822', shoe: '#060606', hair: '#0b0807' }, p);
  const f = figSide(o);
  glow(c, x + 10, 1006, 90, '#000000', .5);
  // контровой свет витрин сзади: кромка ярче сверху (голова, плечи, рука), к ногам гаснет — не обводка-наклейка
  if (!S4.rimL) S4.rimL = mk(W, H);
  const g = S4.rimL.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H);
  g.translate(-1, -2); g.fillStyle = '#ffd29a'; for (const pr of f.prims) { primPath(g, pr, pr.k === 'poly' ? 0 : 3.4); g.fill(); if (pr.k === 'poly') { g.lineWidth = 6.8; g.strokeStyle = '#ffd29a'; g.lineJoin = 'round'; g.stroke(); } }
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-in';
  g.fillStyle = lgrad(g, 0, f.head[1] - o.h, 0, 1010, [[0, 'rgba(0,0,0,1)'], [.45, 'rgba(0,0,0,.8)'], [1, 'rgba(0,0,0,.12)']]); g.fillRect(0, 0, W, H);
  c.drawImage(S4.rimL, 0, 0);
  drawPrims(c, f.prims, '#ffcf94', 0);
  // рот открыт — кричит вслед
  c.fillStyle = '#150707'; ell(c, f.head[0] + .48 * o.h, f.head[1] + .3 * o.h, .07 * o.h, .09 * o.h); c.fill();
}
// отражение фона в мокрой земле: перевёрнутая копия, строки с рябью, прозрачность по глубине (al: [[доля, альфа]])
function reflRows(c, t, bx, y0, y1, step, amp, al) {
  if (!S4.flip) { const F = mk(1500, 1300), g = F.getContext('2d'); g.translate(0, 1300); g.scale(1, -1); g.filter = 'blur(4px)'; g.drawImage(S4.bg, 0, 0); S4.flip = F; S4.rl = mk(W, H); }
  const L = S4.rl, g = L.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H);
  for (let y = y0; y < y1; y += step) {
    const d = y - y0, off = amp * (Math.sin(y * .11 + t * 4) * (1.5 + d * .012) + Math.sin(y * .037 - t * 2.3) * 2.5);
    g.drawImage(S4.flip, 0, y - 690, 1500, step, bx + off, y, 1500, step);
  }
  g.globalCompositeOperation = 'destination-in';
  g.fillStyle = lgrad(g, 0, y0, 0, y1, al.map(([o, a]) => [o, `rgba(0,0,0,${a})`])); g.fillRect(0, y0, W, y1 - y0);
  c.drawImage(L, 0, 0);
}
function puddlePath(c) {   // неровная лужа в перспективе
  const P = []; for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2, r = 1 + .13 * Math.sin(a * 3 + 1) + .07 * Math.sin(a * 5 + 2); P.push([560 + Math.cos(a) * 430 * r, GY + 74 + Math.sin(a) * 52 * r]); }
  spath(c, P, true, .5);
}
function S4draw(c, t) {
  if (!S4.car) { S4.car = buildCar4(); S4.bg = buildBG4(); }
  const dx = carDX(t), roar = t - T_GO, sh = roar > 0 ? Math.exp(-roar * 6) * Math.sin(roar * 55) : 0;
  c.save(); c.translate(0, sh * 8);
  c.drawImage(S4.bg, -200 + dx * .015, -40);
  // дальняя дорога и мокрый асфальт перед камерой: отражения витрин
  c.fillStyle = lgrad(c, 0, 990, 0, H, [[0, '#2a2026'], [.25, '#151820'], [1, '#090b10']]); c.fillRect(0, 990, W, H - 990);
  // отражение того же фасада в мокром асфальте: перевёрнутый фон, рябь по строкам, к камере слабее
  const bx = -200 + dx * .015;
  reflRows(c, t, bx, 990, 1560, 4, .6, [[0, .5], [.45, .22], [1, 0]]);
  rainStreaks(c, t, 120, 8, .18, 60, .1, [0, 0, W, 1000]);
  vadimSide(c, t);
  // машина со смазом
  const v = t < 3.22 ? 0 : 7.5 * (t - 3.22) * PXM / FPS, K = v > 6 ? 7 : 1, carY = GY - 1000;
  const wx = (tt) => CAR_X0 - 40 + carDX(tt) + 40 + WX * PXM;
  // тень под машиной — стоит на земле
  { const x0 = CAR_X0 + dx - 10, x1 = x0 + 4.95 * PXM; c.save(); c.filter = 'blur(14px)'; c.fillStyle = 'rgba(0,0,0,.75)'; c.beginPath(); c.roundRect(x0, GY - 70, x1 - x0, 92, 40); c.fill(); c.filter = 'none'; c.restore(); }
  if (K === 1) c.drawImage(S4.car, CAR_X0 - 40 + dx, carY);
  else { const L = mk(W, H), lg = L.getContext('2d'); for (let k = 0; k < K; k++) { lg.globalAlpha = 1 / (k + 1); lg.drawImage(S4.car, CAR_X0 - 40 + dx - v * .5 * (k / (K - 1)), carY); } c.drawImage(L, 0, 0); }
  // отражение машины в мокром асфальте
  c.save(); c.globalAlpha = .16; c.translate(0, 2 * GY); c.scale(1, -1); c.filter = 'blur(6px)'; c.drawImage(S4.car, CAR_X0 - 40 + dx, carY); c.filter = 'none'; c.restore();
  // лужа перед машиной: зеркало — фасад, машина, колесо, красный фонарь; круги от капель
  const wcx = wx(t), wcy = GY - WR;
  const ang = roar < 0 ? 0 : (roar < .35 ? 40 * roar * roar / .7 + 0 : 40 * .35 / 2 + 40 * (roar - .35)) + carDX(t) / WR;
  const omega = roar < 0 ? 0 : 40 + 7.5 * (t - 3.22) / .372;
  c.save(); puddlePath(c); c.clip();
  c.fillStyle = '#0d1018'; c.fillRect(0, GY, W, 200);
  reflRows(c, t, bx, GY, GY + 200, 3, .35, [[0, .85], [1, .6]]);
  c.save(); c.globalAlpha = .62; c.translate(0, 2 * GY); c.scale(1, -1); c.filter = 'blur(1.5px)'; c.drawImage(S4.car, CAR_X0 - 40 + dx, carY); c.filter = 'none';
  wheel(c, wcx, wcy, ang, omega / FPS * .6); c.restore();
  glow(c, CAR_X0 + dx + 60, GY + 70, 120, '#ff2a18', .6);
  c.strokeStyle = 'rgba(200,215,240,.35)'; c.lineWidth = 1.4;
  for (let i = 0; i < 9; i++) { const ph = (t * 1.7 + i * .37) % 1, rx = 6 + ph * 46, x = 200 + ((i * 263) % 700), y = GY + 30 + ((i * 47) % 80); c.globalAlpha = (1 - ph) * .8; ell(c, x, y, rx, rx * .18); c.stroke(); }
  c.restore();
  c.save(); puddlePath(c); c.strokeStyle = 'rgba(255,210,170,.22)'; c.lineWidth = 2; c.stroke(); c.restore();
  wheel(c, wcx, wcy, ang, omega / FPS * .6);
  spray(c, t, wx);
  rainStreaks(c, t, 50, 9, .3, 140, .1, [0, 0, W, H], 2, 4);
  c.restore();
}
