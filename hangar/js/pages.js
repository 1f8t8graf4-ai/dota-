/* Главная, самолёты, страница самолёта, двигатель, фирма */
(function () {
'use strict';
var $ = X.$, $$ = X.$$, esc = X.esc, nf = K.nf, pl = K.pl;
var MODES = [['paint', 'Краска'], ['ink', 'Чертёж'], ['cut', 'Вырез'], ['xray', 'Рентген'], ['explode', 'По частям']];

/* ---------- самолёт в 3D ---------- */
var JET = /^(tj|ab|tf|fa)$/;
function gunKind(p) { var g = K.guns(p).filter(function (q) { return !q.mg; })[0] || K.guns(p)[0]; if (!g) return null; return /GAU-8/.test(g.n) ? 'gau' : g.i.t === 'gat' ? 'gat' : g.i.t === 'two' ? 'two' : 'one'; }
function hspots(p, t) {
  var A = t.A, x = p.x || {}, L = [], n = p.guns.length, two = K.rotor(p) === 'ka';
  L.push({ k: 'rotor', part: 25, at: [A.rotor[0], 0, (two ? A.rotor2 : A.rotor)[2] + .12], t: two ? 'Два винта' : 'Винт', az: .6, el: .30, z: .5 });
  L.push({ k: 'engine', pid: 1, part: 12, at: A.engine, t: 'Двигатель', az: .7, el: .30, z: .5, ex: [-.10 * t.L, .16 * t.L, .10 * t.L] });
  if (A.gearbox) L.push({ k: 'gbox', pid: 19, part: 12, at: [A.gearbox[0] + .5, A.gearbox[1], A.gearbox[2]], t: 'Редуктор', az: .8, el: .34, z: .46, ex: [0, .19 * t.L, 0] });
  if (A.trotor) L.push({ k: 'tail', part: 26, at: A.trotor, t: 'Хвостовой винт', az: 2.3, el: .16, z: .5 });
  L.push({ k: 'cockpit', pid: 6, part: 15, at: A.cockpit, t: 'Кабина', az: .8, el: .42, z: .42 });
  if (x.rad && A.radar) L.push({ k: 'radar', pid: 4, part: A.radar[2] > 2 ? 14 : 1, at: A.radar, t: 'Радар', az: .5, el: .2, z: .42 });
  if (A.laser) L.push({ k: 'opt', part: 29, at: A.laser, t: 'Глаза', az: .5, el: .02, z: .36 });
  if (A.gun && n) L.push({ k: 'gun', part: 28, at: A.gun, t: n > 1 || p.guns[0][1] > 1 ? 'Пушки' : 'Пушка', az: .75, el: 0, z: .42 });
  if (p.w.length) L.push({ k: 'pylon', part: 8, at: A.pylon || A.wing, t: 'Подвеска', az: .95, el: .02, z: .5 });
  if (x.cm && A.flare) L.push({ k: 'flare', pid: 9, part: 0, at: A.flare, t: 'Ловушки', az: 2.0, el: .34, z: .5 });
  if (x.rwr && A.fin) L.push({ k: 'rwr', pid: 14, part: 4, at: [A.fin[0] + .2, A.fin[1], A.fin[2] + .2], t: 'СПО', az: 2.0, el: .22, z: .55 });
  return L;
}
function spots(p, t) {
  if (K.heli(p)) return hspots(p, t);
  var A = t.A, x = p.x || {}, e = K.eng(p), jet = JET.test(e.e[5]), L = [], sd = Math.abs(A.engine[1]) > .15 ? 1 : 0, w = A.wing, W = p.w.length;
  L.push({ k: 'engine', pid: 1, part: jet ? 6 : e.e[5] === 'tp' ? 9 : 10, at: A.engine, t: 'Двигатель', az: jet ? 2.15 : .55, el: .28, z: jet ? .6 : .55, ex: jet ? [.36 * t.L, -.19 * t.L, sd * .13 * t.L] : [-(e.e[5] === 'tp' ? .12 : .30) * t.L, sd * .05 * t.L, 0] });
  if (A.radar && x.rad) L.push({ k: 'radar', pid: 4, part: 1, at: A.radar, t: 'Радар', az: .42, el: .2, z: .5 }); else if (A.laser && x.laser) L.push({ k: 'laser', part: 1, at: A.laser, t: 'Лазер', az: .42, el: .16, z: .46 });
  L.push({ k: 'cockpit', pid: 6, part: 15, at: A.cockpit, t: 'Кабина', az: .8, el: .5, z: .44 });
  if (A.gun && p.guns.length) L.push({ k: 'gun', pid: 7, part: 14, at: A.gun, t: p.guns.length > 1 || p.guns[0][1] > 1 ? 'Пушки' : 'Пушка', az: .7, el: -.12, z: .48 });
  L.push({ k: 'wing', pid: 18, part: 3, at: w, t: 'Крыло', az: 1.05, el: .5, z: .72 });
  if (W) L.push({ k: 'pylon', part: 8, at: A.pylon || [w[0] - .25, w[1] * .52, w[2] - .28], t: 'Подвеска', az: .95, el: -.1, z: .58 });
  if (x.cm) L.push({ k: 'flare', pid: 9, part: A.flare && A.flare[1] > 1 ? 3 : 0, at: A.flare || [t.L * .8, .3, A.engine[2]], t: 'Ловушки', az: 2.2, el: .4, z: .55 });
  if (x.rwr) L.push({ k: 'rwr', pid: 14, part: 4, at: [A.fin[0] + .25, A.fin[1], A.fin[2] + .35], t: 'СПО', az: 2.0, el: .22, z: .6 });
  if (x.rad && x.rad.ir && A.irst) L.push({ k: 'irst', part: 2, at: A.irst, t: 'ОЛС', az: .5, el: .3, z: .4 });
  if (A.armor || p.id.indexOf('il-2') === 0) L.push({ k: 'armor', pid: 17, part: 0, at: A.armor || [3.2, .5, .1], t: 'Броня', az: .75, el: .1, z: .46 });
  return L;
}
/* как открывается фонарь: slide назад, side вправо, left влево, иначе вверх на задней петле */
var HOOD = { side: /^(bf109|me262|mig21|mig25|su25|yak38|l39|hawk|he219|bv155|mb326|yak130)/, left: /^f104/, slide: /^(mig15|mig17|mig19|q5|la174|yak30|f86|f84g|f89|f11|su7|su11|su15|yak28|harrier|av8b|hunter|seahawk|attacker|meteor|strikemaster|seavixen|buccaneer|j29|md450|p59)/ };
X.hood = function (b, jet) { return HOOD.side.test(b) ? 'side' : HOOD.left.test(b) ? 'left' : HOOD.slide.test(b) || !jet ? 'slide' : 'back'; };
var ACTS = [['eng', 'Мотор', '<circle cx="12" cy="12" r="8.6"/><circle cx="12" cy="12" r="1.9"/><path d="M12 10.100C11.600 7.600 12.400 5.300 14.200 3.700M13.650 11.050C15.600 9.450 18 8.980 20.300 9.750M13.650 12.950C16 13.850 17.600 15.700 18.100 18M12 13.900C12.400 16.400 11.600 18.700 9.800 20.300M10.350 12.950C8.400 14.550 6 15.020 3.700 14.250M10.350 11.050C8 10.150 6.400 8.300 5.900 6"/>'],
  ['gear', 'Шасси', '<path d="M7.500 3l4.200 9.500M4.500 3h7M9.700 8.200l4.600-3.200"/><circle cx="13.400" cy="16.200" r="4.800"/><circle cx="13.400" cy="16.200" r="1.300"/>'],
  ['flap', 'Закрылки', '<path d="M2 11.500C4.500 7.600 10.500 7 15 10.300V12.700C10.500 13.300 5 13.200 2 11.500Z"/><path d="M16.300 11.300L22 17.500 15.900 13.900Z"/>'],
  ['brake', 'Тормоз', '<path d="M2.500 18.500h19M10 18.500L16.500 8M10 18.500h3.600"/><path d="M2.500 9.500h6.500M2.500 13.200h5M6.800 7.300L9 9.500 6.800 11.700"/>'],
  ['hood', 'Фонарь', '<path d="M2.500 19h19M5 19c.6-2.200 2-3.600 4-4.200M20 18.500C19.500 11.500 14.500 6.800 7.800 6.200 9.300 11 13.500 15.600 20 18.500Z"/>'],
  ['stick', 'Рули', '<path d="M5.500 20.500h13M12 20.500v-9.300M10 11.200h4l.6-6.200a1.500 1.500 0 0 0-1.500-1.700h-2.200A1.500 1.500 0 0 0 9.400 5Z"/><path d="M8 15.500c-2 .2-3.300.8-3.300.8M16 15.500c2 .2 3.300.8 3.300.8"/>']];
/* что нужно, чтобы собрать самолёт: файлы, кабина, подвижные части. Одно и то же для страницы и для полёта */
X.planeOpts = function (p, q) {
  var b = K.bin[p.id], t = q[b], e = K.eng(p), jet = JET.test(e.e[5]);
  return { t: t, e: e, jet: jet, b: b, op: { bin: 'm/g/' + b + '.bin', tex: 'm/t/' + p.id + '.webp', meta: t, hood: X.hood(b, jet), jet: jet, crew: p.crew > 1 ? 2 : 1, sil: (q._sil || []).indexOf(p.id) >= 0, ck: { jet: jet, year: +String((K.type(p) || {}).year || '').replace(/\D+/g, '').slice(0, 4) || 1950, c: p.c, heli: K.heli(p) ? 1 : 0, rad: p.x && p.x.rad && !p.x.rad.ir, hud: p.h >= 9.7 } },
    live: { G: t.G, B: t.B, E: t.E, P: t.P, F: t.F, W: t.W, c: p.c, jet: jet, eng: e.e[5] } };
};
X.plane3d = function (el, p, o) {
  o = o || {}; el.classList.add('wait');
  return Promise.all([X.three(), X.json('m/meta.json')]).then(function (q) {
    if (!el.isConnected) return null;
    var z = X.planeOpts(p, q[1]), b = z.b, t = z.t, e = z.e, jet = z.jet, op = z.op, k;
    if (o.pins !== false) op.spots = spots(p, t);
    for (k in o) op[k] = o[k];
    (K.mt = K.mt || {})[p.id] = t; var api = V3D.mount(el, op); api.t = t;
    api.ready.then(function () { if (window.LIVE) LIVE.fit(api, z.live); if (api.onlive) api.onlive(); });
    api.nutro = api.ready.then(function () { return SYS.fit(api, { G: t.G, J: t.J, c: p.c, armor: /^(a_10|su_25|su_39|il[-_]|hs-129|il_)/.test(p.id) || !!t.A.armor, rwr: p.x && p.x.rwr, skel: 'm/s/' + b + '.bin', heli: K.heli(p) ? 1 : 0, P: t.P, A: t.A, E: t.E, F: t.F, W: t.W, L: t.L, jet: jet, crew: p.crew > 1 ? 2 : 1, eng: { t: e.e[5], L: e.e[6], R: e.e[7] }, rad: p.x && p.x.rad ? (function (d) { return d ? { pd: /[dae]/.test(d.kd), sm: d.kd === 'r' } : { pd: p.x.rad.pd }; })(K.rdr(p)) : null, gun: gunKind(p) }); }).catch(function (r) { console.warn(r); });
    return api;
  });
};

/* что за деталь */
function dl(L) { return '<dl class="kv">' + L.filter(function (l) { return l && l[1]; }).map(function (l) { return '<dt>' + l[0] + '</dt><dd>' + l[1] + '</dd>'; }).join('') + '</dl>'; }
var EH = { tj: 'Компрессор сжимает воздух, в камерах горит керосин, горячий газ крутит турбину и вылетает назад. Турбина сидит на одном валу с компрессором, поэтому мотор держит сам себя.', tf: 'Воздух делится. Меньшая часть идёт в огонь, большая обтекает его по второму контуру. Струя выходит холоднее и толще: тяги столько же, керосина меньше, тепловой ракете труднее.', tp: 'Внутри та же реактивная турбина, только почти вся сила уходит на винт. На малой скорости так выгоднее.', rk: 'Воздух не нужен совсем: окислитель возит с собой. Тяга огромная, топлива хватает на несколько минут.', v12: 'Двенадцать цилиндров в два ряда. Бензин горит по очереди, поршни толкают один вал, вал через шестерни крутит винт. Цилиндры остужает вода, поэтому где‑то торчит радиатор.', i12: 'Двенадцать цилиндров висят вниз головой. Так винт выше от земли, лётчику лучше видно вперёд, и пушку можно поставить между рядами. Остужает вода.', h24: 'По сути два плоских мотора друг на друге, 24 цилиндра. Вместо клапанов ходят гильзы.' };
EH.ts = 'Горячий газ сначала крутит компрессор, потом ещё одну турбину. Она сидит на отдельном валу и ничего, кроме винта, не знает. Поэтому винт держит обороты, даже когда мотор прибавляет.'; EH.ab = EH.tj + ' На форсаже керосин льют ещё и за турбину: тяги больше в полтора раза, топлива уходит втрое больше.'; EH.fa = EH.tf + ' На форсаже керосин льют ещё и в саму струю за турбиной.'; EH.r9 = EH.r14 = EH.r18 = EH.r28 = 'Цилиндры стоят звездой вокруг вала, их остужает встречный воздух. Воды и радиатора нет, поэтому одна пуля такой мотор не убьёт.';
function part(p, k) {
  var x = p.x || {}, e, r, g;
  if (k === 'engine') { e = K.eng(p); var tp = JET.test(e.e[5]) ? 'Тяга' : 'Сила', oth = K.withEng(e.k).filter(function (q) { return q !== p; }).slice(0, 5); return { n: e.e[2], t: '<p>' + e.e[9] + '</p>' + dl([['Сколько', e.n > 1 ? e.n + ' ' + pl(e.n, 'штука', 'штуки', 'штук') : 'один'], [tp, e.e[8]]]), how: '<p>' + (EH[e.e[5]] || '') + '</p>', who: dl([['Фирма', e.e[3]], ['Первый запуск', e.e[4]]]) + (oth.length ? '<p>С этим же мотором: ' + oth.map(function (q) { return '<a class="lnk" href="#p/' + q.id + '">' + esc(K.name(q)) + '</a>'; }).join(', ') + '.</p>' : ''), more: '<a class="btn" href="#e/' + e.k + '">Запустить двигатель</a>' }; }
  if (k === 'radar') { r = K.radar(p); var D = K.rdr ? K.rdr(p) : null; return { n: D ? D.n : 'Радар ' + (r.n && !/^\d/.test(r.n) ? K.nb(r.n) : ''), t: (D && D.t ? '<p>' + D.t + '</p>' : '') + '<p>' + r.L.slice(0, 2).join(' ') + '</p>' + dl([['Видит', 'до ' + nf(r.r, 0) + ' км'], ['По сторонам', '±' + r.az + '°']]), how: D ? '<p>' + D.how + '</p>' : '', who: D && D.who ? D.who : '', more: '<a class="btn" href="' + (D ? '#r/' + D.k + '/' + p.id : '#l/radar') + '">' + (D ? 'Включить радар' : 'Научиться') + '</a>' }; }
  if (k === 'laser') return ['Лазер в носу', '<p>За стеклом стоит лазер. Светит только вперёд, поэтому нос держи на танке, пока ракета не прилетит.</p><p>Включается на [2].</p>', '<a class="btn" href="#l/laser">Урок про лазер</a>'];
  if (k === 'rotor') { var ka = K.rotor(p) === 'ka'; return { n: ka ? 'Два винта навстречу' : 'Несущий винт', t: '<p>' + (ka ? 'Один крутится вправо, другой влево. Силы гасят друг друга, поэтому хвостовой винт не нужен, и боковой ветер ему почти не мешает.' : 'И крыло, и руль сразу. Наклонил винт вперёд, полетел вперёд. Прибавил шаг, полез вверх.') + '</p>', how: '<p>Каждая лопасть умеет поворачиваться вокруг себя. Все стали круче: подъём. Сзади круче, спереди положе: винт клонится вперёд. Этим командует тарелка под втулкой.</p>', who: '', more: '<a class="btn" href="#vint/' + K.rotor(p) + '">Покрутить самому</a>' }; }
  if (k === 'gbox') return { n: 'Главный редуктор', t: '<p>Моторы крутятся в десятки раз быстрее винта. Редуктор замедляет вращение и собирает силу обоих моторов на одном валу.</p>', how: '<p>Внутри шестерни стоят в несколько ступеней. Последняя планетарная: маленькие бегают вокруг средней и тащат вал винта.</p>', who: '', more: '<a class="btn" href="#vint/' + K.rotor(p) + '">Посмотреть внутри</a>' };
  if (k === 'tail') return { n: 'Хвостовой винт', t: '<p>Главный винт крутится в одну сторону, а корпус рвётся в другую. Этот винт его держит.</p><p>Отстрелили хвост, и вертолёт закрутит волчком. Поэтому по хвосту и целятся.</p>', how: '<p>Мотора в хвосте нет. От редуктора через всю балку идёт длинный вал.</p>', who: '', more: '<a class="btn" href="#vint/mi">Как это связано</a>' };
  if (k === 'opt') return { n: 'Прицел в носу', t: '<p>' + (x.tvd || x.th ? 'Камеры дневная и тепловая, рядом лазер.' : 'Прицел стрелка, рядом лазер или радиоканал для ракет.') + ' Ими ищут танки за несколько километров и ведут ракету.</p><p>Открыть: [ПКМ] или [X].</p>', how: '<p>Стекло стоит на подвесе и держит картинку ровно, как бы вертолёт ни трясло.</p>', who: '', more: '<a class="btn" href="#keys">Кнопки вертолёта</a>' };
  if (k === 'cockpit' && K.heli(p)) return ['Кабина', '<p>' + (/^ka_5/.test(p.id) ? 'Единственные боевые вертолёты с катапультой. Сначала отстреливаются лопасти, потом ракета вытягивает кресло.' : /^mi_(24|28|35)/.test(p.id) ? 'Двое, один за другим. Спереди тот, кто ищет и стреляет, сзади выше сидит лётчик.' : 'Лётчики сидят рядом, позади целая комната для солдат или груза.') + '</p>' + (/^(ka_5|mi_28)/.test(p.id) ? '<p>Кабина бронированная. Стёкла держат крупный пулемёт.</p>' : '<p>Катапульты нет.</p>') + '<p>Посмотреть изнутри: [V].</p>', '<a class="lnk" href="#keys">Кнопки вертолёта</a>'];
  if (k === 'cockpit') return ['Кабина', '<p>' + (p.crew > 1 ? (p.cls === 'exp_bomber' ? 'Экипаж ' + p.crew + '. Стрелки сами отбиваются от тех, кто подлетел сзади.' : 'Экипаж ' + p.crew + '.') : 'Ты тут один: летишь, целишься и следишь за всем сам.') + (p.r >= 5 ? ' Кресло с ракетой: дёрнул ручку, и тебя выкинуло раньше, чем самолёт развалился.' : ' Катапульты нет, прыгать придётся самому.') + '</p><p>Посмотреть изнутри: [V].</p>', p.r >= 5 ? '<a class="lnk" href="#keys">Все кнопки</a>' : ''];
  if (k === 'gun') { g = K.guns(p); return [g.map(function (q) { return K.nb(q.n) + (q.q > 1 ? ' ×' + q.q : ''); }).slice(0, 2).join(' и '), '<p>' + gunText(g[0]) + '</p>' + dl([['Калибр', nf(g[0].i.c) + ' мм'], ['Длина', nf(g[0].i.L, 2) + ' м']]) + (p.gp ? '<p>Под крыло ещё вешают контейнеры с пушками: ' + p.gp.map(K.nb).join(', ') + '.</p>' : ''), '<a class="btn" href="#w/' + encodeURIComponent('g:' + g[0].n) + '">Разобрать пушку</a>']; }
  if (k === 'wing') return ['Крыло', '<p>' + K.wing(p) + '</p>' + dl([['Полный круг', p.turn ? nf(p.turn, 0) + ' с' : ''], ['Набор высоты', p.climb ? nf(p.climb, 0) + ' м/с' : '']]), ''];
  if (k === 'pylon') { var S = K.sets(p), n = S[0] && S[0].all ? S[0].all.filter(function (q) { return q[0] >= 0; }).length : 0; return ['Подвеска', '<p>Сюда вешают бомбы, ракеты и баки.' + (n ? ' Точек ' + n + ', каждую настраиваешь отдельно.' : ' Наборы готовые, выбираешь целиком.') + ' Видов оружия: ' + p.w.length + '.</p>', S.length ? '<a class="btn" href="#set" data-to="set">Готовые наборы</a>' : '<a class="btn" href="#arm" data-to="arm">Что можно взять</a>']; }
  if (k === 'flare') return ['Ловушки', '<p>Горят жарче мотора. Тепловая ракета видит яркое пятно и уходит за ним. Перед сбросом убери газ, чтобы твой мотор был холоднее.</p>' + dl([['Сколько', x.cm + ' ' + pl(x.cm, 'штука', 'штуки', 'штук')], ['Кнопка', '<kbd>Мышь 4</kbd>']]), '<a class="btn" href="#l/dodge">Уйти от ракеты</a>'];
  if (k === 'rwr') { r = K.rwr(p); var q9 = K.spo(p); return { n: q9.n, t: '<p>СПО, уши самолёта: антенны слышат чужие радары.</p><p>' + r.L.join(' ') + '</p>', how: '<p>Радар светит, чтобы получить эхо. До тебя луч доходит целым, а к нему возвращается слабый отзвук. Поэтому ты слышишь его раньше, чем он видит тебя.</p>', who: q9.by || q9.nm ? '<p>' + (q9.by ? q9.by + '. ' : '') + q9.nm + '</p>' : '', more: '<a class="btn" href="#s/' + p.id + '">Включить СПО</a>' }; }
  if (k === 'irst') return ['ОЛС', '<p>Шарик перед кабиной видит тепло. Находит самолёты километров за ' + nf(x.rad.ir, 0) + ', и враг об этом не узнаёт: ничего не светит.</p>', '<a class="btn" href="#l/radar">Урок про ОЛС</a>'];
  if (k === 'armor') return ['Броня', '<p>' + (/^a_10/.test(p.id) ? 'Лётчик сидит в ванне из титана весом больше полутонны. Держит снаряды 23 мм.' : /^su/.test(p.id) ? 'Кабина сварена из титановых листов толщиной до 24 мм. Баки внутри забиты губкой: пробили — не взорвались.' : 'Броня здесь и есть корпус: мотор, баки и лётчик сидят внутри стальной ванны. Поэтому Ил‑2 возвращались в дырках.') + '</p>', ''];
  return [k, '', ''];
}
var GT = { mg: 'Пулемёт. Самолёты режет, танкам щекотно.', can: 'Обычная автоматическая пушка: один ствол, затвор ходит туда‑сюда.', sp: 'Пружина намотана прямо на ствол и гасит отдачу. Простая и надёжная.', rev: 'Один ствол и барабан на пять патронов, как у револьвера. Первый же снаряд летит в полную силу, разгонять ничего не надо.', gat: 'Гатлинг: стволы крутятся, каждый успевает остыть. Выпускает снаряды сплошной струёй.', two: 'Два ствола стреляют по очереди: отдача одного заряжает второй.', one: 'Один ствол, короткий ход. Лёгкая и невероятно скорострельная.', big: 'Калибр как у маленькой зенитки. Снарядов мало, хватает одного.' };
function gunText(g) { return GT[g.i.t] || GT.can; }
X.gunText = gunText; X.dl = dl; X.MODES = MODES;

/* ---------- первый экран с моделью: общий для самолёта, оружия, двигателя, танка ---------- */
var ICO = { full: '<svg viewBox="0 0 24 24"><path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/></svg>', back: '<svg viewBox="0 0 24 24"><path d="M4 9h5V4M20 9h-5V4M4 15h5v5M20 15h-5v5"/></svg>', plus: '<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>', minus: '<svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg>' };
X.stage = function (box, o) {
  /* o: title, sub, modes, make(el)->Promise(api), part(k)->[t,html,links] | {n,t,how,who,more}, find(h)->то же по детали, name(h), off */
  var R = X.el('<section class="st1"><div class="ttl"><h1>' + o.title + '</h1><p>' + (o.sub || '') + '</p></div><div class="stg wait" role="img" aria-label="' + esc(o.alt || '') + '"><p class="nogl">Твой браузер не показывает 3D. Всё остальное работает.</p></div><div class="tls"><button type="button" class="ic" data-z="full" aria-label="На весь экран">' + ICO.full + '</button><button type="button" class="ic" data-z="in" aria-label="Ближе">' + ICO.plus + '</button><button type="button" class="ic" data-z="out" aria-label="Дальше">' + ICO.minus + '</button></div><div class="bar"></div></section>');
  box.appendChild(R);
  var st = $('.stg', R), bar = $('.bar', R), tls = $('.tls', R), api = null, dead = false, prt = null, mode = 'paint', full = false, iso = null, sl = X.el('<input class="sld" type="range" min="0" max="100" value="100" aria-label="Насколько раскрыть" hidden>');
  var ph = function () { return innerWidth < 720; };
  var acts = X.el('<div class="acts" role="group" aria-label="Оживить" hidden></div>'); bar.appendChild(acts);
  var lay = X.el('<div class="acts lay" role="group" aria-label="Что показать" hidden></div>'); bar.appendChild(lay);
  function live() {
    if (!api || !o.acts) return; var L = ACTS.filter(function (q) { return api.can(q[0]); }); if (!L.length) return;
    acts.innerHTML = L.map(function (q) { return '<button type="button" data-a="' + q[0] + '" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true">' + q[2] + '</svg>' + q[1] + '</button>'; }).join(''); rows(); api.refit();
  }
  function rows() { var x = mode === 'xray' && lay.firstChild; acts.hidden = !acts.firstChild || !!x || mode === 'ink' || mode === 'explode'; lay.hidden = !x; }
  acts.onclick = function (e) { var b = e.target.closest('button'); if (b && api) api.act(b.dataset.a); };
  lay.onclick = function (e) { var b = e.target.closest('button'); if (!b || !api) return; iso = iso === b.dataset.s ? null : b.dataset.s; $$('button', lay).forEach(function (q) { q.setAttribute('aria-pressed', q.dataset.s === iso ? 'true' : 'false'); }); card(null); api.focus(null); api.iso(iso); };
  function layers() { if (!api || !window.SYS || !api.sys) return; var have = {}; api.sys.R.forEach(function (r) { have[SYS.PID[r.pid][1]] = 1; }); lay.innerHTML = SYS.LIST.filter(function (q) { return q[2].some(function (n) { return api.sys.R.some(function (r) { return r.pid === n; }); }); }).map(function (q) { return '<button type="button" data-s="' + q[0] + '" aria-pressed="false" style="--c:#' + ('00000' + SYS.COL[q[0]].toString(16)).slice(-6) + '"><i></i>' + q[1] + '</button>'; }).join(''); rows(); if (mode === 'xray') api.refit(); }
  function onact(k, v) { var b = $('[data-a="' + k + '"]', acts); if (b) b.setAttribute('aria-pressed', v > .5 ? 'true' : 'false'); }
  bar.appendChild(sl);
  var seg = X.seg(o.modes || MODES, 'paint', function (m) { set(m); }, 'Как показать'); bar.appendChild(seg);
  function dark() { var on = mode === 'xray' && R.getBoundingClientRect().bottom > 70 && !dead; document.documentElement.classList.toggle('dk', on); }
  function set(m) { if (!api || !api.mode) return; mode = m; if (iso) { iso = null; $$('button', lay).forEach(function (q) { q.setAttribute('aria-pressed', 'false'); }); api.iso(null); } api.mode(m); R.classList.toggle('dark', m === 'xray'); sl.hidden = !(m === 'cut' || m === 'explode'); sl.value = 100; sl.style.setProperty('--v', '100%'); rows(); dark(); api.refit(); if (o.onmode) o.onmode(m); }
  sl.oninput = function () { sl.style.setProperty('--v', sl.value + '%'); if (api) api.amount(sl.value / 100); };
  function norm(q) { return !q ? null : Array.isArray(q) ? { n: q[0], t: q[1], more: q[2], how: q[3] ? (q[3][0] === '<' ? q[3] : '<p>' + q[3] + '</p>') : '', who: q[4] || '' } : q; }
  function card(s, h) {
    if (prt) { prt.remove(); prt = null; } if (!s && !h) { if (api) api.shift(0, 0); return; } var q = norm(s ? o.part(s.k, s) : o.find(h)); if (!q) return;
    var T = [['t', 'Что это'], ['how', 'Как работает'], ['who', 'Кто сделал']].filter(function (z) { return q[z[0]]; });
    prt = X.el('<div class="prt" role="region" aria-live="polite" data-t><button type="button" class="ic x" aria-label="Закрыть">' + X.I.x + '</button><h3>' + q.n + '</h3><div class="pt"></div>' + (q.more ? '<div class="more">' + q.more + '</div>' : '') + '</div>');
    var pt = $('.pt', prt); function show(k) { pt.innerHTML = X.k(q[k]); X.terms({ querySelectorAll: function () { return [pt]; } }); }
    if (T.length > 1) { var sg = X.seg(T, 't', show, 'О детали'); sg.classList.add('sm'); prt.insertBefore(sg, pt); prt.classList.add('tb'); }
    R.appendChild(prt); show('t'); $('.x', prt).onclick = function () { api.focus(null); card(null); };
    if (!ph() || full) api.shift(-Math.min(.2, (prt.offsetWidth * .5) / R.offsetWidth), 0);
  }
  tls.onclick = function (e) { var b = e.target.closest('button'); if (!b || !api) return; var z = b.dataset.z; if (z === 'full') wide(!full); else api.zoom(z === 'in' ? .72 : 1.38); };
  function wide(v) { full = v; R.classList.toggle('full', v); document.documentElement.classList.toggle('lock', v); $('[data-z=full]', tls).innerHTML = v ? ICO.back : ICO.full; $('[data-z=full]', tls).setAttribute('aria-label', v ? 'Свернуть' : 'На весь экран'); if (api) { api.free(v); if (!v) { api.focus(null); card(null); } setTimeout(function () { if (api) api.refit(); }, 30); } }
  function key(e) { if (e.key === 'Escape' && full) wide(false); }
  addEventListener('keydown', key); addEventListener('scroll', dark, { passive: true });
  o.make(st, { onact: onact, onpick: card, onpart: o.find ? function (h) { card(null, h); } : null, name: o.name || null, top: function () { return ph() && !full ? 4 : $('.ttl', R).offsetTop + $('.ttl', R).offsetHeight - 14; }, bot: function () { return ph() && !full ? 6 : R.offsetHeight - bar.offsetTop + 6; } }).then(function (a) { if (!a) return; if (dead) { a.destroy(); return; } api = a; R.api = a; R.set = function (m) { seg.set(m); set(m); }; a.onlive = live; if (a.nutro) a.nutro.then(function () { if (!dead) layers(); }); if (o.ready) o.ready(a, R); if (o.start) { seg.set(o.start); a.ready.then(function () { set(o.start); }); } }).catch(function (e) { console.warn(e); st.classList.add('v3-no'); });
  return { el: R, set: function (m) { seg.set(m); set(m); }, off: function () { dead = true; removeEventListener('keydown', key); removeEventListener('scroll', dark); document.documentElement.classList.remove('dk', 'lock'); if (api) api.destroy(); } };
};

/* ---------- карточка самолёта ---------- */
X.cp = function (p) { var s = K.sale(p); return '<a class="cp" href="#p/' + p.id + '"><span class="im">' + X.pimg(p) + '</span>' + (s ? '<span class="sl">$' + p.p.usd.usd + '</span>' : '') + '<strong>' + esc(K.name(p)) + K.nk(p) + '</strong><small>' + K.CLS[p.cls] + ', ' + K.C[p.c] + ', ' + K.br(p.g || p.h) + '</small></a>'; };

/* ---------- самолёты ---------- */
var F = { q: '', c: '', t: '', s: '' };
X.route('planes', function (a, m) {
  if (a === 'ussr6') F.s = 'r6'; else if (a === 'heli') F.t = 'exp_helicopter'; else if (a === 'sale') F.s = 'sale';
  m.innerHTML = '<div class="wrap sec" style="padding-bottom:40px"><h1>Авиация</h1><p class="lead" style="margin-top:20px">Все премы, которые есть в игре, и старшие ранги СССР, вместе с вертолётами. Выбери и разбери.</p><div class="flt"><label class="inp">' + X.I.find + '<input type="search" placeholder="Название или прозвище" aria-label="Найти машину" autocomplete="off" value="' + esc(F.q) + '"></label>' + sel('s', 'Все машины', [['prem', 'Только премы'], ['sale', 'Со скидкой сейчас'], ['r6', 'СССР, 6 ранг'], ['r7', 'СССР, 7 ранг'], ['r8', 'СССР, 8 и 9 ранг']]) + sel('t', 'Любая работа', [['exp_assault', 'Штурмовики'], ['exp_fighter', 'Истребители'], ['exp_bomber', 'Бомбардировщики'], ['exp_helicopter', 'Вертолёты']]) + sel('c', 'Любая страна', Object.keys(K.C).map(function (k) { return [k, K.C[k]]; })) + '</div><div class="rn"></div><div class="lst"></div></div>';
  function sel(k, all, L) { return '<span class="sel"><select data-k="' + k + '" aria-label="' + all + '"><option value="">' + all + '</option>' + L.map(function (l) { return '<option value="' + l[0] + '"' + (F[k] === l[0] ? ' selected' : '') + '>' + l[1] + '</option>'; }).join('') + '</select></span>'; }
  var lst = $('.lst', m), rn = $('.rn', m), RN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'];
  var nm = function (s) { return String(s).toLowerCase().replace(/ё/g, 'е').replace(/[^a-zа-я0-9|]/g, ''); };
  function draw() {
    var q = nm(F.q), L = K.P.filter(function (p) { if (F.c && p.c !== F.c || F.t && p.cls !== F.t || F.s === 'prem' && !p.prem || /^r\d/.test(F.s) && (p.c !== 'ussr' || p.prem && F.s !== 'r6' || (F.s === 'r6' ? !p.r6 : F.s === 'r7' ? p.r !== 7 : p.r < 8)) || F.s === 'sale' && !K.sale(p)) return false; if (!q) return true; var t = K.type(p) || {}; return nm([p.n, p.f, p.id, K.tx(p)[0], (K.nick(p) || {}).n, t.nato, t.idx].join('|')).indexOf(q) >= 0; }), G = {};
    L.forEach(function (p) { (G[p.r] = G[p.r] || []).push(p); });
    lst.innerHTML = L.length ? Object.keys(G).sort(function (a, b) { return b - a; }).map(function (r) { return '<div class="rk" id="r' + r + '"><h2>Ранг ' + RN[r] + '</h2><span>' + G[r].length + ' ' + pl(G[r].length, 'машина', 'машины', 'машин') + '</span></div><div class="gp">' + G[r].sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); }).map(X.cp).join('') + '</div>'; }).join('') : '<p class="lead" style="margin-top:48px">Такого нет. Сбрось фильтр или напиши короче.</p>';
    $$('.gp', lst).forEach(function (g) { X.rows(g, function (c) { return c > 3 ? 2 : c > 1 ? 3 : 4; }); });
    var R = Object.keys(G).sort(function (a, b) { return b - a; }); rn.hidden = R.length < 2; rn.innerHTML = '<span>Ранг</span>' + R.map(function (r) { return '<button type="button" data-r="' + r + '" aria-label="Ранг ' + r + '">' + RN[r] + '</button>'; }).join('');
  }
  rn.onclick = function (e) { var b = e.target.closest('button'); if (b) $('#r' + b.dataset.r, m).scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); };
  draw(); $('input', m).oninput = function () { F.q = this.value; draw(); };
  $$('select', m).forEach(function (s) { s.onchange = function () { F[s.dataset.k] = s.value; draw(); }; });
  return { t: 'Авиация' };
});

