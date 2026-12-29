/* Разделы: самолёты, вертолёты, танки, моторы, винт. Радары одной страницей. Зона пуска ракеты: когда пускать, а когда рано */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, D = document, PI = Math.PI, nf = K.nf;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
function tone(n) { var d = X.dark(); return { ink: d ? '232,238,242' : '24,34,42', ac: d ? '242,96,47' : '217,68,28', te: d ? '69,199,191' : '17,122,118', ye: d ? '230,166,63' : '168,105,10' }[n]; }

/* ---------- полоса разделов: всё на виду ---------- */
var IC = {
  air: '<path d="M12 2.500l1.500 7L21 14v1.800l-7.500-2.200-.4 4.600 2.400 1.900V21.500L12 20.500l-3.500 1V20.100l2.400-1.900-.4-4.600L3 15.800V14l7.500-4.500z"/>',
  heli: '<path d="M3 5h16M11 5v3M5 12c0-2.600 2.500-4 6-4h1l7 3.500v1.500l-6 1.500c-1 .8-2.500 1.500-4 1.500-2.500 0-4-1.700-4-4zM8 16v2.500M12 15.500v3M5.500 18.500H15M20 9.500v5"/>',
  tank: '<path d="M3 15.500h18l-1.500 3.500h-15zM6 15.500v-3h11v3M9 12.500v-3h5.500l1.500 3M14.500 10.500H22"/>',
  eng: '<circle cx="12" cy="12" r="8.500"/><circle cx="12" cy="12" r="2.200"/><path d="M12 9.800C11 7 11.600 5 13.500 3.700M14 11.200c2-2.200 4-2.500 5.800-1.200M13.600 13.600c2.600 1.300 3.300 3.200 2.600 5.300M11 14c.2 3-1 4.600-3.200 5.200M9.900 12.300C7.100 13 5.200 12 4.200 10"/>',
  rot: '<path d="M12 20v-9M9 20h6M12 11a1.800 1.800 0 100-3.600 1.800 1.800 0 000 3.600zM10.300 9H2.500M13.700 9h7.800M8 14.500h8"/>'
};
X.hub = function (k) {
  var nh = K.P.filter(K.heli).length, L = [['air', '#planes', 'Самолёты', K.P.length - nh], ['heli', '#planes/heli', 'Вертолёты', nh], ['tank', '#tanks', 'Танки и зенитки', 5], ['eng', '#engines', 'Моторы', (window.EN || []).length], ['rot', '#vint/mi', 'Винт', 'в разрезе']];
  return '<nav class="hub" aria-label="Что разбираем">' + L.map(function (q) { return '<a href="' + q[1] + '"' + (q[0] === k ? ' aria-current="page"' : '') + '><svg viewBox="0 0 24 24" aria-hidden="true">' + IC[q[0]] + '</svg><b>' + q[2] + '</b>' + (q[3] ? '<span>' + q[3] + '</span>' : '') + '</a>'; }).join('') + '</nav>';
};

/* ---------- танки ---------- */
X.route('tanks', function (a, m) {
  var T = [['t72', 'Т‑72Б', 'СССР, 1985', 'Снаряды стоят кругом под экипажем.'], ['leo', 'Леопард 2A5', 'Германия, 1995', 'Лоб не пробить, зато крыша тонкая.'], ['abrams', 'Абрамс M1A2', 'США, 1992', 'Снаряды за стальной дверью, бей в людей и мотор.'], ['pantsir', 'Панцирь‑С1', 'Россия, 2008', 'Достаёт на 20 километров. Снимай первым.'], ['tung', 'Тунгуска', 'СССР, 1986', 'Дальше восьми километров бессильна.']];
  m.innerHTML = '<div class="wrap sec hubp">' + X.hub('tank') + '<h1>Танки и зенитки</h1><p class="lead" style="margin-top:20px">Твои цели. Разрежь и посмотри, где у них снаряды и люди.</p><div class="tkg">' + T.map(function (t) { return '<a class="tkc" href="#v/' + t[0] + '"><span><img src="img/v/' + t[0] + '.webp" alt="" loading="lazy"></span><strong>' + t[1] + '</strong><small>' + t[2] + '</small><p>' + t[3] + '</p></a>'; }).join('') + '<a class="tkc gm3" href="#games/tank"><strong>Куда бить?</strong><p>Игра на минуту: жми туда, где танк взорвётся.</p></a></div></div>';
  return { t: 'Танки и зенитки' };
});

