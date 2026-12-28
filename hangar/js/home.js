/* Главная: слоган, поиск, машина дня в 3D. Ниже вопросы, с которыми сюда приходят */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc, pl = K.pl;
/* машина дня меняется в полночь по часам игрока */
var DAY = ['su_25', 'mi_28nm', 'a_10a_early', 'ka_50', 'mig_29_9_12_sniper', 'su_25tm', 'f_14d', 'jh_7a_prototype', 'j_15'];
function today() { var d = new Date(), n = Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5), L = DAY.filter(function (i) { return K.by[i]; }); return K.by[L[((n - 20814) % L.length + L.length) % L.length]]; }
/* что игрок открывал: до восьми последних машин, только в его браузере */
X.seen = function (id) { var L = X.mem('seen') || []; if (id) { L = [id].concat(L.filter(function (z) { return z !== id; })).slice(0, 8); X.mem('seen', L); } return L; };

X.route('home', function (a, m) {
  var p = today(), nk = K.nick(p), x = K.tx(p), sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); }), nh = K.P.filter(K.heli).length, np = K.P.length - nh, seen = X.seen().map(function (i) { return K.by[i]; }).filter(Boolean), ne = (window.EN || []).length;
  var fast = (seen.length > 2 ? seen : ['su_25', 'mi_28nm', 'a_10a_early', 'mig_29_9_12_sniper', 'su_33'].map(function (i) { return K.by[i]; }).filter(Boolean)).slice(0, 5);
  var DO = [['#planes', 'Самолёты', np], ['#planes/heli', 'Вертолёты', nh], ['#tanks', 'Танки и зенитки', X.GVS.length], ['#engines', 'Моторы', ne]];
  var Q = [
    ['find', 'Купил машину. Что на неё вешать?', 'У каждой готовые наборы: на танки, на зенитку, на самолёты.', X.wimg(253)],
    ['#l/spo', 'Пищит в кабине. Это по мне?', 'Кто на тебя смотрит, с какой стороны и пора ли уходить.', '<canvas class="sc" data-s="spo" width="420" height="420"></canvas>'],
    ['#when', 'Когда пускать ракету?', 'С какой дальности попадёт, а когда выбросишь зря.', X.wimg(352)],
    ['#v/leo', 'Куда стрелять танку?', 'Разрежь его и посмотри, где снаряды и люди.', '<img src="img/v/leo.webp" alt="" loading="lazy" decoding="async">'],
    ['#stat/su_33+mig_29_9_12_sniper', 'Кто кого: Су‑33 или МиГ‑29?', 'Поставь любые две машины рядом.', X.pimg(K.by.su_33 || p)],
    ['#keys', 'Какие кнопки поставить?', 'Раскладка для правши и файл, который загружается в игру.', '<kbd>R</kbd><kbd>Пробел</kbd>'],
    ['#l/fly', 'Ни разу не летал', 'Первый урок на минуту. Сначала смотришь, потом делаешь сам.', X.pimg(K.by.su_25 || p)]
  ];
  m.innerHTML = '<section class="hm"><div class="hmm"><div class="stg"></div><img class="hmp" src="img/b/' + p.id + '.webp" alt=""></div>' +
    '<div class="hmt"><h1>То, чему тебя не научили в War Thunder</h1><p class="lead">Изучи технику, разберись в вооружении и освой игровые механики.</p>' +
    '<button type="button" class="hmf">' + X.I.find + '<span>Найти технику</span><kbd>/</kbd></button>' +
    '<p class="hmq"><span>' + (seen.length > 2 ? 'Недавно смотрел' : 'Часто открывают') + '</span>' + fast.map(function (z) { return '<a href="#p/' + z.id + '">' + esc(K.name(z)) + '</a>'; }).join('') + '</p></div>' +
    '<div class="hmd"><small>Машина дня</small><h2><a href="#p/' + p.id + '">' + esc(K.name(p)) + (nk ? ' «' + esc(nk.n) + '»' : '') + '</a></h2><p>' + x[1] + '</p><p class="hml"><a href="#p/' + p.id + '">Чего ждать</a>' + (p.w.length ? '<a href="#p/' + p.id + '/set">Что повесить</a>' : '') + '<a href="#p/' + p.id + '/hist">Откуда взялась</a></p></div>' +
    '<nav class="hmn" aria-label="Вся техника">' + DO.map(function (d) { return '<a href="' + d[0] + '"><b>' + d[1] + '</b><span>' + d[2] + '</span></a>'; }).join('') + '</nav></section>' +
    '<section class="sec hma"><div class="wrap"><h2 class="rv">С чем помочь?</h2><ul>' + Q.map(function (q) { return '<li class="rv"><a href="' + (q[0] === 'find' ? '#planes' : q[0]) + '"' + (q[0] === 'find' ? ' data-find' : '') + '><span class="t"><b>' + q[1] + '</b><small>' + q[2] + '</small></span><span class="i">' + q[3] + '</span></a></li>'; }).join('') + '</ul></div></section>' +
    (sale.length ? '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Сейчас со скидкой</h2><div class="gp">' + sale.slice(0, 8).map(X.cp).join('') + '</div>' + (sale.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#planes/sale">Все со скидкой</a></p>' : '') + '</div></section>' : '');
  var api = null, dead = false, box = $('.hm', m), st = $('.hm .stg', m);
  $('.hmf', m).onclick = X.find; $('[data-find]', m).onclick = function (e) { e.preventDefault(); X.find(); };
  /* пока 3D собирается, стоит готовая картинка. Коснулся: крутится, нажал коротко: открылась страница */
  X.plane3d(st, p, { pins: false, auto: false, bare: true, az: .62, el: .2, pad: innerWidth < 720 ? 1.08 : 1.16, onhit: function (h) { if (h) location.hash = '#p/' + p.id; }, name: function () { return 'Открыть ' + K.name(p); }, top: function () { return innerWidth < 720 ? 4 : 30; }, bot: function () { return innerWidth < 720 ? 4 : 30; } })
    .then(function (q) { if (!q) return; if (dead) { q.destroy(); return; } api = q; st.api = q; if (innerWidth > 999) q.shift(.075, 0, 1); q.ready.then(function (ok) { if (dead || !ok) return; setTimeout(function () { box.classList.add('go'); }, 260); }); }).catch(function () {});
  var sc = X.scopes ? X.scopes(m, null) : null;
  return { off: function () { dead = true; if (api) api.destroy(); if (sc) sc(); } };
});
})();
