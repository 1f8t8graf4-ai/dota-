// «Завтра» · плоская версия: общие помощники (цвет, формы, зерно, смаз, фигуры людей).
'use strict';
const W = 1080, H = 1920, FPS = 30;
const T_SLAM = 0.13, T_WHIP0 = 1.80, T_WHIP1 = 2.15, T_CUT2 = 3.10, T_GO = 3.12, T_CUT3 = 4.10, T_END = 5.0;
const CV = document.getElementById('c'), X = CV.getContext('2d');

const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
const lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const eio = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const eo = t => 1 - Math.pow(1 - clamp(t), 3);
const ei = t => Math.pow(clamp(t), 3);
function R(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function mk(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function hx(h) { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
function rgba(h, a = 1) { const [r, g, b] = hx(h); return `rgba(${r},${g},${b},${a})`; }
function mixc(h1, h2, t, a = 1) {
  const A = hx(h1), B = hx(h2);
  return `rgba(${Math.round(lerp(A[0], B[0], t))},${Math.round(lerp(A[1], B[1], t))},${Math.round(lerp(A[2], B[2], t))},${a})`;
}
function mixh(h1, h2, t) {
  const A = hx(h1), B = hx(h2), f = v => Math.round(clamp(v, 0, 255)).toString(16).padStart(2, '0');
  return '#' + f(lerp(A[0], B[0], t)) + f(lerp(A[1], B[1], t)) + f(lerp(A[2], B[2], t));
}
function shade(h, k) { const [r, g, b] = hx(h), f = v => Math.round(clamp(v * k, 0, 255)).toString(16).padStart(2, '0'); return '#' + f(r) + f(g) + f(b); }
function glow(c, x, y, r, col, a = 1) {
  if (r < .5) return;
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(.25, rgba(col, a * .5)); g.addColorStop(.6, rgba(col, a * .12)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r);
}
function ell(c, x, y, rx, ry, rot = 0) { c.beginPath(); c.ellipse(x, y, Math.max(.1, rx), Math.max(.1, ry), rot, 0, Math.PI * 2); }
function poly(c, pts, close = true) { c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); if (close) c.closePath(); }
// гладкий замкнутый контур через точки (Catmull–Rom → Безье)
function spath(c, P, closed = true, k = .5, start = true) {
  const n = P.length; if (start) c.beginPath();
  const g = i => closed ? P[(i + n) % n] : P[clamp(i, 0, n - 1)];
  c.moveTo(P[0][0], P[0][1]);
  const last = closed ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3,
      p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3, p2[0], p2[1]);
  }
  if (closed) c.closePath();
}
function lgrad(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); for (const [o, col] of stops) g.addColorStop(o, col); return g; }
function rgrad(c, x, y, r0, r1, stops, x1, y1) { const g = c.createRadialGradient(x, y, r0, x1 ?? x, y1 ?? y, r1); for (const [o, col] of stops) g.addColorStop(o, col); return g; }

// --- зерно и виньетка
const GRAIN = mk(512, 512);
{ const g = GRAIN.getContext('2d'), im = g.createImageData(512, 512), r = R(7);
  for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (r() - .5) * 230; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0); }
function post(c, t, grain = .06, vig = .5) {
  const r = R(Math.floor(t * FPS) * 13 + 1);
  c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = grain;
  const ox = -Math.floor(r() * 512), oy = -Math.floor(r() * 512);
  for (let y = oy; y < H; y += 512) for (let x = ox; x < W; x += 512) c.drawImage(GRAIN, x, y);
  c.restore();
  c.fillStyle = rgrad(c, W / 2, H * .47, H * .3, H * .8, [[0, 'rgba(0,0,0,0)'], [1, `rgba(0,0,0,${vig})`]]);
  c.fillRect(0, 0, W, H);
}

// --- смаз: среднее K копий (точное среднее через альфу 1/(k+1))
const ACC = mk(W, H), ACX = ACC.getContext('2d'), TMP = mk(W, H), TMX = TMP.getContext('2d');
function smear(dst, drawAt, K, dx, dy) {
  ACX.setTransform(1, 0, 0, 1, 0, 0); ACX.globalAlpha = 1; ACX.clearRect(0, 0, W, H);
  for (let k = 0; k < K; k++) {
    const s = K === 1 ? 0 : k / (K - 1) - .5;
    TMX.setTransform(1, 0, 0, 1, 0, 0); TMX.globalAlpha = 1; TMX.fillStyle = '#000'; TMX.fillRect(0, 0, W, H);
    drawAt(TMX, s * dx, s * dy);
    ACX.globalAlpha = 1 / (k + 1); ACX.drawImage(TMP, 0, 0);
  }
  ACX.globalAlpha = 1; dst.drawImage(ACC, 0, 0);
}