/* ---------- когда пускать ---------- */
/* lock: где головка видит цель, на неё жёстко из файлов игры. go: откуда советую я */
X.fire = function (a) {
  var ir = a.k === 'ir', G = a.G || 20, T = a.T || 2, V = a.V || 2.5, d = a.d / 1000, F, far;
  if (ir) { F = { rear: a.rear / 1000, front: (a.front || 0) / 1000 }; far = d >= 45 ? 6 : T >= 4 ? 3 : G >= 35 ? 2.5 : V >= 2.4 ? 2.2 : 1.6; F.gr = Math.min(F.rear * .62, far); F.gf = F.front ? Math.min(F.front, F.front * .95) : 0; F.min = G >= 45 ? .3 : .5; }
  else if (a.k === 'arh') { F = { rear: d * .28, front: d * .55, see: a.see, gr: 8, gf: Math.min(25, d * .28), min: 2 }; }
  else { F = { rear: Math.min(a.see, d) * .55, front: Math.min(a.see, d * .7), see: a.see, gr: Math.min(a.see, d) * .24, gf: Math.min(a.see * (a.dl ? .9 : .6), d * .30, 22), min: a.see < 10 ? 1.5 : 2.5 }; }
  F.max = Math.max(F.rear, F.front); F.ir = ir; return F;
};
X.fireText = function (a) {
  var F = X.fire(a), g = [], b = [], G = a.G, n = function (v) { return nf(v, v < 10 ? 1 : 0); };
  if (F.ir) {
    g.push('<b>В хвост с ' + n(F.min) + '–' + n(F.gr) + ' км.</b> Сопло горячее, головка видит его с ' + n(F.rear) + ' км, но издалека ракета долетит уже без сил.');
    if (F.front) g.push('<b>В лоб с ' + n(F.front) + ' км и ближе.</b> Раньше не захватит. Дождался звука, сразу пускай: сходитесь быстро.');
    if (G >= 40 && a.ang >= 30) g.push('<b>Вбок, когда крутитесь.</b> Голова ракеты поворачивается на ' + a.ang + '°. Смотри на врага и пускай, нос доворачивать не надо.');
    if (!F.front) b.push('<b>В лоб.</b> Нос холодный, эта ракета его не увидит.');
    if (G <= 20) b.push('<b>Он крутит вираж.</b> Ракета держит только ' + G + ' g и проскочит мимо. Жди, пока выровняется.');
    b.push('<b>Он уже сыплет ловушки.</b> Подожди секунду тишины или пускай, когда он на форсаже.'); b.push('<b>За ним солнце.</b> Головка схватит солнце.');
    if (a.T) b.push('<b>Вдогон издалека.</b> Мотор ракеты горит ' + n(a.T) + ' с, дальше она только теряет скорость.');
  } else if (a.k === 'sarh') {
    g.push('<b>Навстречу с ' + n(Math.max(F.min, F.gf * .6)) + '–' + n(F.gf) + ' км.</b> Он сам летит на ракету, поэтому сил ей хватает.'); g.push('<b>Держи захват до попадания.</b> Ракета летит на отражение твоего радара. Отвернул совсем — она ослепла.');
    g.push('<b>Лучше, когда он выше тебя.</b> За ним небо, радару ничто не мешает.');
    b.push('<b>Он прижался к лесу, а радар у тебя без доплера.</b> Земля отвечает громче, захват сорвётся.'); if (G <= 20) b.push('<b>Он крутит вираж.</b> Держит только ' + G + ' g, проскочит мимо.'); b.push('<b>Он встал к тебе боком.</b> Доплер примет его за землю и потеряет.'); b.push('<b>Рядом второй враг.</b> Пока ведёшь этого, ты летишь почти прямо.');
  } else {
    g.push('<b>Навстречу с ' + n(F.gf * .6) + '–' + n(F.gf) + ' км, сам на высоте.</b> Наверху воздух тоньше, ракета долетит быстрее.'); g.push('<b>Веди его до ' + n(a.see) + ' км.</b> Дальше она включает свой радар и находит цель сама. Отворачивай.'); g.push('<b>Захватывай в СНП.</b> СПО врага не поймёт, что выбрали именно его.');
    b.push('<b>Совсем издалека по тому, кто смотрит на тебя.</b> Он развернётся, и ракета не догонит.'); b.push('<b>Он за горой.</b> Без линии на цель ракета не знает, куда лететь.'); b.push('<b>Ближе ' + n(F.min) + ' км.</b> Бери тепловую, она быстрее доворачивает.');
  }
  return { g: g.slice(0, 3), b: b.slice(0, 3) };
};
/* дальность под углом: f=0 сзади, PI в лоб */
function reach(F, f, w) { var r = w ? F.gr : F.rear, h = w ? F.gf : F.front, c = (1 + Math.cos(f)) / 2; if (F.ir) { if (!h) return f > 1.75 ? 0 : r * Math.pow(Math.max(0, Math.cos(f * .82)), .55); return h + (r - h) * Math.pow(c, 1.15); } return h + (r - h) * Math.pow(c, .8); }
X.verdict = function (a, F, d, f) {
  var n = function (v) { return nf(v, 1); }, side = Math.abs(f - PI / 2) < .2;
  if (!F.ir && side) return [0, 'Радар потерял', 'Он летит ровно поперёк. Доплер путает его с землёй. Подожди, пока повернёт.'];
  if (d < F.min) return [0, 'Слишком близко', 'Не успеет довернуть. ' + (F.ir ? 'Бей из пушки.' : 'Бери тепловую или пушку.')];
  if (F.ir && !F.front && f > 1.75) return [0, 'Не видит', 'Нос холодный. Этой ракете нужен его хвост.'];
  if (d > reach(F, f)) return [0, 'Далеко', F.ir ? 'Головка молчит. Отсюда она видит с ' + n(reach(F, f)) + ' км.' : 'Не дотянется. Ближе.'];
  if (d > reach(F, f, 1)) return [1, 'Рано', F.ir ? 'Захват есть, но ракета прилетит уже медленная. Он увернётся.' : 'Долетит, но без сил. Успеет увернуться.'];
  return [2, 'Пускай', f > 2.2 ? 'Летите навстречу, до попадания пара секунд.' : f < .9 ? (F.ir ? 'Хвост горячий, уйти трудно.' : 'Ему придётся разворачиваться, а поздно.') : (a.G >= 40 ? 'Сбоку тоже достанет: разворачивается очень резко.' : 'Захват держит, успеет довернуть.')];
};
X.zone = function (box, i, o) {
  var a = K.A[i], F = X.fire(a), S = { f: o && o.f != null ? o.f : .5, d: o && o.d ? o.d : F.gr * .7, b: o && o.b || -.6 }, dead = false, fly = null, drag = false, raf = 0, P = window.SCOPE.plane;
  var R = X.el('<div class="zn"><div class="znc"><canvas role="img" aria-label="Вид сверху: враг, ты и зона пуска"></canvas><p class="zne">Тяни себя мышкой</p></div><div class="znr"><div class="znv" aria-live="polite"></div><button type="button" class="btn a sml">Пустить</button></div></div>'); box.appendChild(R);
  var cv = $('canvas', R), c = cv.getContext('2d'), out = $('.znv', R), go = $('button', R), last = '', W = 0, H = 0, sc = 1, ox, oy;
  function ver() { var v = X.verdict(a, F, S.d, S.f), h = '<strong>' + v[1] + '</strong><span>' + nf(S.d, 1) + ' км, ' + (S.f < .75 ? 'сзади' : S.f > 2.4 ? 'в лоб' : 'сбоку') + '</span><p>' + v[2] + '</p>'; if (h !== last) { last = h; out.innerHTML = h; out.className = 'znv r' + v[0]; } return v; }
  function pos(e) { var b = cv.getBoundingClientRect(), x = (e.clientX - b.left - ox) / sc, y = (e.clientY - b.top - oy) / sc; S.d = cl(Math.hypot(x, y), .15, F.max * 1.12); var g = Math.atan2(y, x); /* враг летит влево: хвост справа */ S.f = Math.abs(g); S.b = g < 0 ? -1 : 1; fly = null; $('.zne', R).hidden = true; ver(); }
  cv.onpointerdown = function (e) { drag = true; cv.setPointerCapture(e.pointerId); pos(e); e.preventDefault(); }; cv.onpointermove = function (e) { if (drag) pos(e); }; cv.onpointerup = cv.onpointercancel = function () { drag = false; };
  go.onclick = function () { fly = { t: 0, v: ver()[0] }; };
  function zone(w, col, al, st) { var i, n = 90; c.beginPath(); for (i = 0; i <= n; i++) { var f = -PI + i / n * PI * 2, r = reach(F, Math.abs(f), w) * sc, x = Math.cos(f) * r, y = Math.sin(f) * r; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.closePath(); c.fillStyle = 'rgba(' + col + ',' + al + ')'; c.fill(); if (st) { c.lineWidth = 1.6; c.strokeStyle = 'rgba(' + col + ',' + st + ')'; c.stroke(); } }
  function draw(t) {
    if (dead) return; raf = requestAnimationFrame(draw); var b = cv.getBoundingClientRect(); if (!b.width || b.bottom < 0 || b.top > innerHeight) return; var pr = Math.min(2, devicePixelRatio || 1); W = b.width; H = b.height; if (cv.width !== Math.round(W * pr) || cv.height !== Math.round(H * pr)) { cv.width = Math.round(W * pr); cv.height = Math.round(H * pr); }
    var up = 0, k; for (k = 0; k <= 40; k++) up = Math.max(up, Math.abs(Math.sin(k / 40 * PI)) * reach(F, k / 40 * PI)); sc = Math.min((W - 56) / ((F.rear + Math.max(F.front, F.max * .18)) * 1.12), (H - 60) / (up * 2.05)); ox = 28 + Math.max(F.front, F.max * .18) * 1.06 * sc + Math.max(0, (W - 56 - (F.rear + Math.max(F.front, F.max * .18)) * 1.12 * sc) / 2); oy = H * .5;
    c.setTransform(pr, 0, 0, pr, 0, 0); c.clearRect(0, 0, W, H); c.save(); c.translate(ox, oy);
    zone(0, tone('ye'), .10, .5); if (!F.ir) { c.save(); c.globalCompositeOperation = 'destination-out'; [1, -1].forEach(function (s) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 4000, s * PI / 2 - .2, s * PI / 2 + .2); c.closePath(); c.fill(); }); c.restore(); } zone(1, tone('te'), .30, .9); if (!F.ir) { c.save(); c.globalCompositeOperation = 'destination-out'; [1, -1].forEach(function (s) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 4000, s * PI / 2 - .2, s * PI / 2 + .2); c.closePath(); c.fill(); }); c.restore(); }
    c.setLineDash([3, 6]); c.lineWidth = 1; c.strokeStyle = 'rgba(' + tone('ink') + ',.22)'; var lx = 0, st = [.5, 1, 2, 3, 5, 10, 20].filter(function (v) { return F.max / v < 6; })[0] || 20; for (k = st; k < F.max * 1.05; k += st) { c.beginPath(); c.arc(0, 0, k * sc, -.5, .5); c.stroke(); c.fillStyle = 'rgba(' + tone('ink') + ',.6)'; c.font = '500 13px "Fira Sans",sans-serif'; c.textAlign = 'center'; if (k * sc > 52 && k * sc - lx > 46) { c.fillText(nf(k, 1) + ' км', k * sc, 4); lx = k * sc; } } c.setLineDash([]);
    var bang = fly && fly.hit; if (!bang) P(c, 0, 0, 15, -PI / 2, 'rgb(' + tone('ac') + ')'); if (F.ir && !bang) { var gr = c.createRadialGradient(18, 0, 0, 18, 0, 20); gr.addColorStop(0, 'rgba(255,150,60,.9)'); gr.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = gr; c.beginPath(); c.arc(18, 0, 20, 0, PI * 2); c.fill(); }
    var x = Math.cos(S.f) * S.d * sc, y = (S.b < 0 ? -1 : 1) * Math.sin(S.f) * S.d * sc, hd = Math.atan2(-y, -x); P(c, x, y, 14, hd + PI / 2, 'rgb(' + tone('ink') + ')'); c.beginPath(); c.arc(x, y, 24 + Math.sin(t / 420) * 2, 0, PI * 2); c.lineWidth = 1.4; c.strokeStyle = 'rgba(' + tone('ink') + ',.35)'; c.stroke();
    if (fly) { fly.t += .016; var u = Math.min(1, fly.t / .95), ok = fly.v === 2, q = fly.v === 0 ? 0 : fly.v === 1 ? .72 : 1, w = Math.min(u, q || .55), sw = ok ? 0 : (u > .45 ? (u - .45) * 1.7 : 0), mx = x + (0 - x) * w - Math.sin(hd) * sw * 60, my = y + (0 - y) * w + Math.cos(hd) * sw * 60; if (!fly.hit) { c.beginPath(); c.moveTo(x, y); c.lineTo(mx, my); c.lineWidth = 3; c.strokeStyle = 'rgba(' + tone('ink') + ',.25)'; c.stroke(); c.beginPath(); c.arc(mx, my, 4, 0, PI * 2); c.fillStyle = 'rgb(255,180,80)'; c.fill(); } if (u >= 1 && ok && !fly.hit) { fly.hit = fly.t; } if (fly.hit) { var z = (fly.t - fly.hit) * 1.6; c.beginPath(); c.arc(0, 0, 8 + z * 46, 0, PI * 2); c.fillStyle = 'rgba(255,140,50,' + Math.max(0, .8 - z * .8) + ')'; c.fill(); if (z > 1.8) fly = null; } else if (u >= 1 && fly.t > 1.6) fly = null; }
    c.restore();
  }
  ver(); raf = requestAnimationFrame(draw);
  return { el: R, set: function (z) { i = z; a = K.A[i]; F = X.fire(a); S.d = F.gr * .7; S.f = F.ir ? .5 : 2.7; last = ''; fly = null; ver(); }, off: function () { dead = true; cancelAnimationFrame(raf); } };
};
/* блок для страницы ракеты */
X.fireBlock = function (box, i) {
  var a = K.A[i], t = X.fireText(a), s = X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Когда пускать</h2><div class="znw rv"></div><div class="fgb rv" data-t><div><h3>Хорошо</h3><ul>' + t.g.map(function (q) { return '<li>' + q + '</li>'; }).join('') + '</ul></div><div class="no"><h3>Плохо</h3><ul>' + t.b.map(function (q) { return '<li>' + q + '</li>'; }).join('') + '</ul></div></div><p class="cap" style="margin-top:22px">Жёлтым — откуда ' + (a.k === 'ir' ? 'головка видит цель, числа из файлов игры' : 'ракета в принципе достанет') + '. Бирюзовым — откуда советую пускать я.</p></div></section>'); box.appendChild(s);
  return X.zone($('.znw', s), i, a.k === 'ir' ? {} : { f: 2.7 });
};

