/* Облёт: крутишь страницу, камера идёт вокруг машины. Четыре остановки, на каждой одно большое число. */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, nf = K.nf, pl = K.pl, PI = Math.PI;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
function sm(a, b, x) { x = cl((x - a) / (b - a), 0, 1); return x * x * x * (x * (6 * x - 15) + 10); }
function mix(a, b, k) { return a + (b - a) * k; }
var JET = /^(tj|ab|tf|fa|rk)$/;

/* три числа под машиной */
X.nums = function (m, p) {
  var L = []; if (p.spd) L.push([nf(Math.round(p.spd / 10) * 10, 0), 'км/ч', 'Быстрее не полетит']);
  if (p.climb) L.push([nf(p.climb, p.climb < 10 ? 1 : 0), 'м/с', 'Лезет вверх']);
  if (p.x && p.x.cm) L.push([nf(p.x.cm, 0), pl(p.x.cm, 'ловушка', 'ловушки', 'ловушек'), 'От тепловых ракет']); else if (p.ceil) L.push([nf(Math.round(p.ceil / 100) * 100, 0), 'м', 'Потолок']);
  if (L.length < 2) return; m.appendChild(X.el('<section class="nms"><div class="wrap">' + L.map(function (q, i) { return '<div class="rv" style="--i:' + i + '"><b>' + String(q[0]).replace(/[\u00a0 ]/g, '\u2005') + '<i>' + q[1] + '</i></b><span>' + q[2] + '</span></div>'; }).join('') + '</div></section>'));
};

/* остановки: [имя, число, строка, камера {az, el, x, y, d}, что оживить] */
function shots(p) {
  var S = [], x = p.x || {}, e = K.eng(p), G = K.guns(p), H = K.heli(p), jet = JET.test(e.e[5]), rk = e.e[5] === 'rk', set = K.sets(p), all = set[0] && set[0].all, pts = all ? all.filter(function (q) { return q[0] >= 0; }).length : 0, R = K.radar(p), rd = K.rdr(p), g = G[0];
function gun() { return [nf(g.i.c), 'мм', K.nb(g.n) + (g.q > 1 ? ' ×' + g.q : '') + '. ' + (X.gunText ? X.gunText(g) : '')]; }
  /* у мотора бывает разброс по версиям: берём верхнее число и честно пишем «до» */
  function pw() { var t = e.e[8].replace(/\s*(л\.с\.|кгс)$/, ''), r = t.split('–'); return { v: r[r.length - 1], u: /л\.с\./.test(e.e[8]) ? 'л.с.' : 'кгс', to: r.length > 1 ? ', до' : '' }; }
  var P0 = pw();
  if (H) {
    if (g) S.push(['Нос', gun(), { az: .62, el: .02, x: -.30, y: -.02, d: .46 }]);
    if (p.w.length) S.push(['Крылья', [String(p.w.length), pl(p.w.length, 'вид', 'вида', 'видов'), 'Столько разного оружия вешается под крыло.'], { az: 1.05, el: -.34, x: -.02, y: -.04, d: .5 }]);
    S.push(['Моторы', [P0.v, P0.u, 'Каждый из ' + (e.n > 1 ? 'двух ' : '') + e.e[2] + '. Один подбили, второй дотянет.'], { az: 1.5, el: .36, x: -.02, y: .12, d: .5 }, 'eng']);
    if (p.spd) S.push(['Сверху', [nf(p.spd, 0), 'км/ч', 'Для вертолёта это быстро, для ракеты стоишь на месте. Прячься за склоны.'], { az: .35, el: 1.22, x: .04, y: 0, d: .98 }]);
    return S;
  }
  var nose = !jet && !/^(tp)$/.test(e.e[5]);
  if (R && x.rad && x.rad.r) S.push(['Нос', [nf(x.rad.r, 0), 'км', (rd ? rd.n : 'Радар') + '. С такого расстояния он видит истребитель.'], { az: .46, el: .06, x: -.36, y: .01, d: .44 }]);
  else if (nose || !jet) S.push(['Мотор', [P0.v, P0.u, e.e[2] + (e.n > 1 ? ', их ' + e.n : '') + '.'], { az: .5, el: .05, x: -.30, y: .01, d: .5 }, 'eng']);
  if (g && (S.length < 1 || !jet || !R)) S.push([S.length ? 'Стволы' : 'Нос', gun(), S.length ? { az: -.32, el: -.10, x: -.18, y: 0, d: .56 } : { az: .46, el: .03, x: -.36, y: 0, d: .44 }]);
  if (p.w.length) S.push(['Брюхо', pts > 1 ? [String(pts), pl(pts, 'точка', 'точки', 'точек'), 'Под каждую вешаешь своё: ' + p.w.length + ' ' + pl(p.w.length, 'вид', 'вида', 'видов') + ' бомб и ракет.'] : [String(p.w.length), pl(p.w.length, 'вид', 'вида', 'видов'), 'Столько разных бомб и ракет берёт под крыло.'], { az: .95, el: -.62, x: .02, y: 0, d: .72 }]);
  if (jet) S.push(['Хвост', [P0.v, P0.u, (e.n > 1 ? 'Тянет каждый из двух ' : 'Тянет ') + e.e[2] + '.'], { az: 2.72, el: .10, x: .30, y: .02, d: .48, s: .09 }, 'eng']);
  if (p.turn && !H) S.push(['Сверху', [nf(p.turn, 0), 'с', 'Полный круг. ' + (p.turn <= 20 ? 'Перекрутит почти любого.' : p.turn <= 26 ? 'Крутится неплохо, но не со всеми.' : 'Не крутись, бей и уходи.')], { az: .55, el: 1.28, x: .02, y: 0, d: .98 }]);
  return S.slice(0, 5);
}