// --- дождь в кадре (полосы)
function rainStreaks(c, t, n, seed, a, len, ang, area, wmin = 1, wmax = 2.4, col = '#cfe0ff') {
  const r = R(seed); c.save(); c.lineCap = 'round';
  const [x0, y0, x1, y1] = area || [0, 0, W, H], hh = y1 - y0 + len * 2, sp = 2600;
  for (let i = 0; i < n; i++) {
    const x = x0 + r() * (x1 - x0 + 300) - 150, ph = r(), w = lerp(wmin, wmax, r()), aa = a * (.4 + .6 * r());
    const y = y0 - len + ((ph * hh + t * sp * (.8 + .4 * r())) % hh);
    const dx = Math.sin(ang) * len, dy = Math.cos(ang) * len;
    c.strokeStyle = rgba(col, aa); c.lineWidth = w;
    c.beginPath(); c.moveTo(x + (y - y0) * Math.tan(ang), y); c.lineTo(x + (y - y0) * Math.tan(ang) + dx, y + dy); c.stroke();
  }
  c.restore();
}

// --- люди: примитивы в два прохода (сначала кромка света — силуэт шире, потом тело) — свет только по внешнему контуру
// prim: {k:'cap', a:[x,y], b:[x,y], w0, w1, col} | {k:'poly', pts, col} | {k:'ell', x,y,rx,ry,rot,col}
function capPath(c, a, b, w0, w1) {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, ang = Math.atan2(dy, dx);
  c.beginPath();
  c.moveTo(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2); c.lineTo(b[0] + nx * w1 / 2, b[1] + ny * w1 / 2);
  c.arc(b[0], b[1], w1 / 2, ang + Math.PI / 2, ang - Math.PI / 2, true);
  c.lineTo(a[0] - nx * w0 / 2, a[1] - ny * w0 / 2);
  c.arc(a[0], a[1], w0 / 2, ang - Math.PI / 2, ang + Math.PI / 2, true);
  c.closePath();
}
function primPath(c, p, grow = 0) {
  if (p.k === 'cap') capPath(c, p.a, p.b, p.w0 + 2 * grow, p.w1 + 2 * grow);
  else if (p.k === 'ell') ell(c, p.x, p.y, p.rx + grow, p.ry + grow, p.rot || 0);
  else if (p.k === 'poly') { if (p.smooth) spath(c, p.pts, true, .5); else poly(c, p.pts); }
}
function drawPrims(c, prims, rimCol, rimW, rimA = 1) {
  if (rimW > 0) {
    c.save(); c.globalAlpha = rimA; c.fillStyle = rimCol; c.strokeStyle = rimCol; c.lineJoin = 'round';
    for (const p of prims) { if (p.norim) continue; primPath(c, p, p.k === 'poly' ? 0 : rimW); c.fill(); if (p.k === 'poly') { c.lineWidth = rimW * 2; c.stroke(); } }
    c.restore();
  }
  for (const p of prims) { primPath(c, p); c.fillStyle = p.col; c.fill(); }
}