/* ---------- радары одной страницей ---------- */
var EX = [
  [5, 'БВБ', '[B]', 'Крутитесь в двух километрах', 'Искать на экране некогда. Нажал, повёл нос на врага, радар схватил сам. Дальше десяти километров бесполезен.'],
  [2, 'ИД', '[Alt]+[B]', 'Враг прижался к лесу', 'Обычный радар видит кашу: лес отвечает громче. Доплер оставляет на экране только то, что движется.'],
  [6, 'СНП', '[Alt]+[B]', 'Их трое, и они далеко', 'Ведёт всех сразу, и ни один не узнает, что выбран. Из него пускают РВВ‑АЕ: дальше она летит сама.'],
  [7, 'ОЛС', '[Alt]+[A]', 'Хочешь подойти тихо', 'Смотрит на тепло и ничего не излучает. У врага тишина до самой ракеты.'],
  [4, 'ОЛС', '[Alt]+[A]', 'Встал боком и пропал', 'Это нотч: доплер принял его за землю. Теплу всё равно, куда он летит.'],
  [8, 'СНДЦ', '[Alt]+[B]', 'Ищешь колонну танков', 'Показывает на земле всё, что едет. Кто стоит, того не видно.']
];
X.route('radars', function (a, m) {
  var ids = [], find = function (n) { return K.A.findIndex(function (q) { return q.n === n; }); }, MS = [['Р-73', 'Р‑73'], ['Р-60М', 'Р‑60М'], ['Р-3Р', 'Р‑3Р'], ['Р-24Р', 'Р‑24Р'], ['Р-27ЭР1', 'Р‑27ЭР'], ['РВВ-АЕ', 'РВВ‑АЕ'], ['AIM-9M', 'AIM‑9M'], ['AIM-120B', 'AIM‑120B']].map(function (q) { return [String(find(q[0])), q[1]]; }).filter(function (q) { return q[0] >= 0; });
  var RD = {}, SP = {}; K.P.forEach(function (p) { var d = K.rdr(p), s = K.spo && K.rwr(p) ? K.spo(p) : null; if (d && d.k && !RD[d.k]) RD[d.k] = [d, p]; if (s && !SP[s.n]) SP[s.n] = [s, p]; });
  var RL = Object.keys(RD).map(function (k) { return RD[k]; }), SL = Object.keys(SP).map(function (k) { return SP[k]; }), su = function (q) { return q[1].c === 'ussr' ? 0 : 1; }; RL.sort(function (x, y) { return su(x) - su(y) || (y[1].h - x[1].h); }); SL.sort(function (x, y) { return su(x) - su(y) || (y[1].h - x[1].h); });
  m.innerHTML = '<div class="wrap sec rdp"><h1>Радары и СПО</h1><p class="lead" style="margin-top:20px">Как увидеть первым, когда пускать и кто сейчас смотрит на тебя.</p>' +
    '<nav class="hub sm" aria-label="На странице"><a href="#x" data-to="r1"><b>Что включить</b></a><a href="#x" data-to="r2"><b>Когда пускать</b></a><a href="#x" data-to="r3"><b>Живые радары</b></a><a href="#x" data-to="r4"><b>СПО со звуком</b></a><a href="#games"><b>Мини‑игры</b></a></nav>' +
    '<section id="r1"><h2 class="rv">Что включить прямо сейчас</h2><div class="exg">' + EX.map(function (e, i) { return '<a class="exc rv" style="--i:' + i % 3 + '" href="#when/' + e[0] + '"><span>' + e[3] + '</span><strong>' + e[1] + '</strong>' + X.k(e[2]) + '<p>' + e[4] + '</p></a>'; }).join('') + '</div><p style="margin-top:26px"><a class="btn o" href="#when">Попробовать все восемь случаев</a></p></section>' +
    '<section id="r2"><h2 class="rv">Когда какую пускать</h2><p class="lead rv">Красный — враг, летит влево. Встань сзади, сбоку, спереди и нажми «Пустить».</p><div class="msb"></div><div class="znw"></div><div class="fgb" data-t></div></section>' +
    '<section id="r3"><h2 class="rv">Живые радары</h2><p class="lead rv">Макет на столе: двигай врага, меняй режим и смотри на экран.</p><div class="rdl">' + RL.map(card('r')).join('') + '</div></section>' +
    '<section id="r4"><h2 class="rv">СПО: кто на тебя смотрит</h2><p class="lead rv">Включи звук и запомни, как пищит поиск, захват и пуск.</p><div class="rdl">' + SL.map(card('s')).join('') + '</div></section></div>';
  function card(t) { return function (q, i) { var d = q[0]; return '<a class="rdc' + (i > 7 ? ' mr' : '') + '" href="#' + (t === 'r' ? 'r/' + d.k + '/' + q[1].id : 's/' + q[1].id) + '"><span>' + X.pimg(q[1]) + '</span><strong>' + d.n + '</strong><small>' + X.esc(K.name(q[1])) + '</small></a>'; }; }
  $$('.rdl', m).forEach(function (l) { if (!$('.mr', l)) return; var b = X.el('<button type="button" class="btn o">Показать все ' + l.children.length + '</button>'); b.onclick = function () { l.classList.add('all'); b.remove(); }; l.after(b); });
  var z = X.zone($('.znw', m), +MS[0][0], {}), fg = $('.fgb', m); function txt(i) { var t = X.fireText(K.A[i]); fg.innerHTML = '<div><h3>Хорошо</h3><ul>' + t.g.map(function (q) { return '<li>' + q + '</li>'; }).join('') + '</ul></div><div class="no"><h3>Плохо</h3><ul>' + t.b.map(function (q) { return '<li>' + q + '</li>'; }).join('') + '</ul></div><p class="cap">Жёлтым — откуда ракета видит или достанет, бирюзовым — откуда советую пускать. <a class="lnk" href="#w/' + i + '">Разобрать ракету</a></p>'; }
  $('.msb', m).appendChild(X.seg(MS, MS[0][0], function (v) { z.set(+v); txt(+v); X.terms(fg); }, 'Какая ракета')); txt(+MS[0][0]);
  return { t: 'Радары и СПО', off: function () { z.off(); } };
});
})();