/* ---------- один самолёт ---------- */
X.route('p', function (id, m) {
  var p = K.by[id]; if (!p) { location.hash = '#planes'; return; }
  var t = K.type(p), e = K.eng(p), x = K.tx(p), f = K.firm(t.firm), tr = K.traits(p), S = K.sets(p), pr = K.price(p), jet = JET.test(e.e[5]), nt = (GUIDE.notes || {})[id] || {}, W = K.arms(p), R = K.radar(p), Q = K.rwr(p), nk = K.nick(p);
  var st = X.stage(m, { title: esc(K.name(p)) + K.nk(p), alt: (K.heli(p) ? 'Модель вертолёта ' : 'Модель самолёта ') + p.n, sub: K.rank(p) + ', ' + K.CLS[p.cls] + ', ' + K.C[p.c] + ', рейтинг ' + K.br(p.g || p.h), part: function (k) { return part(p, k); }, find: function (h) { if (h.pid === 1 || h.part === 6 && !h.pid && !/^(v12|i12|h24|r\d+)$/.test(e.e[5])) return part(p, 'engine'); if (h.pid === 4) return part(p, 'radar'); if (h.pid === 6) return part(p, 'cockpit'); if (h.pid === 7 || h.part === 10) return p.guns.length ? part(p, 'gun') : null; if (h.pid === 9) return part(p, 'flare'); if (h.pid === 14) return part(p, 'rwr'); if (h.pid === 17) return part(p, 'armor'); if (h.part === 14 && p.x && p.x.rad && p.x.rad.ir) return part(p, 'irst'); return PARTS.find(p, h); },
    name: function (h) { return h.pid === 1 ? 'Двигатель' : h.pid === 4 ? 'Радар' : h.pid === 6 ? 'Кабина' : h.pid === 7 ? 'Пушка' : h.pid === 9 ? 'Ловушки' : h.pid === 14 ? 'Антенны СПО' : h.pid === 17 ? 'Броня' : PARTS.name(p, h); },
    acts: 1, make: function (el, o) { return X.plane3d(el, p, { onpick: o.onpick, onact: o.onact, onpart: o.onpart, name: o.name, top: o.top, bot: o.bot, side: X.edge(), az: .62, el: .2, pad: 1.22 }); }, ready: function (a) { a.ready.then(function () { if (!matchMedia('(prefers-reduced-motion:reduce)').matches) a.intro(1.9); }); } });
  var sub = X.el('<div class="sub"><div class="wrap"><b>' + esc(K.name(p)) + '</b><a href="#who" data-to="who">Кто это</a>' + (W.length || p.guns.length ? '<a href="#set" data-to="set">' + (W.length ? 'Подвесы' : 'Оружие') + '</a>' : '') + (R || Q ? '<a href="#eye" data-to="eye">Радар</a>' : '') + '<a href="#kin" data-to="kin">Родня</a></div></div>'); m.appendChild(sub);
  var spd = p.spd ? nf(Math.round(p.spd / 10) * 10, 0) + ' км/ч' : '';
  m.appendChild(X.el('<section class="sec" id="who"><div class="wrap"><div class="who"><div data-t class="rv"><p class="big">' + t.hist + '</p>' + (x[2] ? '<p>' + x[2] + '</p>' : '') + '</div><dl class="fx rv" style="--i:1">' + [
    ['Почему ' + (nk ? nk.n : ''), nk && nk.w], ['Код НАТО', t.nato ? t.nato + ' <button type="button" class="tm q" data-w="nato" aria-label="Что такое код НАТО">?</button>' : ''], ['На заводе', t.idx], ['Фирма', f ? '<a class="lnk" href="#f/' + f.k + '">' + f.n + '</a>' : ''], ['Первый полёт', t.year], ['Двигатель', '<a class="lnk" href="#e/' + e.k + '">' + e.e[2] + (e.n > 1 ? ' ×' + e.n : '') + '</a>'], ['Скорость', spd], ['Цена', pr[0] + (pr[1] ? ', ' + pr[1] : '')]
  ].filter(function (q) { return q[1]; }).map(function (q) { return '<div><dt>' + q[0] + '</dt><dd>' + q[1] + '</dd></div>'; }).join('') + '</dl></div><div class="pc" data-t><div class="rv"><h3><i>+</i>Сильный</h3><ul>' + tr.good.map(li).join('') + '</ul></div><div class="m rv" style="--i:1"><h3><i>−</i>Слабый</h3><ul>' + tr.bad.map(li).join('') + '</ul></div></div></div></section>'));
  var bay = W.length ? X.bay(m, p, S, nt) : null;
  if (!W.length && p.guns.length) m.appendChild(X.el('<section class="sec" id="set"><div class="wrap"><h2 class="rv">Оружие</h2><p class="lead rv">Под крыло ничего не вешается, бьёшь только тем, что внутри.</p><div class="gw rv" style="margin-top:34px">' + K.guns(p).map(function (g) { return '<a class="cw" href="#w/' + encodeURIComponent('g:' + g.n) + '">' + X.wimg('g:' + g.n) + '<strong>' + esc(K.nb(g.n)) + (g.q > 1 ? ' ×' + g.q : '') + '</strong><small>' + nf(g.i.c) + ' мм' + (g.mg ? ', пулемёт' : '') + '</small></a>'; }).join('') + '</div></div></section>'));
  var RD = K.rdr(p), QS = K.spo ? K.spo(p) : null, ra = RD ? '#r/' + RD.k + '/' + p.id : '#l/radar'; if (R || Q) m.appendChild(X.el('<section class="sec" id="eye"><div class="wrap"><h2 class="rv">Что он видит и слышит</h2><div class="two">' + (R ? '<div class="rv" data-t><a class="cvl" href="' + ra + '" aria-label="Включить радар"><canvas class="sc" data-s="radar" width="640" height="640"></canvas></a><h3>' + R.n + '</h3>' + (RD ? '<p>' + RD.t + '</p>' : '') + R.L.map(function (l) { return '<p>' + X.k(l) + '</p>'; }).join('') + '<p class="cta"><a class="btn" href="' + ra + '">Включить</a><a class="lnk" href="#l/radar">Как читать экран</a></p></div>' : '') + (Q ? '<div class="rv" data-t style="--i:1"><a class="cvl" href="#s/' + p.id + '" aria-label="Включить СПО"><canvas class="sc" data-s="spo" width="640" height="640"></canvas></a><h3>' + (QS ? QS.n : 'СПО') + '</h3><p>СПО: слышит чужие радары и пищит.</p>' + Q.L.map(function (l) { return '<p>' + l + '</p>'; }).join('') + '<p class="cta"><a class="btn" href="#s/' + p.id + '">Включить</a><a class="lnk" href="#l/spo">Понять, кто пищит</a></p></div>' : '') + '</div></div></section>'));
  var kin = K.kin(p), fam = K.planesOf(t.firm).filter(function (q) { return q !== p && kin.indexOf(q) < 0; }).sort(function (a, b) { return Math.abs(a.h - p.h) - Math.abs(b.h - p.h); }), KL = kin.slice(0, 8), rest = fam.slice(0, Math.max(0, 8 - KL.length));
  if (KL.length + rest.length) m.appendChild(X.el('<section class="sec" id="kin"><div class="wrap"><h2 class="rv">' + (f ? f.n : 'Родня') + '</h2>' + (f ? '<p class="lead rv" data-t>' + f.t + '</p>' : '') + '<div class="gp">' + KL.concat(rest).map(X.cp).join('') + '</div>' + (f && fam.length + kin.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#f/' + f.k + '">Все самолёты фирмы</a></p>' : '') + '</div></section>'));
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (a) { a.forEach(function (q) { if (q.isIntersecting) $$('.sub a', m).forEach(function (l) { l.classList.toggle('on', l.dataset.to === q.target.id); }); }); }, { rootMargin: '-30% 0px -60% 0px' }) : null;
  if (io) $$('section[id]', m).forEach(function (s) { io.observe(s); });
  var sc = X.scopes ? X.scopes(m, p) : null;
  return { t: p.n, off: function () { st.off(); if (bay) bay.off(); if (io) io.disconnect(); if (sc) sc(); } };
});
function li(s) { return '<li>' + X.k(s) + '</li>'; }
function nmDiff(a, p) { var n = function (s) { return String(s).toLowerCase().replace(/[^a-zа-я0-9]/g, ''); }; return n(a) !== n(p.n); }

X.lessonOf = function (a) { var k = a.k; return { agt: 'cam', agi: 'cam', gbt: 'gbt', agl: 'laser', beam: 'beam', cmd: 'cmd', gbl: 'gbl', gbs: 'point', arm: 'arm', rk: 'rockets', bm: 'bombs', cl: 'bombs', np: 'bombs', ir: 'heat', sarh: 'radarm', arh: 'radarm', cmd_aa: 'heat', gun: 'guns', ash: 'radarm', tp: 'bombs' }[k] || 'fly'; };

X.cw = function (i, a, q) { return '<a class="cw" href="#w/' + i + '">' + X.wimg(i) + '<strong>' + esc(K.nb(a.n)) + '</strong><small>' + K.short(a) + (q ? '<br>' + q : '') + '</small></a>'; };

/* ---------- двигатель ---------- */
/* ---------- фирма ---------- */
X.route('f', function (k, m) {
  var f = K.firm(k); if (!f) { location.hash = '#planes'; return; } var L = K.planesOf(k).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); });
  m.innerHTML = '<section class="sec" style="padding-bottom:0"><div class="wrap"><h1>' + f.n + '</h1><p class="cap" style="margin-top:14px;font-size:18px">' + f.at + '</p><p class="lead" style="margin-top:26px" data-t>' + f.t + '</p></div></section><section class="sec" style="padding-top:48px"><div class="wrap"><div class="rk" style="margin-top:0"><h2>На сайте</h2><span>' + L.length + ' ' + pl(L.length, 'самолёт', 'самолёта', 'самолётов') + '</span></div><div class="gp">' + L.map(X.cp).join('') + '</div></div></section>';
  return { t: f.n };
});