// поза человека в профиль (смотрит вправо): углы от вертикали вниз, радианы; длины в «головах» h
// o: {x,y — стопы опорной ноги на земле, h — высота головы в px, lean, neck, hip:[th,sh] для ближней/дальней ноги, arm:[up,lo] ...}
function figSide(o) {
  const h = o.h, P = [];
  const L = { th: 1.95 * h, sh: 1.9 * h, ua: 1.45 * h, fa: 1.3 * h, torso: 2.55 * h, foot: .9 * h };
  const dir = (a, l) => [Math.sin(a) * l, Math.cos(a) * l];
  // таз: от опорной стопы вверх по ноге
  const sup = o.legN, fA = sup[1], tA = sup[0];
  const knee = [o.x - dir(fA, L.sh)[0], o.y - .12 * h - dir(fA, L.sh)[1]];
  const hip = [knee[0] - dir(tA, L.th)[0], knee[1] - dir(tA, L.th)[1]];
  const leg = (ang) => { const k = [hip[0] + dir(ang[0], L.th)[0], hip[1] + dir(ang[0], L.th)[1]]; const a = [k[0] + dir(ang[1], L.sh)[0], k[1] + dir(ang[1], L.sh)[1]]; return [k, a]; };
  const [kF, aF] = leg(o.legF), [kN, aN] = [knee, [o.x, o.y - .12 * h]];
  const lean = o.lean || 0, sh = [hip[0] + Math.sin(lean) * L.torso, hip[1] - Math.cos(lean) * L.torso];
  const neckTop = [sh[0] + Math.sin(lean + (o.neck || 0)) * .55 * h, sh[1] - Math.cos(lean + (o.neck || 0)) * .55 * h];
  const head = [neckTop[0] + Math.sin(lean + (o.neck || 0)) * .5 * h, neckTop[1] - Math.cos(lean + (o.neck || 0)) * .5 * h];
  const arm = (a) => { const s0 = [sh[0] - .05 * h, sh[1] + .18 * h]; const e = [s0[0] + dir(a[0], L.ua)[0], s0[1] + dir(a[0], L.ua)[1]]; const w = [e[0] + dir(a[1], L.fa)[0], e[1] + dir(a[1], L.fa)[1]]; return [s0, e, w]; };
  const [sF, eF, wF] = arm(o.armF), [sN, eN, wN] = arm(o.armN);
  const suitF = o.suitF, suit = o.suit, skin = o.skin, shoe = o.shoe, skinF = o.skinF || skin;
  const footP = (a, toe) => ({ k: 'poly', smooth: true, col: toe, pts: [[a[0] - .28 * h, a[1] - .12 * h], [a[0] + .2 * h, a[1] - .16 * h], [a[0] + .62 * h, a[1] - .02 * h], [a[0] + .64 * h, a[1] + .12 * h], [a[0] - .3 * h, a[1] + .12 * h]] });
  // дальние рука и нога — темнее
  P.push({ k: 'cap', a: hip, b: kF, w0: .78 * h, w1: .6 * h, col: suitF });
  P.push({ k: 'cap', a: kF, b: aF, w0: .6 * h, w1: .46 * h, col: suitF });
  P.push(footP(aF, shade(shoe, .7)));
  P.push({ k: 'cap', a: sF, b: eF, w0: .55 * h, w1: .46 * h, col: suitF });
  P.push({ k: 'cap', a: eF, b: wF, w0: .46 * h, w1: .38 * h, col: suitF });
  P.push({ k: 'ell', x: wF[0] + dir(o.armF[1], .32 * h)[0], y: wF[1] + dir(o.armF[1], .32 * h)[1], rx: .19 * h, ry: .3 * h, rot: -o.armF[1], col: skinF });
  // корпус: пиджак — трапеция от плеч к тазу
  const bx = Math.cos(lean), by = Math.sin(lean);
  P.push({ k: 'poly', smooth: true, col: suit, pts: [
    [sh[0] - .55 * h * bx, sh[1] - .55 * h * by + .1 * h], [sh[0] + .5 * h * bx, sh[1] + .5 * h * by + .05 * h],
    [hip[0] + .52 * h * bx, hip[1] + .52 * h * by + .45 * h], [hip[0] - .5 * h * bx, hip[1] - .5 * h * by + .45 * h]] });
  P.push({ k: 'cap', a: [sh[0], sh[1] + .1 * h], b: neckTop, w0: .5 * h, w1: .42 * h, col: skin });
  // голова в профиль: череп + лицо вперёд, нос
  P.push({ k: 'ell', x: head[0], y: head[1], rx: .46 * h, ry: .56 * h, rot: lean * .5, col: skin });
  P.push({ k: 'poly', smooth: true, col: skin, pts: [[head[0] + .2 * h, head[1] - .3 * h], [head[0] + .52 * h, head[1] - .05 * h], [head[0] + .62 * h, head[1] + .1 * h], [head[0] + .5 * h, head[1] + .22 * h], [head[0] + .46 * h, head[1] + .4 * h], [head[0] + .2 * h, head[1] + .5 * h], [head[0], head[1] + .3 * h]] });
  // волосы
  P.push({ k: 'poly', smooth: true, col: o.hair, pts: [[head[0] - .5 * h, head[1] + .1 * h], [head[0] - .48 * h, head[1] - .35 * h], [head[0] - .1 * h, head[1] - .62 * h], [head[0] + .38 * h, head[1] - .5 * h], [head[0] + .46 * h, head[1] - .3 * h], [head[0] + .1 * h, head[1] - .28 * h], [head[0] - .12 * h, head[1] + .02 * h], [head[0] - .3 * h, head[1] + .2 * h]] });
  // ближняя нога
  P.push({ k: 'cap', a: hip, b: kN, w0: .8 * h, w1: .62 * h, col: suit });
  P.push({ k: 'cap', a: kN, b: aN, w0: .62 * h, w1: .48 * h, col: suit });
  P.push(footP(aN, shoe));
  // ближняя рука
  P.push({ k: 'cap', a: sN, b: eN, w0: .58 * h, w1: .48 * h, col: suit });
  P.push({ k: 'cap', a: eN, b: wN, w0: .48 * h, w1: .4 * h, col: suit });
  P.push({ k: 'ell', x: wN[0] + dir(o.armN[1], .34 * h)[0], y: wN[1] + dir(o.armN[1], .34 * h)[1], rx: .2 * h, ry: .32 * h, rot: -o.armN[1], col: skin });
  return { prims: P, head, sh, hip, wN, aN, aF };
}
function lerpPose(A, B, t) {
  const o = {};
  for (const k in A) {
    if (Array.isArray(A[k])) o[k] = A[k].map((v, i) => typeof v === 'number' ? lerp(v, B[k][i], t) : v);
    else if (typeof A[k] === 'number') o[k] = lerp(A[k], B[k], t);
    else o[k] = A[k];
  }
  return o;
}
function poseAt(keys, t) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) if (t < keys[i + 1][0]) return lerpPose(keys[i][1], keys[i + 1][1], eio((t - keys[i][0]) / (keys[i + 1][0] - keys[i][0])));
  return keys[keys.length - 1][1];
}
