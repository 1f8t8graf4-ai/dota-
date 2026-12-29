// «Как бить»: вид сбоку, время идёт от 0 до 1. Всё считается от времени, поэтому можно мотать в обе стороны.
(function () {
  'use strict';
  const TAU = Math.PI * 2, clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a + (b - a) * k;
  const W = 11; let H = 5.6; // мир в километрах; высота своя у каждой сцены

  // точки [время, x, y]; между ними плавная кривая
  function track(pts, t) {
    let i = 0; while (i < pts.length - 2 && t > pts[i + 1][0]) i++;
    const p1 = pts[i], p2 = pts[i + 1], p0 = pts[i - 1] || p1, p3 = pts[i + 2] || p2, d = p2[0] - p1[0], k = clamp((t - p1[0]) / d, 0, 1), k2 = k * k, k3 = k2 * k;
    const f = a => { const m1 = p2 === p0 ? 0 : (p2[a] - p0[a]) / (p2[0] - p0[0]) * d, m2 = p3 === p1 ? 0 : (p3[a] - p1[a]) / (p3[0] - p1[0]) * d; return (2 * k3 - 3 * k2 + 1) * p1[a] + (k3 - 2 * k2 + k) * m1 + (-2 * k3 + 3 * k2) * p2[a] + (k3 - k2) * m2; };
    return [f(1), f(2)];
  }
  const TK = 8.2, G = .32; // где стоит танк и земля
  const S = {
    fnf: { h: 4.3, p: [[0, -.6, 3], [.2, 1, 3.05], [.42, 2.9, 3], [.53, 3.8, 2.8], [.64, 4.15, 2.15], [.76, 3.3, 1.55], [1, .1, 1.35]], go: .42, hit: .8, st: [0, .13, .28, .42], drive: .5, sam: 1, eye: [.13, .42], w: 'missile', arc: .5 },
    tv: { h: 5.5, p: [[0, -.6, 4.3], [.2, 1.1, 4.35], [.38, 2.9, 4.35], [.5, 3.9, 4.2], [.6, 4.2, 3.6], [.72, 3.4, 3], [1, .1, 2.7]], go: .38, hit: .84, st: [0, .14, .38, .5], sam: 1, eye: [.14, .38], w: 'bomb', arc: .2 },
    laser: { h: 4.1, p: [[0, -.6, 3], [.2, 1.1, 3], [.36, 2.6, 2.85], [.7, 5.3, 1.75], [.78, 5.7, 1.35], [.87, 5.2, .95], [1, 3.4, .8]], go: .36, hit: .7, st: [0, .36, .46, .7], beam: [.12, .7], w: 'missile', arc: .15 },
    pod: { h: 5.8, p: [[0, -.6, 4.2], [.2, 1.3, 4.2], [.36, 3, 4.2], [.52, 4.4, 4.25], [.62, 4.75, 4.45], [.74, 4, 4.7], [1, 1.2, 4.6]], go: .36, hit: .8, st: [0, .12, .36, .52], beam: [.12, .8], w: 'bomb', arc: .1, sam: 1 },
    gps: { h: 5.9, p: [[0, -.6, 4.3], [.2, 1.3, 4.55], [.34, 2.8, 4.65], [.44, 3.6, 4.6], [.52, 3.8, 4.2], [.62, 3, 3.8], [1, -.4, 3.4]], go: .34, hit: .86, st: [0, .1, .34, .5], mark: .08, w: 'glide', arc: .9, sam: 1 },
    pop: { h: 2.95, p: [[0, -.6, .75], [.22, 2, .68], [.34, 3.4, .9], [.44, 4.5, 1.65], [.52, 5.3, 1.85], [.6, 6, 1.45], [.68, 6.6, 1.05], [.76, 6.6, .8], [.86, 5.6, .72], [1, 3.4, .75]], go: .58, hit: .7, st: [0, .5, .58, .72], w: 'salvo', arc: 0, hill: 1 },
    dive: { h: 3.6, p: [[0, -.6, 2.7], [.28, 2.6, 2.65], [.42, 4.3, 2.2], [.58, 6.1, 1.4], [.68, 7.2, 1.12], [.78, 8.4, 1.2], [1, 11.5, 1.7]], go: .56, hit: .74, st: [0, .3, .56, .72], w: 'pair', arc: 0, fall: 1 },
    low: { h: 2.8, p: [[0, -.6, 1.2], [.3, 3, 1.1], [.5, 5.4, 1], [.7, 7.8, 1], [1, 11.6, 1.5]], go: .48, hit: .7, st: [0, .48, .58, .74], w: 'cluster', arc: 0, fall: 1 },
    arm: { h: 4.7, p: [[0, -.6, 3.2], [.2, 1, 3.2], [.38, 2.4, 3.15], [.5, 3, 2.5], [.6, 2.6, 1.6], [.74, 1.4, 1.1], [1, -.6, .9]], go: .38, hit: .78, st: [0, .12, .26, .42], w: 'missile', arc: 1.1, sam: 1, radar: 1, atSam: 1 },
    sea: { h: 3, p: [[0, -.6, 1.6], [.3, 1.8, 1.4], [.42, 2.8, 1.3], [.55, 3.4, 1.1], [.7, 2.4, .9], [1, -.4, .9]], go: .42, hit: .84, st: [0, .2, .42, .55], w: 'missile', arc: -.5, sea: 1 },
    ir: { h: 5.6, air: 1, p: [[0, -.6, 1.9], [.3, 1.9, 2.4], [.5, 3.7, 2.8], [.7, 5.1, 3.2], [.85, 5.7, 3.9], [1, 5.9, 4.9]], e: [[0, 3.2, 2.7], [.3, 5, 3], [.76, 8, 3.2], [1, 9.4, 3]], go: .48, hit: .76, st: [0, .2, .48, .74], eye: [.2, .48], w: 'missile', arc: .1 },
    sarh: { h: 4.9, air: 1, p: [[0, -.6, 3.3], [.3, 1.4, 3.45], [.6, 2.9, 3.35], [.8, 3.5, 2.9], [1, 3.2, 2]], e: [[0, 11.6, 2.9], [.72, 7.4, 3], [1, 6, 1.5]], go: .28, hit: .72, st: [0, .28, .42, .72], cone: [.1, .72], w: 'missile', arc: .35 },
    arh: { h: 5.3, air: 1, p: [[0, -.6, 4], [.28, 1.5, 4.2], [.44, 2.4, 4], [.54, 2.5, 3.3], [.68, 1.6, 2.5], [1, -.7, 2.1]], e: [[0, 11.6, 3], [.76, 7, 3.1], [1, 5.4, 1.6]], go: .26, hit: .76, st: [0, .26, .46, .58], cone: [.08, .48], own: [.48, .76], w: 'missile', arc: .55 }
  };
  const K = { agi: 'fnf', agt: 'fnf', gbt: 'tv', agl: 'laser', beam: 'laser', cmd: 'laser', gbl: 'pod', gbs: 'gps', rk: 'pop', bm: 'dive', np: 'low', cl: 'low', arm: 'arm', ash: 'sea', tp: 'sea', ir: 'ir', sarh: 'sarh', arh: 'arh', cmd_aa: 'ir' };

  const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const mix = (a, b, k) => 'rgb(' + a.map((v, i) => Math.round(lerp(v, b[i], k))).join() + ')';
  const rnd = i => { const x = Math.sin(i * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };

  window.Attack = function (canvas, o) {
    const c = canvas.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let kind = o.kind, s = S[K[kind]], t = 0, run = false, raf = 0, last = 0, w = 0, h = 0, dpr = 1, col = {}, seen = false, held = false, hold = 0;
    const X = x => x / W * w, Y = y => h - y / H * h * .98, unit = () => clamp(w / 740, .62, 1.7);

    function paint() { const st = getComputedStyle(canvas), g = hex((st.getPropertyValue('--g').trim() || '#E9B83A')), dark = [16, 18, 15], lite = [255, 255, 255]; col = { sky: mix(g, lite, .1), sun: mix(g, lite, .26), h1: mix(g, dark, .09), h2: mix(g, dark, .2), h3: mix(g, dark, .34), gr: mix(g, dark, .56), ink: mix(g, dark, .9), soft: mix(g, dark, .45), lite: mix(g, lite, .86), hot: '#FF5A1F', beam: '#E4122B' }; }
    function size() { const r = canvas.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(devicePixelRatio || 1, 2); w = r.width; h = r.height; canvas.width = w * dpr; canvas.height = h * dpr; paint(); draw(); }

    const ridge = (base, amp, f, seed, fill) => { c.fillStyle = fill; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w + 12; x += 12) { const k = x / w * f + seed; c.lineTo(x, Y(base + amp * (Math.sin(k) * .6 + Math.sin(k * 2.3 + 1.7) * .28 + Math.sin(k * 5.1) * .12))); } c.lineTo(w, h); c.fill(); };

    function jet(x, y, a, sc, fill, roll) {
      c.save(); c.translate(x, y); c.rotate(-a); c.scale(sc, sc * roll); c.fillStyle = fill;
      c.beginPath(); c.moveTo(46, 1); c.quadraticCurveTo(34, -5, 22, -6.500); c.quadraticCurveTo(15, -11.500, 5, -8.500); c.lineTo(-18, -7); c.lineTo(-32, -23); c.lineTo(-40, -23); c.lineTo(-36, -5.500); c.lineTo(-44, -3); c.lineTo(-44, 3); c.lineTo(-10, 6); c.quadraticCurveTo(28, 6, 46, 1); c.fill();
      c.fillStyle = col.lite; c.globalAlpha = .85; c.beginPath(); c.moveTo(21, -6); c.quadraticCurveTo(14, -10.500, 6, -7.800); c.lineTo(9, -5.500); c.closePath(); c.fill(); c.globalAlpha = 1;
      c.fillStyle = fill; c.beginPath(); c.moveTo(12, 1); c.lineTo(-16, 5.500); c.lineTo(-26, 12); c.lineTo(-14, 12.500); c.closePath(); c.fill();
      c.restore();
    }
    const ang = (pts, k) => { const a = track(pts, Math.max(0, k - .006)), b = track(pts, Math.min(1, k + .006)); return Math.atan2((b[1] - a[1]) / H * h, (b[0] - a[0]) / W * w); };
    function plane(pts, k, fill, sc) { const q = track(pts, k), a = ang(pts, k), r = Math.cos(a), roll = r === 0 ? .15 : Math.sign(r) * clamp(Math.abs(r) * 2.2, .2, 1); jet(X(q[0]), Y(q[1]), a, sc, fill, roll); return q; }

    function tank(x, dead, u, flip) {
      const px = X(x), py = Y(G); c.save(); c.translate(px, py); c.scale(u * (flip ? -1 : 1), u); c.fillStyle = dead ? col.ink : col.ink;
      c.beginPath(); c.roundRect(-30, -13, 60, 13, 6); c.fill(); c.beginPath(); c.moveTo(-30, -12); c.lineTo(-24, -20); c.lineTo(26, -20); c.lineTo(33, -12); c.fill();
      c.save(); if (dead) { c.translate(-6, -3); c.rotate(-.24); } c.beginPath(); c.moveTo(-15, -20); c.lineTo(-10, -30); c.lineTo(12, -30); c.lineTo(17, -20); c.fill(); c.fillRect(-48, -27, 36, 3.500); c.restore();
      c.fillStyle = col.gr; for (let i = -22; i <= 22; i += 11) { c.beginPath(); c.arc(i, -6, 3.600, 0, TAU); c.fill(); } c.restore();
    }
    function sam(x, u, dead) {
      const px = X(x), py = Y(G); c.save(); c.translate(px, py); c.scale(u, u); c.fillStyle = col.ink; c.beginPath(); c.roundRect(-28, -15, 56, 15, 5); c.fill(); c.fillRect(-20, -24, 34, 10);
      if (!dead) { c.save(); c.translate(4, -24); c.rotate(-.75); for (let i = 0; i < 3; i++) c.fillRect(-30, -4 - i * 5, 34, 3.600); c.restore(); c.save(); c.translate(-14, -30); c.scale(Math.cos(t * 42), 1); c.beginPath(); c.ellipse(0, 0, 11, 6, 0, 0, TAU); c.fill(); c.restore(); }
      c.fillStyle = col.gr; for (let i = -18; i <= 18; i += 12) { c.beginPath(); c.arc(i, -2, 5, 0, TAU); c.fill(); } c.restore();
    }
    function ship(x, u) { const px = X(x), py = Y(G); c.save(); c.translate(px, py); c.scale(u * 1.5, u * 1.5); c.fillStyle = col.ink; c.beginPath(); c.moveTo(-60, -14); c.lineTo(56, -14); c.lineTo(70, -20); c.lineTo(58, 2); c.lineTo(-52, 2); c.fill(); c.fillRect(-26, -26, 44, 13); c.fillRect(-10, -38, 16, 14); c.fillRect(-3, -56, 2.500, 20); c.fillRect(30, -20, 16, 7); c.restore(); }

    // путь оружия: от точки пуска к цели
    function shot(k, from, a0, to, arc, fall) {
      if (fall) { const vx = to[0] - from[0]; return [from[0] + vx * k, from[1] + (to[1] - from[1]) * (k * k * .82 + k * .18)]; }
      const L = to[0] - from[0], c1 = [from[0] + Math.cos(a0) * L * .38, from[1] + Math.sin(a0) * L * .2 + arc], c2 = [to[0] - L * .16, to[1] + Math.max(.2, (from[1] - to[1]) * .42) + arc * .3], i = 1 - k;
      return [0, 1].map(n => i * i * i * from[n] + 3 * i * i * k * c1[n] + 3 * i * k * k * c2[n] + k * k * k * to[n]);
    }
    function trail(f, k, n, r, tone) { for (let i = 0; i < n; i++) { const q = i / n; if (q > k) break; const age = k - q, p = f(q), a = clamp(.5 - age * .55, 0, .5); if (a <= 0) continue; c.globalAlpha = a; c.fillStyle = tone; c.beginPath(); c.arc(X(p[0]) + (rnd(i) - .5) * 5, Y(p[1]) + (rnd(i + 90) - .5) * 5 - age * 10, r * (.5 + age * 2.6), 0, TAU); c.fill(); } c.globalAlpha = 1; }
    function body(f, k, u, len, fins) { const a = f(Math.max(0, k - .01)), b = f(Math.min(1, k + .01)), p = f(k), an = Math.atan2(-(b[1] - a[1]) / H * h, (b[0] - a[0]) / W * w); c.save(); c.translate(X(p[0]), Y(p[1])); c.rotate(an); c.scale(u, u); c.fillStyle = col.ink; c.beginPath(); c.roundRect(-len / 2, -2.400, len, 4.800, 2.400); c.fill(); if (fins) { c.beginPath(); c.moveTo(-len / 2, -7); c.lineTo(-len / 2 + 7, 0); c.lineTo(-len / 2, 7); c.fill(); } if (fins > 1) { c.fillRect(-7, -8, 5, 16); } c.restore(); return p; }
    function boom(x, y, k, u, big) {
      if (k <= 0) return; const e = 1 - Math.pow(1 - clamp(k / .1, 0, 1), 3), f = clamp((k - .03) / .1, 0, 1), px = X(x), py = Y(y);
      for (let i = 0; i < 16; i++) { const a = Math.PI * (.08 + .84 * rnd(i + 3)), v = (60 + 90 * rnd(i + 40)) * u * big, q = clamp(k / .2, 0, 1); if (q >= 1) break; c.fillStyle = i % 3 ? col.ink : col.hot; c.globalAlpha = 1 - q; c.beginPath(); c.arc(px + Math.cos(a) * v * q, py - Math.sin(a) * v * q + 70 * u * q * q, 2.600 * u, 0, TAU); c.fill(); }
      for (let i = 0; i < 13; i++) { const age = k - .02 - i * .012; if (age <= 0) continue; c.globalAlpha = clamp(.62 - age * 1.1, 0, .62); c.fillStyle = col.ink; c.beginPath(); c.arc(px + (rnd(i + 7) - .42) * 16 * u + age * 90 * u, py - age * 300 * u - 8, (8 + age * 74) * u * (big > 1 ? 1.15 : 1), 0, TAU); c.fill(); } c.globalAlpha = 1;
      if (f < 1) { c.globalAlpha = 1 - f; c.fillStyle = col.lite; c.beginPath(); c.arc(px, py - 8 * u, e * 54 * u * big, 0, TAU); c.fill(); c.fillStyle = col.hot; c.beginPath(); c.arc(px, py - 8 * u, e * 38 * u * big, 0, TAU); c.fill(); c.globalAlpha = 1; }
    }
    function tag(txt, x, y, u, al) { c.font = `600 ${Math.round(clamp(11 * u, 12.5, 16))}px "Golos Text",system-ui,sans-serif`; const m = c.measureText(txt).width, px = clamp(x, 8, w - m - 24), py = clamp(y, 24, h - 12); c.globalAlpha = al == null ? 1 : al; c.fillStyle = col.ink; c.beginPath(); c.roundRect(px, py - 17, m + 16, 25, 6); c.fill(); c.fillStyle = col.lite; c.fillText(txt, px + 8, py); c.globalAlpha = 1; }

    function draw() {
      if (!w) return; H = s.h; const u = unit(), T = t; c.setTransform(dpr, 0, 0, dpr, 0, 0); c.fillStyle = col.sky; c.fillRect(0, 0, w, h);
      c.fillStyle = col.sun; c.beginPath(); c.arc(w * .3, h * .5, Math.min(w, h * 1.6) * .23, 0, TAU); c.fill();
      for (const [cx, cy, cs, v] of [[.12, .16, 1, .05], [.62, .1, .7, .035], [.86, .3, .85, .06]]) { const x0 = ((cx + T * v) % 1.2 - .1) * w, y0 = cy * h, z = cs * u * 1.1; c.beginPath(); c.roundRect(x0 - 70 * z, y0, 140 * z, 14 * z, 7 * z); c.roundRect(x0 - 34 * z, y0 - 11 * z, 88 * z, 14 * z, 7 * z); c.roundRect(x0 - 96 * z, y0 + 11 * z, 96 * z, 10 * z, 5 * z); c.fill(); }
      if (!s.sea) { ridge(1.15, .55, 5.2, .4, col.h1); ridge(.75, .34, 8, 2.2, col.h2); } else ridge(.9, .1, 3, .4, col.h1);
      const drv = s.drive && T < s.hit ? T * s.drive : s.drive ? s.hit * s.drive : 0, tx = TK + drv, samX = 9.7, dead = !s.air && T >= s.hit;
      // купол зенитки
      if (s.sam && !s.air) { const r = 3.7 / W * w, ry = 2.9 / H * h; c.save(); c.setLineDash([7, 8]); c.lineDashOffset = -T * 90; c.lineWidth = 2; c.strokeStyle = col.ink; c.globalAlpha = s.atSam && dead ? .12 : .55; c.beginPath(); c.ellipse(X(samX), Y(G), r, ry, 0, Math.PI, TAU); c.stroke(); c.globalAlpha = s.atSam && dead ? 0 : .07; c.fillStyle = col.ink; c.fill(); c.restore(); }
      if (s.radar && !dead) for (let i = 0; i < 4; i++) { const q = (T * 5 + i / 4) % 1; c.globalAlpha = (1 - q) * .5; c.lineWidth = 2; c.strokeStyle = col.ink; c.beginPath(); c.arc(X(samX) - 10 * u, Y(G + .2), q * w * .62, Math.PI * 1.02, Math.PI * 1.36); c.stroke(); } c.globalAlpha = 1;
      // след и будущий путь
      c.lineWidth = 2; c.strokeStyle = col.ink; c.setLineDash([2, 9]); c.lineCap = 'round'; c.globalAlpha = .38; c.beginPath(); for (let i = 0; i <= 90; i++) { const q = track(s.p, i / 90); i ? c.lineTo(X(q[0]), Y(q[1])) : c.moveTo(X(q[0]), Y(q[1])); } c.stroke(); c.setLineDash([]); c.globalAlpha = 1;
      if (s.hill) { c.fillStyle = col.h3; c.beginPath(); c.moveTo(X(2.4), Y(0)); c.bezierCurveTo(X(3.1), Y(.3), X(3.3), Y(.62), X(3.9), Y(.62)); c.bezierCurveTo(X(4.6), Y(.62), X(4.7), Y(.25), X(5.5), Y(0)); c.fill(); }
      c.fillStyle = s.sea ? col.h3 : col.gr; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w + 10; x += 10) c.lineTo(x, Y(G + (s.sea ? .035 * Math.sin(x / 26 + T * 40) : .02 * Math.sin(x / 70)))); c.lineTo(w, h); c.fill();

      const me = track(s.p, T), px = X(me[0]), py = Y(me[1]);
      if (s.air) {
        const en = track(s.e, T), at = track(s.e, s.hit), from = track(s.p, s.go), a0 = ang(s.p, s.go), f = k => shot(k, from, a0, k < 1 ? track(s.e, lerp(s.go, s.hit, k)) : at, s.arc), k = (T - s.go) / (s.hit - s.go);
        const cone = (x1, y1, x2, y2, wd, tone, al) => { const a = Math.atan2(y2 - y1, x2 - x1); c.globalAlpha = al; c.fillStyle = tone; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2 + Math.sin(a) * wd, y2 - Math.cos(a) * wd); c.lineTo(x2 - Math.sin(a) * wd, y2 + Math.cos(a) * wd); c.fill(); c.globalAlpha = 1; };
        if (s.cone && T > s.cone[0] && T < s.cone[1]) cone(px + 30 * u, py, X(en[0]), Y(en[1]), 34 * u, col.ink, .16);
        if (s.own && T > s.own[0] && T < s.own[1]) { const m = f(k); cone(X(m[0]), Y(m[1]), X(en[0]), Y(en[1]), 26 * u, col.beam, .32); }
        if (s.eye && T > s.eye[0] && T < s.eye[1]) { const q = clamp((T - s.eye[0]) / .16, 0, 1), r = lerp(70, 34, 1 - Math.pow(1 - q, 3)) * u; c.lineWidth = 3; c.strokeStyle = q >= 1 ? col.beam : col.ink; c.beginPath(); c.arc(X(en[0]), Y(en[1]), r, 0, TAU); c.stroke(); if (q >= 1) tag('Пищит ровно', X(en[0]) + 40 * u, Y(en[1]) - 34 * u, u); }
        if (T < s.hit) plane(s.e, T, col.soft, .95 * u); else { const q = (T - s.hit); c.save(); c.translate(X(at[0] + q * 3), Y(at[1] - q * q * 34)); c.rotate(q * 6); c.globalAlpha = clamp(1 - q * 3.4, 0, 1); jet(0, 0, 0, .95 * u, col.ink, 1); c.restore(); }
        if (k > 0 && k < 1) { trail(f, k, 46, 5 * u, col.lite); body(f, k, u, 26, 2); }
        boom(at[0], at[1], T - s.hit, u, 1);
        if (s.cone && T > s.cone[0] && T < s.cone[1] && T > s.go) tag('Держу захват', px + 24 * u, py + 44 * u, u);
        if (s.own && T > s.own[0] && T < s.own[1]) { const m = f(k); tag('Ракета видит сама', X(m[0]) - 60 * u, Y(m[1]) + 40 * u, u); }
      } else {
        const gx = s.atSam ? samX : tx, goal = [gx, G + .12], from = track(s.p, s.go), a0 = ang(s.p, s.go);
        if (s.sam) sam(samX, u, s.atSam && dead);
        if (s.sea) ship(TK, u); else if (!s.atSam) { tank(tx, dead, u); if (s.w === 'cluster') { tank(TK - 1.05, T > s.hit - .03, u); tank(TK + 1.05, T > s.hit + .03, u); } } else tank(7.6, false, u);
        const f = k => shot(k, from, a0, [s.atSam ? samX : TK + (s.drive || 0) * lerp(s.go, s.hit, k), goal[1]], s.arc, s.fall), k = (T - s.go) / (s.hit - s.go);
        if (s.mark && T > s.mark && T < s.hit) { const q = clamp((T - s.mark) / .08, 0, 1); c.strokeStyle = col.beam; c.lineWidth = 3; const r = lerp(60, 26, 1 - Math.pow(1 - q, 3)) * u; c.beginPath(); c.arc(X(TK), Y(G + .1), r, 0, TAU); c.moveTo(X(TK) - r * 1.4, Y(G + .1)); c.lineTo(X(TK) - r * .6, Y(G + .1)); c.moveTo(X(TK) + r * .6, Y(G + .1)); c.lineTo(X(TK) + r * 1.4, Y(G + .1)); c.stroke(); tag('Точка', X(TK) - 22, Y(G + .1) - 46 * u, u); }
        if (s.eye && T > s.eye[0] && T < s.eye[1]) { const q = clamp((T - s.eye[0]) / .14, 0, 1), r = lerp(64, 38, 1 - Math.pow(1 - q, 3)) * u, cx = X(tx), cy = Y(G) - 16 * u; c.strokeStyle = q >= 1 ? col.beam : col.ink; c.lineWidth = 3; c.setLineDash([r * .7, r * 1.3]); c.lineDashOffset = r * .35; c.strokeRect(cx - r, cy - r * .7, r * 2, r * 1.4); c.setLineDash([]); if (q >= 1) tag('Захват', cx - 26 * u, cy - r * .7 - 14, u); }
        if (s.beam && T > s.beam[0] && T < s.beam[1]) { const bx = px + (K[kind] === 'pod' ? 0 : 40 * u), by = py + (K[kind] === 'pod' ? 10 * u : 4 * u); c.strokeStyle = kind === 'cmd' ? col.ink : col.beam; c.globalAlpha = .75 + .2 * Math.sin(T * 220); c.lineWidth = 2; if (kind === 'cmd') c.setLineDash([3, 8]); c.beginPath(); c.moveTo(bx, by); c.lineTo(X(tx), Y(G) - 20 * u); c.stroke(); c.setLineDash([]); c.globalAlpha = 1; c.fillStyle = c.strokeStyle; c.beginPath(); c.arc(X(tx), Y(G) - 20 * u, 5 * u, 0, TAU); c.fill(); if (T > s.go) tag(kind === 'agl' || kind === 'gbl' ? 'Лазер на цели' : kind === 'beam' ? 'Прицел на цели' : 'Веду сам', px + 30 * u, py - 30 * u, u); }
        if (k > 0 && k < 1) {
          if (s.w === 'missile') { trail(f, k, 46, 5 * u, col.lite); body(f, k, u, 26, 2); }
          else if (s.w === 'glide') body(f, k, u, 28, 2); else if (s.w === 'bomb') body(f, k, u, 22, 1);
          else if (s.w === 'pair') { body(f, k, u, 22, 1); const g = q => { const p = f(clamp(q - .1, 0, 1)); return [p[0] - .16, p[1]]; }; if (k > .1) body(g, k, u, 22, 1); }
          else if (s.w === 'cluster') { if (k < .42) body(f, k, u, 26, 1); else for (let i = 0; i < 22; i++) { const q = f(k), sp = (k - .42) / .58, dx = (rnd(i) - .5) * 3 * sp, dy = (rnd(i + 30) - .5) * .5 * sp; c.fillStyle = col.ink; c.beginPath(); c.arc(X(q[0] + dx), Y(Math.max(G, q[1] + dy)), 2.800 * u, 0, TAU); c.fill(); } }
          else for (let i = 0; i < 9; i++) { const q = k * 1.35 - i * .045; if (q <= 0 || q >= 1) continue; const g = z => { const p = shot(z, from, a0, [TK + (rnd(i) - .5) * 1.1, G + .08 + rnd(i + 5) * .1], 0); return p; }; trail(g, q, 14, 2.600 * u, col.lite); body(g, q, u, 14, 1); }
        }
        if (s.w === 'cluster') for (let i = 0; i < 9; i++) boom(TK + (i - 4) * .33, G, T - s.hit - rnd(i) * .05 + .03, u, .42);
        else if (s.w === 'salvo') for (let i = 0; i < 7; i++) boom(TK + (rnd(i) - .5) * 1.1, G, T - s.hit - i * .012 + .02, u, .5);
        if (s.w !== 'cluster') boom(gx, G + .06, T - s.hit, u, s.w === 'missile' ? 1 : 1.35);
      }
      plane(s.p, T, col.ink, 1.12 * u);
      if (T < s.go && !s.air) { const d = Math.max(0, Math.hypot((s.atSam ? samX : tx) - me[0], me[1])); tag((d * (s.w === 'glide' || s.w === 'arm' ? 2 : 1)).toFixed(1).replace('.', ',') + ' км', px - 18 * u, py - 30 * u, u); }
    }
    function step() { let i = 0; s.st.forEach((v, n) => { if (t >= v) i = n; }); return i; }
    function tick(now) { if (!run) return; const d = Math.min(.05, (now - last) / 1000); last = now; if (hold > 0) hold -= d; else { t += d / 9.5; if (t >= 1) { t = 0; hold = 0; } } draw(); o.on && o.on(t, step()); raf = requestAnimationFrame(tick); }
    function play(v) { if (v === run) return; run = v; if (v) { last = performance.now(); raf = requestAnimationFrame(tick); } else cancelAnimationFrame(raf); o.state && o.state(run); }
    const ro = new ResizeObserver(size); ro.observe(canvas);
    const io = new IntersectionObserver(e => { seen = e[0].isIntersecting; if (!held && !still) play(seen && !document.hidden); }, { threshold: .25 }); io.observe(canvas);
    const vis = () => { if (!held && !still) play(seen && !document.hidden); }; document.addEventListener('visibilitychange', vis);
    if (still) t = s.go + .12;
    return {
      set(k) { kind = k; s = S[K[k]]; t = still ? s.go + .12 : 0; paint(); draw(); o.on && o.on(t, step()); },
      seek(v) { t = clamp(v, 0, .999); draw(); o.on && o.on(t, step()); }, stepAt(i) { t = Math.min(.99, s.st[i] + .002); draw(); o.on && o.on(t, step()); if (!run && !still && !held) play(true); },
      toggle() { held = run; play(!run); }, get running() { return run; }, repaint() { paint(); draw(); },
      kill() { play(false); ro.disconnect(); io.disconnect(); document.removeEventListener('visibilitychange', vis); }
    };
  };
})();
