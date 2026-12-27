/* Экраны самолёта: радар, СПО, ОЛС. Рисуются одинаково на страницах, в уроках и внутри полёта */
(function () {
'use strict';
var G = '#35f06a', GD = 'rgba(53,240,106,.34)', BG = 'rgba(8,52,24,.92)', RD = '#ff5a45', PI = Math.PI, MONO = 'ui-monospace,"SF Mono",Menlo,Consolas,"Roboto Mono",monospace';
var cl = function (v, a, b) { return v < a ? a : v > b ? b : v; };
function tx(c, s, x, y, z, col, al, w) { c.font = (w || 700) + ' ' + z + 'px ' + MONO; c.textAlign = al || 'left'; c.textBaseline = 'middle'; c.fillStyle = col || G; c.fillText(s, x, y); }
function ln(c, a, b, d, e, w, col) { c.beginPath(); c.moveTo(a, b); c.lineTo(d, e); c.lineWidth = w; c.strokeStyle = col || G; c.stroke(); }
function plane(c, x, y, r, rot, col) { c.save(); c.translate(x, y); c.rotate(rot || 0); c.scale(r, r); c.fillStyle = col || G; c.beginPath(); c.moveTo(0, -1); c.lineTo(.17, -.42); c.lineTo(1, .12); c.lineTo(1, .36); c.lineTo(.2, .18); c.lineTo(.16, .62); c.lineTo(.42, .84); c.lineTo(.42, 1); c.lineTo(0, .9); c.lineTo(-.42, 1); c.lineTo(-.42, .84); c.lineTo(-.16, .62); c.lineTo(-.2, .18); c.lineTo(-1, .36); c.lineTo(-1, .12); c.lineTo(-.17, -.42); c.closePath(); c.fill(); c.restore(); }

/* Квадратный экран радара.
   s: on, title, zone:[ширина,высота], km, az (предел экрана), sweep -1..1, scan:[от,до] град, el (центр слоя), elh, bar, targets:[{az,km,fr,sel,lock,age,vx,name,red}], acm:[ширина,высота], lz:[мин,верно,макс] км, irst, v */
function radar(c, x, y, w, h, s) {
  var u = w / 320, fs = s.fs || 1, A = s.az || 60, X = function (a) { return x + w / 2 + a / A * w / 2; }, Y = function (k) { return y + h - k / s.km * h; }, i;
  c.save();
  if (s.on === false) { c.fillStyle = 'rgba(8,30,16,.8)'; c.fillRect(x, y, w, h); tx(c, 'ВЫКЛ', x + w / 2, y + h / 2, 22 * u, GD, 'center'); c.restore(); return; }
  c.fillStyle = BG; c.fillRect(x, y, w, h);
  var a0 = s.scan ? s.scan[0] : -(s.zone ? s.zone[0] / 2 : A), a1 = s.scan ? s.scan[1] : -a0;
  c.fillStyle = 'rgba(53,240,106,.13)'; c.fillRect(X(a0), y, X(a1) - X(a0), h);
  for (i = 1; i < 4; i++) ln(c, x, y + h * i / 4, x + w, y + h * i / 4, 1 * u, GD); for (i = -A + 30; i < A; i += 30) ln(c, X(i), y, X(i), y + h, 1 * u, GD);
  ln(c, X(a0), y, X(a0), y + h, 2 * u); ln(c, X(a1), y, X(a1), y + h, 2 * u);
  if (s.acm) { c.strokeStyle = G; c.lineWidth = 2.5 * u; var bw = s.acm[0] / A * w / 2, bh = s.acm[1] / A * h / 2; c.strokeRect(x + w / 2 - bw / 2, y + h / 2 - bh / 2, bw, bh); }
  if (s.sweep != null && !s.locked) { var sx = X(a0 + (a1 - a0) * (s.sweep + 1) / 2); c.fillStyle = G; c.fillRect(sx - 3 * u, y, 6 * u, h); }
  if (s.lz) { var lx = x + w - 13 * u; ln(c, lx, Y(cl(s.lz[0], 0, s.km)), lx, Y(cl(s.lz[2], 0, s.km)), 3 * u); s.lz.forEach(function (k) { ln(c, lx - 8 * u, Y(cl(k, 0, s.km)), lx + 8 * u, Y(cl(k, 0, s.km)), 3 * u); }); }
  (s.targets || []).forEach(function (t) {
    if (t.km > s.km || Math.abs(t.az) > A) return; var px = X(t.az), py = Y(t.km), al = t.age == null ? 1 : cl(1.25 - t.age / 4, 0, 1); if (al <= 0) return; c.globalAlpha = al;
    var col = t.red ? RD : G, bw = 9 * u, bh = 3.6 * u;
    if (t.lock) { plane(c, px, py, 10 * u, t.hdg == null ? PI : t.hdg, col); c.strokeStyle = col; c.lineWidth = 2.5 * u; c.strokeRect(px - 16 * u, py - 14 * u, 32 * u, 28 * u); if (t.hdg != null) ln(c, px + Math.sin(t.hdg) * 16 * u, py - Math.cos(t.hdg) * 14 * u, px + Math.sin(t.hdg) * 32 * u, py - Math.cos(t.hdg) * 30 * u, 2.5 * u, col); }
    else { c.fillStyle = col; c.fillRect(px - bw, py - bh, bw * 2, bh * 2); if (t.fr) c.fillRect(px - bw, py - bh - 5.5 * u, bw * 2, 2.5 * u); if (t.sel) { c.fillRect(px - 16 * u, py - 11 * u, 3 * u, 22 * u); c.fillRect(px + 13 * u, py - 11 * u, 3 * u, 22 * u); } }
    if (t.name) { c.globalAlpha = 1; tx(c, t.name, px + 21 * u, py, 13 * u, '#eafff0'); }
    c.globalAlpha = 1;
  });
  if (s.elh) { var ey = function (e) { return y + h / 2 - e / 60 * h * .42; }, ex = x - 8 * u; c.strokeStyle = '#38c6ff'; c.lineWidth = 3 * u; c.beginPath(); c.moveTo(ex, ey(s.el + s.elh / 2)); c.lineTo(ex - 11 * u, ey(s.el + s.elh / 2)); c.lineTo(ex - 11 * u, ey(s.el - s.elh / 2)); c.lineTo(ex, ey(s.el - s.elh / 2)); c.stroke(); if (s.bar != null) { c.fillStyle = '#c9ffd8'; c.fillRect(ex - 3 * u, ey(s.el + (s.bar - .5) * s.elh) - 2.5 * u, 13 * u, 5 * u); } [60, 0, -60].forEach(function (e) { ln(c, x, ey(e), x + 9 * u, ey(e), 2 * u); }); }
  if (s.big !== false) { tx(c, s.title || 'ПСК ИД', x + w / 2, y - 33 * u * fs, 20 * u * fs, G, 'center'); if (s.zone) tx(c, s.zone[0] + '°x' + s.zone[1] + '°', x, y - 13 * u * fs, 14 * u * fs); tx(c, s.kmt || s.km + ' км', x + w, y - 13 * u * fs, 14 * u * fs, G, 'right'); tx(c, '-' + A + '°', x + 6 * u, y + 12 * u * fs, 12 * u * fs, 'rgba(150,255,180,.85)'); tx(c, A + '°', x + w - 6 * u, y + 12 * u * fs, 12 * u * fs, 'rgba(150,255,180,.85)', 'right'); tx(c, s.zt || '0 км', x + w, y + h + 13 * u * fs, 13 * u * fs, G, 'right'); }
  else { tx(c, s.title || 'ПСК ИД', x + 3 * u, y - 11 * u, 17 * u); tx(c, s.km + ' км', x + w, y - 11 * u, 17 * u, G, 'right'); }
  if (s.info) { s.info.forEach(function (q, j) { tx(c, q, x, y + h + (13 + j * 18) * u, 14 * u); }); }
  c.restore();
}

/* Круг СПО. s: type let|lamp|four|one, th:[{a (рад, 0 вперёд, по часовой),r 0..1, l буквы, st search|lock|launch|msl}], t время, mute */
function spo(c, x, y, r, s) {
  var u = r / 100, i, t = s.t || 0, bl = Math.floor(t * 5) % 2, T = s.th || [];
  c.save(); c.beginPath(); c.arc(x, y, r, 0, PI * 2); c.fillStyle = 'rgba(5,24,13,.9)'; c.fill(); c.lineWidth = 2 * u; c.strokeStyle = 'rgba(53,240,106,.75)'; c.stroke();
  if (s.type === 'let' || !s.type) {
    [.67, .34].forEach(function (k) { c.beginPath(); c.arc(x, y, r * k, 0, PI * 2); c.lineWidth = 1 * u; c.strokeStyle = GD; c.stroke(); }); for (i = 0; i < 12; i++) { var a = i * PI / 6, q = i % 3 ? .94 : .86; ln(c, x + Math.sin(a) * r * q, y - Math.cos(a) * r * q, x + Math.sin(a) * r, y - Math.cos(a) * r, 1.4 * u, 'rgba(53,240,106,.6)'); }
    plane(c, x, y, 17 * u, 0);
    T.forEach(function (h) { var k = h.st === 'msl' ? .5 : h.r || .74, px = x + Math.sin(h.a) * r * k, py = y - Math.cos(h.a) * r * k, hot = h.st === 'launch' || h.st === 'msl', col = hot ? RD : h.st === 'lock' ? '#ffd24a' : G; if (h.st === 'launch' && bl) c.globalAlpha = .35; tx(c, h.st === 'msl' ? 'MSL' : h.l, px, py, 17 * u, col, 'center', 800); c.globalAlpha = 1; if (h.st === 'lock' || h.st === 'launch') { c.beginPath(); c.arc(px, py, 19 * u, 0, PI * 2); c.lineWidth = 2.4 * u; c.strokeStyle = col; c.stroke(); if (h.st === 'launch') ln(c, x + Math.sin(h.a) * 22 * u, y - Math.cos(h.a) * 22 * u, px - Math.sin(h.a) * 20 * u, py + Math.cos(h.a) * 20 * u, 2 * u, RD); } });
  } else {
    plane(c, x, y, 30 * u, 0, 'rgba(53,240,106,.55)');
    var n = s.type === 'one' ? 1 : s.type === 'four' ? 4 : 10, W = s.type === 'one' ? [PI] : s.type === 'four' ? [PI / 4, PI * 3 / 4, PI * 5 / 4, PI * 7 / 4] : [10, 30, 50, 90, 135, 225, 270, 310, 330, 350].map(function (d) { return d * PI / 180; }), wd = s.type === 'one' ? .9 : s.type === 'four' ? .68 : .14;
    var on = {}; T.forEach(function (h) { var b = 9, bi = -1; W.forEach(function (w, j) { var d = Math.abs(Math.atan2(Math.sin(w - h.a), Math.cos(w - h.a))); if (d < b) { b = d; bi = j; } }); if (s.type === 'one' && b > .9) return; on[bi] = h; });
    for (i = 0; i < n; i++) { var hh = on[i]; c.beginPath(); c.arc(x, y, r * .78, W[i] - PI / 2 - wd, W[i] - PI / 2 + wd); c.lineWidth = 15 * u; c.strokeStyle = hh ? (hh.st === 'launch' ? (bl ? RD : 'rgba(255,90,69,.4)') : hh.st === 'lock' ? '#ffd24a' : G) : 'rgba(53,240,106,.12)'; c.stroke(); }
    if (s.type === 'lamp') { var h0 = T[0], pw = h0 ? h0.st === 'launch' ? 14 : h0.st === 'lock' ? 11 : 5 : 0; for (i = 0; i < 15; i++) { var an = PI * .72 + i / 14 * PI * 1.56; c.beginPath(); c.arc(x + Math.cos(an) * r * .52, y + Math.sin(an) * r * .52, 3.4 * u, 0, PI * 2); c.fillStyle = i <= pw && h0 ? (i > 10 ? RD : '#ffd24a') : 'rgba(255,210,74,.14)'; c.fill(); } }
  }
  c.restore();
}

window.SCOPE = { radar: radar, spo: spo, plane: plane, tx: tx, ln: ln, G: G, RD: RD };

/* живые картинки на страницах */
if (window.X) X.scopes = function (root, p) {
  var L = X.$$('canvas.sc', root), live = true; if (!L.length) return null;
  var rw = p && K.rwr(p), dq = p && K.rdr ? K.rdr(p) : null, rd = dq ? { r: dq.r, az: dq.az, pd: /[dae]/.test(dq.kd), sm: dq.kd === 'r' } : p && p.x && p.x.rad, km = rd ? [10, 20, 40, 75, 150].filter(function (k) { return k >= rd.r * .8; })[0] || 150 : 40, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  L.forEach(function (c) { c._v = true; if ('IntersectionObserver' in window) { c._v = false; c._o = new IntersectionObserver(function (a) { c._v = a[a.length - 1].isIntersecting; }); c._o.observe(c); } });
  function frame(ms) {
    if (!live) return; if (!still) requestAnimationFrame(frame); var t = ms / 1000;
    L.forEach(function (c) {
      if (!c._v && !still) return; var g = c.getContext('2d'), W = c.width, H = c.height; g.clearRect(0, 0, W, H); g.fillStyle = '#07130c'; g.fillRect(0, 0, W, H);
      if (c.dataset.s === 'spo') {
        var q = t % 16, st = q < 4 ? 'search' : q < 8 ? 'lock' : 'launch', a = q < 10 ? .55 : .55 + Math.min(1, (q - 10) / 2.4) * (PI / 2 - .55), gone = q > 13.4, ty = rw ? rw.ty : 'let';
        spo(g, W / 2, H * .45, H * .36, { type: ty, t: t, th: gone ? [] : [{ a: a, l: 'F16', st: st }].concat(ty === 'let' && q < 12 ? [{ a: -1.1, l: 'S1', st: 'search', r: .82 }] : []) });
        g.font = '600 ' + W * .042 + 'px "Fira Sans",sans-serif'; g.textAlign = 'center'; g.fillStyle = q >= 8 && !gone ? '#ff8d7c' : '#cfe9d6'; g.fillText(gone ? 'Встал боком: он тебя потерял' : q < 4 ? 'F‑16 ищет' : q < 8 ? 'F‑16 захватил тебя' : q < 10 ? 'Пустил ракету!' : 'Поворачивай боком', W / 2, H * .925);
      } else {
        var z = t % 14, lk = z > 7, sw = Math.sin(t * 1.5), kk = km, d1 = kk * (.72 - z * .018), sm = rd && (rd.sm || rd.sm == null && rd.az <= 16), T = [{ az: sm ? 3 : -14 + z * .5, km: d1, sel: z > 4, lock: lk, hdg: PI * .92 }]; if (!sm) T.push({ az: 24, km: kk * .46, fr: 1 }, { az: -38, km: kk * .3 });
        radar(g, W * .13, H * .15, W * .76, H * .62, { title: rd && !rd.pd ? lk ? 'СПР' : 'ПСК' : lk ? 'СПР ИД' : 'ПСК ИД', zone: sm ? [10, 10] : [rd ? Math.min(120, rd.az * 2) : 120, 14], km: kk, az: sm ? 20 : 60, sweep: sw, locked: lk, targets: lk ? T.slice(0, 1) : T, el: 0, elh: 14, bar: (Math.floor(t * .5) % 4) / 3, lz: lk ? [kk * .06, kk * .3, kk * .56] : null });
        g.font = '600 ' + W * .042 + 'px "Fira Sans",sans-serif'; g.textAlign = 'center'; g.fillStyle = '#cfe9d6'; g.fillText(z < 4 ? 'Каждая чёрточка — самолёт' : z < 7 ? 'Две палочки по бокам: выбран' : 'Рамка: радар держит его сам', W / 2, H * .925);
      }
    });
  }
  if (still) frame(5000); else requestAnimationFrame(frame);
  return function () { live = false; L.forEach(function (c) { if (c._o) c._o.disconnect(); }); };
};
})();
