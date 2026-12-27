/* Маршрут до боя: выбираешь карту и респ, рисуешь путь, смотришь его роликом. Точки и респы из файлов игры (data/maps.js) */
(function () {
'use strict';
var X = window.X, $ = X.$, $$ = X.$$, esc = X.esc, DO = [['go', 'Проехать'], ['fast', 'Быстро, тут простреливают'], ['look', 'Стой и выгляни'], ['wait', 'Жди своих'], ['cap', 'Захвати точку']], V = 35 / 3.6;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
function name(q) { return q.n.replace(/ ?[-–—] ?танковое сражение/i, ''); }
function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
function km(v) { return v < 950 ? Math.round(v / 10) * 10 + ' м' : (Math.round(v / 100) / 10 + '').replace('.', ',') + ' км'; }

X.route('brif', function (a, m) {
  var W = window.WMAP, D = X.dark(), C = D ? { bg: '#121b24', g: 'rgba(214,228,238,.085)', i: '#e8eef2', s: 'rgba(214,228,238,.55)', me: '#45c7bf', foe: '#ff7257', r: '#ff8a5c', z: 'rgba(214,228,238,.10)' } : { bg: '#eef0ec', g: 'rgba(24,34,42,.08)', i: '#18222a', s: 'rgba(24,34,42,.6)', me: '#117a76', foe: '#c9391a', r: '#d9441c', z: 'rgba(24,34,42,.07)' };
  var cur = W.filter(function (q) { return q.k === (a || X.mem('rt_k')); })[0] || W.filter(function (q) { return q.k === 'poland'; })[0] || W[0], R = null, B = null, sel = -1, drag = null, pl = null, raf = 0, dead = false, ex = false, moved = 0;
  m.innerHTML = '<div class="wrap sec br"><h1>Маршрут до боя</h1><p class="lead" style="margin-top:18px">Нарисуй, куда ехать, и посмотри свой ролик, пока грузится карта. В самом бою ничего не висит.</p><div class="brgd"><div class="brm"><canvas aria-label="Карта. Нажимай, чтобы ставить точки пути"></canvas><div class="brc" aria-live="polite"></div></div><div class="brp"><label class="brs"><span>Карта</span><select>' + W.map(function (q) { return '<option value="' + q.k + '"' + (q === cur ? ' selected' : '') + '>' + esc(name(q)) + '</option>'; }).join('') + '</select></label><div class="brl"></div><p class="cta"><button type="button" class="btn a" data-x="play">Смотреть ролик</button><button type="button" class="btn o" data-x="clr">Стереть путь</button></p></div></div></div>' +
    '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Поставить поверх игры</h2><p class="lead rv" style="margin-top:16px">Можно. Главное, не показывать врагов.</p><ol class="st3 brw"><li class="rv"><div><h3>Второй экран</h3><p>Телефон рядом с монитором. Открыл карту, посмотрел ролик, убрал. Игру это не трогает вообще. Начни с этого.</p></div></li><li class="rv" style="--i:1"><div><h3>Окно поверх игры</h3><p>Маленькая программа видит, какая загрузилась карта, крутит твой ролик и закрывается до старта. Карту берёт со страницы localhost:8111, её открывает сама игра. Сотрудник Gaijin отвечал, что такие окна в целом разрешены и за них не банят.</p><p><a class="lnk" href="https://forum.warthunder.com/t/tools-using-data-provided-on-port-8111/106664/197" target="_blank" rel="noopener">Ответ на форуме, май 2024</a></p></div></li><li class="rv" style="--i:2"><div><h3>Так нельзя</h3><p>Показывать врагов или метры до них поверх боя. Лезть в память и файлы игры, целиться или жать кнопки за тебя.</p></div></li></ol></div></section>';
  var cv = $('canvas', m), cx = cv.getContext('2d'), bx = $('.brm', m), cap = $('.brc', m), lst = $('.brl', m), S = 0;

  function key() { return 'rt_' + cur.k; }
  function load() {
    var P = cur.z.map(function (z) { return [z[1], z[2]]; }).concat(cur.a, cur.b), x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; P.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
    var w = Math.max(x1 - x0, y1 - y0) * 1.34 + 60; B = { x: (x0 + x1) / 2, y: (y0 + y1) / 2, w: w }; R = X.mem(key()); ex = false; sel = -1;
    if (!R || !R.s) { var s = cur.a[0], z = cur.z.slice().sort(function (p, q) { return dist(s, [p[1], p[2]]) - dist(s, [q[1], q[2]]); })[0]; R = { s: s, t: 'a', p: [[z[1], z[2], 'cap']] }; ex = true; }
    X.mem('rt_k', cur.k); list(); draw();
  }
  function save() { ex = false; X.mem(key(), R); }
  function total() { var s = 0, q = R.s; R.p.forEach(function (p) { s += dist(q, p); q = p; }); return s; }
  function list() {
    var q = R.s, t = total(), mn = t / V / 60; lst.innerHTML = '<p class="brt">' + (R.p.length ? '<b>' + km(t) + '</b>, ехать ' + (mn < .75 ? 'меньше минуты' : mn < 1.5 ? 'около минуты' : 'минут ' + Math.round(mn)) + ' на 35 км/ч' : 'Нажми на карту, поставь первую точку') + '</p>' + (ex ? '<p class="bre">Пример: по прямой к ближайшей точке. Нажми на карту и веди по‑своему.</p>' : '') + '<ol>' + R.p.map(function (p, i) { var d = dist(q, p); q = p; return '<li class="' + (i === sel ? 'on' : '') + '" data-i="' + i + '"><b>' + (i + 1) + '</b><select aria-label="Что делать в точке ' + (i + 1) + '">' + DO.map(function (o) { return '<option value="' + o[0] + '"' + (o[0] === p[2] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select><span>' + km(d) + '</span><button type="button" class="ic" data-x="del" aria-label="Убрать точку ' + (i + 1) + '">' + X.I.x + '</button></li>'; }).join('') + '</ol>';
    $('[data-x=play]', m).disabled = !R.p.length;
  }

  /* ---------- рисунок ---------- */
  function fit() { var w = bx.clientWidth, pr = Math.min(2, devicePixelRatio || 1); if (!w) return; if (cv.width !== Math.round(w * pr)) { cv.width = cv.height = Math.round(w * pr); } S = w; cx.setTransform(pr, 0, 0, pr, 0, 0); }
  function P2(p, c) { return [S / 2 + (p[0] - c.x) * S / c.w, S / 2 - (p[1] - c.y) * S / c.w]; }
  function txt(s, x, y, z, col, al, w) { cx.font = (w || 600) + ' ' + z + 'px "Fira Sans",sans-serif'; cx.textAlign = al || 'center'; cx.textBaseline = 'middle'; cx.lineWidth = 4; cx.strokeStyle = C.bg; cx.strokeText(s, x, y); cx.fillStyle = col; cx.fillText(s, x, y); }
  function tank(x, y, a, col, k) { cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(k || 1, k || 1); cx.fillStyle = col; cx.beginPath(); cx.roundRect(-13, -9, 26, 18, 3); cx.fill(); cx.fillStyle = C.bg; cx.fillRect(-13, -6.2, 26, 1.4); cx.fillRect(-13, 4.8, 26, 1.4); cx.beginPath(); cx.arc(-1, 0, 5.6, 0, 7); cx.fill(); cx.fillStyle = col; cx.beginPath(); cx.arc(-1, 0, 4.3, 0, 7); cx.fill(); cx.fillRect(2, -1.2, 17, 2.4); cx.restore(); }
  function draw(st) {
    fit(); if (!S) return; var c = st && st.c || B, u = S / c.w, i, q, n = S < 460, g = c.w > 2600 ? 500 : c.w > 1200 ? 250 : 100; cx.fillStyle = C.bg; cx.fillRect(0, 0, S, S);
    cx.lineWidth = 1; cx.strokeStyle = C.g; cx.beginPath(); for (i = Math.ceil((c.x - c.w / 2) / g) * g; i < c.x + c.w / 2; i += g) { q = P2([i, 0], c)[0]; cx.moveTo(q, 0); cx.lineTo(q, S); } for (i = Math.ceil((c.y - c.w / 2) / g) * g; i < c.y + c.w / 2; i += g) { q = P2([0, i], c)[1]; cx.moveTo(0, q); cx.lineTo(S, q); } cx.stroke(); var vg = cx.createRadialGradient(S / 2, S / 2, S * .3, S / 2, S / 2, S * .76); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, D ? 'rgba(4,8,12,.62)' : 'rgba(24,34,42,.10)'); cx.fillStyle = vg; cx.fillRect(0, 0, S, S);
    if (!st) { cx.fillStyle = C.s; cx.fillRect(16, S - 18, g * u, 2); cx.font = '500 13px "Fira Sans",sans-serif'; cx.textAlign = 'left'; cx.textBaseline = 'alphabetic'; cx.fillText(km(g), 16, S - 25); }
    cur.z.forEach(function (z) { var p = P2([z[1], z[2]], c), r = Math.max(n ? 15 : 19, z[3] * u); cx.beginPath(); cx.arc(p[0], p[1], r, 0, 7); cx.fillStyle = C.z; cx.fill(); cx.lineWidth = 1.6; cx.strokeStyle = C.s; cx.stroke(); txt(z[0], p[0], p[1] + 1, n ? 17 : 21, C.i, 'center', 800); });
    var mine = R.t === 'a' ? cur.a : cur.b, foe = R.t === 'a' ? cur.b : cur.a;
    foe.forEach(function (s) { var p = P2(s, c); cx.beginPath(); cx.arc(p[0], p[1], n ? 13 : 16, 0, 7); cx.setLineDash([4, 4]); cx.lineWidth = 1.6; cx.strokeStyle = C.foe; cx.stroke(); cx.setLineDash([]); txt('враг', p[0], p[1] + (n ? 25 : 31), n ? 13 : 14.5, C.foe); });
    mine.forEach(function (s) { var p = P2(s, c), on = s[0] === R.s[0] && s[1] === R.s[1]; cx.beginPath(); cx.arc(p[0], p[1], n ? 13 : 16, 0, 7); cx.lineWidth = 1.8; cx.strokeStyle = C.me; cx.stroke(); if (on) { cx.fillStyle = C.me; cx.globalAlpha = .22; cx.fill(); cx.globalAlpha = 1; } txt(on ? 'ты' : 'респ', p[0], p[1] + (n ? 25 : 31), n ? 13 : 14.5, C.me); });
    /* путь */
    var A = [R.s].concat(R.p), T = st ? st.d : 1e9, L = 0, last = R.s, ang = 0; cx.lineJoin = cx.lineCap = 'round';
    if (A.length > 1) { cx.beginPath(); A.forEach(function (p, j) { var z = P2(p, c); if (j) cx.lineTo(z[0], z[1]); else cx.moveTo(z[0], z[1]); }); cx.lineWidth = 2.4; cx.setLineDash([2, 8]); cx.strokeStyle = C.r; cx.globalAlpha = st ? .55 : 0; cx.stroke(); cx.setLineDash([]); cx.globalAlpha = 1;
      cx.beginPath(); q = P2(A[0], c); cx.moveTo(q[0], q[1]); for (i = 1; i < A.length; i++) { var l = dist(A[i - 1], A[i]), k = l ? cl((T - L) / l, 0, 1) : 1; if (T < L) break; last = [A[i - 1][0] + (A[i][0] - A[i - 1][0]) * k, A[i - 1][1] + (A[i][1] - A[i - 1][1]) * k]; ang = Math.atan2(-(A[i][1] - A[i - 1][1]), A[i][0] - A[i - 1][0]); q = P2(last, c); cx.lineTo(q[0], q[1]); L += l; } cx.lineWidth = 4; cx.strokeStyle = C.r; cx.stroke(); }
    R.p.forEach(function (p, j) { var z = P2(p, c), on = j === sel && !st; cx.beginPath(); cx.arc(z[0], z[1], on ? 14 : 11.5, 0, 7); cx.fillStyle = on ? C.i : C.r; cx.fill(); cx.lineWidth = 3; cx.strokeStyle = C.bg; cx.stroke(); cx.font = '800 14px "Fira Sans",sans-serif'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = on ? C.bg : '#fff'; cx.fillText(j + 1, z[0], z[1] + .5); });
    if (st) { q = P2(last, c); tank(q[0], q[1], st.a = near(st.a, ang), C.me, 1.5); } else { q = P2(R.s, c); tank(q[0], q[1], A[1] ? Math.atan2(-(A[1][1] - A[0][1]), A[1][0] - A[0][0]) : 0, C.me, 1); }
    return last;
  }
  function near(o, n) { if (o == null) return n; var d = Math.atan2(Math.sin(n - o), Math.cos(n - o)); return o + d * .16; }

  /* ---------- ролик ---------- */
  function play() {
    if (pl) { stop(); return; } var A = [R.s].concat(R.p), tot = total(), LG = [], i; if (!R.p.length) return; for (i = 1; i < A.length; i++) LG.push(dist(A[i - 1], A[i])); var run = cl(tot / 170, 5, 16), hold = 1.5, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
    pl = { t0: 0, d: 0, i: 0, w: 0, c: { x: B.x, y: B.y, w: B.w }, a: null }; sel = -1; bx.classList.add('on'); $('[data-x=play]', m).textContent = 'Стоп'; say('Поехали', ''); bx.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    var prev = 0, end = LG.reduce(function (s, l, j) { return s + (A[j + 1][2] === 'go' ? .5 : hold); }, 0) + run + 1.6, el = 0;
    (function f(ms) {
      if (!pl || dead) return; raf = requestAnimationFrame(f); if (!ms) return; var dt = prev ? Math.min(.05, (ms - prev) / 1000) : 0; prev = ms; el += dt;
      var stopAt = LG.slice(0, pl.i + 1).reduce(function (s, l) { return s + l; }, 0);
      if (pl.w > 0) { pl.w -= dt; if (pl.w <= 0) { pl.i++; if (pl.i >= LG.length) { say('В бой!', ''); pl.out = 1.4; } else say('', ''); } }
      else if (pl.out != null) { pl.out -= dt; if (pl.out <= 0) { stop(); return; } }
      else if (el > .8) { var sp = tot / run * (R.p[pl.i][2] === 'fast' ? 1.5 : 1); pl.d = Math.min(stopAt, pl.d + sp * dt); if (pl.d >= stopAt - .01) { var o = R.p[pl.i]; pl.w = o[2] === 'go' ? .5 : hold; if (o[2] !== 'go') say(DO.filter(function (z) { return z[0] === o[2]; })[0][1], (pl.i + 1) + ' из ' + LG.length); } }
      var at = draw(pl), k = 1 - Math.exp(-dt * 2.2), far = pl.out != null || still, tw = far ? B.w : B.w * .52; pl.c.w += (tw - pl.c.w) * k; pl.c.x += ((far ? B.x : at[0]) - pl.c.x) * k; pl.c.y += ((far ? B.y : at[1]) - pl.c.y) * k;
      var left = Math.max(0, Math.ceil(end - el)), h = $('.brk', cap); if (h) h.textContent = left ? 'до боя ' + left + ' с' : '';
    })(0);
  }
  function say(t, s) { cap.innerHTML = '<span class="brk"></span>' + (t ? '<p><b>' + t + '</b>' + (s ? '<i>' + s + '</i>' : '') + '</p>' : ''); }
  function stop() { cancelAnimationFrame(raf); pl = null; bx.classList.remove('on'); cap.innerHTML = ''; $('[data-x=play]', m).textContent = 'Смотреть ролик'; draw(); }

  /* ---------- рука ---------- */
  function world(e) { var r = cv.getBoundingClientRect(); return [B.x + ((e.clientX - r.left) / r.width - .5) * B.w, B.y - ((e.clientY - r.top) / r.height - .5) * B.w]; }
  cv.onpointerdown = function (e) { if (pl) { stop(); return; } var p = world(e), r = 22 * B.w / S, i; moved = 0; drag = null; for (i = R.p.length - 1; i >= 0; i--) if (dist(p, R.p[i]) < r) { drag = i; sel = i; cv.setPointerCapture(e.pointerId); list(); draw(); e.preventDefault(); return; } drag = [e.clientX, e.clientY]; };
  cv.onpointermove = function (e) { if (pl || drag == null) return; if (typeof drag === 'number') { var p = world(e); R.p[drag][0] = Math.round(p[0]); R.p[drag][1] = Math.round(p[1]); moved = 1; draw(); } else if (Math.hypot(e.clientX - drag[0], e.clientY - drag[1]) > 9) drag = null; };
  cv.onpointerup = function (e) {
    if (pl || drag == null) return; if (typeof drag === 'number') { if (moved) save(); drag = null; list(); draw(); return; } drag = null; var p = world(e), r = 24 * B.w / S, hit = null; [['a', cur.a], ['b', cur.b]].forEach(function (q) { q[1].forEach(function (s) { if (dist(p, s) < r) hit = [q[0], s]; }); });
    if (hit) { if (hit[0] !== R.t || ex) R.p = []; R.t = hit[0]; R.s = hit[1]; } else { if (ex) R.p = []; if (R.p.length >= 12) return; var z = cur.z.filter(function (q) { return dist(p, [q[1], q[2]]) < Math.max(r, q[3]); })[0]; R.p.push(z ? [z[1], z[2], 'cap'] : [Math.round(p[0]), Math.round(p[1]), 'go']); sel = R.p.length - 1; }
    save(); list(); draw();
  };
  cv.onpointercancel = function () { drag = null; };
  m.onclick = function (e) { var b = e.target.closest('[data-x]'); if (!b) return; var x = b.dataset.x; if (x === 'play') play(); else if (x === 'clr') { if (pl) stop(); R.p = []; sel = -1; save(); list(); draw(); } else if (x === 'del') { R.p.splice(+b.closest('li').dataset.i, 1); sel = -1; save(); list(); draw(); } };
  m.onchange = function (e) { var li = e.target.closest('li'); if (li) { R.p[+li.dataset.i][2] = e.target.value; sel = +li.dataset.i; save(); draw(); } else if (e.target.closest('.brs')) { if (pl) stop(); cur = W.filter(function (q) { return q.k === e.target.value; })[0]; X.set && X.set('brif/' + cur.k); load(); } };
  var ro = new ResizeObserver(function () { if (!pl) draw(); }); ro.observe(bx); load(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (!dead && !pl) draw(); });
  return { t: 'Маршрут до боя', off: function () { dead = true; pl = null; cancelAnimationFrame(raf); ro.disconnect(); m.onclick = m.onchange = null; } };
});
})();