X.walk = function (m, p) {
  var S = shots(p); if (S.length < 3) return null;
  var n = S.length, P1 = /–/.test(K.eng(p).e[8]) ? ', до' : '', W = X.el('<section class="wlk" style="--n:' + n + '" aria-label="Облёт машины"><div class="wlks"><div class="stg"></div><div class="wlkt">' + S.map(function (s, i) { return '<div class="wlkc"><small>' + s[0] + (s[3] === 'eng' ? P1 : '') + '</small><b>' + String(s[1][0]).replace(/[\u00a0 ]/g, '\u2005') + '<i>' + s[1][1] + '</i></b><p>' + s[1][2] + '</p></div>'; }).join('') + '</div><ol class="wlkn">' + S.map(function (s, i) { return '<li><button type="button" data-i="' + i + '">' + s[0] + '<i></i></button></li>'; }).join('') + '</ol></div></section>');
  m.appendChild(W); var st = $('.stg', W), C = $$('.wlkc', W), B = $$('.wlkn button', W), api = null, dead = false, raf = 0, cur = -1, hot = 0, io;
  function mount() { X.plane3d(st, p, { pins: false, auto: false, still: 1, dark: true, stand: 0, floor: 0, shadow: 0, bare: 1, az: S[0][2].az, el: S[0][2].el, fit: .96 }).then(function (a) { if (!a) return; if (dead) { a.destroy(); return; } api = a; W.api = a; a.ready.then(function () { on(1); }); }).catch(function () { st.classList.add('v3-no'); }); }
  function on(now) {
    raf = 0; if (dead) return; var r = W.getBoundingClientRect(), h = innerHeight, u = cl(-r.top / ((r.height - h) || 1), 0, 1) * n, i = Math.min(n - 1, Math.floor(u)), ph = innerWidth < 720, wide = innerWidth / h > 1.1;
    if (r.top > h * 1.2 || r.bottom < -h * .2) return;
    if (i !== cur) { cur = i; C.forEach(function (c, j) { c.classList.toggle('on', j === i); c.classList.toggle('up', j < i); }); B.forEach(function (b, j) { if (j === i) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); }); }
    B.forEach(function (b, j) { b.lastChild.style.transform = 'scaleX(' + cl(u - j, 0, 1).toFixed(3) + ')'; });
    if (!api || !api.geo) return; var a = S[i][2], b = S[Math.min(n - 1, i + 1)][2], k = i < n - 1 ? sm(.62, 1, u - i) : 0, L = api.geo.L, q = api.st, dr = (u - i - .3) * .16, z = ph ? 1.5 : wide ? 1.42 : 1.45;
    q.taz = q.az + (((mix(a.az, b.az, k) + dr - q.az) % (2 * PI) + 3 * PI) % (2 * PI) - PI); q.tel = mix(a.el, b.el, k); q.tx = mix(a.x, b.x, k) * L; q.ty = mix(a.y, b.y, k) * L; q.tz = 0; q.td = mix(a.d, b.d, k) * z;
    api.shift(wide ? .15 + mix(a.s || 0, b.s || 0, k) : 0, ph ? -.11 : wide ? 0 : -.08); if (now) { q.az = q.taz; q.el = q.tel; q.cx = q.tx; q.cy = q.ty; q.cz = 0; q.d = q.td; q.sx = q.ux; q.sy = q.uy; }
    api.redraw(); var e = S[i][3] === 'eng' ? 1 : 0; if (e !== hot && api.can && api.can('eng')) { hot = e; api.act('eng', e); }
  }
  function ask() { if (!raf) raf = requestAnimationFrame(function () { on(); }); }
  $('.wlkn', W).onclick = function (e) { var b = e.target.closest('button'); if (!b) return; var r = W.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + (r.height - innerHeight) * ((+b.dataset.i + .3) / n), behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); };
  io = new IntersectionObserver(function (a) { if (a.some(function (q) { return q.isIntersecting; })) { io.disconnect(); if (!dead) mount(); } }, { rootMargin: '70% 0px' }); io.observe(W);
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); on(1);
  return { off: function () { dead = true; io.disconnect(); removeEventListener('scroll', ask); removeEventListener('resize', ask); if (api) api.destroy(); } };
};
})();
