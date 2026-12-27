/* Все моторы: тёмный зал, в каждой рамке один двигатель в разрезе */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, H = document.documentElement;
var GR = [['pis', /^(v12|i12|h24)$/, 'Рядные', 'Цилиндры в два ряда, остужает вода. Нос у самолёта выходит узкий и быстрый.'], ['rad', /^r\d+$/, 'Звёзды', 'Цилиндры стоят кругом, остужает встречный ветер. Толстые, зато живучие.'], ['jet', /^tj$/, 'Первые реактивные', 'Сжал воздух, поджёг, выбросил назад. Винта больше нет.'], ['ab', /^(ab|fa)$/, 'С форсажем', 'За турбиной льют ещё керосин. Тяги в полтора раза больше, топливо кончается на глазах.'], ['fan', /^tf$/, 'Двухконтурные', 'Часть воздуха идёт мимо огня. Струя холоднее, ракете труднее, керосина уходит меньше.'], ['tp', /^(tp|ts)$/, 'Турбовинтовые и вертолётные', 'Внутри реактивный, а почти вся сила уходит на винт.'], ['rk', /^rk$/, 'Ракетный', 'Воздух не нужен. Горит две минуты, потом ты планёр.']];
var cur = '';
X.route('engines', function (a, m) {
  var N = {}; K.P.forEach(function (p) { var e = K.eng(p); if (e) N[e.k] = (N[e.k] || 0) + 1; }); if (GR.some(function (g) { return g[0] === a; })) cur = a;
  m.innerHTML = '<section class="ens"><div class="wrap">' + X.hub('eng') + '<h1>Моторы</h1><p class="lead">' + EN.length + ' двигателя, от поршней до форсажа. Каждый можно завести, замедлить и разобрать.</p><div class="enf"></div><div class="enl"></div></div></section>';
  var bar = X.seg([['', 'Все']].concat(GR.map(function (g) { return [g[0], g[2]]; })), cur, function (v) { cur = v; draw(); X.set('engines' + (v ? '/' + v : '')); }, 'Какие моторы'); $('.enf', m).appendChild(bar);
  function card(e, i) { var n = N[e[0]] || 0; return '<a class="enc" href="#e/' + e[0] + '"><span><img src="img/eng/' + e[0] + '.webp" width="720" height="450" alt="" loading="' + (i < 4 ? 'eager' : 'lazy') + '" decoding="async"></span><b>' + e[4] + '</b><strong>' + e[2] + '</strong><small>' + e[3] + '<br>' + e[8] + (n ? ' <em>на ' + n + ' ' + K.pl(n, 'машине', 'машинах', 'машинах') + '</em>' : '') + '</small></a>'; }
  function draw() { var k = 0; $('.enl', m).innerHTML = GR.filter(function (g) { return !cur || g[0] === cur; }).map(function (g) { var L = EN.filter(function (e) { return g[1].test(e[5]); }).sort(function (a, b) { return parseInt(a[4], 10) - parseInt(b[4], 10); }); return '<div class="enh"><h2>' + g[2] + '</h2><p>' + g[3] + '</p></div><div class="eng2">' + L.map(function (e) { return card(e, k++); }).join('') + '</div>'; }).join(''); }
  draw(); H.classList.add('nt'); document.body.classList.add('ntb');
  return { t: 'Моторы', off: function () { H.classList.remove('nt'); document.body.classList.remove('ntb'); } };
});
})();
