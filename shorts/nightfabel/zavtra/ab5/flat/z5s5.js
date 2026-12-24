// План 4 (4,1–5,0 с): кран вверх над проспектом. Настоящая перспектива (свой расчёт проекции),
// сталинские фасады с витринами, фонари, фары шлейфами, мокрый асфальт с отражениями, высотка в дымке.
// Вадим — маленький посреди дороги, руки на голове; машина уходит с красными огнями.
'use strict';
const V3 = { sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2],
  cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
  nrm: a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, lerp: (a, b, t) => a.map((v, i) => lerp(v, b[i], t)) };
function cam5(E, T, f) { const fw = V3.nrm(V3.sub(T, E)), rt = V3.nrm(V3.cross(fw, [0, 0, 1])), up = V3.cross(rt, fw); return { E, fw, rt, up, f }; }
function toC(C, p) { const d = V3.sub(p, C.E); return [V3.dot(d, C.rt), V3.dot(d, C.up), V3.dot(d, C.fw)]; }
function scr(C, q) { return [W / 2 + q[0] * C.f / q[2], H / 2 - q[1] * C.f / q[2], q[2]]; }
function P5(C, p) { const q = toC(C, p); return q[2] > .3 ? scr(C, q) : null; }
function clipP(C, P) {
  const Q = P.map(p => toC(C, p)), out = [], N = .3;
  for (let i = 0; i < Q.length; i++) {
    const a = Q[i], b = Q[(i + 1) % Q.length], ia = a[2] > N, ib = b[2] > N;
    if (ia) out.push(a);
    if (ia !== ib) { const k = (N - a[2]) / (b[2] - a[2]); out.push([a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, N]); }
  }
  return out.length >= 3 ? out.map(q => scr(C, q)) : null;
}
function fillP(c, C, P, col) { const s = clipP(C, P); if (!s) return null; poly(c, s); c.fillStyle = col; c.fill(); return s; }
const HAZE = '#2b3152', fogK = z => 1 - Math.exp(-z / 520);
// --- город (генерация один раз)
const CITY = (() => {
  const r = R(2012), B = [], cols = ['#b39270', '#a78868', '#c2a283', '#9d8a7b', '#b6906c', '#a99482'];
  for (const sd of [-1, 1]) {
    let y = -70;
    while (y < 1120) {
      const len = 46 + r() * 50, h = 24 + r() * 12;
      B.push({ sd, y0: y, y1: y + len, h, col: cols[Math.floor(r() * cols.length)], seed: Math.floor(r() * 1e6), tower: r() < .22 });
      y += len;   // фасады сплошной стеной, как на Тверской
    }
  }
  const cars = [];
  for (let i = 0; i < 64; i++) {
    const out = r() < .5, lane = Math.floor(r() * 3), x = (out ? 1 : -1) * (1.8 + lane * 3.5), v = (out ? 1 : -1) * (10 + r() * 6);
    const p = r(), col = p < .12 ? '#d2a230' : p < .35 ? '#9aa2ac' : p < .5 ? '#c9ccd2' : p < .7 ? '#3a4150' : '#15171c';
    cars.push({ x, y0: -60 + r() * 900, v, col });
  }
  for (let i = 0; i < 14; i++) { const sd = r() < .5 ? -1 : 1; cars.push({ x: sd * 13.3, y0: 25 + i * 38 + r() * 10, v: 0, col: ['#15171c', '#9aa2ac', '#3a4150'][i % 3], parked: true }); }
  return { B, cars };
})();
function sky5(c, C) {
  const pitch = Math.asin(-C.fw[2]), yh = H / 2 + C.f * Math.tan(pitch);
  c.fillStyle = lgrad(c, 0, yh - 1500, 0, yh + 40, [[0, '#0a1430'], [.4, '#18265a'], [.72, '#34407a'], [.9, '#7a5a7a'], [1, '#c9845e']]);
  c.fillRect(0, 0, W, H);
  const r = R(4);   // облака: низ подсвечен городом, мягкие края
  c.save(); c.filter = 'blur(16px)';
  for (let i = 0; i < 14; i++) {
    const x = r() * W * 1.4 - W * .2, y = yh - 60 - r() * 900, rx = 260 + 380 * r(), ry = 22 + 34 * r(), k = 1 - (yh - y) / 1000;
    c.fillStyle = lgrad(c, 0, y - ry, 0, y + ry, [[0, `rgba(40,48,96,${.35})`], [1, `rgba(${Math.round(150 + 80 * k)},${Math.round(100 + 40 * k)},${Math.round(120 - 20 * k)},${.18 + .2 * k})`]]);
    ell(c, x, y, rx, ry); c.fill();
  }
  c.restore();
  return yh;
}
function tower5(c, C) {
  const cx = 0, cy = 1230, tiers = [[80, 50, 0, 95], [50, 36, 95, 150], [30, 24, 150, 182], [16, 14, 182, 204]];
  const base = mixh('#5a6080', HAZE, .55), lit = 'rgba(255,214,160,.35)';
  for (const [w, d, z0, z1] of tiers) {
    const s = fillP(c, C, [[cx - w / 2, cy - d / 2, z0], [cx + w / 2, cy - d / 2, z0], [cx + w / 2, cy - d / 2, z1], [cx - w / 2, cy - d / 2, z1]], base);
    if (s) { c.fillStyle = lgrad(c, 0, s[0][1], 0, s[2][1], [[0, 'rgba(255,200,140,.28)'], [1, 'rgba(255,200,140,0)']]); poly(c, s); c.fill(); }
    const r = R(z0 + 3);
    for (let z = z0 + 4; z < z1 - 2; z += 4.5) for (let x = -w / 2 + 3; x < w / 2 - 3; x += 4) if (r() < .25) fillP(c, C, [[cx + x, cy - d / 2 - .1, z], [cx + x + 1.6, cy - d / 2 - .1, z], [cx + x + 1.6, cy - d / 2 - .1, z + 2], [cx + x, cy - d / 2 - .1, z + 2]], lit);
  }
  const a = P5(C, [cx - 5, cy - 7, 204]), b = P5(C, [cx + 5, cy - 7, 204]), tp = P5(C, [cx, cy - 7, 248]);
  if (a && b && tp) { poly(c, [a, b, tp]); c.fillStyle = base; c.fill(); const st = P5(C, [cx, cy - 7, 251]); glow(c, st[0], st[1], 26, '#ff3a2a', .9); glow(c, st[0], st[1], 6, '#ffd0c0', 1); }
}
function ground5(c, C) {
  fillP(c, C, [[-15, -60, 0], [15, -60, 0], [15, 1200, 0], [-15, 1200, 0]], '#141823');
  for (const sd of [-1, 1]) {
    fillP(c, C, [[sd * 15, -60, 0], [sd * 22, -60, 0], [sd * 22, 1200, 0], [sd * 15, 1200, 0]], '#2a2730');
    fillP(c, C, [[sd * 15, -60, .02], [sd * 15.25, -60, .02], [sd * 15.25, 1200, .02], [sd * 15, 1200, .02]], '#4a4650');
  }
  // мокрый асфальт: светлее к фонарям вдали
  const s = clipP(C, [[-15, 60, 0], [15, 60, 0], [15, 1200, 0], [-15, 1200, 0]]);
  if (s) { poly(c, s); c.fillStyle = 'rgba(120,90,110,.10)'; c.fill(); }
  // разметка
  for (let y = -50; y < 700; y += 12) for (const x of [-10.5, -7, -3.5, 3.5, 7, 10.5]) fillP(c, C, [[x - .08, y, .01], [x + .08, y, .01], [x + .08, y + 3, .01], [x - .08, y + 3, .01]], 'rgba(220,220,230,.35)');
  for (const x of [-.18, .18]) fillP(c, C, [[x - .07, -50, .01], [x + .07, -50, .01], [x + .07, 900, .01], [x - .07, 900, .01]], 'rgba(220,220,230,.45)');
}
function streak(c, C, p, len, w, col, a) {   // отражение источника на мокрой дороге — вертикальная полоса
  const p0 = P5(C, [p[0], p[1], 0]), p1 = P5(C, [p[0], p[1], -len]);
  if (!p0 || !p1) return;
  const wpx = Math.max(1.5, w * C.f / p0[2]);
  c.strokeStyle = lgrad(c, p0[0], p0[1], p1[0], p1[1], [[0, rgba(col, a)], [1, rgba(col, 0)]]); c.lineWidth = wpx; c.lineCap = 'round';
  c.beginPath(); c.moveTo(p0[0], p0[1]); c.lineTo(p1[0], p1[1]); c.stroke();
}
function reflGlow(c, C, p, hz, col, a, rm = 1, st = 4) {   // отражение огня в мокром асфальте: зеркальная точка, вытянута к камере
  const m = P5(C, [p[0], p[1], -hz]); if (!m) return;
  const r = Math.max(2, rm * C.f / m[2]);
  c.save(); c.globalCompositeOperation = 'lighter'; c.translate(m[0], m[1]); c.scale(1, st);
  c.fillStyle = rgrad(c, 0, 0, 0, r, [[0, rgba(col, a)], [.35, rgba(col, a * .35)], [1, rgba(col, 0)]]);
  c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.restore();
}
function building5(c, C, b) {
  const x = b.sd * 22, fk = fogK(Math.max(1, toC(C, [x, (b.y0 + b.y1) / 2, b.h / 2])[2]));
  const s = clipP(C, [[x, b.y0, 0], [x, b.y1, 0], [x, b.y1, b.h], [x, b.y0, b.h]]);
  if (!s) return;
  const pb = P5(C, [x, (b.y0 + b.y1) / 2, 0]) || s[0], pt = P5(C, [x, (b.y0 + b.y1) / 2, b.h]) || s[2];
  c.fillStyle = lgrad(c, pb[0], pb[1], pt[0], pt[1], [[0, mixh(mixh(b.col, '#ffb070', .35), HAZE, fk)], [.25, mixh(shade(b.col, .62), HAZE, fk)], [1, mixh(shade(b.col, .2), HAZE, fk)]]);
  poly(c, s); c.fill();
  const r = R(b.seed), zc = toC(C, [x, b.y0, 10])[2];
  const sz = 1.6 * C.f / Math.max(1, zc);
  // карниз и руст
  fillP(c, C, [[x - b.sd * .05, b.y0, b.h - 1.6], [x - b.sd * .05, b.y1, b.h - 1.6], [x - b.sd * .05, b.y1, b.h - .5], [x - b.sd * .05, b.y0, b.h - .5]], mixc(shade(b.col, .55), HAZE, fk));
  fillP(c, C, [[x - b.sd * .05, b.y0, b.h - 2.0], [x - b.sd * .05, b.y1, b.h - 2.0], [x - b.sd * .05, b.y1, b.h - 1.6], [x - b.sd * .05, b.y0, b.h - 1.6]], mixc('#000000', HAZE, fk, .5));
  fillP(c, C, [[x - b.sd * .05, b.y0, 5.6], [x - b.sd * .05, b.y1, 5.6], [x - b.sd * .05, b.y1, 6.1], [x - b.sd * .05, b.y0, 6.1]], mixc(shade(b.col, 1.15), HAZE, fk, .9));
  // пилястры через пролёт: светлее снизу, где их достаёт свет витрин
  const near = sz > 3.2, xf = x - b.sd * .06;
  if (near) for (let y = b.y0 + 3.85; y < b.y1 - 3; y += 6.8) {
    const q = clipP(C, [[xf, y, 6.1], [xf, y + .7, 6.1], [xf, y + .7, b.h - 2], [xf, y, b.h - 2]]); if (!q) continue;
    const p0 = P5(C, [xf, y, 6.1]), p1 = P5(C, [xf, y, b.h - 2]);
    c.fillStyle = p0 && p1 ? lgrad(c, p0[0], p0[1], p1[0], p1[1], [[0, mixc(mixh(b.col, '#ffc080', .3), HAZE, fk, .95)], [1, mixc(shade(b.col, .5), HAZE, fk, .9)]]) : mixc(b.col, HAZE, fk);
    poly(c, q); c.fill();
  }
  // окна этажей: у ближних домов рама, подоконник, переплёт; тёмные стёкла отражают небо
  const floors = Math.floor((b.h - 8) / 3.3), xw = x - b.sd * .04;
  for (let k = 0; k < floors; k++) for (let y = b.y0 + 2.2; y < b.y1 - 2; y += 3.4) {
    const p = r(), z = 7 + k * 3.3, lit = p < .42;
    if (sz < 2.2 && p > .45) continue;
    if (near) {
      fillP(c, C, [[xf, y - .16, z - .12], [xf, y + 1.66, z - .12], [xf, y + 1.66, z + 2.24], [xf, y - .16, z + 2.24]], mixc(shade(b.col, lit ? 1.12 : .9), HAZE, fk));
      fillP(c, C, [[xf, y - .22, z - .3], [xf, y + 1.72, z - .3], [xf, y + 1.72, z - .12], [xf, y - .22, z - .12]], mixc(shade(b.col, .55), HAZE, fk));
    }
    let col;
    if (lit) col = p < .05 ? mixc('#a9c0ff', HAZE, fk * .6) : mixc(p < .25 ? '#ffc66c' : '#ffe0a6', HAZE, fk * .55);
    else if (near) { const g0 = P5(C, [xw, y, z + 2.1]), g1 = P5(C, [xw, y, z]); col = g0 && g1 ? lgrad(c, g0[0], g0[1], g1[0], g1[1], [[0, mixc('#4a5a8a', HAZE, fk)], [.55, mixc('#1f2234', HAZE, fk)], [1, mixc('#141218', HAZE, fk)]]) : mixc('#1d1719', HAZE, fk); }
    else col = mixc('#1d1719', HAZE, fk);
    fillP(c, C, [[xw, y, z], [xw, y + 1.5, z], [xw, y + 1.5, z + 2.1], [xw, y, z + 2.1]], col);
    if (near) {   // переплёт: вертикаль и фрамуга
      const fcol = lit ? mixc('#6a4a32', HAZE, fk, .85) : mixc(shade(b.col, .8), HAZE, fk, .8);
      fillP(c, C, [[xw, y + .71, z], [xw, y + .79, z], [xw, y + .79, z + 2.1], [xw, y + .71, z + 2.1]], fcol);
      fillP(c, C, [[xw, y, z + 1.52], [xw, y + 1.5, z + 1.52], [xw, y + 1.5, z + 1.6], [xw, y, z + 1.6]], fcol);
    }
  }
  // витрины первого этажа
  for (let y = b.y0 + 2; y < b.y1 - 4; y += 6.5) {
    const xs = x - b.sd * .04, q = r();
    let wc = mixc('#ffcf8a', HAZE, fk * .5);
    if (near) { const g0 = P5(C, [xs, y, 4.6]), g1 = P5(C, [xs, y, .6]); if (g0 && g1) wc = lgrad(c, g0[0], g0[1], g1[0], g1[1], [[0, mixc('#ffe6b8', HAZE, fk * .5)], [.6, mixc('#ffc77c', HAZE, fk * .5)], [1, mixc('#e09050', HAZE, fk * .5)]]); }
    const sw = fillP(c, C, [[xs, y, .6], [xs, y + 4.2, .6], [xs, y + 4.2, 4.6], [xs, y, 4.6]], wc);
    if (sw && near) {   // переплёты витрины, вывеска без надписи, козырёк
      const mc = mixc('#4a3424', HAZE, fk, .9);
      for (const yy of [y + 1.35, y + 2.8]) fillP(c, C, [[xs - b.sd * .01, yy, .6], [xs - b.sd * .01, yy + .12, .6], [xs - b.sd * .01, yy + .12, 4.6], [xs - b.sd * .01, yy, 4.6]], mc);
      fillP(c, C, [[xs - b.sd * .01, y, 3.5], [xs - b.sd * .01, y + 4.2, 3.5], [xs - b.sd * .01, y + 4.2, 3.6], [xs - b.sd * .01, y, 3.6]], mc);
      fillP(c, C, [[xs, y - .2, 4.85], [xs, y + 4.4, 4.85], [xs, y + 4.4, 5.45], [xs, y - .2, 5.45]], q < .55 ? mixc(q < .2 ? '#ffffff' : '#ffe2b0', HAZE, fk * .5, .9) : mixc('#2a1e1a', HAZE, fk));
      fillP(c, C, [[xs, y - .3, 4.7], [xs, y + 4.5, 4.7], [xs - b.sd * 1.1, y + 4.5, 4.55], [xs - b.sd * 1.1, y - .3, 4.55]], mixc(q < .5 ? '#6a2a24' : '#24303a', HAZE, fk));
    }
    if (sw && sz > 3) { const m = P5(C, [x - b.sd * .3, y + 2.1, 2.5]); if (m) glow(c, m[0], m[1], 3.2 * C.f / m[2], '#ffb066', .35 * (1 - fk)); }
  }
  if (b.tower) {     // башенка со шпилем на углу
    const ty = b.y0 + 2, tx0 = x - b.sd * 1, tx1 = x - b.sd * 9;
    fillP(c, C, [[tx0, ty, b.h], [tx0, ty + 8, b.h], [tx0, ty + 8, b.h + 9], [tx0, ty, b.h + 9]], mixc(shade(b.col, .3), HAZE, fk));
    const a = P5(C, [tx0, ty, b.h + 9]), bb = P5(C, [tx0, ty + 8, b.h + 9]), tp = P5(C, [tx0, ty + 4, b.h + 24]);
    if (a && bb && tp) { poly(c, [a, bb, tp]); c.fillStyle = mixc(shade(b.col, .32), HAZE, fk); c.fill();
      c.save(); c.globalCompositeOperation = 'lighter'; poly(c, [a, [(a[0] + bb[0]) / 2, (a[1] + bb[1]) / 2], tp]); c.fillStyle = 'rgba(255,190,120,.10)'; c.fill(); c.restore();
      const st = P5(C, [tx0, ty + 4, b.h + 24.5]); if (st) glow(c, st[0], st[1], Math.max(2, .9 * C.f / st[2]), '#ff4030', .7); }
  }
}
function carBox(c, C, x, y, col, len = 4.6, wid = 1.85, hgt = 1.42) {
  const x0 = x - wid / 2, x1 = x + wid / 2, y0 = y - len / 2, y1 = y + len / 2, fk = fogK(Math.max(1, toC(C, [x, y, 1])[2]));
  const body = mixh(col, HAZE, fk * .8);
  fillP(c, C, [[x0, y0, .3], [x1, y0, .3], [x1, y0, hgt * .75], [x0, y0, hgt * .75]], shade(body, .55));
  const sd = Math.sign(C.E[0] - x) || 1, xs = sd > 0 ? x1 : x0;
  fillP(c, C, [[xs, y0, .3], [xs, y1, .3], [xs, y1, hgt * .75], [xs, y0, hgt * .75]], shade(body, .75));
  fillP(c, C, [[x0, y0, hgt * .75], [x1, y0, hgt * .75], [x1, y1, hgt * .75], [x0, y1, hgt * .75]], shade(body, .9));
  fillP(c, C, [[x0 + .15, y0 + 1.1, hgt * .75], [x1 - .15, y0 + 1.1, hgt * .75], [x1 - .2, y0 + 1.4, hgt], [x0 + .2, y0 + 1.4, hgt]], '#0a0c12');
  fillP(c, C, [[x0 + .2, y0 + 1.4, hgt], [x1 - .2, y0 + 1.4, hgt], [x1 - .2, y1 - 1.3, hgt], [x0 + .2, y1 - 1.3, hgt]], shade(body, 1.1));
}
function lights5(c, C, x, y, v, len, tail, k = 1) {
  const back = y - len / 2, front = y + len / 2;
  c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
  const pairs = tail ? [[x - .7, back, .85, '#ff2a1c'], [x + .7, back, .85, '#ff2a1c']] : [[x - .68, back, .7, '#fff0d0'], [x + .68, back, .7, '#fff0d0']];
  for (const [lx, ly, lz, col] of pairs) {
    const p = P5(C, [lx, ly, lz]); if (!p) continue;
    const q = P5(C, [lx, ly - v * .3, lz]);
    const w = Math.max(1.5, .2 * C.f / p[2]);
    if (q && Math.abs(v) > .5) { c.strokeStyle = lgrad(c, p[0], p[1], q[0], q[1], [[0, rgba(col, Math.min(1, .5 * k))], [1, rgba(col, 0)]]); c.lineWidth = w * .6; c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); c.stroke(); }
    glow(c, p[0], p[1], Math.max(4, 1.3 * C.f / p[2]), col, .8 * k);
    reflGlow(c, C, [lx, ly], lz, col, .45 * k, .35, 4);
  }
  c.restore();
}
function lamps5(c, C, pass) {
  for (let y = -10; y < 1100; y += 30) for (const sd of [-1, 1]) {
    const x = sd * 15.7, hx = x - sd * 3.2;
    if (pass === 0) {   // лужи света на асфальте и отражения
      const p = P5(C, [hx, y, 0]); if (!p) continue;
      const rx = 8.5 * C.f / p[2];
      c.save(); c.globalCompositeOperation = 'lighter';
      c.translate(p[0], p[1]); c.scale(1, .45);
      c.fillStyle = rgrad(c, 0, 0, 0, rx, [[0, 'rgba(255,190,110,.30)'], [.5, 'rgba(255,190,110,.10)'], [1, 'rgba(255,190,110,0)']]);
      c.beginPath(); c.arc(0, 0, rx, 0, 7); c.fill(); c.restore();
      reflGlow(c, C, [hx, y], 10.6, '#ffc27a', .42, 1.1, 3.5);
      continue;
    }
    const a = P5(C, [x, y, 0]), b = P5(C, [x, y, 10.75]), h = P5(C, [hx, y, 10.6]);
    if (!a || !b || !h || a[2] < 4) continue;
    const w = Math.max(1, .13 * C.f / a[2]), fk = fogK(a[2]);
    c.strokeStyle = mixc('#0c0d12', HAZE, fk * .8); c.lineWidth = w; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(h[0], h[1]); c.stroke();
    glow(c, h[0], h[1], Math.max(5, 2.4 * C.f / h[2]), '#ffcf8a', .95);
    glow(c, h[0], h[1], Math.max(2, .45 * C.f / h[2]), '#fff4dc', 1);
    // конус света
    const g0 = P5(C, [hx - 3.5, y, 0]), g1 = P5(C, [hx + 3.5, y, 0]);
    if (g0 && g1) { c.save(); c.globalCompositeOperation = 'lighter'; poly(c, [h, g0, g1]); c.fillStyle = lgrad(c, h[0], h[1], h[0], g0[1], [[0, 'rgba(255,200,130,.10)'], [1, 'rgba(255,200,130,0)']]); c.fill(); c.restore(); }
  }
}
function vadimBack(c, C, t) {
  const fp = P5(C, [11.7, -.6, 0]), hp = P5(C, [11.7, -.6, 1.8]); if (!fp || !hp) return;
  const hh = fp[1] - hp[1], s = hh, x = fp[0], y = fp[1];
  const L = (a, b) => [x + a * s, y + b * s];
  const sway = Math.sin(t * 7) * .01;
  // пятно света от фонаря вокруг него и длинная тень от фар машины
  c.save(); c.globalCompositeOperation = 'lighter';
  c.translate(x, y); c.scale(1, .45);   // градиент — уже в сдвинутых координатах
  c.fillStyle = rgrad(c, 0, 0, 0, 2.3 * s, [[0, 'rgba(255,196,120,.5)'], [.45, 'rgba(255,196,120,.16)'], [1, 'rgba(255,196,120,0)']]);
  c.beginPath(); c.arc(0, 0, 2.3 * s, 0, 7); c.fill(); c.restore();
  const sh0 = P5(C, [11.7, -.6, 0]), sh1 = P5(C, [10.9, -3.4, 0]);
  if (sh0 && sh1) { c.strokeStyle = lgrad(c, sh0[0], sh0[1], sh1[0], sh1[1], [[0, 'rgba(0,0,0,.5)'], [1, 'rgba(0,0,0,0)']]); c.lineWidth = .14 * s; c.lineCap = 'round'; c.beginPath(); c.moveTo(sh0[0], sh0[1]); c.lineTo(sh1[0], sh1[1]); c.stroke(); }
  c.fillStyle = 'rgba(0,0,0,.45)'; ell(c, x, y + .01 * s, .13 * s, .035 * s); c.fill();
  const P = [
    { k: 'cap', a: L(-.055, -.5), b: L(-.07, -.03), w0: .085 * s, w1: .07 * s, col: '#12151c' },
    { k: 'cap', a: L(.055, -.5), b: L(.07, -.03), w0: .085 * s, w1: .07 * s, col: '#12151c' },
    { k: 'ell', x: L(-.075, 0)[0], y: L(0, -.015)[1], rx: .05 * s, ry: .025 * s, col: '#060606' },
    { k: 'ell', x: L(.075, 0)[0], y: L(0, -.015)[1], rx: .05 * s, ry: .025 * s, col: '#060606' },
    { k: 'poly', smooth: true, col: '#191d27', pts: [L(-.14, -.81), L(.14, -.81), L(.115, -.47), L(-.115, -.47)] },
    { k: 'cap', a: L(-.13, -.79), b: L(-.25 + sway, -.93), w0: .07 * s, w1: .06 * s, col: '#191d27' },
    { k: 'cap', a: L(.13, -.79), b: L(.25 - sway, -.93), w0: .07 * s, w1: .06 * s, col: '#191d27' },
    { k: 'cap', a: L(-.25 + sway, -.93), b: L(-.05, -.97), w0: .06 * s, w1: .05 * s, col: '#191d27' },
    { k: 'cap', a: L(.25 - sway, -.93), b: L(.05, -.97), w0: .06 * s, w1: .05 * s, col: '#191d27' },
    { k: 'cap', a: L(0, -.82), b: L(0, -.86), w0: .07 * s, w1: .06 * s, col: '#3a2a24' },
    { k: 'ell', x: L(0, 0)[0], y: L(0, -.915)[1], rx: .062 * s, ry: .072 * s, col: '#140e0b' },
    { k: 'ell', x: L(-.045, 0)[0], y: L(0, -.965)[1], rx: .04 * s, ry: .022 * s, col: '#b08068' },
    { k: 'ell', x: L(.045, 0)[0], y: L(0, -.965)[1], rx: .04 * s, ry: .022 * s, col: '#b08068' },
  ];
  // свет витрин справа — кромка только с одной стороны: силуэт цветом света, сдвинутый к источнику, потом тело
  c.save(); c.globalAlpha = .85; c.translate(Math.max(1, .012 * s), -Math.max(.5, .004 * s));
  for (const p of P) { primPath(c, p); c.fillStyle = '#ffc888'; c.fill(); }
  c.restore();
  drawPrims(c, P, '#ffc888', 0);
  c.save(); c.globalAlpha = .18; c.translate(0, 2 * y); c.scale(1, -1); drawPrims(c, P, '#ffc888', 0); c.restore();
}
function S5draw(c, t) {
  const u = clamp((t - T_CUT3) / (T_END - T_CUT3)), e = eo(u);
  const E = V3.lerp([9.6, -9.6, 2.6], [8.2, -23, 14.5], e), T = V3.lerp([12.4, 8, 1.1], [8.8, 72, 0], eio(u));
  const C = cam5(E, T, lerp(1080, 1260, u));
  sky5(c, C); tower5(c, C); ground5(c, C); lamps5(c, C, 0);
  // отражения витрин на тротуаре
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const b of CITY.B) for (let y = b.y0 + 4; y < b.y1 - 2; y += 6.5) if (y < 500) streak(c, C, [b.sd * 21.8, y], 3, 2.4, '#ffb36a', .16);
  c.restore();
  const Bs = CITY.B.slice().sort((a, b) => toC(C, [b.sd * 22, (b.y0 + b.y1) / 2, 0])[2] - toC(C, [a.sd * 22, (a.y0 + a.y1) / 2, 0])[2]);
  for (const b of Bs) building5(c, C, b);
  // машины (дальние — первыми)
  const cars = CITY.cars.map(k => { let y = k.y0 + k.v * (t - 4); if (!k.parked) y = ((y + 80) % 960 + 960) % 960 - 80; return { ...k, y }; });
  const yh = 2.0 + .5 * 7.5 * Math.pow(Math.max(0, t - 3.22), 2);
  cars.push({ x: 13.2, y: yh + 2.3, v: 7.5 * (t - 3.22), col: '#0b0c10', hero: true });
  cars.sort((a, b) => toC(C, [b.x, b.y, 0])[2] - toC(C, [a.x, a.y, 0])[2]);
  for (const k of cars) {
    const z = toC(C, [k.x, k.y, 0])[2]; if (z < 7) continue;   // машина у самой камеры закрыла бы весь кадр
    carBox(c, C, k.x, k.y, k.col);
    if (k.v >= 0) lights5(c, C, k.x, k.y, k.v, 4.6, true, k.hero ? 1.6 : k.parked ? .3 : 1);
    if (k.v < 0) { c.save(); lights5(c, C, k.x, k.y + 4.6, k.v, 4.6, false, 1); c.restore(); }
  }
  vadimBack(c, C, t);
  lamps5(c, C, 1);
  // дождь и дымка
  rainStreaks(c, t, 160, 12, .2, 80, .12, [0, 0, W, H], 1, 2.6);
  c.fillStyle = lgrad(c, 0, 0, 0, H, [[0, 'rgba(40,50,90,0)'], [.45, 'rgba(60,60,100,.12)'], [1, 'rgba(10,12,20,.2)']]); c.fillRect(0, 0, W, H);
}