/* ---------- главная ---------- */
X.route('home', function (a, m) {
  var HL = ['a_10a_early', 'su_25tm', 'j_15', 'jh_7a_prototype', 'mig_29_9_12_sniper'], hn = (+X.mem('hn') || 0) % HL.length, H = K.by[X.mem('hero') || HL[hn]], sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); });
  m.innerHTML = '<section class="hs"><div class="hk"><div class="stg"></div><div class="ht h0 on"><h1>Разбери самолёт до винтика</h1><div><p class="lead">388 машин War Thunder: все премы и шестой ранг СССР. Кто это, чем бьёт, как на нём выжить.</p><p class="cta"><a class="btn a" href="#planes">Выбрать самолёт</a><a class="btn o" href="#l/fly">Первый урок</a></p></div></div><div class="ht"><h2>Снаружи</h2><p class="lead">Каждый самолёт стоит в своей раскраске. Крути, приближай, жми на точки.</p></div><div class="ht"><h2>Внутри</h2><p class="lead">Два мотора, баки, радар, кресло, пушка. Разрежь и посмотри, что где лежит.</p></div><div class="ht"><h2>По частям</h2><p class="lead">У каждой детали своя история: зачем придумали, кто сделал, где ещё стоит.</p></div></div></section>' +
    '<section class="sec"><div class="wrap"><h2 class="rv">С чего начать</h2><ol class="st3"><li class="rv"><a href="#keys"><h3>Поставь кнопки</h3><p>Раскладка для правши, где всё под рукой. Каждая кнопка объяснена.</p></a></li><li class="rv" style="--i:1"><a href="#learn"><h3>Пройди уроки</h3><p>Сначала смотришь, как надо, потом делаешь сам. По минуте на урок.</p></a></li><li class="rv" style="--i:2"><a href="#p/su_25tm"><h3>Возьми штурмовик</h3><p>Су‑39 прощает ошибки: 16 ракет по танкам и камера, которая держит цель.</p></a></li></ol></div></section>' +
    '<section class="sec" style="padding-top:0"><div class="wrap"><div class="bn"><a class="b1 rv" href="#arms"><div><h2>Оружие</h2><p>476 ракет, бомб и торпед. Что летит на тепло, что на лазер, что просто падает.</p></div><div class="lw" aria-hidden="true">' + [253, 352, 126, 56, 307, 336].map(function (i) { return X.wimg(i); }).join('') + '</div></a><a class="b2 dk rv" href="#l/spo"><h2>СПО</h2><p>Почему пищит и куда крутить.</p><canvas class="sc" data-s="spo" width="600" height="600"></canvas></a><a class="b3 dk rv" href="#l/radar"><h2>Радар</h2><p>Каждая чёрточка на экране.</p><canvas class="sc" data-s="radar" width="600" height="600"></canvas></a><a class="b4 rv" href="#dict"><h2>Словарь</h2><p>Нажал на слово, и всё понятно.</p><div class="wd" aria-hidden="true">' + ['НАР', 'ПРР', 'нотч', 'БВБ', 'КАБ', 'ОЛС', 'СНДЦ', 'ГСН', 'CCIP', 'MSL'].map(function (w) { return '<span>' + w + '</span>'; }).join('') + '</div></a><a class="b5 rv" href="#planes/ussr6"><h2>6 ранг СССР</h2><p>Кого качать первым.</p>' + X.pimg(K.by.su_25 || K.by.su_25k, 1) + '</a></div></div></section>' +
    (sale.length ? '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Сейчас со скидкой</h2><div class="gp">' + sale.slice(0, 8).map(X.cp).join('') + '</div>' + (sale.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#planes/sale">Все со скидкой</a></p>' : '') + '</div></section>' : '');
  var hs = $('.hs', m), st = $('.stg', m), T = $$('.ht', m), api = null, dead = false, step = -1, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  X.plane3d(st, H, { pins: false, auto: false, az: .58, el: .2, fit: .92 }).then(function (q) { if (!q) return; if (dead) { q.destroy(); return; } api = q; st.api = q; var V0 = view(0); q.shift(V0[3], V0[4], 1); q.st.d = q.st.td = V0[2]; q.ready.then(function () { if (!still) q.intro(2.4); step = -1; on(); }); }).catch(function () { st.classList.add('v3-no'); });
  /* азимут, высота, расстояние, сдвиг кадра */
  function view(s) { var w = innerWidth / innerHeight > 1.25, n = innerWidth < 720; return s === 0 ? [.58, .2, w ? 1.14 : n ? 1.06 : 1, w ? .09 : 0, w ? .01 : n ? .01 : -.02] : s === 1 ? [1.0, .16, w ? .84 : n ? 1.12 : .9, w ? .1 : 0, n ? .07 : w ? -.06 : -.08] : s === 2 ? [1.12, .3, w ? 1.04 : n ? 1.12 : 1, w ? .1 : 0, n ? .07 : -.08] : [.92, .34, w ? 1.74 : n ? 1.84 : 1.5, w ? .06 : 0, n ? .07 : w ? -.05 : -.1]; }
  function on() {
    var r = hs.getBoundingClientRect(), h = r.height - innerHeight, k = Math.max(0, Math.min(1, -r.top / Math.max(1, h))), s = k < .16 ? 0 : k < .44 ? 1 : k < .72 ? 2 : 3;
    if (s !== step) {
      step = s; T.forEach(function (t, i) { t.classList.toggle('on', i === s); });
      if (api) { api.nutro.then(function () { if (dead || step !== s || !api.mode) return; api.mode(s === 2 ? 'cut' : s === 3 ? 'explode' : 'paint'); var V = view(s); api.view(V[0], V[1], V[2]); api.shift(V[3], V[4]); }); }
    }
  }
  X.mem('hn', hn + 1); addEventListener('scroll', on, { passive: true }); on();
  var sc = X.scopes ? X.scopes(m, H) : null;
  return { off: function () { dead = true; removeEventListener('scroll', on); if (api) api.destroy(); if (sc) sc(); } };
});
})();
